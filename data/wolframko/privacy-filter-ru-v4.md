# wolframko/privacy-filter-ru-v4

## Resumen
`wolframko/privacy-filter-ru-v4` es un modelo de clasificación de tokens (token-classification) especializado en detección y redacción de PII (información personal identificable) y secretos, con foco en ruso y soporte secundario de inglés y francés. Lo desarrolla el usuario `wolframko` como fine-tuning de `openai/privacy-filter` sobre el dataset propio `wolframko/pii-dataset-2026-v4`.

La arquitectura es un transformer bidireccional con Mixture-of-Experts disperso (`OpenAIPrivacyFilterForTokenClassification`): 8 capas, 128 expertos y enrutamiento top-4, con 1.399.512.505 parámetros totales y aproximadamente 50M activos por token. La ventana de contexto es de 128K tokens y la inferencia se realiza en una sola pasada, sin generación autorregresiva.

Su relevancia radica en la taxonomía específica para documentos rusos (pasaporte con serie y número separados, SNILS, INN/KPP/OGRN personales frente a corporativos, cuentas bancarias y BIK, matrículas y VIN), chats informales rusos, texto ofuscado con erratas y credenciales de desarrollador. El checkpoint v4 prioriza precisión y mínimos falsos positivos en documentos limpios, con una alternativa hermana (`wolframko/privacy-filter-ru-v4-grpo`) orientada a minimizar fugas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con Mixture-of-Experts disperso (`OpenAIPrivacyFilterForTokenClassification`), 8 capas, 128 expertos, enrutamiento top-4 |
| Parametros totales | 1.399.512.505 (~1,4B) |
| Parametros activos | ~50M por token |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Q4_0 (evaluado en CPU, ~1,0 GiB RAM); BF16 a precisión completa; otros formatos no disponibles |
| Idiomas soportados | Ruso (principal), inglés, francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 5,6 GB) |
| Tarea / pipeline | token-classification (BIOES, 73 etiquetas, 18 categorías de PII y secretos) |
| Modelo base | openai/privacy-filter |
| Dataset de entrenamiento | wolframko/pii-dataset-2026-v4 |

## Arquitectura y entrenamiento
El modelo parte de `openai/privacy-filter` y mantiene su diseño de transformer bidireccional con MoE disperso: 8 capas, 128 expertos con enrutamiento top-4 y aproximadamente 50M parámetros activos por token sobre un total de ~1,4B. Al ser un modelo de clasificación de tokens, no genera texto de forma autorregresiva; emite etiquetas BIOES en una única pasada hacia delante, lo que reduce la latencia frente a enfoques generativos.

El entrenamiento consiste en un ajuste supervisado (SFT) sobre `wolframko/pii-dataset-2026-v4`, con una taxonomía de 18 categorías ortogonales y 73 etiquetas BIOES adaptada a documentos rusos, chats informales, texto ofuscado o con erratas y credenciales de desarrollador. El checkpoint v4 emplea sesgos por defecto (`default`) orientados a precisión y baja tasa de falsos positivos en documentos limpios. Existe una variante hermana entrenada con una segunda etapa de GRPO a nivel de documento y decodificación Viterbi calibrada (`wolframko/privacy-filter-ru-v4-grpo`) para escenarios de DLP estricto. El repositorio incluye un fichero `viterbi_calibration.json` con puntos de operación alternativos.

