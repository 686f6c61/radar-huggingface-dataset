# olaverse/YellowMIST-Glide-1.0-CY

## Resumen

YellowMIST-Glide-1.0-CY es un modelo de prediccion de siguiente palabra y autocompletado disenado especificamente para teclados y cajas de texto en dispositivos. Lo desarrolla Olaverse Labs y forma parte de la familia YellowMIST Glide, donde cada modelo cubre un grupo regional o de escritura; esta variante cubre el grupo cirilico con 55 idiomas. El problema que aborda es la baja calidad de los teclados moviles en idiomas con pocos recursos, ofreciendo sugerencias locales sin depender de la nube.

Arquitectura y tamano: es un decodificador estilo GPT-2 con 8 capas, dimension de modelo 320, 5 cabezas de atencion y una longitud de contexto de 512 tokens. Con aproximadamente 15,16 millones de parametros (15.160.640 segun los pesos safetensors), el modelo pesa unos 20 MB en formato int8 ONNX y genera una sugerencia en torno a 20 ms, lo que lo hace viable para ejecucion en CPU en el propio dispositivo.

Es relevante ahora porque la model card indica que este repositorio se ha movido a `olaverse/YellowMIST-Glide-1.0` (carpeta `CY/`) y que la mayoria de idiomas usan ya `olaverse/YellowMIST-Glide-1.1`. Aun asi, el repositorio se mantiene para versiones antiguas de la libreria `yellowmist`. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo GPT-2 (transformer) |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX) y fp32 (ONNX y checkpoint PyTorch) |
| Idiomas soportados | 55 idiomas del grupo cirilico (abk, abq, ady, agx, alt, ava, azj, bak, bel, bul, bxr, che, chu, chv, crh, dar, gag, inh, kaa, kaz, kbd, khk, kir, kjh, koi, kpv, krc, kum, lbe, lez, mdf, mhr, mkd, mrj, myv, nog, orv, oss, rmy, ron, rue, rus, sah, srp, tab, tat, tgk, tuk, tyv, udm, uig, ukr, uzn, xal, yrk) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), checkpoint PyTorch (`next.pt`), tokenizer JSON |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo GPT-2 con 8 capas, dimension oculta de 320 y 5 cabezas de atencion, con una ventana de contexto de 512 tokens. El tokenizador es un BPE a nivel de byte con un vocabulario de 16.384 tokens. La entrada al modelo ONNX se compone del token de idioma (por ejemplo, `rus_Cyrl`) seguido del texto ya tecleado; la salida son logits sobre el vocabulario y se toma la ultima posicion para predecir el siguiente token.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se menciona que la libreria `yellowmist` anade un postprocesado propio: completa la palabra a medio escribir mediante una busqueda en haz sobre las piezas que la componen, continua mientras el modelo tiene confianza, recurre a una lista de palabras (`bigram/<label>.tsv.gz`) como respaldo y aplica ajustes calibrados por idioma desde `calibration.json`. El parametro `eagerness` (0-1) controla cuantas sugerencias se muestran. Existe un cuaderno de ajuste fino para continuar el preentrenamiento y afinar los modelos YellowMIST con texto propio.

## Capacidades

- Prediccion de siguiente palabra y autocompletado de texto para teclados y cajas de texto.
- Finalizacion de palabras a medio escribir mediante busqueda en haz sobre piezas del tokenizador.
- Generacion de sugerencias con umbral de confianza calibrado por idioma (parametro `eagerness`).
- Respaldo a lista de palabras y bigramas cuando el modelo no alcanza la confianza suficiente.
- Soporte multilingue para 55 idiomas del grupo cirilico mediante tokens de idioma.
- Ejecucion en dispositivo (on-device) con ONNX Runtime sobre CPU.
- Inferencia de baja latencia (unos 20 ms por sugerencia) y huella reducida (unos 20 MB en int8).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Teclados moviles en idiomas cirilicos con pocos recursos: el modelo ofrece sugerencias de siguiente palabra en unos 20 ms y 20 MB, por lo que puede integrarse en teclados Android o iOS sin depender de la nube ni de conexion.
- Autocompletado en cajas de texto de aplicaciones: integrado mediante la libreria `yellowmist`, completa palabras y frases mientras el usuario escribe, con un umbral de confianza ajustable para no mostrar sugerencias erroneas.
- Procesamiento totalmente local y privado: al ejecutarse en el dispositivo con ONNX Runtime, el texto del usuario no sale del terminal, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Soporte de idiomas minoritarios en sistemas operativos: cubre 55 idiomas cirilicos (entre ellos kazajo, kirguis, tártaro, bashkir, udmurto, sajá) que los teclados comerciales suelen atender deficientemente.
- Ajuste fino para dominios concretos: el cuaderno de fine-tuning permite adaptar el modelo al vocabulario de un sector (medico, legal, tecnico) con texto propio y desplegarlo despues en el dispositivo.
- Prototipado de funciones de escritura asistida: la API de la libreria (`suggest(texto, idioma, eagerness)`) y la CLI permiten evaluar rapidamente la calidad de las sugerencias antes de integrarlas en produccion.
- Sistemas con recursos muy limitados: con 15 millones de parametros y formato int8, puede ejecutarse en CPU de moviles de gama baja o en navegador mediante ONNX Runtime Web.

## Benchmarks y rendimiento

