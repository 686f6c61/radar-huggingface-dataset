# smkrv/letopis-pii-mmbert-small-int8-coreml

## Resumen

`letopis-pii-mmbert-small-int8-coreml` es un clasificador de tokens (token classification) para deteccion y redaccion de datos personales (PII) en local, desarrollado por Sergey Makarov (usuario `smkrv`) como parte del proyecto Letopis. Se trata de un modelo derivado de `Horizon-Labs/pii-redactor-small`, a su vez basado en el backbone `jhu-clsp/mmBERT-small` de Johns Hopkins University CLSP, convertido a Core ML con cuantizacion de 8 bits (`LUT8`) para ejecutarse en la Apple Neural Engine (ANE) de macOS 14+ e iOS 17+.

El modelo resuelve un problema concreto: enmascarar nombres, direcciones, telefonos, correos, identificadores bancarios y secretos en texto multilingue sin enviar los datos a la nube, lo que resulta relevante para aplicaciones de privacidad en dispositivo y flujos de transcripcion local. Cubre 36 idiomas y 5 alfabetos (cirilico, latino, georgiano, armenio y griego), con un esquema de 17 clases de entidad y 69 etiquetas BIOES.

El paquete pesa 148,38 MiB (135,30 MiB del `MMBertPII.mlmodelc` mas 13,08 MiB del `tokenizer.json` minificado) y, segun la model card, alcanza una latencia p50 de 4,86 ms con `seq_len = 256` en una Apple M4, con el 98,75 % de las operaciones en la ANE y un 99,78 % de acuerdo en el argmax por token respecto a PyTorch FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (backbone `jhu-clsp/mmBERT-small`, 22 capas, `hidden_size = 384`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`input_ids` de forma `[1, 256]`) |
| Tipos de cuantizacion | LUT8 (tablas de consulta k-means de 8 bits en las 90 proyecciones lineales con mas de 10.000 parametros; embeddings de tokens `[256000, 384]` normalizados por fila y escalados con `Float16 [256000, 1]` sin cuantizar) |
| Idiomas soportados | 36: ru, en, uk, be, kk, uz, ky, tg, az, hy, ka, el, de, fr, es, it, pl, ro, nl, pt, cs, sk, sl, hr, bg, hu, sv, da, fi, et, lv, lt, mt, tt, ba, tk |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`MMBertPII.mlmodelc`), paquete de 135,30 MiB; tokenizer JSON de 13,08 MiB |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en un transformer encoder de la familia ModernBERT (`ModernBertForTokenClassification`), con 22 capas, dimension oculta de 384 y un vocabulario de 256.000 tokens. La entrada son dos tensores `Int32` de forma `[1, 256]` (`input_ids` con `<bos>=2`, `<eos>=1` y `<pad>=0`, y `attention_mask`), y la salida es un tensor `Float16 [1, 256, 69]` de logits que se decodifica con una Viterbi BIOES restringida (`o_bias = 1.0` en `config.json`). El esquema cubre 17 clases de entidad (`PERSON`, `STREET_ADDRESS`, `HOUSE_APT`, `POSTCODE`, `CITY_REGION`, `ORG_PRIVATE`, `PHONE`, `EMAIL`, `CREDIT_CARD`, `BANK_ACCOUNT`, `GOV_ID`, `PASSPORT`, `MEDICAL_ID`, `DRIVER_VEHICLE_ID`, `DATE_OF_BIRTH`, `USERNAME_HANDLE`, `SECRET`) con 69 etiquetas BIOES.

El post-entrenamiento se realizo con Clean-Document Focal SFT (3 epocas, con un 25 % de aumento de datos tipo ASR en minusculas y sin puntuacion) seguido de GRPO a nivel de documento sobre 2.000 documentos, utilizando exclusivamente datos de licencia permisiva: 87.800 turnos sinteticos de dialogo ASR conversacional con inyeccion de slots en 36 idiomas, generados con `Qwen/Qwen3-30B-A3B-Instruct-2507` (Apache-2.0) y auditados con doble profesor para curacion de spans y decontaminacion de holdout mediante Jaccard de 5-gramas; `wolframko/Kordon-Corpus-159K` (subconjunto `train` de supervision completa, CC-BY-4.0); `redmadrobot-rnd/pii_train` (MIT); `gretelai/synthetic_pii_finance_multilingual` (Apache-2.0); y un subconjunto estratificado de 22 idiomas de `ai4privacy/pii-masking-openpii-1.5m` (CC-BY-4.0). La innovacion tecnica destacable es la compresion `LUT8` mediante `constexpr_lut_to_dense` sobre las 90 proyecciones lineales, combinada con embeddings escalados en `Float16`, que permite ejecutar el 98,75 % de las operaciones en la Apple Neural Engine sin operaciones en GPU.

## Capacidades

