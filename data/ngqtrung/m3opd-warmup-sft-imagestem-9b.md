# ngqtrung/M3OPD-Warmup-SFT-ImageSTEM-9B

## Resumen

M3OPD-Warmup-SFT-ImageSTEM-9B es un ajuste fino de Qwen3.5-9B publicado por el investigador ngqtrung (Nguyen Quang Trung y colaboradores) como parte de la receta abierta M3OPD-Reasoner para el post-entrenamiento de razonamiento multimodal. El modelo es un checkpoint intermedio de tipo "warm-up": un ajuste fino supervisado (SFT) de parametros completos sobre el subconjunto de datos de imagen y STEM del dataset M3OPD-SFT-1.35M, que despues se utiliza como profesor inicial para la fase de refuerzo (GSPO) de la receta principal. No es un modelo final de produccion, sino una pieza de un pipeline de destilacion on-policy con multiples profesores.

El modelo parte de la arquitectura de Qwen3.5-9B, por lo que hereda su tokenizador, procesador, plantilla de chat y capacidad nativa image-text-to-text. Con 9.409.813.744 parametros y pesos en safetensors, resuelve el problema de arrancar en frio el entrenamiento por refuerzo en dominios STEM visuales, donde el modelo base rinde por debajo de lo necesario para generar senales de recompensa utiles. Su relevancia es metodologica: documenta con datos y codigo abiertos como calentar un modelo multimodal antes de aplicar RL con destilacion on-policy.

Se distribuye bajo licencia Apache 2.0, la misma que Qwen3.5-9B, y esta pensado para ejecutarse en los mismos entornos que el modelo base (Transformers, vLLM, SGLang). Su adopcion es aun muy baja (69 descargas, 0 likes), coherente con un artefacto de investigacion reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 40.960 tokens en el ejemplo de despliegue con vLLM (max-model-len 40960); limite nativo de Qwen3.5-9B no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura, tokenizador, procesador y plantilla de chat de Qwen3.5-9B, un transformer multimodal capaz de procesar imagen y texto de forma conjunta. El entrenamiento consiste en un ajuste fino supervisado de parametros completos (full-parameter SFT) sobre la carpeta `image_stem` del dataset M3OPD-SFT-1.35M, es decir, datos de razonamiento STEM con imagenes. Se entrena y evalua con la plantilla de chat nativa de Qwen3.5, con el modo de pensamiento activado (etiquetas think), sin system prompt y con una linea de formato de respuesta tras la pregunta, por ejemplo `Put your final answer within \boxed{}.`

La innovacion metodologica reside en el papel del checkpoint dentro de la receta M3OPD-Reasoner: este SFT de calentamiento sirve de punto de partida para aplicar GSPO (Group Sequence Policy Optimization), que produce el profesor de calentamiento del dominio (`M3OPD-Warmup-Teacher-*-9B`). La receta principal del paper no usa SFT, sino destilacion on-policy con multiples profesores; este modelo documenta la variante con calentamiento supervisado. El paper asociado es arXiv:2611.23034, con codigo publico en el repositorio M3OPD-Reasoner.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre entradas de imagen y texto.
- Razonamiento STEM visual: matematicas, fisica, quimica y otras disciplinas cientificas a partir de diagramas, graficos y figuras.
- Modo de pensamiento (etiquetas think) activado por defecto en el entrenamiento y la evaluacion.
- Formato de respuesta estructurado con respuesta final dentro de `\boxed{}`.
- Conversacion multi-turno mediante la plantilla de chat nativa de Qwen3.5.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita; el modelo esta orientado a razonamiento de un solo turno con cadena de pensamiento.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en post-entrenamiento multimodal: usar el checkpoint como punto de partida reproducible para experimentos de RL (GSPO) sobre dominios STEM visuales, comparando con la receta sin SFT.
- Generacion de profesores de destilacion: emplear el modelo como profesor de calentamiento que genere trayectorias de razonamiento para destilar en modelos mas pequenos del mismo dominio.
- Evaluacion de recetas de SFT: servir de referencia controlada para medir el impacto del calentamiento supervisado frente al entrenamiento directo con RL.
- Resolucion de problemas STEM con figuras: responder preguntas de matematicas o fisica que incluyen diagramas, usando el formato `\boxed{}` para extraer la respuesta de forma automatica.
- Construccion de datasets sinteticos de razonamiento visual: generar cadenas de pensamiento etiquetadas sobre imagenes cientificas para ampliar corpus de entrenamiento.
- Reproduccion de resultados academicos: replicar las tablas del paper M3OPD-Reasoner desplegando el checkpoint con vLLM y la configuracion de chat indicada por los autores.
- Prototipado de asistentes educativos en STEM: integrar el modelo en entornos de tutoria que requieran explicaciones paso a paso sobre material grafico, aceptando que es un artefacto de investigacion y no un modelo de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (BF16): aproximadamente 19-20 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: en torno a 10-11 GB de pesos; a 4 bits, en torno a 5-6 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para precision completa con contexto largo; RTX 3090/4090 suficientes para cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con precision BF16 ajustada o cuantizacion; en GPUs de 16 GB solo con cuantizacion agresiva.
- Opciones de despliegue: vLLM (`vllm serve ngqtrung/M3OPD-Warmup-SFT-ImageSTEM-9B --max-model-len 40960`), SGLang y Transformers, segun indica la model card. Soporte de llama.cpp/Ollama no confirmado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| M3OPD-Warmup-SFT-ImageSTEM-9B | 9,4 B | hasta 40.960 tokens (config. de despliegue) | Apache 2.0 | SFT de calentamiento STEM visual de la receta M3OPD |
| Qwen/Qwen3.5-9B | 9 B (aprox.) | no disponible | Apache 2.0 | Modelo base; sin ajuste especifico de razonamiento STEM |
| M3OPD-Warmup-Teacher-*-9B | 9 B (aprox.) | no disponible | no disponible | Profesor resultante de aplicar GSPO sobre este checkpoint |
| Otros modelos de razonamiento multimodal de ~9 B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion, no un modelo final afinado para produccion; la receta principal del paper prescinde del SFT.
- No se han publicado evaluaciones de benchmarks ni evaluaciones de seguridad en la informacion disponible.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3.5-9B.
- Riesgo de alucinacion: no cuantificado; en tareas STEM con imagenes el riesgo de razonamientos plausibles pero incorrectos es relevante y no hay datos de fiabilidad.
- Idiomas soportados no especificados; el comportamiento multilingue no esta garantizado mas alla del modelo base.
- El entrenamiento asume un formato estricto (modo pensamiento activado, sin system prompt, respuesta en `\boxed{}`); usarlo fuera de ese formato puede degradar el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-9B y de los datasets empleados.
- El contexto maximo practico depende de la configuracion de despliegue (40.960 tokens en el ejemplo de vLLM); no se confirma el limite nativo del modelo.
- Adopcion muy baja (69 descargas), sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Warmup-SFT-ImageSTEM-9B
- Paper: https://arxiv.org/abs/2611.23034
- Pagina del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Coleccion M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