La model card incluye resultados de YellowMIST-Bench (pista de siguiente palabra) sobre texto reservado. La metrica es el porcentaje de pulsaciones ahorradas con Tab. Se comparan el modo por defecto (corte fijo 0,4), el modo calibrado (ajustes de `calibration.json`) y una linea base de lista de palabras mas bigramas.

| Idioma | Ahorro por defecto | Ahorro calibrado | Precision calibrada | Ahorro bigrama | Uso |
|---|---|---|---|---|---|
| rus_Cyrl | 1,0% | 2,3% | 35,8% | 1,3% | glide + respaldo bigrama |
| ukr_Cyrl | 1,0% | 1,0% | 62,1% | 3,0% | solo glide |
| bul_Cyrl | 1,2% | 1,7% | 58,1% | 1,5% | solo glide |
| srp_Cyrl | 0,5% | 2,3% | 45,8% | 1,8% | glide + respaldo bigrama |
| kaz_Cyrl | 2,0% | 5,6% | 53,6% | 3,3% | glide + respaldo bigrama |
| mkd_Cyrl | 1,4% | 2,0% | 60,0% | 2,1% | glide + respaldo bigrama |
| bel_Cyrl | 1,2% | 2,9% | 43,0% | 2,2% | glide + respaldo bigrama |
| khk_Cyrl | 0,8% | 0,6% | 63,6% | 2,1% | solo glide |
| tgk_Cyrl | 2,1% | 2,7% | 61,8% | 2,2% | solo glide |
| uzn_Cyrl | 2,4% | 6,7% | 43,8% | 4,2% | glide + respaldo bigrama |
| kir_Cyrl | 2,2% | 5,2% | 51,6% | 3,8% | glide + respaldo bigrama |
| tat_Cyrl | 1,7% | 2,2% | 71,2% | 2,4% | solo glide |
| bak_Cyrl | 1,4% | 2,3% | 51,5% | 2,1% | glide + respaldo bigrama |
| kaa_Cyrl | 1,4% | 3,6% | 36,8% | 2,4% | glide + respaldo bigrama |
| sah_Cyrl | 5,8% | 7,4% | 48,4% | 2,7% | glide + respaldo bigrama |
| udm_Cyrl | 0,6% | 4,7% | 47,3% | 2,9% | glide + respaldo bigrama |
| che_Cyrl | 0,2% | 1,3% | 48,3% | 1,4% | solo bigrama |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta pensado para ejecucion en CPU. En int8 ocupa unos 20 MB en memoria.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. Una GPU no aporta ventajas significativas dado el tamano del modelo.
- Cabe en cualquier GPU de consumo, pero su destino natural es el dispositivo (movil, navegador, escritorio) sin acelerador dedicado.
- Opciones de despliegue: ONNX Runtime (recomendado, con `graph_optimization_level = ORT_ENABLE_BASIC`), libreria `yellowmist` en Python o JavaScript, CLI `yellowmist suggest`, y checkpoint PyTorch (`next.pt`) para ajuste fino.
- Latencia y throughput: aproximadamente 20 ms por sugerencia en el dispositivo segun la model card; no se detalla throughput agregado ni latencia en otros hardwares.
- Tamano del repositorio: 0,4 GB (incluye pesos fp32, int8 y checkpoint PyTorch).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de autocompletado en dispositivo (por ejemplo, modelos de teclado de Gboard, SwiftKey u otros modelos pequenos de prediccion). Los unicos datos comparativos disponibles son los de la linea base bigrama incluida en YellowMIST-Bench, que se recoge en la tabla de benchmarks anterior. Para el resto de alternativas, el dato figura como no disponible.

## Limitaciones y advertencias

- El repositorio esta marcado como movido: el modelo se mantiene para versiones antiguas de la libreria `yellowmist`; las versiones nuevas cargan desde `olaverse/YellowMIST-Glide-1.0` (carpeta `CY/`) y la mayoria de idiomas usan ya `olaverse/YellowMIST-Glide-1.1`.
- El ahorro de pulsaciones es modesto en varios idiomas (por debajo del 3% en ruso, ucraniano, bulgaro, serbio, macedonio, belga, khk y tártaro), por lo que el beneficio practico depende del idioma y de la calibracion.
- La precision calibrada varia entre el 35,8% (ruso) y el 71,2% (tártaro), lo que implica que una parte relevante de las sugerencias mostradas puede ser incorrecta.
- El modelo esta limitado al grupo cirilico; no cubre otros alfabetos ni scripts.
- La ventana de contexto es de solo 512 tokens, suficiente para autocompletado pero no para tareas de generacion de texto largo.
- No se documentan sesgos conocidos, pero al entrenarse sobre texto de idiomas con pocos recursos puede reflejar desequilibrios de dominio y vocabulario.
- Riesgo de alucinacion: al ser un modelo de prediccion de siguiente palabra, puede generar continuaciones plausibles pero incorrectas; la libreria mitiga esto con umbrales de confianza y respaldo a bigramas.
- Licencia Apache 2.0: permite uso comercial y modificacion, con las obligaciones habituales de atribucion y aviso de licencia.
- Para produccion, conviene validar la calibracion por idioma y el parametro `eagerness` con datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-CY
- Repositorio nuevo (carpeta CY): https://huggingface.co/olaverse/YellowMIST-Glide-1.0/tree/main/CY
- Version 1.1: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Cuaderno de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
