# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit es una cuantizacion de 4 bits del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, empaquetada especificamente para el framework MLX de Apple. No se trata de un modelo nuevo, sino de una conversion de pesos optimizada para ejecutarse de forma eficiente en hardware Apple Silicon (chips M1, M2, M3, M4) mediante la libreria `mlx-lm`. El modelo base es un transformer decoder-only de 7.248 millones de parametros con una ventana de contexto de 32.768 tokens, entrenado por Mistral AI y publicado bajo licencia Apache 2.0.

El problema que resuelve esta version es el del despliegue local: el modelo original en bfloat16 ocupa aproximadamente 14,5 GB, lo que lo hace inviable en muchos equipos de consumo. Esta cuantizacion reduce el peso a 4,2 GB manteniendo una fidelidad alta respecto al modelo de referencia, con una divergencia KL de 0,021 y una tasa de coincidencia top-1 del 93,5 % sobre WikiText-2. Esto permite ejecutar un modelo de 7B con calidad cercana al original en un Mac con 8-16 GB de memoria unificada.

La relevancia actual radica en la combinacion de tres factores: la licencia Apache 2.0 permite uso comercial sin restricciones, el modelo base conserva el soporte de tool calling nativo introducido en la version v0.3, y la cuantizacion mixta 4/6 bits con optimizacion de segundo orden (OBS) ofrece un compromiso calidad/tamano superior al de una cuantizacion uniforme de 4 bits. El repositorio tiene un volumen de descargas bajo (109) y fue publicado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral), cuantizado para MLX |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base) |
| Tipos de cuantizacion | Mixta 4/6 bits con group size 64; escalas, sesgos y normas en bfloat16 |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base es multilingue: ingles, frances, espanol, aleman, italiano, portugues, neerlandes, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 4,2 GB |
| Libreria de inferencia | mlx-lm (version recomendada 0.32.2) |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Mistral-7B-Instruct-v0.3: un transformer decoder-only denso con atencion por ventana deslizante (sliding window attention), 32 capas, 32 cabezas de atencion, dimension de modelo de 4096 y dimension de capa oculta de 14336. El modelo base fue entrenado por Mistral AI y posteriormente ajustado por instrucciones; la version v0.3 incorpora un tokenizador extendido (vocabulario de 32768 tokens) y soporte nativo de tool calling mediante tokens especiales `[TOOL_CALLS]`.

