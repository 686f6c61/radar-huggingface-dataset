# ngxson/writing-style-hsllm

## Resumen

writing-style-hsllm es un modelo pequeno (2B parametros) especializado en transferencia de estilo de escritura few-shot. Desarrollado por ngxson, toma varios textos de ejemplo escritos por una persona y reescribe un texto de entrada imitando su estilo (tono, vocabulario, mayusculas, puntuacion y estructura) sin alterar el significado. Esta afinado especificamente para escritura de desarrolladores: descripciones de pull requests, comentarios de issues y revisiones, mensajes de commit y comentarios de codigo.

El modelo parte de Qwen/Qwen3.5-2B y se ha afinado mediante LoRA (r=16, alpha=32, sobre todas las capas lineales del backbone de texto) fusionado en los pesos finales. Con 1.881.825.088 parametros y un repositorio de 3.8 GB en safetensors, es lo bastante compacto para ejecutarse en hardware de consumo. La licencia Apache 2.0 facilita su integracion en herramientas internas de desarrollo.

Su relevancia actual reside en la automatizacion de tareas de escritura repetitiva en flujos de ingenieria: normalizar el estilo de comentarios generados por LLM para que coincidan con el de un equipo, o reescribir borradores con la voz de un autor concreto. No reescribe codigo, solo prosa tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-2B), LoRA fusionado |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max 2048 tokens) |
| Tipos de cuantizacion | GGUF disponible (p. ej. Q8_0); safetensors en bf16 |
| Idiomas soportados | ingles (en la practica, solo ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.5-2B. El ajuste se realizo con LoRA en bf16 (r=16, alpha=32) sobre todas las capas lineales del backbone de texto, y posteriormente se fusiono en los pesos. El entrenamiento consistio en 1 epoca sobre 32.500 filas, con secuencias de hasta 2048 tokens y calculo de perdida solo sobre la completion.

Cada fila de entrenamiento tiene la forma (ejemplos de estilo, fuente neutra) -> texto original. La fuente neutra se genera en dos llamadas aisladas a un LLM: una resume el original en puntos de contenido conservando la estructura de parrafos y listas, y otra reescribe solo esos puntos como prosa neutra. Asi el modelo aprende a reintroducir el estilo. Los datos provienen de la escritura propia del autor en GitHub (parrafos sueltos y posts completos multi-parrafo) y de frases de All the News 2.1 usando el split de autor de HyperStyler. Los datos de entrenamiento no se publican.

## Capacidades

- Transferencia de estilo de escritura few-shot a partir de 4 a 10 ejemplos.
- Reescritura de prosa tecnica manteniendo el significado.
- Manejo de posts completos con varios parrafos y listas.
- Ajuste de tono, vocabulario, mayusculas, puntuacion y estructura (layout).
- Especializado en escritura de desarrollador: PRs, issues, revisiones, commits y comentarios de codigo.
- Plantilla de chat integrada con system prompt y modo thinking desactivado.
- No reescribe codigo.

## Casos de uso

- Normalizacion de comentarios de PR: dado un conjunto de revisiones previas de un ingeniero, reescribir comentarios generados por otro LLM para que suenen a esa persona antes de publicarlos.
- Mensajes de commit coherentes: usar commits historicos de un repositorio como ejemplos de estilo y reescribir descripciones de cambios nuevas con el mismo tono y formato.
- Documentacion interna: adaptar notas tecnicas o guias al estilo editorial de un equipo concreto, manteniendo parrafos y listas.
- Respuestas en issues: generar respuestas a issues de GitHub con la voz del mantenedor a partir de respuestas anteriores suyas.
- Limpieza de estilo en contenido generado: pasar borradores producidos por un LLM por el modelo con ejemplos del autor para eliminar el tono generico.
- Preparacion de contenido para publicacion: reescribir entradas de blog o changelogs con el estilo de un autor concreto antes de revision editorial.

## Benchmarks y rendimiento

Evaluacion con la puntuacion conjunta del setup HyperStyler / STYLL: sqrt(sqrt(away * towards) * sim), usando embeddings de estilo LUAR y Mutual Implication Score para el significado.

| | own posts (joint) | same layout | own paragraphs (joint) | News (joint) |
|---|---|---|---|---|
| Qwen3.5-2B sin fine-tuning | - | - | 0,441 | **0,337** |
| writing-style-hsllm | **0,548** | **73%** | **0,674** | 0,154 |

- own posts: 64 posts multi-parrafo reservados del autor, con saltos de linea aplanados.
- same layout: porcentaje de salidas con el mismo numero de parrafos y elementos de lista.
- own paragraphs: 288 parrafos sueltos reservados del autor.
- News: primeros 30 pares de autor de la evaluacion News de HyperStyler; el modelo es conservador en este dominio.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB en bf16 para los pesos; en GGUF Q8_0 en torno a 2 GB, y menos con cuantizaciones mas agresivas.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090); tambien A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas.
- Opciones de despliegue: llama.cpp / llama-server con `--jinja`, Ollama, vLLM, TGI y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| writing-style-hsllm | ~1,88B | no disponible | Transferencia de estilo few-shot para escritura de desarrollador | Apache 2.0 |
| Qwen3.5-2B (base) | ~2B | no disponible | Modelo generalista de texto | segun Qwen |
| Modelos de estilo generalistas (p. ej. basados en LLM grandes) | variable | variable | Transferencia de estilo sin especializacion | variable |

No se dispone de datos de benchmarks comparativos con alternativas especificas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en ingles en la practica.
- Entradas de hasta unos 1.500 caracteres de prosa vistas en entrenamiento; textos mas largos pueden degradar el resultado.
- Alrededor del 27% de las salidas multi-parrafo fusionan o dividen un parrafo, alterando el layout.
- Entrenado mayoritariamente con la escritura de un unico autor; la transferencia a estilos muy distintos es mas debil.
- Rendimiento notablemente inferior en dominio de noticias (News joint 0,154 frente a 0,337 del base), por lo que no es adecuado para estilos fuera del ambito de desarrollo.
- Algunas muestras se quedan cerca del texto de entrada; se recomienda muestrear 2 o 3 candidatos y elegir uno.
- Riesgo de alucinacion o de alterar matices de significado al reescribir; conviene revisar la salida en contextos sensibles.
- No reescribe codigo; no debe usarse para transformar bloques de codigo.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento no se publican, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngxson/writing-style-hsllm
- Version GGUF: https://huggingface.co/ngxson/writing-style-hsllm-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- HyperStyler (repositorio): https://github.com/JK-SHIN-PG/HyperStyler
