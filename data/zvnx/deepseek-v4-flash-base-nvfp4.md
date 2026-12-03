# zvnx/DeepSeek-V4-Flash-Base-NVFP4

## Resumen

DeepSeek-V4-Flash-Base-NVFP4 es una cuantizacion en NVFP4 del modelo base DeepSeek-V4-Flash-Base, publicada por el usuario zvnx. Se trata de una variante de pesos de 4 bits en formato NVFP4 (formato de coma flotante de 4 bits de NVIDIA) generada con ModelOpt y pensada para su despliegue eficiente en GPUs de arquitectura SM120, como la RTX PRO 6000. El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 153.491.743.698 parametros totales segun los safetensors del repositorio.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de gran tamano con requisitos de memoria reducidos respecto a los pesos originales, manteniendo la etiqueta de licencia MIT. El repositorio ocupa 173,4 GB y esta orientado a text-generation en ingles y chino. La model card es extremadamente escueta y solo indica el comando de servicio recomendado en SGLang con el backend `flashinfer_cutlass` para GPUs SM120.

No se dispone de informacion sobre el proceso de entrenamiento, la composicion del dataset ni resultados de benchmarks en la informacion proporcionada. Esta ficha se limita a los datos verificables del repositorio y advierte explicitamente alli donde falta informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia DeepSeek-V4 (tag `deepseek_v4`) |
| Parametros totales | 153.491.743.698 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA), generado con ModelOpt; tags adicionales indican 8-bit y fp8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 173,4 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de DeepSeek-V4-Flash-Base, identificado por los tags como un transformer MoE de la familia DeepSeek-V4. La cuantizacion se realizo con ModelOpt de NVIDIA en formato NVFP4, un esquema de coma flotante de 4 bits con escalas compartidas por bloques que busca preservar la precision frente a cuantizaciones enteras de 4 bits. El repositorio incluye tambien etiquetas de 8-bit y fp8, lo que sugiere pesos mixtos o metadatos de cuantizacion combinada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del modelo base en la informacion proporcionada. Tampoco se detalla el esquema exacto de cuantizacion por capa ni que componentes (atencion, expertos, embeddings) se mantienen en mayor precision.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y conversacion multi-turno (pipeline text-generation).
- Al ser un modelo MoE de gran escala, se espera capacidad para tareas de codigo y matematicas, aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Despliegue de inferencia de texto a gran escala en GPUs SM120: el modelo esta empaquetado para servirse con SGLang usando `--moe-runner-backend flashinfer_cutlass`, lo que lo hace adecuado para entornos con RTX PRO 6000 u otras GPUs SM120 donde se busca aprovechar el formato NVFP4.
- Generacion de texto bilingue ingles-chino: util para aplicaciones de traduccion, resumen o redaccion en ambos idiomas, que son los unicos declarados en la model card.
- Prototipado de pipelines de text-generation: al ser una variante cuantizada de un modelo base, sirve para evaluar el comportamiento del modelo DeepSeek-V4-Flash-Base con menor huella de memoria antes de decidir un despliegue en mayor precision.
- Experimentacion en investigacion con modelos MoE cuantizados: permite estudiar el impacto de NVFP4 en la calidad de salida frente a los pesos originales.
- Servicio de chat y asistencia textual: el pipeline text-generation y el contexto de conversacion permiten integrarlo en interfaces de chat, siempre que se valide la calidad tras la cuantizacion.
- Evaluacion comparativa de backends de cuantizacion: util para equipos que comparan NVFP4 frente a fp8 u otras variantes en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 173,4 GB en safetensors; con cuantizacion NVFP4 el peso en memoria es coherente con ese tamano, por lo que se requiere un entorno con al menos ~174 GB de memoria para cargar los pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: GPUs SM120, como la RTX PRO 6000, segun la model card. No se confirma soporte en otras arquitecturas.
- Cabe en consumer GPU: no se dispone de confirmacion; por el volumen de pesos, no cabe en GPUs de consumo de 24-48 GB sin tecnicas adicionales no documentadas.
- Opciones de despliegue: SGLang con `--moe-runner-backend flashinfer_cutlass` (unica opcion documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Flash-Base-NVFP4 (este) | 153,5 B | no disponible | MIT | Hugging Face |
| DeepSeek-V4-Flash-Base (original) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es minima y no documenta sesgos, riesgos de alucinacion ni evaluaciones de calidad tras la cuantizacion.
- La cuantizacion NVFP4 puede degradar la precision respecto a los pesos originales; no se aportan metricas que lo cuantifiquen.
- Solo se declaran los idiomas ingles y chino; el rendimiento en castellano no esta garantizado.
- El despliegue documentado se limita a SGLang y GPUs SM120; el uso en otro hardware o backend no esta soportado oficialmente.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base DeepSeek-V4-Flash-Base antes de un uso comercial.
- No hay informacion sobre longitud de contexto, parametros activos ni requisitos exactos de memoria, lo que dificulta el dimensionamiento en produccion.
- Repositorio con 276 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zvnx/DeepSeek-V4-Flash-Base-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Resultado de busqueda web (no relacionado con el modelo): https://www.btcc.com/en-US/news/flash-article/142182
