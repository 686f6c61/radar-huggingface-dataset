# seanlab007/gpt-oss-120b

## Resumen
`seanlab007/gpt-oss-120b` es una réplica alojada en Hugging Face del modelo abierto `gpt-oss-120b` de OpenAI, una familia de pesos abiertos orientada a razonamiento, tareas agénticas y uso general en producción. El modelo emplea una arquitectura Mixture of Experts (MoE) con 117B parámetros totales y 5,1B parámetros activos por token, lo que permite ejecutarlo en una única GPU de 80 GB (NVIDIA H100 o AMD MI300X) gracias a la cuantización MXFP4 de los pesos MoE.

Su relevancia actual radica en la combinación de licencia Apache 2.0 sin restricciones copyleft, esfuerzo de razonamiento configurable (low, medium, high) y acceso completo a la cadena de pensamiento (etiquetas think), además de capacidades nativas de function calling, navegación web y ejecución de código Python. El modelo se entrenó con el formato de respuesta harmony de OpenAI y debe usarse exclusivamente con ese formato para funcionar correctamente.

El repositorio analizado es una copia publicada por el usuario `seanlab007` el 29 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta. El tamaño del repositorio es de 195,8 GB, coherente con el peso de los parámetros en precisión MXFP4/safetensors.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer |
| Parametros totales | 117B (según model card del original) |
| Parametros activos | 5,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8-bit tag en el repo), safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF indirecto vía Ollama/LM Studio |

## Arquitectura y entrenamiento
El modelo es un Mixture of Experts con 117B parámetros totales y 5,1B activos por token, entrenado sobre el formato de respuesta harmony de OpenAI. La cuantización MXFP4 se aplica durante el post-entrenamiento sobre los pesos MoE, lo cual reduce el requisito de memoria hasta permitir ejecución en una sola GPU de 80 GB y, en la variante 20B, en menos de 16 GB. Todas las evaluaciones publicadas del original se realizaron con esa misma cuantización MXFP4.

No se dispone de información pública en la model card proporcionada sobre el número exacto de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO. El modelo expone la cadena de pensamiento completa (etiquetas think) y permite ajustar el esfuerzo de razonamiento entre niveles low, medium y high, lo que sugiere entrenamiento específico con razonamiento extendido. El repositorio de `seanlab007` no añade información técnica propia más allá de los tags del Hub.

## Capacidades
- Generación de texto y razonamiento de alto nivel en un único contexto de diálogo.
- Cadena de pensamiento visible mediante etiquetas think, con esfuerzo configurable (low, medium, high).
- Razonamiento multi-paso y descomposición de problemas complejos.
- Function calling nativo y salidas estructuradas (Structured Outputs).
- Capacidades agénticas: navegación web integrada y ejecución de código Python.
- Ejecución compatible con endpoints OpenAI (endpoints_compatible) y vLLM.
- Ajuste fino permitido por la licencia Apache 2.0.
- Formato de chat harmony obligatorio para uso correcto.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con razonamiento visible, útil cuando se requiere depuración del comportamiento y no solo la respuesta final.
- Agentes de investigación web: su capacidad nativa de navegación permite construir pipelines que consultan documentación, comparan fuentes y sintetizan resultados sin orquestación externa completa.
- Asistente de código en producción: el soporte de function calling y ejecución de Python lo hace apto para pipelines de CI/CD donde el modelo propone parches, ejecuta tests y corrige iterativamente.
- Análisis de documentación técnica en una sola GPU 80 GB: despliegue con vLLM o Transformers Serve exponiendo API compatible con OpenAI para integrarse en aplicaciones internas.
- Razonamiento matemático y auditoría lógica: el modo de esfuerzo alto y la cadena de pensamiento completa permiten revisar pasos intermedios en problemas complejos.
- Generación de salidas estructuradas (JSON) para integración con bases de datos y sistemas de ticketing, usando Structured Outputs del formato harmony.
- Prototipado en investigación: la licencia Apache 2.0 y los formatos safetensors/GGUF permiten experimentación y ajuste fino sin restricciones copyleft.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información proporcionada. El paper asociado (arXiv:2508.10925) y la model card original pueden contener métricas, pero no se incluyen en los datos facilitados; no se presentan cifras no verificadas.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 80 GB en MXFP4 para `gpt-oss-120b`, según la model card (una sola GPU de 80 GB).
- GPU recomendadas: NVIDIA H100 80 GB, AMD MI300X 80 GB; explícitamente mencionadas en la documentación del modelo.
- Cabe en consumer GPU: no para la variante 120B; la variante 20B sí se indica por debajo de 16 GB de memoria.
- Opciones de despliegue: vLLM (wheels específicos `vllm==0.10.1+gptoss`), Transformers (`transformers serve`), Ollama (`gpt-oss:120b`), LM Studio (`lms get openai/gpt-oss-120b`) y referencias PyTorch/Triton del repo `openai/gpt-oss`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el repositorio `seanlab007/gpt-oss-120b` ocupa 195,8 GB, por lo que conviene verificar el almacenamiento disponible antes de descargarlo.

## Comparativa con modelos similares
| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-120b (`seanlab007/gpt-oss-120b`) | 117B / 5,1B | no disponible | Apache 2.0 | Hugging Face (réplica) |
| gpt-oss-120b (original OpenAI) | 117B / 5,1B | no disponible | Apache 2.0 | Hugging Face (`openai/gpt-oss-120b`) |
| gpt-oss-20b | 21B / 3,6B | no disponible | Apache 2.0 | Hugging Face (`openai/gpt-oss-20b`) |
| Otros MoE abiertos comparables | no disponible | no disponible | no disponible | no disponible |

La réplica `seanlab007` se distingue por ser un espejo del original sin cambios visibles en la metadata; funcionalmente coincide con `openai/gpt-oss-120b`. La variante `20b` es la alternativa directa de menor huella de memoria.

## Limitaciones y advertencias
- Requiere el formato harmony de OpenAI; usar `model.generate` sin plantilla de chat ni paquete `openai-harmony` produce resultados incorrectos según la propia model card.
- La cadena de pensamiento (etiquetas think) no está pensada para mostrarse al usuario final; su exposición puede generar confusión o filtración de razonamiento interno.
- Riesgo de alucinación no cuantificado en la información disponible; sin benchmarks publicados no es posible acotarlo.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide validar su idoneidad para cargas multilingües o documentos largos.
- Licencia Apache 2.0 permisiva, pero el uso comercial debe respetar las condiciones originales del modelo OpenAI y de los datos de entrenamiento no públicos.
- El repositorio tiene 0 descargas y 0 likes; conviene verificar la integridad de los pesos frente al original antes de emplearlo en producción.
- Tamaño del repo (195,8 GB) y requisito de 80 GB de VRAM implican costes de infraestructura significativos.
- La precisión MXFP4 es parte del entrenamiento, pero puede introducir diferencias numéricas frente a otras cuantizaciones posteriores.

## Enlaces
- Repositorio analizado: https://huggingface.co/seanlab007/gpt-oss-120b
- Repositorio original: https://huggingface.co/openai/gpt-oss-120b
- Variante 20B: https://huggingface.co/openai/gpt-oss-20b
- Paper / model card: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Demo / cookbook: https://gpt-oss.com
- Guías: https://cookbook.openai.com/topic/gpt-oss
- Repositorio de código: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
- Licencia: https://huggingface.co/seanlab007/gpt-oss-120b/blob/main/LICENSE
