# TheBoringDept/privacy-engine-nano

## Resumen

`privacy-engine-nano` es un modelo de detección de información personal identificable (PII) desarrollado por TheBoringDept, diseñado específicamente para el procesamiento de alto volumen de registros y telemetría. Se trata de una CNN dilatada personalizada de tan solo 3,5 millones de parámetros (4,24 MB), empaquetada en formato ONNX con cuantización dinámica INT8, lo que permite su ejecución en CPU sin necesidad de PyTorch ni GPU.

El modelo resuelve el problema de la redacción automática de datos sensibles en flujos masivos de texto en inglés, ofreciendo latencias de 2,16 ms por documento en Rust CLI (1.078 documentos por segundo en 4 núcleos) con un consumo de memoria inferior a 100 MB. Su relevancia radica en que habilita la protección de datos en tiempo real dentro de pipelines de registro y telemetría donde los modelos transformer convencionales resultan demasiado lentos o costosos.

Forma parte de una arquitectura en cascada de la propia compañía, actuando como segunda etapa opcional en un pipeline Rust, y se distribuye bajo licencia Apache 2.0 con pesos y código abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN dilatada personalizada (custom dilated CNN), formato ONNX-17 |
| Parametros totales | 3.459.461 (3,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinámica (MatMul+Gather), FP32 de referencia |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`detector.onnx` + `model.json`) |
| Tamano del repositorio | 4,24 MB |
| Memoria pico (RSS) | 93,6 MB (Python) / 99,6 MB (Rust CLI) |
| Latencia p50 (1 hilo) | 4,7 ms (Python) / 2,16 ms (Rust CLI) |
| Throughput | 1.078,0 docs/s en 4 núcleos (Rust CLI) |

## Arquitectura y entrenamiento

El modelo es una CNN dilatada personalizada, no un transformer ni un modelo preentrenado de propósito general. Emplea un esquema de cuantización dinámica INT8 sobre operaciones MatMul y Gather, con una paridad verificada frente a FP32: la diferencia máxima entre PyTorch y ONNX FP32 es de 5e-6, y en el conjunto de calibración el F1 pasa de 0,9434 en FP32 a 0,9433 en INT8.

El entrenamiento se realizó sobre 32.317 documentos de entrenamiento, 1.150 de desarrollo y 1.150 de calibración. La composición del dataset incluye 6.500 documentos de OpenPII EN, 8.000 de Nemotron-PII, 4.000 de Gretel-EN, 4.000 de Gravitee (excluyendo el subconjunto financiero de gretelai), 1.317 de Tamarillo, 500 de PII-TRACE, 3.500 documentos reales sin PII (RFCs de IETF, Rust Book, FastAPI, NumPy, documentación de la biblioteca estándar de Python, cosmopedia-100k), 2.000 negativos operativos duros (versiones, licencias, hashes, SKUs sin fechas, horas ni IPv4) y 2.500 negativos sintéticos limpios.

La deduplicación se llevó a cabo excluyendo los 2.519 digests SHA-256 únicos de los paneles A–H y aplicando MinHash LSH con `zlib.crc32` determinista (umbral 0,75, 206 descartes). La receta de entrenamiento consistió en 6 épocas, `batch_size=32`, `lr=2.5e-3`, `outside_weight=0.85`, `critical_boost=1.25` y `org_boost=1.35`, con calibración sobre el conjunto `cal` (temperatura 0,85, suelo 0,36, `risk_cut=0.78`).

## Capacidades

- Detección y redacción de PII en texto en inglés (correos electrónicos, tarjetas de crédito, identificadores, etc.).
- Reconocimiento de entidades nombradas (NER) orientado a privacidad.
- Procesamiento de alto volumen en CPU con latencia de milisegundos.
- Ejecución sin PyTorch: solo requiere el runtime ONNX y los archivos `detector.onnx` y `model.json`.
- Integración en cascadas de procesamiento (actúa como etapa 2 de un pipeline Rust).
- API Python (`PrivacyEngine(model="nano")`, alias heredado `"nano-v4-i8"`) con método `protect()` y objeto de sesión con `close()`.
- Verificación de integridad mediante pins SHA-256 publicados para ambos archivos.
- No dispone de tool calling, agentes, capacidades multimodales ni modo de razonamiento extendido.

## Casos de uso