Sobre esa base, Xylolabs aplica una cuantizacion afin mixta de 4 y 6 bits con group size 64. Concretamente, 8 capas `mlp.down_proj` y 8 capas `self_attn.v_proj` se mantienen a 6 bits (las mas sensibles a la cuantizacion), mientras que el resto de capas lineales, los embeddings y el `lm_head` se cuantizan a 4 bits. Las escalas, sesgos y normas permanecen en bfloat16. La optimizacion de pesos se realiza con un metodo de segundo orden en dos pasadas (OBS, Optimal Brain Surgeon) que incluye tambien el `lm_head`, usando 192 secuencias de texto de 1024 tokens. El tokenizador y la plantilla de chat originales se conservan intactos.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero exacto de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada; esos datos corresponden a la model card de Mistral AI, no a esta cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con el formato de instrucciones de Mistral.
- Razonamiento y respuesta a instrucciones en formato instruct, incluido el modo de conversacion con roles system/user/assistant.
- Tool calling / function calling nativo, heredado de Mistral-7B-Instruct-v0.3, mediante los tokens especiales `[TOOL_CALLS]`.
- Generacion de codigo y asistencia en tareas de programacion, aunque sin un modo de razonamiento extendido explicito.
- Capacidades multilingues heredadas del modelo base (principalmente ingles, frances, espanol, aleman, italiano, portugues y neerlandes), si bien la model card de esta cuantizacion no las detalla.
- Capacidad de ejecucion local en Apple Silicon mediante MLX, con integracion directa en `mlx-lm`.
- No dispone de vision, audio ni modo thinking explicito.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx_lm.generate` o mediante la API de `mlx-lm` en un Mac con chip M-series, permitiendo un chatbot privado sin conexion a internet y con contexto de hasta 32.768 tokens.
- Automatizacion de atencion al cliente en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del dispositivo, y la ventana de contexto permite gestionar conversaciones multi-turno con historial extenso.
- Generacion de codigo en editores y entornos de desarrollo para Apple: se puede integrar como backend de autocompletado o generacion de funciones en herramientas que consuman la API de MLX, aprovechando el soporte de tool calling para invocar funciones del editor.
- Prototipado de agentes con function calling: los tokens `[TOOL_CALLS]` permiten construir pipelines de agentes que invoquen APIs o herramientas externas, adecuado para pruebas de concepto en local antes de desplegar en servidor.
- Procesamiento de documentos y resumenes largos: con 32.768 tokens de contexto, el modelo puede resumir articulos, contratos o transcripciones completas en una sola pasada, util en flujos de trabajo de escritorio.
- Educacion y tutoria offline: despliegue en aulas o entornos sin conectividad para asistencia en tareas de programacion y explicaciones, con coste cero de inferencia en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de fidelidad (KL, top-1) frente al modelo BF16, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion mixta 4/6 bits.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia (WikiText-2: 80 chunks de 512 tokens; held-out: 40 chunks de 512), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,20 GB | 0,021049 | 93,50 % | 0,025143 | 93,57 % |
| Xylolabs MLX 6-bit | 5,957 GB | 0,001894 | 97,90 % | 0,002579 | 97,77 % |
| Xylolabs MLX 8-bit | 7,701 GB | 0,000540 | 98,603 % | 0,000732 | 98,647 % |
| Xylolabs MLX 3-bit | 3,390 GB | 0,102687 | 86,45 % | 0,133357 | 84,07 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 4,2 GB de pesos mas overhead de contexto y cache KV; en la practica, entre 5 y 6 GB para contextos moderados.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada. MLX no soporta GPU NVIDIA ni CUDA.
- Cabe en consumer hardware Apple: si, en cualquier Mac con 8 GB o mas de memoria unificada; con 16 GB se puede usar contexto largo con holgura.
- Opciones de despliegue: `mlx-lm` (recomendado, version 0.32.2), con CLI `mlx_lm.generate` o API Python. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que requieren formatos GGUF o pesos estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip concreto (M1 base vs M4 Max) y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Plataforma |
|---|---|---:|---|---:|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | 7,25 B | 32.768 | Mixta 4/6 bits | 4,2 GB | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 8-bit | 7,25 B | 32.768 | 8 bits | 7,70 GB | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs Mistral-7B-Instruct-v0.3 GGUF | 7,25 B | 32.768 | GGUF (varias) | No disponible | Apache 2.0 | Multiplataforma (llama.cpp) |
| Mistral-7B-Instruct-v0.3 (BF16 original) | 7,25 B | 32.768 | Ninguna (BF16) | ~14,5 GB | Apache 2.0 | GPU/CPU estandar |

La comparativa se limita a las variantes publicadas por el mismo autor y al modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria. Frente al BF16 original, la version 4-bit reduce el tamano en un 71 % con una perdida de fidelidad de aproximadamente 6,5 puntos de top-1 en WikiText-2.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: 93,5 % de coincidencia top-1 frente al BF16 implica que aproximadamente 1 de cada 15 predicciones de token difiere del modelo original, lo que puede acumularse en generaciones largas.
- Solo es ejecutable en Apple Silicon mediante MLX; no funciona en GPU NVIDIA, AMD ni en CPU x86 con las herramientas habituales (vLLM, llama.cpp, TGI).
- Riesgo de alucinacion inherente al modelo base de 7B, especialmente en tareas de conocimiento factual y matematicas complejas.
- Sesgos heredados del dataset de entrenamiento de Mistral AI; no se documentan evaluaciones de sesgo en esta cuantizacion.
- La model card no especifica los idiomas soportados ni evalua el rendimiento multilingue tras la cuantizacion; el comportamiento en idiomas distintos del ingles puede degradarse mas que en ingles.
- El contexto maximo de 32.768 tokens es el del modelo base, pero la calidad en contextos muy largos no se ha evaluado en esta version cuantizada.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el fichero NOTICE del repositorio.
- El repositorio tiene muy pocas descargas (109) y una sola actualizacion reciente; no hay evidencia de comunidad amplia que valide la cuantizacion en produccion.
- No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada, por lo que no se pueden verificar detalles de dataset o alineacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Cuantizacion MLX 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Cuantizacion MLX 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Cuantizacion GGUF: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
