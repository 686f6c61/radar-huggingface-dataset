# penguin-Ai/Penguin-PII-68M

## Resumen

Penguin-PII-68M es un modelo de clasificación de tokens (token classification) especializado en detectar información personal identificable (PII) en texto en inglés para su posterior enmascarado o redacción. Lo desarrolla el usuario de Hugging Face penguin-Ai y está afinado a partir del encoder Ettin-68M de jhu-clsp, un modelo de la familia ModernBERT con 68,47 millones de parámetros.

El modelo resuelve un problema concreto de cumplimiento y privacidad: localizar entidades sensibles (nombres, direcciones, teléfonos, identificadores, etc.) dentro de flujos de texto antes de almacenarlos, compartirlos o enviarlos a otros sistemas. Cubre 65 tipos de etiqueta y se distribuye con licencia MIT, lo que facilita su integración en pipelines comerciales.

Su relevancia radica en la combinación de tamaño reducido (apto para CPU y GPU de gama baja), licencia permisiva y resultados publicados en el benchmark PIIMB, con una F2 media de 0,957 en el subconjunto en inglés. Es una alternativa ligera frente a soluciones basadas en modelos generativos de mayor coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base Ettin-68M |
| Parametros totales | 68.474.499 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 según repo; no se documentan variantes GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de encoder tipo transformer ModernBERT, heredada de jhu-clsp/ettin-encoder-68m, con 68,47 millones de parámetros. La cabeza de clasificación de tokens asigna una de 65 etiquetas de PII a cada token o span del texto de entrada, y el pipeline recomendado usa `aggregation_strategy="simple"` para consolidar spans.

El ajuste fino se realizó sobre un dataset sintético propio del autor, `penguin-Ai/penguin-pii-training-rows`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un encoder de clasificación). Tampoco se detallan innovaciones técnicas adicionales más allá del propio backbone ModernBERT.

## Capacidades

- Detección de PII en texto en inglés con 65 tipos de etiqueta distintos.
- Clasificación a nivel de token con agregación de spans para obtener entidades completas.
- Redacción o enmascarado de entidades detectadas (el modelo localiza; el enmascarado lo aplica el pipeline del usuario).
- Integración directa con la librería `transformers` mediante el pipeline `token-classification`.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es un modelo discriminativo de clasificación.
- Capacidad multilingüe limitada: está entrenado para inglés y rinde peor en tareas multilingües de PIIMB (0,906 en ai4privacy-multi y 0,395 en mapa-eur-lex).

## Casos de uso

- Redacción de PII en logs de aplicaciones: el modelo se ejecuta sobre cada línea o registro antes de persistirlo, enmascarando nombres, teléfonos y direcciones para cumplir políticas de privacidad sin enviar datos sensibles a almacenes centrales.
- Anonimización previa a entrenamiento de modelos: en pipelines de preparación de datasets, se pasa cada documento por el modelo para sustituir entidades personales por marcadores antes de alimentar un LLM o un clasificador.
- Cumplimiento RGPD/GDPR en atención al cliente: se procesan transcripciones o correos entrantes para localizar datos personales antes de reenviarlos a sistemas de terceros o de archivarlos.
- Enmascarado en formularios y documentos escaneados con OCR: tras extraer el texto de un PDF o imagen, el modelo localiza identificadores y direcciones para redactarlos en la versión compartida.
- Filtrado de datos en pipelines de analítica: antes de agregar textos libres (reseñas, tickets, encuestas) a un data warehouse, se detectan y eliminan nombres y contactos para reducir el riesgo de fuga.
- Detección de fugas en respuestas de modelos generativos: como capa posterior a un LLM, se escanea la salida en busca de PII antes de mostrarla al usuario o de registrarla.
- Preprocesado para sistemas de DLP (data loss prevention): integrado como microservicio, clasifica fragmentos de texto en tiempo real y marca los que contienen información sensible.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PIIMB, subconjunto `sentences`, evaluados con el evaluador del propio benchmark (F2 de enmascarado, precisión y recall):

| Tarea | F2 | Precision | Recall |
|---|---|---|---|
| ai4privacy-en | 0,966 | 0,942 | 0,972 |
| gretel | 0,972 | 0,922 | 0,985 |
| nemotron-pii | 0,934 | 0,952 | 0,930 |
| privy | 0,956 | 0,885 | 0,976 |
| Media de las cuatro | 0,957 | 0,925 | 0,966 |

En tareas multilingües de PIIMB el rendimiento cae: 0,906 en ai4privacy-multi y 0,395 en mapa-eur-lex, coherente con su entrenamiento solo en inglés.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 68,47 millones de parámetros, los pesos en fp32 ocupan aproximadamente 274 MB y en bf16/fp16 unos 137 MB. El repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también funciona en CPU para cargas moderadas.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), endpoints de inferencia del Hub; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos generativos, no a encoders de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos de detección de PII en la información proporcionada. Como referencia estructural, el modelo base Ettin-68M (jhu-clsp) es un encoder generalista de 68M de parámetros sin cabeza de PII; Penguin-PII-68M añade la cabeza de clasificación de 65 etiquetas. No se han encontrado en la búsqueda web alternativas comparables con métricas publicadas.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Penguin-PII-68M | 68,47M | no disponible | Detección de PII (65 etiquetas) | MIT | Hugging Face |
| jhu-clsp/ettin-encoder-68m | 68M (aprox.) | no disponible | Encoder generalista (base) | no disponible en la información | Hugging Face |
| Alternativas de detección de PII | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo hacia el recall: el autor advierte que puede enmascarar términos que no son personales, lo que puede degradar la legibilidad de textos procesados.
- Solo inglés: el rendimiento cae notablemente en tareas multilingües (0,395 de F2 en mapa-eur-lex), por lo que no es adecuado para textos en otros idiomas.
- Los spans detectados pueden empezar con un espacio; es necesario recortarlo antes de aplicar el enmascarado.
- Riesgo de falsos negativos y positivos inherente a la clasificación de tokens; en producción conviene combinarlo con reglas o revisión humana en casos críticos.
- Entrenado sobre un dataset sintético propio: la generalización a dominios reales no está validada en la información disponible.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- No se documentan la longitud máxima de contexto ni el comportamiento ante entradas muy largas; habrá que trocear el texto en fragmentos.
- No es un modelo generativo: no puede explicar sus decisiones ni justificar por qué una entidad fue marcada.

## Enlaces

- Hugging Face: https://huggingface.co/penguin-Ai/Penguin-PII-68M
- Dataset de entrenamiento: https://huggingface.co/datasets/penguin-Ai/penguin-pii-training-rows
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