- Redacción de registros de servidor en tiempo real: el modelo procesa flujos de logs a 1.078 documentos por segundo en 4 núcleos, redactando correos, tarjetas y otros identificadores antes de que los registros se almacenen o se envíen a sistemas de observabilidad.
- Saneamiento de telemetría de aplicaciones: al ejecutarse con menos de 100 MB de RAM y sin GPU, puede desplegarse en el propio host de la aplicación o en sidecars ligeros para eliminar PII de trazas y métricas.
- Cumplimiento de privacidad en pipelines de datos: como etapa de preprocesado en ETL, permite filtrar PII antes de que los datos lleguen a almacenes analíticos o modelos de terceros.
- Segunda etapa de una cascada de detección: en arquitecturas donde un detector más costoso filtra candidatos, `nano` actúa como verificación rápida y de bajo coste para confirmar o descartar entidades.
- Procesamiento de documentación técnica y corpus: entrenado con negativos duros (versiones, hashes, SKUs), reduce falsos positivos al sanear documentación de ingeniería, RFCs y referencias de API.
- Enmascarado en herramientas de desarrollo: integrado en linters o pre-commit hooks para detectar PII accidental en commits, ficheros de configuración o fixtures de test.
- Anonimización de conjuntos de datos para investigación: permite limpiar corpus en inglés antes de compartirlos o publicarlos, manteniendo la estructura del texto.

## Benchmarks y rendimiento

Resultados en 8 paneles sobre 2.585 documentos en inglés (held-out):

| Runtime | A (p50) | B | D | E | F | C Cln | G Cln (FP) | H Cln (FP) | mSpan | mCrit | mCln |
|---|---:|---:|---:|---:|---:|---:|---|---|---:|---:|---:|
| Python (1 hilo) | 0,954 (4,7 ms) | 0,835 | 0,844 | 0,942 | 0,963 | 0,745 | 0,621 (0,0239) | 0,883 (0,0049) | 0,9076 | 0,9597 | 0,7498 |
| Rust CLI (1 hilo) | 0,961 (2,16 ms) | 0,830 | 0,844 | 0,942 | 0,962 | 0,745 | 0,621 | 0,883 | 0,9078 | 0,9620 | 0,7498 |

Paridad FP32/INT8 en calibración: F1 de 0,9434 en FP32 frente a 0,9433 en INT8.

## Requisitos de hardware

- VRAM estimada: 0 MB; el modelo está diseñado para ejecución en CPU.
- Memoria RAM pico: 93,6 MB en Python y 99,6 MB en Rust CLI.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU moderna, incluidos entornos con recursos muy limitados (contenedores, edge, Raspberry Pi).
- Opciones de despliegue: runtime ONNX (Python) o CLI en Rust; no requiere PyTorch, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 4,7 ms p50 por documento en Python (1 hilo), 2,16 ms en Rust CLI (1 hilo), 1.078,0 docs/s en 4 núcleos con Rust CLI.
- Tamaño de descarga: 4,24 MB (`detector.onnx` + `model.json`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio autor indica que para prosa general conviene usar `privacy-engine-base` (`model="base"`), que prioriza precisión sobre velocidad, mientras que `nano` sacrifica algo de exactitud y preservación de texto limpio (C=0,745, G=0,621) a cambio de 2 ms en CPU y menos de 100 MB de RAM.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| privacy-engine-nano | 3,5 M | No disponible | Apache-2.0 | Detección PII en CPU, alta velocidad |
| privacy-engine-base | No disponible | No disponible | Apache-2.0 | Detección PII en prosa general |
| Otros modelos NER/PII | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo inglés y solo texto; no soporta otros idiomas ni modalidades (imagen, audio).
- Al ser una CNN pequeña no preentrenada, presenta menor precisión y peor preservación de texto limpio que modelos mayores: C=0,745 y G=0,621 en los paneles de evaluación.
- Riesgo de falsos positivos en texto limpio (0,0239 en el panel G) y de falsos negativos en entidades poco representadas.
- No es una certificación regulatoria, ni una garantía universal de seguridad, ni ofrece garantías de privacidad diferencial.
- Recomendado para registros y telemetría de alto volumen; para prosa general se indica `privacy-engine-base`.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantías.
- Los datos de entrenamiento provienen solo de corpus permisivos (CC BY 4.0, Apache-2.0, MIT/BSD/PSF); no se usaron datasets CC BY-NC ni ND.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.
- No se especifica la longitud de contexto soportada, por lo que el comportamiento con documentos muy largos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/TheBoringDept/privacy-engine-nano
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
