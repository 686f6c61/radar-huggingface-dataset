# rbsriram/nullify-68m

## Resumen

Nullify 68M es un modelo de clasificación de tokens (token classification) especializado en la detección y el enmascarado de información personal identificable (PII) y datos sensibles en texto en inglés. Lo desarrolla el usuario independiente rbsriram y se construye mediante fine-tuning del encoder jhu-clsp/ettin-encoder-68m, un transformer tipo ModernBERT de 68 millones de parámetros. Su función es localizar con precisión de carácter (offsets de inicio y fin) cada span sensible —nombres, correos, teléfonos, direcciones, credenciales, organizaciones, entre otros— y devolverlo listo para redactar.

El modelo resuelve un problema recurrente en pipelines de datos y aplicaciones conversacionales: filtrar PII antes de enviar texto a servicios externos, registrarlo o almacenarlo. Su principal atractivo es la eficiencia: con 68 M de parámetros procesa un mensaje típico en unos 8,5 ms en CPU de portátil y ocupa alrededor de 0,7 GB de memoria, lo que permite ejecutarlo íntegramente en local sin GPU y sin dependencia de APIs de terceros.

Es relevante ahora porque compite en la categoría de "privacy filters" ligeros frente a alternativas mucho mayores (0,6 B y 1,5 B de parámetros) y reporta resultados competitivos en benchmarks de redacción, con licencia Apache 2.0 y pesos en safetensors y ONNX. Todo el procesamiento es offline, lo que encaja con requisitos de cumplimiento y soberanía del dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base: jhu-clsp/ettin-encoder-68m), cabeza de clasificación de tokens |
| Parametros totales | 68.434.485 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens; entradas mayores se procesan en ventanas cortadas en límites de línea |
| Tipos de cuantizacion | No disponible (se distribuyen pesos float32; existen safetensors y ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |
| Pipeline | token-classification |
| Tamano del repositorio | 0,5 GB |
| Backends de inferencia | PyTorch (transformers) u ONNX Runtime |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT (Ettin), con 68 M de parámetros, al que se le añade una cabeza de token classification para etiquetado BIO de spans de PII. Trabaja a nivel de token y devuelve offsets en puntos de código Unicode (semántica half-open), lo que permite reconstruir la posición exacta de cada entidad en el texto original. Las entradas de más de 1.024 tokens se segmentan en ventanas cortadas en límites de línea para no partir entidades.

El fine-tuning se realizó sobre tres conjuntos de datos orientados a PII: nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1 y mks-logic/SPY. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles. Sí se documenta el conjunto de etiquetas nativo (NAME_GIVEN, NAME_FAMILY, EMAIL, PHONE, ADDRESS, ID, USERNAME, URL, IP, SECRET, ORGANIZATION, DATE, LOCATION) y una capa de post-proceso (`nullify.py`) que unifica nombres y apellidos en un único span PERSON y aplica perfiles de enmascarado. El checkpoint ONNX produce la misma salida que el de PyTorch en 1.931 textos de prueba.

## Capacidades

- Detección de entidades PII a nivel de span con offsets de carácter exactos (inicio, fin, etiqueta, score y texto).
- Enmascarado configurable: `profile="default"` oculta PERSON, EMAIL, PHONE, ADDRESS, ID, USERNAME, URL, IP, SECRET y ORGANIZATION, y deja visibles DATE y LOCATION; `profile="all"` oculta todas las clases.
- Fusión de nombre y apellido contiguos en un único span PERSON, con las partes disponibles bajo `parts`.
- Procesamiento de textos largos mediante ventanas de 1.024 tokens cortadas en límites de línea.
- Ejecución local en CPU (ONNX) o GPU (PyTorch), sin llamadas a servicios externos.
- Salida determinista y reproducible entre backends (paridad ONNX/PyTorch verificada).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de pensamiento: es exclusivamente un clasificador de tokens.

## Casos de uso

- Redacción de PII antes de enviar prompts a LLMs de terceros: el modelo enmascara nombres, correos y teléfonos en 8,5 ms por mensaje en CPU, lo que permite interponerlo como proxy local en cada petición sin añadir latencia perceptible.
- Cumplimiento y privacidad en pipelines de datos: se aplica como paso previo al almacenamiento o al logging de conversaciones, sustituyendo entidades por etiquetas como [PERSON] o [EMAIL] y conservando la estructura del texto.
- Atención al cliente automatizada: filtra datos personales de transcripciones multi-turno antes de que se guarden en sistemas de ticketing o se analicen con herramientas de analítica.
- Anonimización de datasets para investigación o entrenamiento: procesa lotes de documentos en local y devuelve spans exactos que permiten construir versiones redactadas reproducibles, con el mismo mapeo de etiquetas entre ejecuciones.
- Detección de secretos y credenciales en repositorios o registros: la clase SECRET (F1 84,5) y la clase IP (F1 86,3) permiten marcar claves y direcciones antes de publicar logs o artefactos.
- Enmascarado selectivo en documentos legales o financieros: con `profile="default"` se preservan fechas y lugares (útiles para contexto temporal y geográfico) mientras se ocultan identificadores, cuentas y organizaciones.
- Preprocesado en aplicaciones de escritorio o móviles sin conectividad: al ocupar unos 0,7 GB y funcionar con ONNX Runtime, cabe en entornos con CPU y sin GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados en la model card (batch size 1, float32, sin umbral, una pasada):

| Metrica | Nullify 68M | PII-Tracer 0.6B | OpenAI Privacy Filter 1.5B | GLiNER2 PII 307M |
|---|---:|---:|---:|---:|
| Privacy-Bench, F1 oficial | 86,6 | 77,8 | 73,3 | 84,6 |
| PII-TRACE, F1 exact-span (post-proceso común) | 93,4 | 97,0 | 89,4 | 68,7 |
| PII-TRACE, F1 exact-span (salida por defecto) | 92,7 | — | — | — |
| PII-TRACE, F1 exact-span (salida cruda) | 66,4 | 96,8 | 89,4 | 60,9 |
| PII-TRACE, conversaciones limpias marcadas (de 50, menor es mejor) | 21 | 5 | 9 | 21 |
| RedactionBench, R-Score (por defecto) | 0,539 | 0,601 | 0,536 | 0,445 |
| RedactionBench, R-Score (todas las clases) | 0,446 | — | — | — |
| RedactionBench, 101 documentos reales, contenido oculto (por defecto / todas las clases) | 68,7 % / 77,9 % | — | 69,3 % | — |

Resultados publicados de Privacy-Bench con el mismo scorer: Tonic Identity Synthesis 92,5; Tonic Textual 92,1; Claude Opus 5 88,3; Claude Sonnet 5 87,0; GPT-6 astra 86,8; GPT-5.6 sol 86,1; GPT-5.6 terra 84,8; Presidio 82,8; GLiNER2 75,1.

Precisión, recall y F1 por clase en el conjunto de test retenido (239 documentos):

| Clase | Precision | Recall | F1 |
|---|---:|---:|---:|
| EMAIL | 97,6 | 100 | 98,8 |
| NAME_GIVEN | 98,3 | 98,8 | 98,6 |
| NAME_FAMILY | 97,6 | 98,2 | 97,9 |
| DATE | 100 | 95,5 | 97,7 |
| URL | 88,9 | 100 | 94,1 |
| ADDRESS | 94,7 | 90,0 | 92,3 |
| PHONE | 89,7 | 87,5 | 88,6 |
| IP | 84,6 | 88,0 | 86,3 |
| SECRET | 96,8 | 75,0 | 84,5 |
| USERNAME | 100 | 73,1 | 84,4 |
| LOCATION | 88,2 | 78,9 | 83,3 |
| ID | 59,3 | 95,2 | 73,1 |
| ORGANIZATION | 55,8 | 92,8 | 69,7 |

Latencia medida en Apple M4, batch 1, cuatro hilos de CPU: mediana de 8,5 ms por mensaje con ONNX en CPU y 8,0 ms con PyTorch en GPU (434 mensajes, mediana de 39 tokens). Una entrada de 1.024 tokens tarda 307 ms en CPU y 84 ms en GPU; 0,40 s desde el arranque hasta el primer resultado con ONNX.

## Requisitos de hardware

- Memoria: aproximadamente 0,7 GB en CPU hasta 1.024 tokens; 1,5 GB en GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 2 GB de VRAM es suficiente para el backend PyTorch. No se especifican modelos concretos en la documentación.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU de portátil; la latencia de referencia es de 8,5 ms por mensaje en un Apple M4.
- Opciones de despliegue: ONNX Runtime (backend sin PyTorch) o PyTorch con transformers; el paquete se carga mediante `snapshot_download` y la clase `Nullify` del propio repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de tokens de este tamaño).
- Throughput: no se publica una cifra agregada de mensajes por segundo; la latencia por mensaje es la métrica reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Privacy-Bench F1 | PII-TRACE F1 (post-proceso) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Nullify 68M | 68 M | 1.024 tokens | 86,6 | 93,4 | Apache 2.0 | Hugging Face (safetensors + ONNX) |
| PII-Tracer 0.6B | 0,6 B | No disponible | 77,8 | 97,0 | No disponible | No disponible |
| OpenAI Privacy Filter 1.5B | 1,5 B | No disponible | 73,3 | 89,4 | No disponible | No disponible |
| GLiNER2 PII 307M | 307 M | No disponible | 84,6 | 68,7 | No disponible | No disponible |

