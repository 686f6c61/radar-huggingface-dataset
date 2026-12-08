# rapid-mlx/G9v3-39A5B-MLX-4bit

## Resumen

G9v3-39A5B-MLX-4bit es una conversión a formato MLX y cuantización de 4 bits del modelo ai9stars/G9v3-39A5B, un transformer causal de tipo mezcla de expertos (MoE) con 38.967.481.920 parámetros totales y 5.000 millones activos por token. La conversión la mantiene el proyecto rapid-mlx, que también publica el runtime necesario para servir el modelo en Apple Silicon. El objetivo es hacer viable en un Mac con memoria unificada un modelo de casi 39.000 millones de parámetros que, en bf16, no cabría en la mayoría de equipos de consumo.

La relevancia práctica del modelo está en tres rasgos combinados: ventana de contexto de 128.000 tokens, soporte nativo de tool calling mediante un formato XML propio y modo de razonamiento con etiquetas think al estilo Qwen3. La arquitectura `g9v3` no existe en mlx-lm, de modo que el modelo solo funciona con el backbone MLX incluido en rapid-mlx, que se registra en el sistema de resolución de modelos de mlx-lm. La licencia es Apache-2.0, heredada del modelo base.

La cuantización no es uniforme: los 320 expertos enrutados de cada capa se guardan a 4 bits con grupo de 64, mientras que atención, MLP densa de la primera capa, expertos compartidos, embeddings y `lm_head` se mantienen a 8 bits. El resultado son 4,681 bits por peso de media y un repositorio de 22,8 GB, que según el autor exige un mínimo de 32 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (`g9v3`), atención GQA con compuertas, 320 expertos enrutados + 1 compartido por capa |
| Parametros totales | 38.967.481.920 |
| Parametros activos | 5.000 millones por token (32 de 320 expertos enrutados + 1 compartido) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 4 bits grupo 64 (expertos enrutados, afín) + 8 bits grupo 64 (atención, MLP densa de primera capa, expertos compartidos, embeddings, `lm_head`); 4,681 bits por peso de media |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |
| Tamano del repositorio | 22,8 GB |
| Memoria unificada minima | 32 GB (catalogo rapid-mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal con mezcla de expertos: 320 expertos enrutados por capa, de los que se activan 32 por token, más un experto compartido siempre activo. Esto da 38.967 millones de parámetros totales con 5.000 millones activos, una ratio de activación en torno al 12,8 %. La atención usa GQA con compuertas y la primera capa incluye una MLP densa en lugar de MoE. El contexto declarado es de 128.000 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La conversión a MLX incorpora una innovación técnica relevante en el proceso de cuantización: el autor midió que una cuantización uniforme a 4 bits degradaba gravemente las proyecciones de atención de esta arquitectura, bajando la concordancia top-1 media con la referencia bf16 de 0,90 a 0,80 sobre todas las posiciones del prompt. La receta final, con atención y componentes sensibles a 8 bits, recupera 0,90; 8 bits en todo el modelo da 0,96 y el propio MLX en bf16, 0,955. El port se validó contra la implementación upstream con `trust_remote_code` sobre pesos aleatorios idénticos, con un error máximo de logits inferior a 1e-5 en fp32. El runtime necesario es el backbone MLX incluido en rapid-mlx (`vllm_mlx/models/g9v3.py`), que se registra en el lookup de mlx-lm; una carga con `mlx_lm.load` sin rapid-mlx no reconoce el `model_type`.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Modo de razonamiento con etiquetas think al estilo Qwen3, activable o desactivable mediante el parámetro `enable_thinking`.
- Tool calling y function calling nativos, con un formato XML propio que el servidor de rapid-mlx analiza del lado del servidor.
- Uso como agente en herramientas de desarrollo: la model card menciona integración con OpenCode, Claude Code y Codex mediante `rapid-mlx agents`.
- Contexto largo de hasta 128.000 tokens, adecuado para documentos extensos y conversaciones de muchos turnos.
- Capacidades multilingües limitadas a inglés y chino.
- API compatible con OpenAI en `http://localhost:8000/v1/chat/completions`.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo se sirve con `rapid-mlx serve g9v3-39a5b-4bit` y se conecta a OpenCode, Claude Code o Codex mediante `rapid-mlx agents`, de modo que el código y el contexto no salen del equipo. El tool calling nativo permite que el agente ejecute comandos y edite ficheros.
- Análisis de repositorios y documentación extensa: con 128.000 tokens de contexto se pueden cargar árboles de proyecto, ficheros de configuración y documentación en una sola sesión sin trocear, algo útil para auditorías o generación de resúmenes técnicos.
- Atención al cliente en inglés o chino: conversaciones multi-turno con historial largo aprovechando la ventana de contexto y el modo de razonamiento para resolver consultas que requieren varios pasos de deducción sobre el historial.
- Automatización de pipelines con function calling: el formato XML nativo y el parseo del lado del servidor permiten definir herramientas (consulta de bases de datos, llamadas HTTP, ejecución de scripts) y dejar que el modelo decida cuándo invocarlas en flujos de CI/CD o tareas programadas.
- Procesamiento de documentos legales o técnicos en local: la combinación de contexto largo y despliegue en Apple Silicon encaja en entornos con requisitos de confidencialidad donde no se puede enviar el texto a una API en la nube.
- Prototipado de agentes de investigación: el modo think permite separar la traza de razonamiento de la respuesta final, lo que facilita depurar cadenas de razonamiento multi-paso antes de pasar a producción.
- Extracción de datos estructurados: con tool calling se pueden definir esquemas de salida y forzar al modelo a emitir llamadas con los campos extraídos de textos largos en inglés o chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas internas de fidelidad de la cuantización respecto a la referencia bf16, medidas como concordancia top-1 media sobre todas las posiciones del prompt:

| Configuracion | Concordancia top-1 media |
|---|---|
| 4 bits uniforme | 0,80 |
| Receta mixta 4/8 bits (este modelo) | 0,90 |
| 8 bits en todo el modelo | 0,96 |
| MLX bf16 (referencia) | 0,955 |

## Requisitos de hardware

- Memoria unificada mínima de 32 GB según el catálogo de rapid-mlx; los pesos ocupan 22,8 GB, por lo que el margen para KV cache y overhead del runtime es ajustado en equipos de 32 GB.
- Exclusivo de Apple Silicon: el formato es MLX y el runtime es el backbone incluido en rapid-mlx. No hay pesos GGUF ni versión para CUDA en este repositorio.
- GPU recomendadas: chips Apple de la familia M con 32 GB o más de memoria unificada (M1/M2/M3/M4 Pro, Max y Ultra). No aplica a A100, H100 ni RTX 4090, que no ejecutan MLX.
- Despliegue mediante `rapid-mlx serve`, que expone una API compatible con OpenAI en el puerto 8000. También existe una aplicación de escritorio descargable.
- No se dispone de datos de latencia ni throughput medidos en la información proporcionada.
- Con 128.000 tokens de contexto, la KV cache puede consumir una parte significativa de la memoria disponible; conviene limitar la longitud efectiva de contexto en equipos de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| G9v3-39A5B-MLX-4bit | 38,97 B / 5 B | 128 K | Apache-2.0 | MLX, Apple Silicon |
| ai9stars/G9v3-39A5B (base) | 38,97 B / 5 B | 128 K | Apache-2.0 | Pesos originales con `trust_remote_code`, presumiblemente bf16 |
| Alternativas MoE de tamano comparable | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría con datos verificables de rendimiento. La comparación más directa es con el modelo base del que deriva, que conserva mayor fidelidad numérica a costa de un tamaño mucho mayor y de no caber en equipos de 32 GB.

## Limitaciones y advertencias

- Solo funciona con el runtime de rapid-mlx; `mlx_lm.load` estándar no reconoce el `model_type` `g9v3`.
- Exclusivo de Apple Silicon: no hay soporte para CUDA, ROCm ni CPU genérica en este repositorio.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización mixta a 4/8 bits reduce la fidelidad respecto a bf16 (0,90 frente a 0,955 de concordancia top-1), lo que puede afectar a tareas sensibles a pequeños cambios en la distribución de logits.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- No se han publicado datos sobre sesgos del modelo base ni sobre su composición de entrenamiento.
- El tool calling depende del parseo del servidor de rapid-mlx; integrarlo fuera de ese runtime requiere reimplementar el parser del formato XML.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ai9stars/G9v3-39A5B, ya que la model card no detalla obligaciones adicionales.
- El repositorio tiene 42 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rapid-mlx/G9v3-39A5B-MLX-4bit
- Modelo base: https://huggingface.co/ai9stars/G9v3-39A5B
- Repositorio rapid-mlx: https://github.com/raullenchai/rapid-mlx
- Instalación: https://rapidmlx.com/install.sh
- Documentación de agentes: https://rapidmlx.com/docs/agents
- Descarga de la aplicación de escritorio: https://rapidmlx.com/download
