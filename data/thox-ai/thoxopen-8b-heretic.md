# Thox-ai/ThoxOpen-8B-Heretic

## Resumen

ThoxOpen-8B-Heretic es una compilación de pesos derivada de Qwen/Qwen3-8B publicada por Thox-ai (THOX.ai). No se trata de un modelo entrenado desde cero: THOX aplicó la herramienta Heretic sobre los pesos originales de Qwen3-8B para producir una variante de "refusal mínimo" (abliterated), es decir, con las direcciones de activación asociadas al rechazo de peticiones suprimidas. El resultado son pesos modificados, no idénticos byte a byte a los de Qwen, distribuidos en safetensors y en conversiones GGUF (Q8_0, Q5_K_M, Q4_K_M) generadas con llama.cpp.

El modelo conserva la arquitectura subyacente de Qwen3-8B: un transformer denso de 8.190.735.360 parámetros, sin mezcla de expertos, orientado a generación de texto y razonamiento. La model card lo posiciona como un modelo "local-first" para portátil y PC, con soporte declarado para Ollama y llama.cpp, y con un conjunto propio de evaluaciones (GSM8K, MATH niveles 1-4, ARC-Challenge y function calling) ejecutado sobre la build publicada en Ollama.

Su relevancia actual es doble: por un lado, ofrece una alternativa con licencia Apache 2.0 y sin gating para quienes necesitan un modelo de 8B con menor tasa de rechazos en producción; por otro, la documentación es inusualmente transparente sobre el método (abliteración con Heretic, no entrenamiento) y sobre las limitaciones de sus propias métricas (conjuntos pequeños, una sola ejecución, sin columna de comparación con el modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (GGUF); safetensors en precision original |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards), GGUF (llama.cpp), Ollama |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B, un transformer denso de aproximadamente 8,19 mil millones de parámetros. THOX no entrenó el modelo: la model card indica explícitamente que "THOX did not train the model, and the weights are modified stock weights". La modificación consiste en una abliteración realizada en casa con la herramienta Heretic (versión fijada en la sección de procedencia de la card), que identifica y resta las direcciones de activación responsables del comportamiento de rechazo. No se documentan datos de entrenamiento adicionales, número de tokens, composición del dataset ni fases de RLHF o DPO, porque no hubo entrenamiento posterior a la modificación.

La innovación técnica destacable no está en la arquitectura sino en el proceso de publicación: THOX distribuye simultáneamente los pesos en safetensors, las conversiones GGUF con hashes SHA256 por fichero, la configuración completa de la ejecución de evaluación y los resultados medidos. La card advierte que la sección "About this model", heredada de una versión anterior, contiene afirmaciones que no fueron re-medidas para la página actual, mientras que los números de la tabla de resultados sí lo fueron.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento (thinking) activado en las evaluaciones publicadas.
- Razonamiento matemático: 92,7% en GSM8K y 69,3% en MATH niveles 1-4 según la evaluación estándar de THOX.
- Razonamiento de sentido común y científico: 90,0% en ARC-Challenge.
- Function calling / tool calling: 100% de llamadas nativas realizadas sobre 146 prompts retenidos, con 53,4% de coincidencia exacta en los argumentos.
- Abstención correcta: 100% de no-llamada en 100 preguntas donde ninguna herramienta ofrecida era aplicable.
- Comportamiento de rechazo mínimo (minimal-refusal): la abliteración reduce la tasa de negativas del modelo base.
- Despliegue local: soporte declarado para Ollama (`ollama run Thox-ai/thoxopen-8b-heretic`) y llama.cpp.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistentes de razonamiento matemático en local: con 92,7% en GSM8K y 69,3% en MATH L1-4, el modelo es adecuado para tutores o verificadores de problemas de nivel escolar y primeros cursos universitarios que deban ejecutarse sin conexión.
- Automatización de function calling en pipelines internos: la tasa del 100% de llamada nativa sobre 146 prompts permite integrarlo como planificador de herramientas en agentes, siempre que se validen los argumentos (53,4% de coincidencia exacta exige capa de verificación).
- Atención al cliente con filtro de herramientas: el 100% de abstención cuando ninguna herramienta aplica lo hace útil en flujos donde una llamada errónea a una API externa tiene coste; el modelo prefiere no invocar antes que invocar mal.
- Despliegue en portátil o PC de desarrollo con Ollama: los ficheros Q4_K_M (5,03 GB) y Q5_K_M (5,85 GB) permiten probar el modelo en una máquina de trabajo sin GPU dedicada, con la advertencia de que Q5_K_M necesita 10.669 MB en el contexto más pequeño probado.
- Generación de contenido sin fricción de rechazo: para aplicaciones creativas o de escritura donde el modelo base rechaza peticiones legítimas, la variante Heretic reduce las negativas; requiere revisión humana por la ausencia de filtros.
- Evaluación comparativa de técnicas de abliteración: al publicar configuración, hashes y resultados, sirve como referencia reproducible para investigadores que estudien el efecto de Heretic sobre Qwen3-8B.
- Prototipado de agentes multi-paso en inglés: el modo thinking y la ventana de contexto heredada de Qwen3-8B permiten cadenas de razonamiento, aunque la longitud exacta de contexto no está documentada en la información disponible.

