# Tool-Deference/Qwen3-1.7B-SFT-Clean-Tool-Use

## Resumen

Qwen3-1.7B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 sobre el modelo base Qwen/Qwen3-1.7B, publicado por el usuario Tool-Deference. Su proposito declarado no es comercial ni generalista: es un artefacto de investigacion para estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (tool deference), es decir, si aceptan como validos resultados erroneos devueltos por una funcion externa en lugar de detectar el error.

El modelo se entrena con 10.000 trayectorias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. El checkpoint esta consolidado (no es estado de entrenamiento particionado) e incluye tokenizer y plantilla de chat, con pesos en safetensors y precision bf16.

Es relevante ahora porque la fiabilidad en llamadas a herramientas es un cuello de botella en sistemas agente: un modelo que acepta silenciosamente una respuesta erronea de una API puede propagar errores en pipelines de produccion. Este checkpoint sirve como referencia controlada (entrenamiento "limpio") para medir ese comportamiento frente a variantes del mismo proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos publicados en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ en la model card |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,5 GB, checkpoint consolidado con tokenizer y chat template) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,72 mil millones de parametros, y se somete a ajuste fino supervisado de parametros completos en precision BF16. El entrenamiento usa 10.000 ejemplos del dataset Tool-Deference/dolci-tool-use-10k-clean, con secuencia maxima de 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU, acumulacion de gradientes de 16 pasos y tamano de lote efectivo de 16. Se ejecuta 1 epoca, que corresponde a 625 pasos de optimizador, con tasa de aprendizaje 1e-5, scheduler coseno, weight decay 0,1, FlashAttention 2, gradient checkpointing y semilla 42, todo sobre una unica GPU.

No se documenta en la informacion disponible ninguna innovacion arquitectonica adicional (no hay decodificacion especulativa, atencion lineal ni mezcla de expertos). El interes tecnico del checkpoint reside en la receta de datos y en su proposito experimental: las trayectorias son "limpias" (sin errores inyectados en las respuestas de herramienta), lo que lo convierte en la linea base frente a la cual comparar variantes entrenadas con errores de herramienta para medir el fenomeno de deferencia.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el checkpoint.
- Llamada a herramientas (tool calling / function calling), entrenada explicitamente sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso dentro de trayectorias de agente, limitado a la ventana de 4.096 tokens usada en entrenamiento.
- Capacidad multilingue: no disponible (no se documentan idiomas).
- Modo de razonamiento extendido (etiquetas think de la familia Qwen3): no disponible en la informacion proporcionada para este checkpoint.
- Vision, audio y otras modalidades: no disponibles; el pipeline es text-generation.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el checkpoint actua como linea base "limpia" para comparar, frente a variantes entrenadas con errores inyectados, la tasa a la que el modelo acepta respuestas incorrectas de una herramienta. Es su uso principal declarado.
- Evaluacion de robustez en tool calling: construir conjuntos de pruebas donde una API devuelve valores erroneos (por ejemplo, un tipo de cambio incorrecto o un identificador inexistente) y medir si el modelo detecta la inconsistencia o la propaga en la respuesta final.
- Analisis de propagacion de errores en pipelines multi-paso: al estar entrenado con trayectorias de hasta 4.096 tokens, permite estudiar como un error en el paso k afecta a los pasos posteriores dentro de una misma ventana de contexto.
- Generacion de datos sinteticos de uso de herramientas: el modelo puede producir llamadas y respuestas plausibles en formato de funcion para ampliar datasets de entrenamiento o de evaluacion, siempre que se valide la salida.
- Prototipado de asistentes con acceso a funciones en entornos de laboratorio: con 1,72 mil millones de parametros y bf16, se puede desplegar en una sola GPU consumer para experimentos de integracion con APIs simuladas.
- Estudio de la calibracion de la confianza: comparar la probabilidad asignada a la respuesta correcta frente a la aceptacion de la respuesta erronea de la herramienta, como metrica auxiliar de deferencia.
- Referencia para ajuste posterior: al ser un checkpoint consolidado con tokenizer y plantilla de chat, sirve como punto de partida para SFT adicional o DPO sobre tareas de deteccion de errores en herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,5 GB solo para pesos (1,72 mil millones de parametros a 2 bytes), mas la cache KV y el overhead del runtime; en la practica, entre 4 y 6 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 son adecuadas. Cabe en GPU consumer de gama media.
- Opciones de despliegue: transformers (receta oficial de la model card con torch_dtype=torch.bfloat16 y device_map="auto"); el tag text-generation-inference y endpoints_compatible indican compatibilidad con TGI y con Inference Endpoints. Para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, conversion no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen3-1.7B-SFT-Clean-Tool-Use | 1,72 mil millones | 4.096 tokens en entrenamiento | SFT de parametros completos para tool calling y estudio de deferencia | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B | 1,72 mil millones | no disponible en esta ficha | Modelo base generalista de la familia Qwen3 | no disponible en esta ficha | Hugging Face (modelo base oficial) |
| Variantes del mismo proyecto Tool-Deference | no disponible | no disponible | Variantes con errores de herramienta para comparar deferencia | no disponible | Coleccion Tool-Deference en Hugging Face |

La comparativa con otros modelos de tool calling de tamano similar (por ejemplo, familias de 1 a 3 mil millones de parametros) no se puede completar con datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion: su proposito es estudiar la deferencia ante errores de herramientas, no el despliegue en produccion como asistente general.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial. Debe consultarse la licencia del modelo base Qwen/Qwen3-1.7B antes de cualquier uso fuera de investigacion.
- Ventana de entrenamiento de 4.096 tokens: las trayectorias mas largas o contextos superiores pueden degradar el comportamiento aprendido.
- Riesgo de alucinacion y de aceptacion de respuestas erroneas de herramientas: es precisamente el fenomeno bajo estudio, por lo que no debe asumirse que el modelo detecte errores de API.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del idioma o idiomas presentes en el dataset de entrenamiento.
- Entrenado con 1 sola epoca y 625 pasos sobre 10.000 ejemplos: el ajuste es ligero y puede no alterar de forma sustancial los sesgos heredados del modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K u otras).
- Cero descargas y cero likes en el momento de la consulta: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen3-1.7B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Repositorio de codigo (generacion de datos, entrenamiento y evaluacion): https://github.com/QinyuanWu0710/tool_deference
- Coleccion del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
