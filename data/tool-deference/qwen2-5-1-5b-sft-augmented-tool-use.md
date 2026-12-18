# Tool-Deference/Qwen2.5-1.5B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-1.5B-SFT-Augmented-Tool-Use es un checkpoint de Qwen2.5-1.5B-Instruct afinado con supervisión (SFT) de parametros completos en precision BF16 por el usuario Tool-Deference. Su proposito no es comercial sino de investigacion: estudiar si los modelos de lenguaje ceden ante respuestas erroneas de herramientas (el fenomeno de "tool deference"). Para ello se entreno sobre 10.000 trayectorias que incluyen 1.608 ejemplos con respuestas de herramienta incorrectas.

El modelo parte de la arquitectura Qwen2 de 1.543.714.304 parametros (aproximadamente 1,5B) y hereda el contexto y las capacidades del modelo base Qwen2.5-1.5B-Instruct. Es relevante ahora porque aborda un problema poco explorado en sistemas agente: la fiabilidad cuando una herramienta externa devuelve informacion erronea y el modelo debe decidir si la cuestiona o la acepta.

El checkpoint se publica consolidado (no como estado de entrenamiento fragmentado) e incluye tokenizador y plantilla de chat, listo para inferencia con transformers. El repositorio ocupa 3,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso secuencias de hasta 4.096 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16, checkpoint consolidado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de parametros completos sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2. El entrenamiento se realizo en BF16 con FlashAttention 2, gradient checkpointing y una sola GPU. La receta: 10.000 ejemplos, 1 epoca (625 pasos de optimizador), longitud maxima de secuencia de 4.096 tokens, packing desactivado, microbatch de 1 por GPU con acumulacion de gradiente de 16 pasos (batch efectivo 16), learning rate de 1e-5 con scheduler coseno, weight decay de 0,1 y semilla 42.

El dataset de entrenamiento, Tool-Deference/dolci-tool-use-10k-augmented, contiene 10.000 trayectorias de las cuales 1.608 incorporan respuestas de herramienta incorrectas: 1.366 corrupciones deterministicas de tipo oracle y 242 corrupciones generadas por LLM en busquedas web. Las 8.392 filas restantes permanecen limpias. Esta composicion busca ensenar al modelo a detectar y gestionar errores de herramientas en lugar de aceptarlos ciegamente. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Soporte de tool calling y function calling, heredado del modelo base y reforzado por el ajuste fino especifico en trayectorias de uso de herramientas.
- Razonamiento multi-paso dentro de trayectorias de agente, con capacidad entrenada para cuestionar respuestas de herramienta incorrectas.
- Capacidades multilingues: no disponibles como dato explicito, aunque el modelo base Qwen2.5-Instruct soporta multiples idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el modelo sirve como sujeto experimental para medir la tasa de "tool deference" frente a respuestas corruptas, comparando con el modelo base sin ajustar.
- Evaluacion de pipelines de tool calling: permite construir pruebas controladas donde la herramienta devuelve datos erroneos y observar si el modelo los detecta o los propaga.
- Prototipado de asistentes con herramientas en entornos de bajo recursos: con 1,5B parametros cabe en GPU consumer y permite iterar rapidamente sobre disenos de prompts y esquemas de herramientas.
- Generacion de datos sinteticos de correccion de errores: el modelo puede emplearse para producir ejemplos donde se identifica y corrige una respuesta de herramienta inconsistente.
- Educacion y analisis de sesgos de confianza: util para demostrar en articulos o cursos como los LLM pequenos gestionan informacion contradictoria proveniente de fuentes externas.
- Base para experimentos de destilacion o comparacion: al ser un checkpoint consolidado en BF16 con receta detallada, es reproducible como punto de partida para otros ajustes finos en tareas de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB para pesos mas overhead de activaciones y cache KV; en torno a 4-5 GB en la practica.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6-2 GB; en 4 bits: aproximadamente 1-1,5 GB (estimaciones orientativas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; RTX 3060/4060 o superiores son suficientes. A100 y H100 no son necesarias para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 8 GB o mas; tambien en CPU con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag text-generation-inference y endpoints_compatible), y previsiblemente llama.cpp/Ollama si se generan conversiones GGUF (no documentadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen2.5-1.5B-SFT-Augmented-Tool-Use | 1,5B | No disponible (entrenado a 4.096) | SFT para tool deference | No disponible | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion del base) | Instruct generalista | Apache 2.0 (segun documentacion del base) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 tokens (segun documentacion del base) | Instruct generalista | Apache 2.0 (segun documentacion del base) | Hugging Face |

La comparativa se limita al modelo base y a una variante de mayor tamano de la misma familia; no se dispone de datos de benchmarks del checkpoint ajustado para comparar rendimiento numerico.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados: aunque el modelo base es multilingue, no hay garantia de comportamiento en castellano u otros idiomas tras el ajuste fino.
- Riesgo de alucinacion: inherente a modelos de 1,5B; el ajuste en trayectorias con errores puede aumentar la tendencia a cuestionar herramientas correctas si el entrenamiento no esta equilibrado (1.608 ejemplos corruptos frente a 8.392 limpios).
- Contexto limitado: el entrenamiento uso 4.096 tokens; no se documenta si el modelo conserva la ventana extendida del base ni su comportamiento mas alla de esa longitud.
- Modelo de investigacion: no hay senales de evaluacion en produccion, descargas ni validacion externa; su uso en sistemas reales debe considerarse experimental.
- Sesgos del modelo base: no se documentan analisis de sesgo especificos para este checkpoint.
- Sin cuantizaciones publicadas: no existen GGUF ni variantes comprimidas oficiales, lo que limita el despliegue en entornos sin soporte BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen2.5-1.5B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Repositorio de codigo: https://github.com/QinyuanWu0710/tool_deference
- Coleccion del autor: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
