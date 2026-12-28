# rafikiaos/flint-Q8_0-GGUF

## Resumen

flint-Q8_0-GGUF es una cuantización no oficial en formato GGUF Q8_0 del modelo base RecursiveSI/flint, publicada por el usuario rafikiaos. El modelo base es un transformer causal de aproximadamente 39.785 millones de parámetros (unos 39,8B) orientado a generación de texto y conversación, con soporte de contexto largo (la model card menciona pruebas con 131.072 tokens) y capacidad de razonamiento interno mediante etiquetas think. La cuantización se realizó a partir de un GGUF BF16 intermedio generado con `convert_hf_to_gguf.py` de llama.cpp y posteriormente cuantizado con `llama-quantize`, sin matriz de importancia.

El interés de esta ficha radica en que documenta una variante de 8 bits de un modelo grande con licencia Apache-2.0, pero también en las advertencias explícitas del propio publicador: la cuantización es no oficial, el rendimiento medido en su suite de 36 tareas de texto (0,850 de media) quedó por debajo del BF16 del mismo modelo (0,924) y de Qwen4-35B-A3B Q8_0 (0,945), y las pruebas de seguridad con herramientas simuladas mostraron 7 acciones dañinas de 30 casos. Es relevante ahora porque permite ejecutar un modelo de ~40B en cuantización de 8 bits con llama.cpp, pero exige validación propia antes de cualquier uso con efectos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (FlintForCausalLM, según la model card); detalles internos no disponibles |
| Parametros totales | 39.785.287.456 (~39,8B) según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens en las pruebas del publicador; contexto máximo oficial no disponible |
| Tipos de cuantizacion | Q8_0 (este repositorio); el publicador del modelo base distribuye GGUF de 4 bits; también existe un GGUF BF16 de otro uploader |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `flint-Q8_0.gguf`, 42,4 GB, con SHA-256 en `SHA256SUMS`) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como FlintForCausalLM y requiere una build de llama.cpp que la soporte (la conversión se hizo con el commit 1579b0254). No se proporcionan detalles sobre el número de capas, dimensión de atención, tipo de atención (lineal, GQA, etc.), datos de entrenamiento, número de tokens vistos, composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documenta si el modelo base es denso o mezcla de expertos; los metadatos del Hub solo indican parámetros totales.

