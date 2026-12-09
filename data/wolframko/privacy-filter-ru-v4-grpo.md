# wolframko/privacy-filter-ru-v4-grpo

## Resumen

`wolframko/privacy-filter-ru-v4-grpo` es un modelo de clasificación de tokens (token-classification) especializado en la detección de información personal identificable (PII) y secretos en textos en ruso, inglés y francés. Lo desarrolla el autor independiente wolframko como un fine-tune en dos fases del modelo `openai/privacy-filter`, y está pensado para su uso en pipelines de DLP (prevención de fuga de datos) y redacción automática de documentos sensibles.

La arquitectura es un transformer bidireccional con mezcla de expertos dispersa (MoE): 8 capas, 128 expertos y enrutamiento top-4, con 1.5B parámetros totales y aproximadamente 50M activos por token, una ventana de contexto de 128K tokens y una sola pasada forward. El modelo cubre 18 categorías ortogonales de PII y secretos mapeadas a 73 etiquetas BIOES, y define dos puntos de operación calibrados (`default` y `low_fp`) que el usuario puede seleccionar según priorice minimizar fugas o minimizar falsos positivos.

Su relevancia radica en que ofrece métricas de fuga a nivel de documento (Doc Leak Rate) y de falsos positivos en documentos limpios (Clean-Doc FPR) sobre cuatro benchmarks públicos estrictamente separados del entrenamiento, con resultados que superan al modelo base de OpenAI y a alternativas comunitarias en ruso, manteniendo un consumo de memoria en CPU de aproximadamente 1 GiB en cuantización Q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con MoE dispersa (`OpenAIPrivacyFilterForTokenClassification`), 8 capas, 128 expertos, top-4 routing |
| Parametros totales | 1.399.512.505 (~1.5B) |
| Parametros activos | ~50M por token |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Q4_0 (usada en benchmarks, ~1.0 GiB RAM), BF16; otras no disponibles |
| Idiomas soportados | Ruso (ru), inglés (en), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `openai/privacy-filter` y se entrena en dos etapas sobre el dataset `wolframko/pii-dataset-2026-v4`. La primera etapa (SFT) consiste en un fine-tuning supervisado de todos los parámetros con enmascaramiento de etiquetas parciales, focal loss sobre documentos limpios y aumentaciones de robustez, dando lugar al checkpoint intermedio `wolframko/privacy-filter-ru-v4`. La segunda etapa aplica Group Relative Policy Optimization (GRPO) a nivel de documento con G=16 y regularización KL (β=0.06), optimizando directamente una recompensa de fuga cero y precisión en documentos limpios sobre secuencias BIOES muestreadas, combinada con sesgos de transición Viterbi BIOES calibrados.

La innovación principal es el uso de decodificación Viterbi calibrada a nivel de documento, que impone restricciones estructurales sobre las secuencias BIOES para evitar transiciones inválidas y reducir fugas. El modelo expone dos puntos de operación mediante `viterbi_calibration.json`: `default` (Viterbi calibrada, orientada a mínima fuga de PII) y `low_fp` (sesgos a 0.0, orientada a mínima tasa de falsos positivos en documentos limpios). La taxonomía cubre 18 categorías ortogonales de PII y secretos con 73 etiquetas BIOES.

## Capacidades

- Detección y clasificación de PII en textos en ruso, inglés y francés (nombres, emails, teléfonos, cuentas bancarias, identificadores gubernamentales, identificadores de organización, matrículas de vehículos, entre otras).
- Detección de secretos (tokens, credenciales) evaluada sobre el benchmark eGemma Secrets.
- Clasificación de tokens por etiquetas BIOES con decodificación Viterbi calibrada a nivel de documento.
- Dos modos de operación seleccionables: `default` (mínima fuga) y `low_fp` (mínimos falsos positivos en documentos limpios).
- Procesamiento en una sola pasada forward, sin reglas regex ni post-procesado externo.
- Inferencia en CPU viable con cuantización Q4_0 (~1.0 GiB RAM, 0 VRAM de GPU).
- Ventana de contexto de 128K tokens para documentos largos.

## Casos de uso

