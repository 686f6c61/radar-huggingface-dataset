# sanoopy/GLM-5.3-abliterated-MLX-4bit

## Resumen

GLM-5.3-abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo GLM-5.3 de Zhipu AI (zai-org), modificada para reducir los rechazos de generacion mediante la tecnica de abliteration. El autor de la ficha, sanoopy, no entrena ni fusiona pesos: parte del paquete MLX 4-bit oficial de mlx-community y sustituye un conjunto definido de tensores de proyeccion de salida por los equivalentes "uncensored" publicados por MoonMath-ai, re-cuantizandolos con el mismo esquema del paquete base.

El modelo es un MoE (mixture of experts) de gran escala con arquitectura glm_moe_dsa, con 743.377.019.904 parametros totales segun los safetensors del repositorio. El repositorio ocupa 418,3 GB, lo que refleja el enorme numero de parametros y las 91 shards del pack original. Esta pensado para ejecutarse exclusivamente en hardware Apple Silicon mediante la libreria MLX y mlx-lm.

Su relevancia es doble: por un lado ofrece una via para ejecutar un MoE de casi 750.000 millones de parametros en un Mac de gama alta con cuantizacion 4-bit; por otro, la abliteration permite experimentar con prompts que el modelo original rechazaria. No obstante, es un artefacto derivado, sin benchmarks publicados por el autor y con una licencia heredada restrictiva que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (mixture of experts, transformer con atencion dispersa) |
| Parametros totales | 743.377.019.904 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | en, zh |
| Licencia | other (license_name: glm-5.3) |
| Formato de pesos | safetensors (MLX, 91 shards) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 emplea una arquitectura de mezcla de expertos con atencion dispersa (glm_moe_dsa), segun la etiqueta de arquitectura del repositorio. El pack aqui publicado no introduce cambios arquitectonicos: es una cuantizacion 4-bit del modelo original realizada por mlx-community, sobre la que se han transplantado tensores de proyeccion de salida. En concreto, 33 de las 91 shards llevan 132 tensores reemplazados, todos ellos proyecciones de salida: `self_attn.o_proj` en las capas 30 a 62 (33 capas) y `mlp.down_proj` en los expertos compartidos 34 a 44 (11 capas), incluyendo pesos, escalas y sesgos.

Cada tensor sustituido se desquantiza a fp32, se toma del release BF16 abliterado de MoonMath-ai y se re-cuantiza a affine 4-bit con group size 64, el mismo esquema del pack base. Las 58 shards restantes son byte-identicas al pack original (enlaces simbolicos a los blobs base). Las proyecciones de entrada de atencion, el router, los embeddings, las normas y el cache KV no se tocan. El autor no proporciona informacion sobre datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO del modelo original, por lo que esos datos deben consultarse en la model card de zai-org/GLM-5.3.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y generacion de codigo, heredados del modelo base GLM-5.3.
- Soporte de tool calling y function calling segun las capacidades del modelo original (no verificado en esta cuantizacion).
- Capacidad de agentes y razonamiento multi-paso, supeditada a la ventana de contexto del modelo base.
- Reduccion de rechazos mediante abliteration: responde a un conjunto mas amplio de prompts que el modelo original, aunque no elimina los rechazos por completo.
- Capacidades multilingues limitadas a los idiomas declarados (en, zh).
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite comparar el comportamiento del GLM-5.3 original frente a la version abliterada en las mismas prompts, util para estudiar que direcciones de activacion controlan los rechazos.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas sensibles que el modelo original rechazaria, ejecutada localmente en un Mac.
- Prototipado en Apple Silicon: desarrolladores con Mac Studio de memoria unificada alta pueden probar un MoE de gran escala sin depender de GPUs NVIDIA ni de servicios en la nube.
- Analisis de texto en ingles y chino: resumen, extraccion de entidades y clasificacion de documentos bilingues, aprovechando el soporte nativo de ambos idiomas.
- Evaluacion de cuantizaciones: sirve como referencia para medir la perdida de calidad de la abliteration y de la cuantizacion 4-bit frente al BF16 original en tareas controladas.
- Experimentacion con prompts adversarios: banco de pruebas para estudiar la robustez de las defensas del modelo base y el efecto del transplant de tensores.
- Generacion de codigo asistida en local: uso de mlx-lm para completar y explicar codigo en un entorno sin conexion, siempre que la calidad se valide empiricamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base, y advierte que la abliteration "cuesta un poco de capacidad general", sin cuantificar esa perdida.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio pesa 418,3 GB en 4-bit, por lo que se necesita un Mac con al menos esa cantidad de memoria unificada disponible; en la practica, un Mac Studio con 512 GB de memoria unificada o superior.
- GPU recomendadas: exclusivamente Apple Silicon (series M2 Ultra, M3 Ultra y M4 Max/Ultra con memoria suficiente). No es compatible con CUDA ni con GPUs NVIDIA.
- GPU de consumo: no cabe en ninguna GPU de consumo tipo RTX 4090 (24 GB) ni en MacBook con memoria estandar; requiere configuraciones de gama alta de Apple.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`) y mlx-serve. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato MLX.
- Latencia y throughput: no disponibles. Dependeran del ancho de banda de memoria del chip Apple Silicon empleado y del numero de expertos activos por token, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| sanoopy/GLM-5.3-abliterated-MLX-4bit | 743,4 B (MoE) | no disponible | 4-bit MLX | other (glm-5.3) | Apple Silicon |
| mlx-community/GLM-5.3-4bit (base) | 743,4 B (MoE) | no disponible | 4-bit MLX | glm-5.3 | Apple Silicon |
| MoonMath-ai/GLM-5.3-Uncensored-NVFP4 | no disponible | no disponible | NVFP4 | glm-5.3 | NVIDIA |
| zai-org/GLM-5.3-BF16 (original) | 743,4 B (MoE) | no disponible | BF16 | glm-5.3 | Multiples |

La comparativa se limita a la propia linea de derivados del GLM-5.3, ya que no se dispone de datos de rendimiento para contrastar con modelos de otros fabricantes. La diferencia clave entre el pack base y este radica en los 132 tensores de proyeccion de salida sustituidos; frente al release NVFP4 de MoonMath-ai, cambia el formato de cuantizacion y la plataforma de destino.

## Limitaciones y advertencias

- La abliteration reduce los rechazos pero no los elimina, y el propio autor reconoce una perdida de capacidad general no cuantificada.
- Es un artefacto derivado sin entrenamiento adicional ni evaluacion publicada: no hay garantia de que el comportamiento en tareas especificas sea equivalente al del modelo original.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala, no mitigado por la modificacion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La licencia glm-5.3 es de tipo "other": es imprescindible revisar el texto incluido en LICENSE antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- La cadena de responsabilidad es multiple (Zhipu AI como origen, mlx-community por la cuantizacion, MoonMath-ai por la abliteration y sanoopy por el transplant), lo que complica la trazabilidad ante incidencias.
- Requiere hardware Apple Silicon de gama muy alta (mas de 400 GB de memoria unificada), lo que excluye su uso en la mayoria de entornos de produccion convencionales.
- El modelo puede generar contenido sensible o inapropiado al haberse reducido sus mecanismos de rechazo; debe desplegarse con filtros externos si se expone a usuarios finales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sanoopy/GLM-5.3-abliterated-MLX-4bit
- Modelo base cuantizado: https://huggingface.co/mlx-community/GLM-5.3-4bit
- Pesos abliterados de origen: https://huggingface.co/MoonMath-ai/GLM-5.3-Uncensored-NVFP4
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-BF16
