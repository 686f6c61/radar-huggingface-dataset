# victorbennett/Verdin-4B-v1.2

## Resumen

Verdin-4B v1.2 es un modelo de decisión tipada ("typed-decision model") desarrollado por el usuario victorbennett y publicado en Hugging Face. No es un modelo generativo de texto: recibe un estado junto con una pregunta que incluye opciones con nombre y devuelve una probabilidad para cada opción, además de una cabeza adicional para "desconocido". Está pensado para integrarse en el llamado Decision Index, un marco de evaluación de decisiones.

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante LoRA (rango 16, learning rate 5e-5, una época) sobre 256.153 filas públicas renderizadas del Decision Index, con dos semillas que después se combinan en un "LoRA soup". Los pesos se fusionan y se convierten al runtime propio `verdin` en bf16.

Su relevancia es acotada pero específica: cubre la categoría de "system-one" o decisión rápida y determinista, donde no se necesita generar una respuesta en lenguaje natural sino puntuar alternativas de forma calibrada. La licencia Apache 2.0 y la compatibilidad declarada con endpoints facilitan su integración, aunque el ecosistema en torno al modelo es muy reciente y con escasa tracción (0 descargas en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B, ajustado con LoRA y fusionado; runtime propio `verdin` con atención por chunks y estado bidireccional |
| Parametros totales | 4B (heredados del modelo base; no se detalla recuento exacto tras la fusión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Capacidad declarada: max_state 262.144, max_branch 263.168, max_packed 524.288 tokens |
| Tipos de cuantizacion | Pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `verdin-c1s-soup-262k/`), más snapshot del código de serving en `verdin/` |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B (commit `851bf6e8`) mediante un ajuste LoRA de rango 16 con learning rate 5e-5 durante una época, sobre 256.153 filas públicas renderizadas del Decision Index. Se ejecutaron dos semillas (0 y 1) con la misma receta y un parámetro `KEV_UNKNOWN=1` por semilla; los dos adaptadores se combinan en un LoRA soup, se fusionan con los pesos base y se convierten al runtime `verdin` en bf16.

El runtime de serving (`verdin.server`, endpoint `/v1/systemone`) usa atención por chunks de 1024 MB, un máximo de 16.384 tokens por lote y caché de prefijo desactivada, con estado bidireccional de 8.192 tokens (`KEV_STATE_BIDIR=8192`). La calibración aplica un único prior sobre nombres de opción: las opciones cuya clave es exactamente `NONE` reciben un desplazamiento de logit δ = T·ln(0,0067) compensado por la temperatura de la cabeza (`KEV_NONE_MULT_EFF=0.0067`), sin eliminar opciones ni truncar prompts, manteniendo las probabilidades normalizadas.

## Capacidades

- Puntuación de decisiones tipadas: dada una pregunta con opciones nombradas, devuelve una probabilidad por opción.
- Cabeza de "desconocido": modela explícitamente la posibilidad de que ninguna opción sea correcta.
- Calibración de probabilidades: salida normalizada con ajuste específico para la opción `NONE`.
- Manejo de estados y ramas largas: capacidad declarada de hasta 262.144 tokens de estado y 524.288 empaquetados, sin truncamiento.
- Serving compatible con endpoints (`endpoints_compatible` según los tags del repositorio).
- No genera texto: no es un modelo de chat, razonamiento en lenguaje natural ni generación de código.
- Capacidades multilingües: no disponibles en la documentación.

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales: dado el estado de la conversación y un conjunto cerrado de intenciones, el modelo devuelve la probabilidad de cada una, lo que permite umbrales de confianza y derivación a humano cuando la masa de probabilidad se concentra en "desconocido".
- Enrutamiento de tickets de soporte: se presenta el texto del ticket como estado y las categorías de cola como opciones; la distribución resultante permite priorizar y asignar sin generar texto.
- Selección de herramienta en pipelines de agentes: con las herramientas disponibles como opciones nombradas, el modelo puntúa cuál invocar, integrándose en un orquestador que decide antes de ejecutar.
- Moderación o triaje de contenido: opciones como permitir, revisar o bloquear con probabilidades calibradas, útil para definir políticas por umbral.
- Evaluación de decisiones en investigación: el Decision Index y el conjunto de resultados públicos (`verdin-v1.2-results`) permiten reproducir puntuaciones y comparar variantes del modelo.
- Decisión sobre ramas largas de contexto: con capacidad declarada de hasta 262.144 tokens de estado, adecuado para puntuar opciones a partir de documentos extensos sin truncar.
- Sistemas "system-one" de baja latencia: al no generar texto y usar atención por chunks con batching, encaja en rutas de decisión rápida donde la latencia de decodificación autoregresiva sería un coste innecesario.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la suite pública 0.3 del Decision Index.

| Suite | Filas totales | Puntuables | Exclusiones oficiales | Cobertura | Índice | Raw |
|---|---|---|---|---|---|---|
| Public 0.3 | 140.620 | 140.178 | 442 | 1,0 | 61,84 | 71,16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4B parámetros en bf16, en torno a 8-9 GB solo para pesos; el runtime reserva además atención por chunks de hasta 1024 MB y estado bidireccional de 8.192 tokens, por lo que conviene prever margen adicional.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) o A100/H100 son opciones razonables, aunque no hay validación publicada.
- GPU de consumo: probablemente cabe en GPUs de 16-24 GB en bf16, sujeto a la memoria de activaciones del runtime `verdin`; no confirmado.
- Opciones de despliegue: el autor proporciona `verdin.server` con endpoint `/v1/systemone` y flags `--attn-chunk-mb`, `--max-batch-tokens` y `--prefix-cache`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verdin-4B v1.2 | 4B | 262.144 (estado) | Decisión tipada con probabilidades | Apache 2.0 | Hugging Face, runtime propio |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible en la información | Generación de texto general | No disponible en la información | Hugging Face |
| Alternativas de clasificación/reranking | No disponible | No disponible | Puntuación de opciones | No disponible | No disponible |

No se dispone de información sobre modelos comparables específicos de decisión tipada en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas en lenguaje natural; solo puntúa opciones predefinidas.
- Idiomas soportados no documentados; el rendimiento fuera del inglés (idioma probable del dataset de entrenamiento) es incierto.
- El ajuste se basa en un único dataset (Decision Index) y una sola época; el riesgo de sobreajuste al formato de renderizado del índice es alto.
- La calibración depende de un prior específico sobre la clave `NONE`; cambiar los nombres de las opciones puede alterar la distribución de probabilidades.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración incorrecta: probabilidades altas en opciones erróneas si el estado se sale de la distribución de entrenamiento.
- Tracción mínima (0 descargas, 1 like en la consulta) y autor individual: sin validación independiente ni soporte de comunidad.
- El despliegue requiere el runtime `verdin` propietario; no hay garantía de compatibilidad con stacks estándar como transformers pese a la etiqueta `transformers`.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones heredadas del modelo base Qwen/Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/victorbennett/Verdin-4B-v1.2
- Resultados de la suite pública: https://huggingface.co/datasets/victorbennett/verdin-v1.2-results
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