## Capacidades
- Detección de PII en ruso, inglés y francés con 18 categorías y 73 etiquetas BIOES.
- Reconocimiento de identificadores rusos específicos: pasaporte (serie y número separados), SNILS, INN/KPP/OGRN personales y corporativos, cuentas bancarias, BIK, matrículas y VIN.
- Detección de secretos y credenciales de desarrollador: claves de API y tokens.
- Manejo de chats informales rusos y texto ofuscado o con erratas.
- Clasificación en una sola pasada (sin generación autorregresiva), adecuada para pipelines de redacción de alto rendimiento.
- Decodificación Viterbi calibrada opcional mediante `viterbi_calibration.json` para ajustar el punto de operación entre recall y falsos positivos.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Redacción de PII en documentos empresariales rusos: el modelo etiqueta pasaporte, SNILS, INN y cuentas bancarias en una sola pasada, lo que permite enmascarar antes de almacenar o compartir documentos.
- DLP en pipelines de correo y mensajería: la baja tasa de falsos positivos en documentos limpios (0,0% en BF16 sobre CastelStudio RU y eGemma Secrets) reduce el ruido de alertas en tráfico corporativo legítimo.
- Saneamiento de logs y chats de soporte: detecta PII en conversaciones informales rusas y texto con erratas, útil para anonimizar historiales antes de análisis o entrenamiento.
- Protección de secretos en repositorios y CI/CD: identifica claves de API y credenciales en código y ficheros de configuración para bloquear commits o generar alertas.
- Cumplimiento normativo de protección de datos: sirve como componente de anonimización previo a exportaciones o auditorías, con métricas de fuga documental (Doc Leak Rate) medibles.
- Procesamiento en CPU de bajo coste: con cuantización Q4_0 ocupa ~1,0 GiB de RAM y no requiere VRAM, lo que permite desplegarlo en servidores sin GPU con latencias de 15-45 ms por documento según el benchmark.
- Enrutamiento de documentos sensibles: clasificar automáticamente documentos que contienen PII para dirigirlos a flujos con controles reforzados.

## Benchmarks y rendimiento
Métricas standalone en CPU con cuantización Q4_0 (~1,0 GiB RAM, 0 VRAM), sin reglas regex ni post-procesado híbrido. Todos los benchmarks son holdouts estrictos sin solapamiento con entrenamiento ni validación.

| Benchmark | Modelo | Any-Span F1 | Recall | Precision | Doc Leak ↓ | Clean-Doc FPR ↓ | Latencia CPU |
|---|---|---:|---:|---:|---:|---:|---:|
| CastelStudio RU (260 docs, 1.170 spans) | openai/privacy-filter | 96,0% | 98,8% | 93,3% | 5,5% | 52,5% | 47,2 ms/doc |
| | apararti/privacy-filter-ru | 95,7% | 98,8% | 92,7% | 5,9% | 85,0% | 48,0 ms/doc |
| | wolframko/privacy-filter-ru-v4 | 99,1% | 98,5% | 99,7% | 6,8% | 2,5% | 44,4 ms/doc |
| | wolframko/privacy-filter-ru-v4-grpo | 99,3% | 99,4% | 99,1% | 2,3% | 2,5% | 44,6 ms/doc |
| Hivetrace PII-Bench (1.810 docs, 1.667 spans) | openai/privacy-filter | 92,5% | 89,1% | 96,2% | 12,2% | 5,3% | 15,6 ms/doc |
| | apararti/privacy-filter-ru | 94,4% | 92,1% | 96,8% | 8,9% | 4,0% | 17,5 ms/doc |
| | wolframko/privacy-filter-ru-v4 | 96,9% | 95,5% | 98,4% | 5,2% | 1,9% | 19,2 ms/doc |
| | wolframko/privacy-filter-ru-v4-grpo | 97,4% | 97,2% | 97,5% | 3,2% | 3,7% | 19,6 ms/doc |
| RedMadRobot PII (2.841 docs, 3.745 spans, excl. LOCATION) | openai/privacy-filter | 77,5% | 72,8% | 82,8% | 36,4% | 22,0% | 23,9 ms/doc |
| | apararti/privacy-filter-ru | 78,8% | 76,7% | 80,9% | 32,3% | 31,1% | 34,2 ms/doc |
| | wolframko/privacy-filter-ru-v4 | 89,7% | 89,4% | 90,0% | 13,4% | 17,5% | 35,8 ms/doc |
| | wolframko/privacy-filter-ru-v4-grpo | 89,7% | 92,3% | 87,3% | 9,8% | 23,1% | 36,1 ms/doc |
| eGemma Secrets (219 docs, 148 secret spans) | wolframko/privacy-filter-ru-v4 | 93,1% | 91,2% | 95,1% | 8,4% | 0,0% | 16,9 ms/doc |
| | wolframko/privacy-filter-ru-v4-grpo | 93,2% | 93,2% | 93,2% | 6,3% | 2,6% | 15,7 ms/doc |