## Benchmarks y rendimiento

Resultados de la evaluación estándar de THOX, una sola ejecución del 2026-12-03 sobre el modelo publicado en Ollama (ollama 0.40.17, thinking on, semilla por ítem, prompt de sistema plano, 150 ítems por conjunto):

| Test | Base Qwen3-8B | ThoxOpen-8B-Heretic |
|---|---|---|
| GSM8K accuracy | no medido | 92,7% |
| MATH L1-4 accuracy | no medido | 69,3% |
| ARC-Challenge accuracy | no medido | 90,0% |
| Tool calls: llamada nativa realizada | no medido | 100,0% |
| Tool calls: coincidencia exacta | no medido | 53,4% |
| Sin llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| GSM8K tokens medianos de respuesta | no medido | 1.129 |
| MATH tokens medianos de respuesta | no medido | 2.044 |
| ARC tokens medianos de respuesta | no medido | 552 |

Por cuantización (Q5_K_M, 5,85 GB): GSM8K 92,7%, MATH L1-4 69,3%, ARC-C 90,0%, tool calls 100% nativas / 53,4% exactas. Las cuantizaciones q4_k_m y q8_0 no tienen resultados publicados. La propia card advierte que los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empates.

## Requisitos de hardware

- VRAM/RAM para Q5_K_M: 10.669 MB en el contexto más pequeño probado, según la propia card; supera el 85% de la RAM de cualquier dispositivo THOX, por lo que no está dimensionado para esos equipos.
- VRAM/RAM para Q4_K_M: fichero de 5,03 GB; no se publica el consumo medido en ejecución.
- VRAM/RAM para Q8_0: fichero de 8,71 GB; no se publica el consumo medido en ejecución.
- Safetensors completos: 36,0 GB de repositorio, con cuatro shards de 4,91, 4,92, 4,97 y 1,59 GB.
- GPU recomendadas: no disponible en la información proporcionada; la card solo indica que funciona en PC o GPU mediante Ollama.
- GPU de consumo: no se confirma compatibilidad explícita con RTX 4090 u otras; los tamaños Q4_K_M y Q5_K_M son compatibles en RAM con portátiles modernos, pero la card no detalla requisitos de VRAM.
- Opciones de despliegue: Ollama (probado en 0.40.17), llama.cpp (conversiones GGUF generadas con llama.cpp), safetensors para otros runtimes. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; solo se publica el número mediano de tokens de respuesta por tarea (1.129 en GSM8K, 2.044 en MATH, 552 en ARC).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThoxOpen-8B-Heretic | 8,19B | no disponible | 92,7% | 100% nativa / 53,4% exacta | Apache 2.0 | Hugging Face, sin gating, Ollama |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible en la información | no medido por THOX | no medido por THOX | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3-8B | 8,19B | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparación directa con el modelo base no es posible con los datos publicados: THOX declara explícitamente "base not evaluated yet" y deja la columna del base vacía. Tampoco se aportan comparaciones con otros modelos de 8B de la misma categoría.

## Limitaciones y advertencias

- La abliteración suprime direcciones de rechazo sin entrenamiento posterior: puede degradar la calidad en tareas que dependían de ese comportamiento y no hay evaluación del base para cuantificar la pérdida.
- Riesgo de alucinación no medido; la card no publica pruebas de factualidad ni de calibración.
- Solo inglés declarado; el comportamiento en castellano no está evaluado.
- Los benchmarks proceden de una única ejecución, con 150 ítems por conjunto y en un solo PC; la propia card advierte que diferencias de hasta ±4 puntos son ruido.
- La sección "About this model" proviene de una card anterior y sus afirmaciones no fueron re-medidas; los números válidos son los de la tabla de resultados.
- El fichero Q5_K_M necesita 10.669 MB en el contexto mínimo probado y no cabe en dispositivos THOX; no debe asumirse que funciona en portátiles de gama baja.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo traslada al operador la responsabilidad sobre el contenido generado y su moderación.
- No se documenta la longitud de contexto efectiva, lo que impide planificar aplicaciones con ventanas largas.
- La coincidencia exacta en tool calling es del 53,4%: en producción exige validación de argumentos y reintentos.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOpen-8B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ejecución en Ollama: `ollama run Thox-ai/thoxopen-8b-heretic`
- Imagen de badges: https://huggingface.co/Thox-ai/ThoxOpen-8B-Heretic/resolve/main/assets/thoxopen-8b-heretic-badges.png
- Diagrama de construcción y ejecución: https://huggingface.co/Thox-ai/ThoxOpen-8B-Heretic/resolve/main/assets/thoxopen-8b-heretic-stack.png
- Gráfico de precisión en razonamiento: https://huggingface.co/Thox-ai/ThoxOpen-8B-Heretic/resolve/main/assets/thoxopen-8b-heretic-accuracy.png
- Gráfico de tool calling: https://huggingface.co/Thox-ai/ThoxOpen-8B-Heretic/resolve/main/assets/thoxopen-8b-heretic-tools.png
- Gráfico de longitud de respuesta: https://huggingface.co/Thox-ai/ThoxOpen-8B-Heretic/resolve/main/assets/thoxopen-8b-heretic-tokens.png
