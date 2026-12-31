# tensorwire/GLM-4.5-Air-int5k32

## Resumen
GLM-4.5-Air-int5k32 es una cuantización en formato int5k32 del modelo GLM-4.5-Air de Z.ai (repositorio original `zai-org/GLM-4.5-Air`), realizada por Tensorwire. No es un modelo nuevo: mantiene la arquitectura MoE (mezcla de expertos) y el entrenamiento del original, pero cambia el formato numérico de los pesos y la disposición de los ficheros para su uso con el motor propietario de Tensorwire. El objetivo es reducir el tamaño de los pesos a aproximadamente 5,5 bits por parámetro manteniendo una calidad cercana a la del modelo original.

El paquete pesa 74,88 GB repartidos en 46 ficheros `.safetensors` (uno por capa), un `skeleton.safetensors` con tensores fuera de capa (embedding y cabeza de salida) y los ficheros de configuración y tokenizador sin modificar respecto al original. El formato int5k32 se inspira en la estructura de bloques de Q5_K de llama.cpp, pero con orden de bytes propio, por lo que no es un GGUF y transformers y vLLM no pueden cargarlo como modelo.

Su relevancia es acotada: sirve a desarrolladores que ya operan el motor Tensorwire y necesitan una versión compacta de GLM-4.5-Air, pero no es sustituible por la ruta estándar de pesos del ecosistema. El repositorio figura vacío de licencia explícita en su propia ficha (la licencia MIT se hereda del repositorio original), con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `glm4_moe`; MoE por la estructura de pesos y expertos descrita) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5 bits por peso en bloques de 32 con escala/mínimo de 6 bits y dos factores FP16 por grupo de 256; ~5,5 bits/parámetro), F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del original; el repo no incluye fichero LICENSE) |
| Formato de pesos | safetensors, layout propietario Tensorwire (46 ficheros `L00000.safetensors`–`L00045.safetensors` + `skeleton.safetensors`, `chain-freeze.json`, índice y `MANIFEST.md5`) |

Datos adicionales de composición de pesos (del propio repo):

| Tipo almacenado | Tensores | GB |
|---|---|---|
| int5k32 | 17.648 | 73,22 |
| F16 | 277 | 1,24 |

## Arquitectura y entrenamiento
La información disponible no detalla el entrenamiento del modelo original (número de tokens, composición del dataset, fases de RLHF o DPO), sólo describe la cuantización. Se sabe que el modelo base usa una arquitectura de mezcla de expertos (etiqueta `glm4_moe`), con capas lineales de atención, expertos, router y cabeza de salida cuantizados a int5k32; el embedding, las normalizaciones (norms), los sesgos de atención y el pequeño sesgo del router (`e_score_correction_bias`) se mantienen en FP16 (antes BF16 en el original, con posible pérdida de precisión en valores muy pequeños; en el bias del router también cambia ligeramente su valor al pasar de FP32 a FP16).

Cambios concretos aplicados por Tensorwire respecto al original `zai-org/GLM-4.5-Air` (revisión `a24ceef6ce4f3536971efe9b778bdaa1bab18daa`):
- Cuantización de capas lineales, expertos, router y cabeza de salida a int5k32.
- Conversión de tensores FP16 originales (en BF16) a FP16.
- División de los tensores en un fichero por capa (46 capas).
- Eliminación de la capa draft original (capa 46); el `config.json` conserva `num_nextn_predict_layers`, por lo que puede referirse a un tensor ausente.

