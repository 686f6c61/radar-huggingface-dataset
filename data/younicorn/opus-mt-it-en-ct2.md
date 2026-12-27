# Younicorn/opus-mt-it-en-CT2

## Resumen

`Younicorn/opus-mt-it-en-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-it-en`, especializado en la traduccion de italiano a ingles. Lo publica el usuario Younicorn el 26 de diciembre de 2026 y esta pensado para inferencia optimizada: no es un modelo entrenado desde cero, sino una reempaquetado en formato CTranslate2 con cuantizacion de 8 bits (int8) disponible en dos carpetas (`float16/` e `int8_float16/`), lo que permite elegir la precision en tiempo de carga.

La propuesta de valor es el despliegue: reduce el tamano del repositorio a unos 0,3 GB y permite ejecutar traduccion en GPU CUDA o CPU con un consumo de memoria de proceso de entre 441 y 505 MB en carga ligera, segun los datos del autor. El modelo base es un transformer encoder-decoder de la familia OPUS-MT de Helsinki-NLP, entrenado sobre datos paralelos de OPUS.

Es relevante para desarrolladores que necesitan un motor de traduccion italiano-ingles ligero, autoalojado y de latencia baja, integrable en servicios con CTranslate2 en lugar de requerir un runtime de transformers completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (base: Helsinki-NLP/opus-mt-it-en), convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | Italiano (it) y ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversion a CTranslate2 del checkpoint `Helsinki-NLP/opus-mt-it-en`, un transformer encoder-decoder orientado a traduccion automatica neuronal. La conversion produce dos carpetas almacenadas: `float16/`, de 177 MB, que admite carga en tipos float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este ultimo para CPU Intel); e `int8_float16/`, de 93 MB, que carga unicamente en tipos int8. El tipo de computo se selecciona en el momento de la carga, de modo que un mismo artefacto sirve para distintos compromisos de precision y rendimiento.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste por RLHF o DPO. El entrenamiento corresponde al modelo base de Helsinki-NLP sobre corpus paralelos de OPUS; la contribucion de este repositorio es exclusivamente la conversion a CTranslate2 y la medicion de calidad y velocidad de cada variante.

## Capacidades

- Traduccion de texto de italiano a ingles.
- Inferencia en GPU CUDA y en CPU con el mismo artefacto CTranslate2.
- Seleccion del tipo de computo en tiempo de carga (float16, bfloat16, int8 y variantes int8_float16, int8_bfloat16, int8_float32, int16).
- Ejecucion de alto rendimiento: 219,1 frases/s en GPU con `float16/` y 169,4 frases/s en GPU con `int8_float16/`, segun las mediciones del autor sobre una RTX 4070 Ti.
- Calidad de traduccion medida en fleurs-it-en con chrF: 61,07 para `float16/` y 61,46 para `int8_float16/`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al par italiano-ingles.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Servicio de traduccion autoalojado italian-ingles: con 441-505 MB de memoria de proceso en carga ligera, el modelo se puede desplegar en un contenedor pequeno que traduzca textos de usuario sin depender de APIs externas.
- Traduccion por lotes de documentacion tecnica: a 219,1 frases/s en GPU con `float16/`, es adecuado para procesar volumenes altos de parrafos en pipelines offline.
- Localizacion de interfaces y catalogos de producto: chrF de 61,07 en fleurs-it-en permite generar borradores de traduccion para revision humana, reduciendo el coste de traduccion profesional.
- Motor de traduccion en CPU para entornos sin GPU: la carpeta `float16/` admite carga en int16 para CPU Intel, lo que permite ejecutar el modelo en servidores sin acelerador.
- Normalizacion de texto de entrada en un pipeline de NLP: traduccion previa de contenidos italianos a ingles para alimentar clasificadores, buscadores o sistemas de recuperacion entrenados en ingles.
- Backend de subtitulado o transcripcion traducida: traduccion por frases cortas de subtitulos generados en italiano, con latencia adecuada en GPU por el rendimiento de frases por segundo.
- Prototipos y pruebas de concepto: el tamano de 93 MB en `int8_float16/` facilita distribuir el modelo en entornos de desarrollo y pruebas con recursos limitados.