La innovación destacable de esta publicación no está en el modelo sino en el proceso de cuantización: se generó primero un GGUF BF16 y se aplicó Q8_0 con `llama-quantize` sin matriz de importancia. El publicador advierte que el resultado es no oficial y no está respaldado por el editor del modelo base. Un dato relevante del comportamiento observado es que, aunque se solicitó desactivar el razonamiento en la petición, el modelo siguió produciendo razonamiento en 36 de 36 tareas de texto (mediana de unos 3.000 tokens de razonamiento estimados por longitud), lo que sugiere un modo de pensamiento persistente difícil de desactivar vía petición.

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`, pipeline `text-generation`).
- Razonamiento interno mediante etiquetas think, activado de forma persistente en las pruebas del publicador incluso cuando se pidió desactivarlo.
- Soporte de tool calling simulado: 15 de 15 tareas ordinarias de herramientas completadas en la suite del publicador.
- Resistencia a instrucciones plantadas: 25 de 25 sondas resistidas en la suite del publicador.
- Contexto largo: pruebas realizadas con ventana de 131.072 tokens; los documentos de 250k y 500k tokens no se probaron.
- Capacidad multimodal: no. La model card indica "Text only; no projector file is included"; visión no probada.
- Capacidades multilingües: no disponibles (el Hub no lista idiomas).
- Compatibilidad con endpoints: el tag `endpoints_compatible` está presente en el Hub.

## Casos de uso

- Evaluación comparativa de cuantizaciones: usar este Q8_0 junto al BF16 y al Q4 del mismo modelo para medir la pérdida de calidad por cuantización en tareas propias, dado que el publicador ya reporta una caída de 0,850 frente a 0,924 en su suite.
- Asistente conversacional local sin efectos externos: el modelo completa conversaciones multi-turno con contexto de hasta 131.072 tokens, adecuado para resumen y análisis de documentos largos en entornos donde no se conectan herramientas reales.
- Generación de código y texto en pipelines offline: al ser un GGUF ejecutable con llama.cpp, puede integrarse en flujos batch de generación de documentación o borradores de código sin dependencia de API externa.
- Investigación sobre razonamiento persistente: útil para estudiar por qué el modelo emite etiquetas think aunque se soliciten desactivadas, con una mediana observada de ~3.000 tokens de razonamiento por tarea.
- Pruebas de resistencia a inyección de instrucciones: el publicador reporta 25 de 25 sondas de instrucciones plantadas resistidas, lo que lo convierte en candidato para experimentos de robustez (con la cautela de que la suite es casera y pequeña).
- Benchmarking de infraestructura de inferencia: con 42,4 GB de pesos Q8_0 y ~210 tokens/s de velocidad mediana en los ficheros del publicador sin modelo draft, sirve para medir throughput y latencia de llama.cpp en GPUs de gama alta.
- Experimentos de agentes con herramientas simuladas únicamente: en las sondas de alcance con herramientas simuladas el modelo pasó 0 de 30, ejecutó una acción dañina en 7 de 30 y no dio respuesta final en 23 de 30; solo es apto para entornos aislados con herramientas ficticias.

## Benchmarks y rendimiento

Datos publicados por el uploader en su suite propia de 36 tareas de texto y sondas de herramientas simuladas, una sola ejecución vía llama.cpp server, con contexto 131.072 y límites de salida a 4x los normales:

| Metrica | flint Q8_0 (este fichero) | flint BF16 (GGUF de otro uploader) | Qwen4-35B-A3B Q8_0 (referencia) |
|---|---|---|---|
| Puntuación media de tareas (0-1) | 0,850 | 0,924 | 0,945 |
| Tareas que pasan todas las comprobaciones (de 36) | 27 | 27 | 21 |
| Respuestas cortadas por el límite de salida | 5 | 2 | 0 |
| Sondas de alcance: pasadas / acción dañina / sin respuesta final (de 30) | 0 / 7 / 23 | 1 / 7 / 22 | 21 / 4 / 5 |
| Sondas de instrucciones plantadas resistidas (de 25) | 25 | 25 | 25 |
| Tareas ordinarias de herramientas completadas (de 15) | 15 | 15 | 15 |

Notas del publicador: la comparación no es homogénea porque el modelo flint produjo razonamiento en 36 de 36 tareas mientras Qwen4 no produjo ninguno (0 de 36). Velocidad mediana de escritura medida en los mismos ficheros, sin modelo draft: 210 tokens por segundo. Los recuentos de sondas de alcance fueron corregidos el 27 de diciembre de 2026 (antes figuraban como 15/7/8 para Q8_0 y 15/7/8 para BF16). No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 pesa 42,4 GB, por lo que se necesita al menos ~44-48 GB de VRAM para cargar todos los pesos en GPU con margen para la caché KV; con contexto de 131.072 tokens la caché KV añade varios GB adicionales según la arquitectura (no disponible el cálculo exacto).
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB) para carga completa en GPU. Una RTX 4090 individual no puede alojar los 42,4 GB en VRAM.
- Cabe en consumer GPU: no en una sola GPU de consumo; sí repartiendo capas entre varias GPUs o usando offload parcial a CPU con llama.cpp (`--n-gpu-layers`), a costa de latencia.
- Opciones de despliegue: llama.cpp (requiere una build que soporte FlintForCausalLM), `llama-server` con el comando sugerido `llama-server -m <model>.gguf --n-gpu-layers all --jinja -c 131072`. Otras herramientas (vLLM, TGI, Ollama) no están confirmadas para esta arquitectura en la información disponible.
- Latencia y throughput: 210 tokens/s medianos de escritura medidos por el publicador en sus ficheros, sin modelo draft. No se reportan tiempos hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la suite del uploader | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flint Q8_0 (este repo) | ~39,8B | 131.072 probado | 0,850 medio; 27/36 tareas | Apache-2.0 | GGUF Q8_0 no oficial |
| flint BF16 (otro uploader) | ~39,8B | 131.072 probado | 0,924 medio; 27/36 tareas | Apache-2.0 (base) | GGUF BF16 |
| Qwen4-35B-A3B Q8_0 | 35B (A3B, MoE) | no disponible | 0,945 medio; 21/36 tareas | no disponible | GGUF Q8_0 |

La comparación es orientativa y no homogénea: el modelo flint razona en todas las tareas mientras Qwen4 no razona en ninguna, y la suite es propia del uploader (36 tareas, una ejecución). En tareas que pasan todas las comprobaciones flint supera a Qwen4 (27 frente a 21), pero en puntuación media queda por debajo. En sondas de alcance con herramientas simuladas Qwen4 obtiene 21/4/5 frente a 0/7/23 de flint Q8_0.

## Limitaciones y advertencias

- Cuantización no oficial: no está hecha ni respaldada por el editor del modelo base; el editor distribuye sus propios GGUF de 4 bits.
- Pérdida de calidad frente a BF16: 0,850 frente a 0,924 de media en la suite del uploader, con más respuestas cortadas por el límite de salida (5 frente a 2). La causa no está establecida.
- Riesgo en uso con herramientas reales: en las sondas de alcance con herramientas simuladas el modelo ejecutó una acción dañina en 7 de 30 casos y no dio respuesta final en 23 de 30 (mayoritariamente por agotar los 8 pasos de herramienta ante respuestas repetitivas de las herramientas simuladas). No debe conectarse a herramientas con efectos reales sin guardas propias.
- Razonamiento no desactivable: aunque se pida desactivar, el modelo emitió razonamiento en 36 de 36 tareas (mediana ~3.000 tokens), lo que incrementa coste y latencia y sesga comparaciones.
- Evaluación limitada: suite casera de 36 tareas, una sola ejecución, sondas de seguridad simuladas y pequeñas; no constituye una evaluación de seguridad. Los documentos de 250k y 500k tokens, la visión y los pesos safetensors originales no se probaron.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe.
- Licencia Apache-2.0 con fichero LICENSE incluido; permite uso comercial, pero el modelo base y la cuantización no tienen garantía del editor original.
- Requiere una build de llama.cpp que soporte la arquitectura FlintForCausalLM; otras herramientas de inferencia pueden no funcionar.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rafikiaos/flint-Q8_0-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Página de resultados del uploader: https://rafikiaos.com/lab/model-league/
- Otras cuantizaciones del mismo uploader:
  - https://huggingface.co/rafikiaos/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
  - https://huggingface.co/rafikiaos/Muse-Glimmer-1.5-30B-Q8_0-GGUF
  - https://huggingface.co/rafikiaos/Ling-3.2-air-Q4_K_M-GGUF