- Redacción automática de documentos en ruso: el modelo detecta spans de PII y permite sustituirlos o enmascararlos antes de almacenar o compartir textos, con una tasa de fuga a nivel de documento del 2.3% en CastelStudio RU en modo `default`.
- DLP en correo corporativo: integrado como clasificador de tokens sobre cuerpos de email y adjuntos en ruso e inglés, con un Clean-Doc FPR del 2.5% en CastelStudio RU que limita las alertas falsas.
- Cumplimiento normativo de protección de datos: auditoría de bases de datos y registros para localizar identificadores gubernamentales, cuentas bancarias y teléfonos antes de exportaciones o migraciones.
- Detección de secretos en repositorios y logs: uso del checkpoint en modo `default` para identificar credenciales y tokens en textos en inglés y ruso con una tasa de fuga del 6.3% en eGemma Secrets.
- Anonimización previa a entrenamiento de modelos: filtrado de PII en corpus de texto antes de usarlos como datos de entrenamiento, aprovechando la ventana de 128K tokens para procesar documentos completos.
- Procesamiento en entornos sin GPU: despliegue en CPU con cuantización Q4_0 (~1.0 GiB RAM) para pipelines de redacción en servidores sin aceleradores, con latencias de 15.7 a 44.6 ms por documento según el benchmark.
- Atención al cliente y transcripciones: detección de datos personales en conversaciones multi-turno en ruso antes de su almacenamiento o análisis.

## Benchmarks y rendimiento

Resultados standalone en CPU con cuantización Q4_0 (~1.0 GiB RAM, 0 VRAM de GPU), sin reglas regex ni post-procesado externo. Todos los benchmarks son holdouts estrictos sin solapamiento con entrenamiento o validación.

| Benchmark | Modelo | Any-Span F1 | Recall | Precision | Doc Leak ↓ | Clean-Doc FPR ↓ | Latencia CPU |
|---|---|---:|---:|---:|---:|---:|---:|
| CastelStudio RU (260 docs, 1.170 spans) | `openai/privacy-filter` | 96.0% | 98.8% | 93.3% | 5.5% | 52.5% | 47.2 ms/doc |
| | `apararti/privacy-filter-ru` | 95.7% | 98.8% | 92.7% | 5.9% | 85.0% | 48.0 ms/doc |
| | `wolframko/privacy-filter-ru-v4` | 99.1% | 98.5% | 99.7% | 6.8% | 2.5% | 44.4 ms/doc |
| | **`privacy-filter-ru-v4-grpo`** | **99.3%** | **99.4%** | 99.1% | **2.3%** | 2.5% | 44.6 ms/doc |
| Hivetrace PII-Bench (1.810 docs, 1.667 spans) | `openai/privacy-filter` | 92.5% | 89.1% | 96.2% | 12.2% | 5.3% | 15.6 ms/doc |
| | `apararti/privacy-filter-ru` | 94.4% | 92.1% | 96.8% | 8.9% | 4.0% | 17.5 ms/doc |
| | `wolframko/privacy-filter-ru-v4` | 96.9% | 95.5% | 98.4% | 5.2% | 1.9% | 19.2 ms/doc |
| | **`privacy-filter-ru-v4-grpo`** | **97.4%** | **97.2%** | 97.5% | **3.2%** | 3.7% | 19.6 ms/doc |
| RedMadRobot PII (2.841 docs, 3.745 spans, sin LOCATION) | `openai/privacy-filter` | 77.5% | 72.8% | 82.8% | 36.4% | 22.0% | 23.9 ms/doc |
| | `apararti/privacy-filter-ru` | 78.8% | 76.7% | 80.9% | 32.3% | 31.1% | 34.2 ms/doc |
| | `wolframko/privacy-filter-ru-v4` | 89.7% | 89.4% | 90.0% | 13.4% | 17.5% | 35.8 ms/doc |
| | **`privacy-filter-ru-v4-grpo`** | **89.7%** | **92.3%** | 87.3% | **9.8%** | 23.1% | 36.1 ms/doc |
| eGemma Secrets (219 docs, 148 secret spans) | `wolframko/privacy-filter-ru-v4` | 93.1% | 91.2% | 95.1% | 8.4% | 0.0% | 16.9 ms/doc |
| | **`privacy-filter-ru-v4-grpo`** | **93.2%** | **93.2%** | 93.2% | **6.3%** | 2.6% | 15.7 ms/doc |

Punto de operación `low_fp` (sesgos a 0.0, BF16) del mismo checkpoint:

| Benchmark | Any-Span F1 | Doc Leak | Clean-Doc FPR |
|---|---:|---:|---:|
| CastelStudio RU | 99.1% | 7.7% | 0.0% |
| Hivetrace | 96.6% | 6.4% | 1.6% |
| RedMadRobot | 88.8% | 17.5% | 16.3% |
| eGemma Secrets | 92.6% | 11.2% | 0.0% |

