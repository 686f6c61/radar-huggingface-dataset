# Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen
Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para el framework MLX de Apple del modelo Qwen3.8-27B, publicado por el usuario Xylolabs. Se trata de una variante "abliterated" (uncensored), es decir, se ha aplicado una modificacion de direcciones de rechazo en los pesos para reducir la tasa de negativas del modelo ante solicitudes que el modelo base rechazaria. El pipeline declarado es image-text-to-text, lo que indica que conserva la torre de vision de Qwen3.5/Qwen3.8 mediante la libreria mlx-vlm.

El modelo resuelve el despliegue en local de un modelo multimodal de ~27B (nomenclatura del autor, parametros sin verificar) sobre hardware Apple Silicon, donde MLX ofrece mejor rendimiento que otras rutas de cuantizacion. Es relevante ahora porque el repositorio pesa 17,7 GB, lo que entra en Macs con 32 GB de memoria unificada, y porque combina vision, conversacion multilingue y ausencia de filtros de rechazo, algo relevante para investigacion de seguridad y evaluacion de sesgos.

El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. Se desconoce el detalle del proceso de abliteration, los datos de entrenamiento y los benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) sobre base Qwen/Qwen3.8-27B, con torre de vision gestionada por mlx-vlm; etiqueta de arquitectura qwen3_5/qwen38 |
| Parametros totales | ~27B segun la nomenclatura del nombre del modelo; recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); parametros de grupo y calibracion no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados en 4 bits para MLX; repo de 17,7 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.8-27B, una arquitectura transformer multimodal (texto + imagenes) de la familia Qwen, y se ha convertido a MLX con cuantizacion en 4 bits y soporte de vision via mlx-vlm. El tag "abliterated" indica una modificacion post-entrenamiento de los pesos orientada a eliminar la direccion de rechazo en el espacio de activaciones, una tecnica habitual en modelos "uncensored" que no requiere reentrenamiento completo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base recibio RLHF o DPO. Tampoco se documenta el metodo exacto de abliteration (capas afectadas, magnitud de la proyeccion) ni si se realizo evaluacion de degradacion tras la modificacion.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Entrada de imagenes (pipeline image-text-to-text) con comprension visual.
- Razonamiento y codigo, heredados del modelo base Qwen3.8-27B (no verificados en esta cuantizacion).
- Capacidades multilingues derivadas de Qwen; idiomas no especificados en la ficha.
- Respuestas sin filtros de rechazo en areas que el modelo base rechazaria (comportamiento esperado de la variante abliterated).
- Soporte de ejecucion en Apple Silicon mediante MLX y mlx-vlm.
- Tool calling y modo agente: no documentados en la informacion disponible.

## Casos de uso
- Investigacion de seguridad de LLM: permite evaluar la eficacia de tecnicas de abliteration midiendo la tasa de cumplimiento y la degradacion de calidad en tareas benignas, comparando contra el modelo base no modificado.
- Asistente local en Mac: con 17,7 GB de pesos, cabe en Mac con 32 GB de memoria unificada, permitiendo conversaciones privadas sin salida a internet.
- Analisis de imagenes en local: capturas de pantalla, documentos escaneados o fotografias procesadas por un modelo de 27B sin enviar datos a terceros.
- Redaccion creativa sin restricciones de contenido: guiones, ficcion con tematicas sensibles o dialogos de personajes donde los filtros de rechazo interrumpen la generacion.
- Red teaming y generacion de prompts adversarios: obtencion de respuestas de referencia para construir datasets de evaluacion interna o de alineacion.
- Extraccion de informacion de imagenes y documentos: transcripcion/descripcion de contenido visual combinada con razonamiento sobre el texto extraido, en entornos de investigacion.
- Evaluacion de cuantizacion 4-bit en MLX: punto de partida para medir la perdida de calidad frente al modelo base en tareas de texto y vision.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay datos sobre MMLU, HumanEval, GSM8K ni evaluaciones multimodales para esta cuantizacion, ni comparaciones con el modelo base original.

## Requisitos de hardware
- VRAM/memoria: los pesos ocupan 17,7 GB en disco; en inferencia en Mac con memoria unificada se recomienda al menos 24-32 GB de RAM compartida para margen de activaciones y cache KV.
- Hardware recomendado: Apple Silicon (M1/M2/M3/M4 Pro/Max/Ultra). No es ejecutable en GPUs CUDA sin conversion a GGUF u otro formato.
- Cabe en consumer GPU? Formato MLX esta orientado a Apple Silicon; para NVIDIA/AMD habria que buscar cuantizaciones GGUF equivalentes o convertirlas.
- Opciones de despliegue: libreria mlx, mlx-vlm para vision. No compatible directamente con vLLM, TGI ni llama.cpp sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit | ~27B (sin verificar) | no disponible | MLX 4-bit | Apache 2.0 | Gated, 765 descargas |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | safetensors completos | Apache 2.0 | Publico |
| Cuantizaciones GGUF 4-bit de Qwen3.8-27B (terceros) | ~27B | no disponible | GGUF | Apache 2.0 | Depende del autor |
| Variantes abliterated 8-bit MLX | no disponible | no disponible | MLX 8-bit | Apache 2.0 | no disponible |

No hay datos de rendimiento comparado disponibles para esta ficha; la comparativa es estructural (formato, licencia y disponibilidad).

## Limitaciones y advertencias
- El acceso es restringido (gated): es necesario iniciar sesion en Hugging Face y aceptar condiciones antes de descargar.
- La cuantizacion 4-bit introduce perdida de precision no medida: no hay evaluacion publicada de degradacion frente al modelo base.
- La abliteration puede reducir la fidelidad en tareas benignas y aumentar la probabilidad de generar contenido danino, sesgado o factualmente incorrecto sin aviso.
- Riesgo de alucinacion: presente como en cualquier LLM multimodal; sin datos de evaluacion especificos.
- Uso legal: Apache 2.0 permite uso comercial, pero el autor original del modelo base y los responsables del despliegue deben verificar cumplimiento de politicas de contenido vigentes en su jurisdiccion.
- No hay informacion sobre idiomas realmente soportados ni sobre longitud de contexto, pese a que el modelo base es Qwen.
- Fiabilidad del nombre: "27B" no esta verificado contra los pesos; el repo pesa 17,7 GB en 4 bits, coherente con un modelo de ese orden, pero no es prueba definitiva.
- No se documenta el comportamiento de tool calling ni de modo agente; asumir que puede fallar sin pruebas especificas.
- Recomendacion: para produccion en entornos sensibles, comparar salidas contra el modelo base y aplicar filtros propios.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Otros enlaces (paper, blog, demos): no disponibles en la informacion proporcionada.
