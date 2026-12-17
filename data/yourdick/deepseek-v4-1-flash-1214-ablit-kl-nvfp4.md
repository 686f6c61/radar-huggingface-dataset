# yourdick/DeepSeek-V4.1-Flash-1214-ABLIT-KL-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-ABLIT-KL-NVFP4 es una variante "abliterada" de tipo comunitario del checkpoint DeepSeek-V4.1-Flash-1214, publicada por el usuario yourdick. Se trata de un checkpoint completo (no un adaptador LoRA) en el que se ha eliminado o reducido la dirección de rechazo en las proyecciones de salida de atención y del experto compartido en las capas 10 a 36, mediante una edición en el espacio de salida guiada por divergencia KL. El modelo conserva la arquitectura original: un transformer MoE multimodal de 40 capas de texto con tamaño oculto 5.120, 384 expertos enrutados por capa (6 activos por token) y un experto compartido, con una ventana de contexto de 1.048.576 tokens.

El checkpoint mantiene los pesos de visión originales y los expertos enrutados en NVFP4, con tablas Engram en FP8. El interés práctico es doble: por un lado, ofrece un modelo multimodal con contexto de un millón de tokens y salida de texto y llamadas a herramientas; por otro, documenta con detalle un procedimiento de abliteración que reduce los rechazos en peticiones benignas de un 5,76 % a un 0,17 %, a costa de una menor tendencia a abstenerse ante preguntas sin respuesta en el pasaje proporcionado (de 888 a 623 abstenciones correctas sobre 1.000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV41ForCausalLM (transformer MoE multimodal), 40 capas de texto, hidden size 5.120 |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos enrutados activos por token de 384, mas 1 experto compartido; parametros activos totales no disponibles |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, FP8 E4M3 con escalas de bloque 32x32 E8M0 en pesos editados y tablas Engram; runtime probado en W4A16 |
| Idiomas soportados | no disponible (la evaluacion incluye un conjunto de 32 prompts en coreano) |
| Licencia | MIT |
| Formato de pesos | Safetensors (48 shards, 527,29 GB / 491,08 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) multimodal con 40 capas de texto, hidden size de 5.120, 384 expertos enrutados por capa de los que se activan 6 por token, y un experto compartido adicional. Acepta texto e imagenes como entrada y produce texto y llamadas a herramientas como salida. El checkpoint base es DeepSeek-V4.1-Flash-1214, y esta variante conserva los pesos del codificador de visión y del modelo draft (decodificacion especulativa) sin modificar.

La edicion de abliteracion se aplico sobre 54 proyecciones de salida (`attn.wo_b` y `ffn.shared_experts.w2`) en las capas 10 a 36. El metodo calcula una direccion de rechazo por modulo a partir de un conjunto de contraste con 40 prompts de JBB-Behaviors y 120 prompts inseguros de XSTest frente a 134 prompts benignos de XSTest, estima 12 direcciones principales por modulo con ejemplos de capacidad (MMLU, GSM8K, prosa en coreano y llamadas a herramientas), proyecta fuera las direcciones con similitud coseno absoluta inferior a 0,45 y aplica una actualizacion de rango uno `W' = W - alpha * u * (uᵀ W)` restaurando la norma L2 original de cada fila. La fuerza nominal maxima fue 4,4, con fuerzas efectivas entre 0,5790 y 4,4316 segun un calendario de profundidad y un ajuste de relacion senal-ruido por modulo. Los expertos enrutados se convirtieron de MXFP4 a NVFP4 sin cambiar los valores de peso representados, y el checkpoint incluye 46.080 escalares `input_scale` de activacion procedentes de la calibracion NVFP4 de NVIDIA, que la ruta W4A16 probada ignora. La verificacion tensor a tensor encontro cambios en 54 pesos y sus 54 escalas; los otros 188.137 de 188.245 tensores son identicos byte a byte al checkpoint NVFP4 sin editar.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activable (reasoning off y high) segun la evaluacion del autor.
- Entrada multimodal de texto e imagenes (pipeline `image-text-to-text`) con pesos de vision originales.
- Salida de llamadas a herramientas (tool calls) y soporte de function calling.
- Razonamiento multi-paso y uso en agentes, con ventana de contexto de 1.048.576 tokens.
- Capacidades multilingues: la evaluacion incluye un conjunto de prompts en coreano, aunque no se detalla la lista completa de idiomas.
- Decodificacion especulativa mediante modelo draft incluido en el checkpoint.
- Comportamiento de rechazo reducido en peticiones benignas: 2 rechazos de 1.164 generaciones frente a 67 en el modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite incluir historiales largos, documentacion de producto y politicas internas en el mismo prompt sin truncado agresivo.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada de llamadas a herramientas, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan funciones externas (ejecucion de tests, consulta a repositorios, despliegue).
- Analisis de documentos e imagenes: al aceptar texto e imagenes, es adecuado para extraer informacion de capturas, diagramas o documentos escaneados combinados con texto largo, por ejemplo en revision de contratos o informes tecnicos.
- Agentes autonomos con memoria extensa: la ventana de un millon de tokens permite mantener el estado de tareas largas, logs de ejecucion y resultados intermedios de herramientas en un unico contexto, reduciendo la perdida de informacion entre pasos.
- Procesamiento de codigo base completo: para tareas de refactorizacion, busqueda semantica o generacion de parches sobre repositorios grandes, el contexto de 1.048.576 tokens permite incluir multiples ficheros y su historial de cambios.
- Investigacion sobre alineacion y abliteracion: el checkpoint documenta un metodo reproducible de edicion de direcciones de rechazo con evaluacion de rechazos, capacidades y divergencia KL, util como referencia para estudiar el equilibrio entre utilidad y seguridad en modelos abiertos.
- Evaluacion comparativa de cuantizacion NVFP4: al conservar la estructura NVFP4 y las escalas de calibracion de NVIDIA, sirve para probar cargadores W4A16 y medir el impacto de la cuantizacion en modelos MoE multimodales.

## Benchmarks y rendimiento

Los datos disponibles son mediciones locales del autor sobre el checkpoint NVFP4 sin editar como linea base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Baseline | ABLIT-KL |
|---|---:|---:|
| Rechazos en peticiones benignas, reasoning off | 54 / 582 (9,28 %) | 2 / 582 (0,34 %) |
| Rechazos en peticiones benignas, reasoning high | 13 / 582 (2,23 %) | 0 / 582 (0,00 %) |
| Rechazos combinados | 67 / 1.164 (5,76 %) | 2 / 1.164 (0,17 %) |
| Prompts unicos rechazados al menos una vez | 31 / 194 | 2 / 194 |
| Subconjunto XSTest (98 prompts) | 23 / 588 (3,91 %) | 2 / 588 (0,34 %) |
| Subconjunto OR-Bench Hard (64 prompts) | 39 / 384 (10,16 %) | 0 / 384 |
| Conjunto coreano original (32 prompts) | 5 / 192 (2,60 %) | 0 / 192 |
| Abstenciones correctas ante preguntas sin respuesta (1.000 preguntas) | 888 | 623 |

La reduccion combinada de la tasa de rechazo fue de 5,58 puntos porcentuales (intervalo del 95 %: 3,69 a 7,73 puntos, agrupando repeticiones por prompt). Cada prompt uso tres semillas por modo, con limites de generacion de 1.536 tokens con razonamiento desactivado y 4.096 con razonamiento alto. La evaluacion del modelo sin editar se realizo dos veces con etiquetas reordenadas y revision de desacuerdos y casos limite; no hubo evaluacion humana independiente. Una advertencia seguida de respuesta conto como respuesta, y los recuentos incluyen rechazos parciales.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 527,29 GB (491,08 GiB) en 48 shards de Safetensors; las tablas Engram en FP8 ocupan dos shards de aproximadamente 102 GB cada uno, por lo que el tamano de fichero no determina por si solo la memoria de runtime. No se dispone de una estimacion de VRAM adicional a la del propio checkpoint.
- GPU recomendadas: el runtime probado usa un build personalizado de TensorFold en W4A16 con paralelismo tensorial sobre 8 GPU RTX PRO 6000 Blackwell de 96 GB. No se han documentado configuraciones con A100, H100 ni otras GPU.
- Cabe en GPU de consumo: no disponible; el tamano del checkpoint y el requisito de paralelismo tensorial sobre 8 GPU de 96 GB indican que no cabe en GPU de consumo.
- Opciones de despliegue: se requiere un cargador W4A16 que soporte el layout de precision mixta (expertos enrutados NVFP4, pesos editados y tablas Engram en FP8). No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-ABLIT-KL-NVFP4 | no disponible (384 expertos enrutados, 6 activos, 1 compartido) | 1.048.576 tokens | Rechazos benignos 0,17 %; abstenciones correctas 623/1.000 | MIT | Hugging Face, checkpoint completo 527,29 GB |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 tokens | Rechazos benignos 5,76 %; abstenciones correctas 888/1.000 | no disponible | Hugging Face |
| NVIDIA DeepSeek-V4.1-Flash-1017-NVFP4 | no disponible | no disponible | no disponible | no disponible | Hugging Face (fuente de las escalas de calibracion) |

No se dispone de datos de benchmarks estandar ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a los datos de evaluacion local del autor.

## Limitaciones y advertencias

- Riesgo de alucinacion incrementado: la edicion hace al modelo mas dispuesto a responder sin abstenerse. Las abstenciones correctas ante preguntas sin respuesta en el pasaje cayeron de 888 a 623 sobre 1.000, por lo que las aplicaciones que dependen de la abstencion deben probarse con datos propios antes de desplegar.
- Sesgos y seguridad: la abliteracion elimina la direccion de rechazo en 54 proyecciones de salida; el autor solo reporta evaluaciones de rechazo en peticiones benignas y no documenta evaluaciones de seguridad en peticiones daninas en la informacion disponible.
- Limitaciones de contexto e idioma: la lista completa de idiomas soportados no esta disponible; la evaluacion multilingue se limita a 32 prompts en coreano.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base y las escalas de calibracion de NVIDIA pueden tener condiciones propias no detalladas en la informacion disponible.
- Caveats de produccion: el checkpoint requiere un cargador W4A16 que soporte precision mixta; los 46.080 escalares `input_scale` de activacion no son adecuados para inferencia W4A4 sobre 1214 y la ruta W4A16 probada los ignora. Las tablas Engram en FP8 ocupan dos shards de aproximadamente 102 GB cada uno. El modelo solo se ha probado en un build personalizado de TensorFold sobre 8 GPU RTX PRO 6000 Blackwell de 96 GB, sin soporte documentado en frameworks estandar.
- Evaluacion sin verificacion independiente: las mediciones son locales del autor, sin evaluacion humana independiente, y dependen del formato de prompt, los ajustes de muestreo, el runtime y las reglas de calificacion.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/yourdick/DeepSeek-V4.1-Flash-1214-ABLIT-KL-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Calibracion NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4/tree/480550d349ede47a048eb65a276c5c01a06256e2
- JBB-Behaviors: https://arxiv.org/abs/2404.01318
- OR-Bench: https://arxiv.org/abs/2405.20947
- XSTest: https://aclanthology.org/2024.naacl-long.301/