- Deteccion y clasificacion de entidades PII en 17 clases (personas, direcciones, telefonos, correos, tarjetas, cuentas bancarias, identificadores gubernamentales, pasaportes, identificadores medicos, permisos y vehiculos, fechas de nacimiento, nombres de usuario y secretos).
- Etiquetado a nivel de token con decodificacion BIOES restringida mediante Viterbi, lo que evita secuencias de etiquetas invalidas.
- Cobertura multilingue de 36 idiomas y 5 alfabetos (cirilico, latino, georgiano, armenio y griego).
- Ejecucion en dispositivo en la Apple Neural Engine de macOS 14+ e iOS 17+, sin dependencia de red.
- Robustez ante texto tipo ASR: minusculas y ausencia de puntuacion, gracias al 25 % de aumento de datos durante el SFT.
- No es un modelo generativo: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Redaccion de PII en transcripciones de voz en local: el modelo procesa ventanas de 256 tokens sobre transcripciones ASR (minusculas, sin puntuacion) y enmascara nombres, direcciones y organizaciones antes de que el texto salga del dispositivo, aprovechando su entrenamiento especifico con datos ASR.
- Enmascarado previo al envio de prompts a un LLM en la nube: se ejecuta como paso de preprocesado en macOS o iOS para sustituir entidades sensibles por marcadores antes de construir la peticion al modelo remoto.
- Cumplimiento de privacidad en aplicaciones de notas y correo: integrado como clasificador Core ML en apps nativas para detectar tarjetas, cuentas bancarias e identificadores gubernamentales en documentos y registros antes de almacenarlos o sincronizarlos.
- Anonimizacion de conjuntos de datos multilingues en pipelines de investigacion: al cubrir 36 idiomas con licencia Apache-2.0 y datos de entrenamiento permisivos, es adecuado para preprocesar corpus en cirilico, latin, georgiano, armenio y griego sin restricciones de licencia.
- Filtrado de secretos en registros y telemetria: la clase `SECRET` y `USERNAME_HANDLE` permiten redactar credenciales y handles en logs generados en el dispositivo antes de exportarlos para depuracion.
- Redaccion en tiempo real en interfaces de chat o formularios: con una latencia p50 de 4,86 ms por ventana de 256 tokens en Apple M4, el modelo puede ejecutarse de forma interactiva mientras el usuario escribe o dicta.
- Procesado por lotes en servidores Apple Silicon: el paquete Core ML puede ejecutarse en Mac con Neural Engine para anonimizar documentos en lote con un rendimiento de milisegundos por ventana.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, F1 por entidad, etc.). Los unicos datos de rendimiento disponibles son de ejecucion:

| Metrica | Valor |
|---|---|
| Latencia p50 (`seq_len = 256`, Apple M4 ANE) | 4,86 ms |
| Operaciones en Apple Neural Engine | 868 / 879 (98,75 %) |
| Operaciones en GPU | 0 |
| Acuerdo de argmax por token frente a PyTorch FP32 | 99,78 % en 36 idiomas |
| Tamano del paquete | 148,38 MiB (135,30 MiB modelo + 13,08 MiB tokenizer) |

No se han publicado resultados de benchmarks de calidad de etiquetado (F1, precision, recall por clase) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en disco: el paquete ocupa 148,38 MiB en disco; en ejecucion, el modelo cabe holgadamente en la memoria unificada de cualquier Mac o dispositivo iOS compatible.
- GPU/acceleradores recomendados: Apple Neural Engine de Apple M4 (datos de rendimiento publicados); requiere macOS 14+ o iOS 17+.
- Compatibilidad con consumer GPU: no aplica a GPU NVIDIA o AMD; el formato Core ML esta orientado a Apple Silicon y a la Neural Engine. No hay version GGUF ni safetensors publicada en este repositorio.
- Opciones de despliegue: Core ML (`coremltools`/Core ML runtime) en macOS e iOS; el modelo se distribuye como `MMBertPII.mlmodelc` junto con `tokenizer.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 4,86 ms por ventana de 256 tokens en Apple M4 con el 98,75 % de operaciones en ANE; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `smkrv/letopis-pii-mmbert-small-int8-coreml` | no disponible (backbone 22 capas, hidden 384) | 256 tokens | 36 | Apache-2.0 | Core ML (LUT8) | Optimizado para ANE, 4,86 ms p50 en M4 |
| `Horizon-Labs/pii-redactor-small` | no disponible | no disponible | no disponible | Apache-2.0 | no disponible | Modelo base PII del que deriva este fine-tune |
| `jhu-clsp/mmBERT-small` | no disponible | no disponible | multilingue | MIT | no disponible | Backbone encoder multilingue; no es un modelo PII por si mismo |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto fija de 256 tokens: los documentos mas largos deben trocearse en ventanas, con el riesgo de perder entidades que crucen el limite entre fragmentos.
- No se publican metricas de calidad (F1, precision, recall) por clase ni por idioma, por lo que el rendimiento real de redaccion en produccion no esta cuantificado en la informacion disponible.
- Riesgo de falsos positivos y falsos negativos inherente a un clasificador de tokens; la decodificacion Viterbi con `o_bias = 1.0` favorece la clase `O`, lo que puede reducir detecciones en casos ambiguos.
- El modelo esta empaquetado exclusivamente para Core ML y Apple Neural Engine (macOS 14+, iOS 17+); no es desplegable directamente en entornos Linux, Windows o con servidores de inferencia habituales (vLLM, TGI).
- Parte de los datos de entrenamiento son sinteticos (87.800 turnos generados con Qwen3-30B-A3B-Instruct-2507), lo que puede introducir sesgos de distribucion respecto a texto real.
- Aunque la licencia es Apache-2.0, el uso requiere mantener las atribuciones del `NOTICE` (mmBERT-small MIT, pii-redactor-small Apache-2.0, Kordon-Corpus-159K CC-BY-4.0 y pii-masking-openpii-1.5m CC-BY-4.0).
- No soporta generacion de texto, razonamiento, tool calling ni agentes; su unico proposito es el etiquetado de tokens PII.

## Enlaces

- Hugging Face: https://huggingface.co/smkrv/letopis-pii-mmbert-small-int8-coreml
- Modelo base PII: https://huggingface.co/Horizon-Labs/pii-redactor-small
- Backbone: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset Kordon-Corpus-159K: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Dataset pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Aplicacion Letopis: https://letopisapp.com/
- App Store: https://apps.apple.com/app/id6777051316
- Idiomas y cobertura PII: https://letopisapp.com/languages/
- Transcripciones locales para flujos con LLM: https://letopisapp.com/private-llm-transcripts/