## Benchmarks y rendimiento

| Metrica | float16/ | int8_float16/ |
|---|---|---|
| Tamano del artefacto | 177 MB | 93 MB |
| Calidad (fleurs-it-en, chrF) | 61,07 | 61,46 |
| Velocidad (GPU, frases/s) | 219,1 | 169,4 |
| Memoria del proceso (carga ligera) | 505 MB | 441 MB |
| Dispositivos | CUDA, CPU | CUDA, CPU |

Mediciones del autor sobre una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA. La memoria indicada corresponde a una carga ligera; lotes mayores consumen mas. No se han publicado resultados de benchmarks del tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de traduccion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria del proceso medida es de 505 MB (`float16/`) y 441 MB (`int8_float16/`) en carga ligera, con la salvedad de que un lote mayor incrementa el consumo.
- GPU recomendadas: una NVIDIA RTX 4070 Ti (12 GB) es la referencia medida por el autor; el modelo cabe ampliamente en cualquier GPU consumer reciente con CUDA (incluidas RTX 3060, 4060, 4090), dado el tamano del artefacto.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con CUDA; tambien en CPU.
- Opciones de despliegue: CTranslate2 (runtime nativo, con GPU CUDA o CPU), y carga de la variante `float16/` en int16 para CPU Intel. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no implementan CTranslate2.
- Latencia y throughput estimados: 219,1 frases/s (float16) y 169,4 frases/s (int8_float16) en GPU RTX 4070 Ti; no se proporcionan cifras de velocidad en CPU.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| Younicorn/opus-mt-it-en-CT2 (`float16/`) | CTranslate2 | 177 MB | it-en | apache-2.0 | 219,1 frases/s en GPU; chrF 61,07 en fleurs-it-en |
| Younicorn/opus-mt-it-en-CT2 (`int8_float16/`) | CTranslate2 | 93 MB | it-en | apache-2.0 | 169,4 frases/s en GPU; chrF 61,46 en fleurs-it-en |
| Helsinki-NLP/opus-mt-it-en | Transformers | no disponible en la informacion | it-en | apache-2.0 | Modelo base sin conversion; requiere runtime de Transformers |
| Otros modelos de traduccion it-en | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparables en la informacion disponible |

## Limitaciones y advertencias

- El modelo solo cubre el par italiano-ingles; no traduce otros idiomas.
- No se ha medido el rendimiento en dominios especificos (juridico, medico, tecnico); la unica metrica de calidad disponible es chrF en fleurs-it-en.
- Riesgo de alucinacion y errores de fidelidad en frases largas o con terminologia especializada, comun en modelos de traduccion de la familia OPUS-MT.
- Sesgos de genero y culturales heredados del corpus paralelo de OPUS; no se documento ningun analisis de sesgo en el repositorio.
- No se ha verificado la calidad de las cuantizaciones int8 para casos de uso sensibles; el autor reporta una calidad ligeramente superior en `int8_float16/` (61,46 frente a 61,07 en chrF), pero con menor velocidad.
- La licencia apache-2.0 permite uso comercial; no obstante, no se ha publicado una evaluacion de conformidad con normativas sectoriales.
- El modelo y el repositorio cuentan con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.
- No se dispone de informacion sobre longitud de contexto maxima, parametros totales ni datos de entrenamiento originales; debe consultarse la model card del modelo base `Helsinki-NLP/opus-mt-it-en` para esos detalles.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-it-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-it-en
- Libreria CTranslate2: no se proporciona enlace en la informacion disponible
- Paper, blog, repositorio o demo adicionales: no disponibles
