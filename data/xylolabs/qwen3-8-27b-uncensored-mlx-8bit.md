# Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base Qwen/Qwen3.8-27B, publicada por el usuario Xylolabs el 26 de noviembre de 2026 y actualizada el 29 de diciembre de 2026. Se distribuye como un modelo multimodal de tipo image-text-to-text, etiquetado como "abliterated" y "uncensored", es decir, con las capas de rechazo del modelo original atenuadas o eliminadas para reducir las negativas a peticiones sensibles. El pipeline declarado es image-text-to-text y la libreria asociada es mlx-vlm.

El repo ocupa 29,5 GB en disco y contiene pesos en safetensors cuantizados a 8 bits. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0, heredada del modelo base. En el momento de redactar esta ficha el modelo acumula 655 descargas y 0 likes, lo que indica una adopcion muy incipiente.

Su relevancia es limitada pero concreta: permite ejecutar un modelo de ~27B de parametros y capacidades de vision en hardware Apple Silicon mediante MLX, con un peso en disco de 29,5 GB, y con las restricciones de contenido del modelo original relajadas, algo que interesa a desarrolladores que necesitan evaluar comportamientos sin filtros o construir prototipos de investigacion sobre modelos abliterated. No se dispone de informacion detallada sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia qwen3_5; no se detalla en la informacion disponible) |
| Parametros totales | no disponible (el nombre del modelo sugiere ~27B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); no se indican otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion MLX, libreria mlx / mlx-vlm) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Las etiquetas de la model card apuntan a la familia qwen3_5 y a una variante multimodal (image-text-to-text), con soporte via mlx-vlm, pero no se detalla la configuracion del vision encoder ni del projector.

La innovacion declarada es double: por un lado, la cuantizacion a 8 bits en MLX para inferencia en Apple Silicon; por otro, el proceso de "abliteration" (modificacion de pesos para eliminar direcciones de rechazo) aplicado sobre Qwen/Qwen3.8-27B. No se documentan en la informacion disponible los metodos exactos de cuantizacion (por ejemplo, group size o esquema de escalas) ni los detalles del proceso de abliteracion (layers intervenidas, intensidad, evaluacion de regresion).

## Capacidades

- Generacion de texto conversacional multirregunta (pipeline conversational).
- Procesamiento conjunto de imagen y texto (image-text-to-text), con soporte via mlx-vlm.
- Modo conversacional sin filtros de rechazo reforzados ("uncensored" / "abliterated"), segun las etiquetas del repo.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni de agentes multi-paso.
- No se documentan capacidades especificas de razonamiento, matematicas o codigo mas alla de lo implicito en el modelo base.
- No se documenta modo "thinking" ni etiquetas think.
- No se documenta soporte de audio.
- Idiomas soportados: no disponible.

## Casos de uso

- Prototipado de modelos multimodales en Apple Silicon: la cuantizacion MLX de 8 bits permite cargar el modelo en un Mac con Apple Silicon y memoria unificada suficiente (29,5 GB en disco), ejecutando inferencia imagen-texto sin depender de CUDA.
- Investigacion sobre abliteration y seguridad de modelos: util para comparar el comportamiento del modelo base frente a la variante sin rechazos en tareas de evaluacion de sesgo, toxicidad o cumplimiento de politicas.
- Evaluacion de robustez de filtros: permite estudiar como cambia la tasa de cumplimiento de peticiones sensibles al eliminar direcciones de rechazo, como insumo para disenar clasificadores o guardarrailes externos.
- Asistentes conversacionales de dominio acotado: el modo conversacional y el pipeline image-text-to-text permiten montar demos locales de chat con imagenes (por ejemplo, descripcion de capturas o documentos) en entornos de desarrollo sobre macOS.
- Generacion de descripciones de imagenes en local: util en flujos de trabajo de etiquetado o revision de imagenes que no deben salir a servicios en la nube, aprovechando el pipeline image-text-to-text.
- Entornos de desarrollo offline: al ser un repo MLX que se ejecuta en local, encaja en prototipos con requisitos de privacidad donde no se quiere enviar datos a APIs externas.
- Benchmarking comparativo de cuantizaciones: sirve como referencia para medir degradacion de calidad de 8 bits MLX frente a otras cuantizaciones del mismo base model.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 29,5 GB en disco; para inferencia en memoria unificada se necesita al menos aproximadamente esa cantidad mas el overhead de runtime y cache KV (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (chips M-series); no se documenta compatibilidad con CUDA ni con GPUs dedicadas.
- Cabe en consumer GPU: no disponible para GPUs NVIDIA/AMD. En Apple Silicon, encaja en equipos con memoria unificada de 36 GB o superior, siempre que el runtime MLX lo permita (dato orientativo no confirmado).
- Opciones de despliegue: libreria MLX y mlx-vlm (las unicas declaradas). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, dado que el formato es MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit | no disponible (~27B segun nombre) | no disponible | MLX 8-bit, safetensors | Apache 2.0 | Variante abliterated y cuantizada del base |
| Qwen/Qwen3.8-27B (base) | no disponible (~27B segun nombre) | no disponible | safetensors original | no disponible en la informacion | Modelo original sin abliteration ni cuantizacion MLX |
| Otras cuantizaciones MLX del mismo base | no disponible | no disponible | MLX (4-bit, 6-bit, etc.) | Apache 2.0 | No disponible en la informacion proporcionada para comparar resultados |

No se dispone en la informacion proporcionada de datos de rendimiento ni de otros modelos comparables de la misma categoria para realizar una comparativa numerica.

## Limitaciones y advertencias

- El modelo ha sido "abliterated" y etiquetado como "uncensored": es esperable una tasa mayor de cumplimiento de peticiones sensibles y una menor capacidad de rechazo ante contenido danino. No se documenta en la informacion disponible evaluacion de seguridad de esta variante.
- Riesgo de alucinacion: no se documenta evaluacion especifica; al tratarse de una cuantizacion de 8 bits y de una modificacion de pesos, puede presentar degradacion respecto al modelo base.
- Contexto maximo: no disponible, lo que impide garantizar ventanas largas en produccion.
- Idiomas soportados: no disponible; no se puede asegurar calidad multilingue ni para castellano.
- La cuantizacion MLX limita el despliegue a entornos compatibles (Apple Silicon / runtime MLX); no hay soporte documentado para servidores GPU.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que anade friccion a pipelines automatizados.
- Licencia Apache 2.0 heredada del base model, pero la modificacion abliterated puede tener implicaciones legales o de politica de uso en aplicaciones expuestas al publico; conviene revisar las condiciones de uso del base model.
- Repo con muy poca traccion (655 descargas, 0 likes, creado en noviembre de 2026): sin senales de mantenimiento ni de soporte comunitario.
- El alcance del recuento de parametros no esta verificado; el tamano real de los pesos no debe inferirse del nombre del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Libreria mlx-vlm: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
