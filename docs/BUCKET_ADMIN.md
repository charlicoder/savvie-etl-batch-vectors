# Bucket Administration Docs

## Copy Test Data

`savviedev` account

```bash
aws s3 --profile=savviedev cp --recursive s3://savviedev-etl-surrogate-products/ s3://savviedev-test/

aws s3 --profile=savviedev cp --recursive s3://savviedev-test/ s3://savviedev-etl-surrogate-products/
```

`savviestage` account

```bash
aws s3 --profile=savviestage rm --recursive s3://savviestage-test/

aws s3 --profile=savviestage cp --recursive s3://savviestage-etl-surrogate-products/ s3://savviestage-test/
```

`savviestage` account

```bash
aws s3 --profile=savviestage rm --recursive s3://savviestage-test/

aws s3 --profile=savviestage cp --recursive s3://savviestage-etl-surrogate-products/ s3://savviestage-test/
```