Nullify 68M es el más pequeño de la comparativa y el que mejor F1 obtiene en Privacy-Bench, aunque PII-Tracer 0.6B lo supera en PII-TRACE y RedactionBench. La ventaja diferencial de Nullify es el coste: dos órdenes de magnitud menos parámetros que el filtro de OpenAI y ejecución en CPU sin GPU.

## Limitaciones y advertencias

- Solo admite inglés; no se ha validado su comportamiento en otros idiomas.
- Ventana de contexto de 1.024 tokens; los textos más largos se segmentan en ventanas, lo que puede partir entidades en los límites si no coinciden con saltos de línea.
- Riesgo de falsos positivos: en PII-TRACE marca 21 de 50 conversaciones limpias como sensibles, frente a 5 de PII-Tracer y 9 del filtro de OpenAI.
- Rendimiento desigual por clase: ORGANIZATION (F1 69,7) e ID (F1 73,1) son claramente más débiles que EMAIL o nombres; en ORGANIZATION la precisión es solo del 55,8 %, con muchos falsos positivos.
- La salida cruda difiere mucho de la salida por defecto (F1 66,4 frente a 92,7 en PII-TRACE): el rendimiento depende del post-proceso de `nullify.py`; usar las etiquetas nativas sin ese mapeo degrada los resultados.
- No cubre departamentos, roles, nombres de producto que no sean marcas, referencias operativas (pedidos, facturas, SKU) ni identificadores públicos de seguridad.
- No se documentan sesgos demográficos ni evaluaciones de equidad; al tratar nombres propios, podría tener un rendimiento distinto según el origen cultural del nombre.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el modelo es un proyecto personal con 100 descargas y 1 like en el momento de la consulta.
- No es un modelo generativo: no puede explicar sus decisiones ni razonar sobre el contexto; solo etiqueta spans.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rbsriram/nullify-68m
- Modelo base (Ettin Encoder 68M): https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Script de adaptación para PII-TRACE: https://huggingface.co/rbsriram/nullify-68m/blob/main/eval/piitrace_adapter.py
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset gretelai/gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset mks-logic/SPY: https://huggingface.co/datasets/mks-logic/SPY