## Requisitos de hardware

- VRAM estimada: 0 GB de VRAM en CPU con cuantización Q4_0; el modelo reporta ~1.0 GiB de RAM en ese modo. En BF16, el tamaño del repo es de 2.8 GB, por lo que la inferencia en GPU requiere aproximadamente 3 GB de VRAM más overhead.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para BF16 (RTX 3050, RTX 4060, etc.); A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, con holgura en BF16 y de forma trivial en cuantización Q4_0.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints; el modelo es compatible con despliegue en CPU. No se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 15.7 a 44.6 ms por documento en CPU con Q4_0 según el benchmark (CastelStudio RU 44.6 ms/doc, Hivetrace 19.6 ms/doc, RedMadRobot 36.1 ms/doc, eGemma Secrets 15.7 ms/doc).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CastelStudio RU F1 / Leak / FPR | Hivetrace F1 / Leak / FPR | RedMadRobot F1 / Leak | Licencia |
|---|---|---|---|---|---|---|
| `wolframko/privacy-filter-ru-v4-grpo` | 1.5B totales, ~50M activos | 128K | 99.3% / 2.3% / 2.5% | 97.4% / 3.2% / 3.7% | 89.7% / 9.8% | Apache 2.0 |
| `openai/privacy-filter` | no disponible | no disponible | 96.0% / 5.5% / 52.5% | 92.5% / 12.2% / 5.3% | 77.5% / 36.4% | no disponible |
| `apararti/privacy-filter-ru` | no disponible | no disponible | 95.7% / 5.9% / 85.0% | 94.4% / 8.9% / 4.0% | 78.8% / 32.3% | no disponible |
| `wolframko/privacy-filter-ru-v4` | 1.5B totales, ~50M activos | 128K | 99.1% / 6.8% / 2.5% | 96.9% / 5.2% / 1.9% | 89.7% / 13.4% | Apache 2.0 |

El checkpoint GRPO mejora al SFT intermedio en tasa de fuga de documentos en los cuatro benchmarks (2.3% frente a 6.8% en CastelStudio RU; 3.2% frente a 5.2% en Hivetrace; 9.8% frente a 13.4% en RedMadRobot; 6.3% frente a 8.4% en eGemma Secrets), a costa de un mayor Clean-Doc FPR en RedMadRobot (23.1% frente a 17.5%) y eGemma Secrets (2.6% frente a 0.0%).

## Limitaciones y advertencias

- El modelo está entrenado principalmente para ruso, con soporte secundario de inglés y francés; el rendimiento en francés no está cuantificado en los benchmarks publicados.
- El Clean-Doc FPR en RedMadRobot es elevado: 23.1% en modo `default` y 16.3% en modo `low_fp`, lo que implica un volumen notable de falsos positivos en ese dominio.
- La tasa de fuga de documentos en RedMadRobot alcanza el 9.8% en modo `default` y el 17.5% en `low_fp`; para flujos con requisitos de fuga cero habría que combinar con otras capas.
- El modo `low_fp` reduce drásticamente los falsos positivos en documentos limpios pero incrementa la tasa de fuga en todos los benchmarks (7.7% en CastelStudio RU, 6.4% en Hivetrace, 11.2% en eGemma Secrets).
- No se han publicado datos sobre sesgos demográficos, lingüísticos o de otro tipo en la información disponible.
- No se detalla el número de tokens de entrenamiento ni la composición completa del dataset `wolframko/pii-dataset-2026-v4`.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de `openai/privacy-filter`, cuyos términos de licencia no se detallan en la información disponible; conviene verificar la compatibilidad antes de un despliegue comercial.
- El modelo es un clasificador de tokens, no un generador: no produce texto redactado por sí mismo, sino etiquetas que deben integrarse en un pipeline de sustitución o enmascaramiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/privacy-filter-ru-v4-grpo
- Checkpoint SFT intermedio: https://huggingface.co/wolframko/privacy-filter-ru-v4
- Modelo base original: https://huggingface.co/openai/privacy-filter
- Dataset de entrenamiento: https://huggingface.co/datasets/wolframko/pii-dataset-2026-v4
- Modelo comparativo comunitario: `apararti/privacy-filter-ru` (referenciado en los benchmarks; sin URL explícita en la información disponible)