El formato int5k32 divide cada fila de una matriz de pesos en grupos de 256 pesos y cada grupo en 8 bloques de 32. Cada peso es un entero de 5 bits, cada bloque lleva una escala y un mínimo de 6 bits, y cada grupo lleva dos factores FP16. Es una estructura equivalente en tablas de bloques a Q5_K de llama.cpp, pero con orden de bytes propio y ligado al motor Tensorwire.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`; etiquetas `conversational`, `text-generation`).
- Modelo base por mezcla de expertos, por lo que conserva las capacidades del original GLM-4.5-Air, aunque el detalle no se documenta en la ficha.
- No se documenta explícitamente soporte de tool calling, razonamiento multi-paso, agentes ni capacidades multimodales en la información disponible; hay que remitirse a la model card del original.
- Multilingüismo: no disponible en esta ficha; depende del original.
- Etiquetas think: la ficha de este paquete no las menciona; si el original las utiliza, se respeta su comportamiento.
- Los ficheros de tokenizador, plantilla de chat (`chat_template.jinja`) y configuración de generación son los del autor original sin cambios, por lo que el formato de conversación es el del modelo base.

## Casos de uso
- Despliegue en el motor Tensorwire: única vía práctica de uso, ya que transformers, vLLM y llama.cpp no pueden cargar este layout. Adecuado si la organización ya opera ese runtime y necesita ocupar 73,22 GB de pesos int5k32 en lugar de los pesos BF16 originales.
- Inferencia local en hardware con ~75 GB de memoria libre (varias GPUs o nodo de multi-GPU): el formato reduce el espacio ocupado por capas lineales y expertos frente a BF16, manteniendo el embedding y las normas en FP16.
- Experimentación en cuantización de MoE: sirve como muestra de cuantización de 5 bits con grupos de 256 y bloques de 32 para comparar frente a GGUF Q5_K si se dispone de la misma ruta de inferencia.
- Integración conversacional sobre la plantilla de chat original: el paquete conserva `chat_template.jinja` y `tokenizer_config.json`, por lo que se puede preparar turnos de chat como en el modelo base.
- Evaluación de derivas de calidad tras cuantizar: el paquete permite verificar con `md5sum -c MANIFEST.md5` la integridad de la descarga antes de comparar respuestas frente al original.
- Punto de partida para pipelines de reempaquetado: los ficheros `chain-freeze.json` e índice permiten reproducir la disposición de tensores o convertir a otros formatos propios.

No se recomienda para producción con los frameworks habituales de la comunidad (transformers, vLLM, TGI, Ollama) porque no cargan este layout.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La propia ficha advierte que las puntuaciones del modelo original (MMLU, HumanEval, GSM8K, etc.) corresponden a los pesos originales en el software del autor y no son extrapolables a esta cuantización.

## Requisitos de hardware
- Tamaño de pesos: 74,88 GB en disco (73,22 GB int5k32 + 1,24 GB F16). Como mínimo, se necesita esa cantidad de memoria/unificada para cargarlo; el cálculo exacto de activaciones no se documenta.
- VRAM estimada: no disponible de forma oficial; un límite inferior práctico ronda los 75 GB entre memoria de GPU y memoria CPU del motor Tensorwire.
- GPU recomendadas: no especificadas; por tamaño, configuraciones de varias GPUs de 40–80 GB (A100 80 GB, H100 80 GB, A6000) o nodos multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en tarjetas de consumo individuales; sería necesario repartir entre múltiples GPUs o descargar al host, algo que depende del motor Tensorwire.
- Despliegue: exclusivamente Tensorwire. No está soportado en transformers, vLLM, TGI, llama.cpp ni Ollama. Esta última sólo podría usar el modelo original o una conversión GGUF externa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato de pesos | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| GLM-4.5-Air-int5k32 (este) | no disponible | no disponible | safetensors con layout Tensorwire (~5,5 bits/parámetro) | MIT | Sólo motor Tensorwire |
| zai-org/GLM-4.5-Air (original) | no disponible | no disponible | BF16 safetensors | MIT | transformers, vLLM y otros frameworks estándar |
| Cuantizaciones GGUF Q5_K de GLM-4.5-Air (comunidad) | no disponible | depende del original | GGUF 5 bits | MIT | llama.cpp, Ollama y derivados |

La ventaja de este paquete frente al original es la reducción del peso a ~75 GB y la disposición por capa; su desventaja es la dependencia total del motor Tensorwire y la ausencia de benchmarks propios que validen la deriva de calidad.

## Limitaciones y advertencias
- Los pesos de 5 bits se aproximan a los originales pero no son idénticos; las respuestas pueden diferir de las del modelo original.
- La ficha no ofrece métricas de calidad tras la cuantización; las puntuaciones del original no aplican a esta versión.
- La conversión de FP16 originales (en BF16) a FP16 puede perder precisión en valores muy pequeños; el `e_score_correction_bias` cambia ligeramente al pasar de FP32 a FP16.
- Se ha eliminado la capa draft (capa 46); el `config.json` sigue nombrando `num_nextn_predict_layers`, lo que puede provocar incongruencias si algún componente intenta usar decodificación especulativa con capa draft.
- Licencia MIT heredada del original, pero el repositorio no contiene fichero LICENSE con titular de derechos; conviene verificar el alcance antes de uso comercial.
- El repo no ha sido revisado por Z.ai (declaración explícita de Tensorwire).
- El repositorio presenta 0 descargas y 0 likes en la fecha consultada; no hay comunidad que valide el uso.
- No hay datos sobre idiomas, sesgos ni riesgo de alucinación específicos de esta cuantización; los riesgos del modelo original se trasladan sin cambios.
- El uso en frameworks estándar no es posible; cualquier intento de cargarlo en transformers o vLLM fallará por el layout.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/tensorwire/GLM-4.5-Air-int5k32
- Repositorio base: https://huggingface.co/zai-org/GLM-4.5-Air
- Revisión del base referida: https://huggingface.co/zai-org/GLM-4.5-Air/blob/a24ceef6ce4f3536971efe9b778bdaa1bab18daa/README.md
- Enlace de licencia indicado en la ficha: https://huggingface.co/zai-org/GLM-4.5-Air/blob/a24ceef6ce4f3536971efe9b778bdaa1bab18daa/README.md
