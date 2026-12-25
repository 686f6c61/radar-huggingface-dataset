# TheWirelessPhoenix/Qwen3.5-4B-abliterated-mxfp4

## Resumen
TheWirelessPhoenix/Qwen3.5-4B-abliterated-mxfp4 es una conversion al formato MLX en cuantizacion de 4 bits (mxfp4) de huihui-ai/Huihui-Qwen3.5-4B-abliterated, que a su vez deriva del modelo base Qwen/Qwen3.5-4B. Con 4 000 millones de parametros, la variante "abliterated" elimina las direcciones de rechazo de pesos para reducir el comportamiento de censura del modelo original. La arquitectura mantiene la estructura de Qwen 3.5 y el pipeline es de tipo imagen-texto a texto, por lo que soporta entrada multimodal.

La relevancia de esta ficha radica en que combina tres facetas poco comunes: la familia Qwen 3.5 (con modalidades de razonamiento y vision), un proceso de abliteracion que permite casos de uso de investigacion sin filtros de rechazo, y un formato MLX optimizado para Apple Silicon. El repo ocupa 2,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.5-4B, multimodal) |
| Parametros totales | 4B (segun etiqueta del nombre) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (mxfp4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
No se dispone de detalles del entrenamiento ni de la composicion del dataset en la informacion proporcionada. La arquitectura corresponde al modelo base Qwen/Qwen3.5-4B, del que no se especifican aqui parametros tecnicos (transformer, multimodal imagen-texto, etc.). El proceso de abliteracion, comun en las variantes huihui-ai, consiste en proyectar fuera los pesos las direcciones que correlacionan con el comportamiento de rechazo, sin reentrenar el modelo.

La conversion a MLX se realizo con mlx-vlm version 0.8.6, lo que convierte los tensores originales a un formato optimizado para ejecucion en Apple Silicon (Unified Memory). La cuantizacion mxfp4 reduce el peso a 4 bits por parametro, objetivo de que el modelo quepa en Macs con 16-24 GB de RAM unificada.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Inferencia multimodal imagen-texto a texto (segun pipeline_tag).
- Razonamiento de tipo think (etiquetas think en la familia Qwen 3.5; no detallado en la model card).
- Capacidades de codigo, matematicas y comprension lectora heredadas del base Qwen3.5-4B.
- Comportamiento "uncensored": rechazo reducido ante peticiones que el modelo original filtraria.
- No se documentan tool calling ni agentes en la informacion proporcionada.

## Casos de uso
- Investigacion sobre seguridad de modelos: estudiar como responde un modelo de 4B sin los mecanismos de rechazo, midiendo sesgos y riesgos residuales.
- Prototipado local en Mac: ejecucion en Apple Silicon via mlx-vlm para asistentes conversacionales offline sin depender de APIs.
- Analisis de imagenes con descripciones libres: dada la entrada multimodal, se puede pedir al modelo describir, resumir o clasificar el contenido de una imagen sin censura previa.
- Generacion de texto creativo en entornos controlados: la variante abliterated permite redactar contenido sensible (ficcion, escenarios de rol) que otros modelos rechazan.
- Educación y evaluacion de modelos abliterados: comparar salidas frente a Qwen3.5-4B original en benchmarks de refusal rate.
- Analisis de datos no estructurados: extraccion de informacion de texto e imagenes en un pipeline local con contexto limitado (4B).
- Red teaming de aplicaciones: usar el modelo como generador adversario para probar filtros de moderacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: aproximadamente 2,5-3,5 GB para los pesos (repo de 2,9 GB) mas overhead de KV cache para contexto.
- Cabe en Apple Silicon con 8-16 GB de memoria unificada (M1/M2/M3/M4), que es el objetivo de la cuantizacion mxfp4 + MLX.
- En GPU convencional: requiere un port de los pesos; el repo es MLX, por lo que no sirve ejecutarlo en CUDA sin conversion previa.
- Despliegue: mlx-vlm (comando `python -m mlx_vlm.generate` documentado); otros frameworks (vLLM, llama.cpp, Ollama, TGI) no soportan directamente este formato.
- Latencia y throughput: no disponibles; dependera del chip Apple y del contexto.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato/Plataforma |
|---|---|---|---|---|
| TheWirelessPhoenix/Qwen3.5-4B-abliterated-mxfp4 | 4B | no disponible | Apache 2.0 | MLX (Apple Silicon) |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated | 4B | no disponible | Apache 2.0 (heredada) | safetensors (original) |
| Qwen/Qwen3.5-4B | 4B | no disponible | Apache 2.0 | safetensors |

Diferencias clave: la version de huihui-ai es la fuente sin cuantizar; el modelo base Qwen3.5-4B es la version con censura; el de TheWirelessPhoenix introduce un paso adicional de cuantizacion mxfp4 y conversion a MLX.

## Limitaciones y advertencias
- Al ser abliterated, el modelo puede producir contenido que el Qwen 3.5 original rechazaria; usar en produccion requiere filtros y evaluacion propios.
- Riesgo de alucinacion tipico de modelos 4B; no apto para tareas de alta precision sin verificacion.
- Idiomas soportados no documentados; probablemente herede los del base, pero no se confirma.
- La cuantizacion 4 bits introduce degradacion adicional frente al original.
- El repo esta pensado para MLX; no se puede cargar en vLLM/llama.cpp sin port.
- La model card original de Qwen3.5-4B es la referencia de comportamiento esperado, pero la abliteration altera la distribucion de salidas.

## Enlaces
- Hugging Face: https://huggingface.co/TheWirelessPhoenix/Qwen3.5-4B-abliterated-mxfp4
- Modelo base intermedio: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo Qwen3.5-4B (base original): https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Libreria mlx-vlm: https://huggingface.co/docs/transformers/model_doc/mlx-vlm (referencia general de la libreria; no enlazada en la model card)
