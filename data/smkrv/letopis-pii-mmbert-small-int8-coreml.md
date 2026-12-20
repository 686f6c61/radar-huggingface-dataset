# smkrv/letopis-pii-mmbert-small-int8-coreml

## Resumen

`letopis-pii-mmbert-small-int8-coreml` es un clasificador de tokens (token classification) precompilado en formato Core ML con cuantización de 8 bits, diseñado para la redacción de datos personales (PII) en local, sobre dispositivos Apple. Lo publica Sergey Makarov (usuario `smkrv`) y se apoya en dos modelos previos: el backbone `jhu-clsp/mmBERT-small` de Johns Hopkins University CLSP y el ajuste fino de PII `Horizon-Labs/pii-redactor-small`.

El modelo cubre 17 clases de entidad PII (persona, dirección, teléfono, email, tarjeta de crédito, cuenta bancaria, documento de identidad, pasaporte, identificador médico, permiso de conducir o vehículo, fecha de nacimiento, nombre de usuario y secreto, entre otras) con un esquema BIOES de 69 etiquetas, y declara soporte para 36 idiomas y 5 sistemas de escritura (cirílico, latino, georgiano, armenio y griego).

Su relevancia práctica está en el despliegue: el bundle ocupa 148,38 MiB (`MMBertPII.mlmodelc` de 135,30 MiB más el `tokenizer.json` minificado de 13,08 MiB) y está optimizado para el Neural Engine de Apple en macOS 14+ e iOS 17+, con una latencia declarada de 4,86 ms de mediana (p50) para secuencias de 256 tokens en un Apple M4. Esto permite anonimizar texto sensible sin salir del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ModernBERT (`ModernBertForTokenClassification`), 22 capas, `hidden_size = 384`, `vocab_size = 256000` |
| Parametros totales | no disponible (el repo pesa 0,2 GB; el bundle Core ML cuantizado 135,30 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`input_ids` de forma `[1, 256]`) |
| Tipos de cuantizacion | LUT8 (tablas de búsqueda k-means de 8 bits) en las 90 proyecciones lineales; embeddings normalizados por fila con escalas `Float16` por token |
| Idiomas soportados | 36 idiomas: ru, en, uk, be, kk, uz, ky, tg, az, hy, ka, el, de, fr, es, it, pl, ro, nl, pt, cs, sk, sl, hr, bg, hu, sv, da, fi, et, lv, lt, mt, tt, ba, tk |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`MMBertPII.mlmodelc`), entrada `Int32`, salida `logits` `Float16 [1, 256, 69]` |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en `ModernBertForTokenClassification` con backbone `mmBERT-small` (22 capas, dimensión oculta 384 y vocabulario de 256.000 tokens). La cabeza de clasificación emite 69 etiquetas BIOES sobre 17 clases de entidad PII, y la decodificación se realiza con Viterbi restringido a BIOES válidos, con un `o_bias = 1.0` configurado en `config.json`. La entrada son dos tensores `Int32` de forma `[1, 256]`: `input_ids` (con `<bos>=2`, `<eos>=1` y relleno `<pad>=0`) y `attention_mask`. La salida son logits en `Float16` de forma `[1, 256, 69]`.

La conversión a Core ML comprime con LUT8 las 90 proyecciones lineales de más de 10.000 parámetros mediante tablas de búsqueda k-means de 8 bits (`constexpr_lut_to_dense`), y cuantiza los embeddings de tokens `[256000, 384]` normalizando por fila y multiplicando por escalas `Float16 [256000, 1]` sin cuantizar. El post-entrenamiento se hizo con "Clean-Document Focal SFT" (3 épocas, con un 25 % de aumento de datos tipo ASR en minúsculas y sin puntuación) y GRPO a nivel de documento sobre 2.000 documentos. Los datos declarados son exclusivamente de licencia permisiva: 87.800 turnos sintéticos de diálogo ASR con inyección de slots en 36 idiomas generados con `Qwen/Qwen3-30B-A3B-Instruct-2507` (Apache-2.0), más `wolframko/Kordon-Corpus-159K` (CC-BY-4.0), `redmadrobot-rnd/pii_train` (MIT), `gretelai/synthetic_pii_finance_multilingual` (Apache-2.0) y un subconjunto estratificado de 22 idiomas de `ai4privacy/pii-masking-openpii-1.5m` (CC-BY-4.0).

## Capacidades

- Detección y clasificación de entidades PII en texto: 17 clases (`PERSON`, `STREET_ADDRESS`, `HOUSE_APT`, `POSTCODE`, `CITY_REGION`, `ORG_PRIVATE`, `PHONE`, `EMAIL`, `CREDIT_CARD`, `BANK_ACCOUNT`, `GOV_ID`, `PASSPORT`, `MEDICAL_ID`, `DRIVER_VEHICLE_ID`, `DATE_OF_BIRTH`, `USERNAME_HANDLE`, `SECRET`).
- Etiquetado BIOES de 69 etiquetas con decodificación Viterbi restringida, lo que evita secuencias de etiquetas inválidas.
- Multilingüe: 36 idiomas declarados y 5 sistemas de escritura (cirílico, latino, georgiano, armenio y griego).
- Robustez a texto sin mayúsculas ni puntuación, por el aumento de datos tipo ASR aplicado en el ajuste.
- Inferencia en dispositivo sobre Apple Neural Engine (macOS 14+, iOS 17+), con 868 de 879 operaciones (98,75 %) ejecutadas en ANE y 0 operaciones en GPU según el autor.
- No es un modelo generativo: no hay generación de texto, razonamiento conversacional, tool calling ni modo de pensamiento.

## Casos de uso