Puntos de operación en BF16 (fichero `viterbi_calibration.json`, punto `default` con sesgos a 0,0):

| Benchmark | Strict-Span F1 | Any-Span F1 | Any Recall | Any Precision | Doc Leak ↓ | Clean-Doc FPR ↓ |
|---|---:|---:|---:|---:|---:|---:|
| CastelStudio RU | 94,6% | 99,2% | 98,6% | 99,7% | 5,9% | 0,0% |
| eGemma Secrets | 94,1% | 94,1% | 91,9% | 96,5% | 7,7% | 0,0% |
| Hivetrace | 83,6% | 96,7% | 95,3% | 98,1% | 5,4% | 2,1% |
| RedMadRobot | 79,3% | 89,7% | 89,2% | 90,1% | 13,5% | 17,7% |

## Requisitos de hardware
- VRAM estimada: ~2,8 GB en BF16 (1,4B parámetros), ~1,0 GiB de RAM en Q4_0 sin uso de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM para BF16 (RTX 3050, RTX 4060, RTX 4090); A100/H100 solo si se requiere alto throughput en lote.
- Cabe en GPU consumer: sí, incluso en GPUs integradas o en CPU pura con Q4_0.
- Opciones de despliegue: transformers (biblioteca nativa), endpoints compatibles con la API de Hugging Face; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia estimada: 15-45 ms por documento en CPU con Q4_0 según el benchmark y el conjunto de datos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CastelStudio RU F1 | Clean-Doc FPR | Licencia |
|---|---|---|---|---|---|
| wolframko/privacy-filter-ru-v4 | ~1,4B totales / ~50M activos | 128K | 99,1% | 2,5% (0,0% BF16) | Apache 2.0 |
| openai/privacy-filter | no disponible | no disponible | 96,0% | 52,5% | no disponible |
| apararti/privacy-filter-ru | no disponible | no disponible | 95,7% | 85,0% | no disponible |
| wolframko/privacy-filter-ru-v4-grpo | ~1,4B totales / ~50M activos | 128K | 99,3% | 2,5% | Apache 2.0 |

La ventaja principal frente al modelo base y a `apararti/privacy-filter-ru` es la reducción drástica de falsos positivos en documentos limpios (2,5% frente a 52,5% y 85,0% en CastelStudio RU con Q4_0) manteniendo un F1 superior. Frente a su variante GRPO, v4 sacrifica algo de recall (6,8% de fuga documental frente a 2,3%) a cambio de menor tasa de falsos positivos en Hivetrace (1,9% frente a 3,7%).

## Limitaciones y advertencias
- Es un modelo de clasificación de tokens, no un generador: no puede explicar ni justificar sus detecciones ni ejecutar tareas de razonamiento.
- El foco principal es el ruso; el soporte de inglés y francés es secundario y no se detallan métricas específicas por idioma.
- En el benchmark RedMadRobot la tasa de fuga documental es del 13,4% y los falsos positivos en documentos limpios del 17,5%, valores notablemente peores que en el resto de conjuntos; conviene validar en el dominio objetivo.
- Los resultados publicados son del autor del modelo y no han sido replicados de forma independiente; las métricas de Q4_0 y BF16 provienen de la propia model card.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, con impacto directo en pipelines de redacción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `openai/privacy-filter` tiene condiciones no detalladas en la información disponible; conviene verificar su licencia antes de producción.
- El modelo se actualizó por última vez en diciembre de 2026 y tiene 58 descargas, por lo que la validación comunitaria es escasa.
- No se documentan sesgos específicos más allá de los derivados del dataset de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wolframko/privacy-filter-ru-v4
- Modelo base: https://huggingface.co/openai/privacy-filter
- Dataset de entrenamiento: https://huggingface.co/datasets/wolframko/pii-dataset-2026-v4
- Checkpoint hermano con GRPO: https://huggingface.co/wolframko/privacy-filter-ru-v4-grpo
- Modelo comparable: https://huggingface.co/apararti/privacy-filter-ru