- Redacción de PII en dispositivos Apple: integrar el `.mlmodelc` en una app de iOS o macOS para sustituir nombres, direcciones y teléfonos por marcadores antes de enviar texto a un servidor o a un modelo en la nube. La ventana de 256 tokens encaja con mensajes, formularios y turnos individuales de chat.
- Transcripción de voz y actas de reuniones: el ajuste con aumento de datos ASR (25 % en minúsculas y sin puntuación) permite procesar transcripciones con puntuación deficiente y detectar identificadores antes de almacenarlas o compartirlas.
- Cumplimiento de RGPD en aplicaciones de atención al cliente: anonimizar campos como `PHONE`, `EMAIL`, `GOV_ID` o `BANK_ACCOUNT` en el propio dispositivo, de modo que los datos personales no salgan del terminal del usuario.
- Enmascarado de documentos financieros multilingües: el modelo se entrenó con `gretelai/synthetic_pii_finance_multilingual` y cubre `CREDIT_CARD`, `BANK_ACCOUNT` y `SECRET`, lo que lo hace apto para preprocesar extractos o correos con datos de pago antes de un análisis posterior.
- Preprocesado de corpus para investigación: filtrar identificadores de personas y organizaciones privadas (`PERSON`, `ORG_PRIVATE`) en conjuntos de datos multilingües antes de publicarlos o de entrenar otros modelos.
- Registro y trazabilidad (logging) segura: aplicar el clasificador a logs de aplicaciones para eliminar `USERNAME_HANDLE`, `EMAIL` y `SECRET` antes de enviarlos a un sistema de observabilidad centralizado.
- Filtrado de entradas en pipelines de moderación: detectar `SECRET` y credenciales en texto libre introducido por usuarios antes de pasarlo a un sistema posterior.

## Benchmarks y rendimiento

El autor no publica una tabla de benchmarks estándar (MMLU, F1 por entidad, etc.). Los únicos datos de rendimiento disponibles son de despliegue y concordancia:

| Metrica | Valor |
|---|---|
| Operaciones en Neural Engine (seq_len = 256) | 868 / 879 (98,75 %) |
| Operaciones en GPU | 0 |
| Latencia mediana (p50) en Apple M4 | 4,86 ms |
| Concordancia de argmax por token con PyTorch FP32 | 99,78 % en 36 idiomas |
| Tamano del bundle | 148,38 MiB (135,30 MiB modelo + 13,08 MiB tokenizer) |

No se han publicado resultados de benchmarks de precisión por entidad (F1, recall) en la información disponible.

## Requisitos de hardware

- Diseñado específicamente para Apple Neural Engine: macOS 14+ e iOS 17+.
- VRAM/unified memory: el bundle ocupa 148,38 MiB en disco; el peso del modelo cuantizado es de 135,30 MiB, muy por debajo de lo que requiere un modelo en FP16.
- GPU recomendadas: no aplica; el autor declara 0 operaciones en GPU y 98,75 % en ANE. Funciona en chips Apple con Neural Engine (serie M y A), con el Apple M4 como referencia medida (p50 de 4,86 ms).
- Cabe en cualquier dispositivo Apple moderno con Neural Engine; no hay datos de despliegue en GPU NVIDIA ni en CPU x86.
- Opciones de despliegue: exclusivamente Core ML (`coremltools`, runtime de Core ML en iOS/macOS). No se distribuyen pesos en safetensors, GGUF ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 4,86 ms de mediana para 256 tokens en Apple M4; no se publica throughput agregado ni latencia en otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `smkrv/letopis-pii-mmbert-small-int8-coreml` | no disponible (bundle 135,30 MiB) | 256 tokens | Core ML (LUT8) | Apache-2.0 | 17 clases PII, 36 idiomas, optimizado para ANE |
| `Horizon-Labs/pii-redactor-small` | no disponible | no disponible | no disponible | Apache-2.0 | Modelo base de PII del que deriva este ajuste |
| `jhu-clsp/mmBERT-small` | no disponible | no disponible | no disponible | MIT | Backbone ModernBERT multilingüe de 22 capas y `hidden_size` 384 |

No se dispone de datos de rendimiento comparativo (F1 por entidad) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto fija de 256 tokens: los documentos más largos deben trocearse, con el riesgo de perder entidades que crucen la frontera entre fragmentos.
- Es un clasificador de tokens, no un modelo generativo: no admite instrucciones en lenguaje natural ni razonamiento; solo etiqueta tokens.
- Exclusivo de Core ML y Apple Neural Engine: no es directamente utilizable en Linux, Windows ni GPU NVIDIA sin reconvertir los pesos, y el autor no publica los pesos originales en safetensors.
- Riesgo de falsos positivos y negativos inherente a la detección de PII, especialmente en `SECRET`, `USERNAME_HANDLE` y direcciones parciales; el autor no publica métricas de precisión o recall por entidad.
- Parte de los datos de entrenamiento son sintéticos (87.800 turnos generados con `Qwen/Qwen3-30B-A3B-Instruct-2507`), lo que puede introducir sesgos de distribución respecto a texto real.
- El modelo se entrenó con datos de licencias permisivas, pero la atribución de `Kordon-Corpus-159K` y `pii-masking-openpii-1.5m` es CC-BY-4.0, por lo que conviene conservar los avisos de atribución en despliegues derivados.
- No se han publicado evaluaciones independientes; los datos de rendimiento proceden únicamente del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smkrv/letopis-pii-mmbert-small-int8-coreml
- Backbone: https://huggingface.co/jhu-clsp/mmBERT-small
- Ajuste base de PII: https://huggingface.co/Horizon-Labs/pii-redactor-small
- Dataset `Kordon-Corpus-159K`: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Dataset `pii-masking-openpii-1.5m`: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
