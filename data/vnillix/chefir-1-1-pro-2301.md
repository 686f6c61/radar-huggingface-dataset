# vnillix/Chefir-1.1-Pro-2301

## Resumen

Chefir-1.1-Pro-2301 es un modelo de lenguaje publicado en Hugging Face por el usuario vnillix, con identificador `vnillix/Chefir-1.1-Pro-2301`. Se distribuye en formato safetensors y esta etiquetado con la arquitectura `qwen3_5`, lo que sugiere que deriva de la familia Qwen 3.5, aunque la model card no detalla el linaje exacto ni el proceso de entrenamiento. El repositorio ocupa 4,6 GB y los metadatos del Hub indican 2.274.069.824 parametros totales, es decir, aproximadamente 2,27 mil millones.

El modelo no cuenta con pipeline declarado, licencia explicita ni idiomas documentados en la informacion disponible, y presenta cifras de adopcion minimas (0 descargas y 1 like en el momento de la consulta). Su relevancia es limitada por ahora: se trata de un checkpoint pequeno en terminos de parametros, adecuado para experimentacion en GPU de consumo, pero sin documentacion tecnica publicada que permita evaluar su calidad, su proceso de alineamiento o sus restricciones de uso.

La ficha se redacta con la informacion disponible en el Hub; cualquier dato ausente se marca explicitamente como no disponible en lugar de inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (etiqueta del Hub; detalles internos no disponibles) |
| Parametros totales | 2.274.069.824 (~2,27 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,6 GB |
| Pipeline declarado | no disponible |
| Fecha de creacion | 2026-12-23 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

La unica referencia arquitectonica es la etiqueta `qwen3_5` asociada al repositorio, que apunta a un transformer de la familia Qwen 3.5. No se ha publicado informacion sobre el numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal), uso de mezcla de expertos ni sobre mecanismos de decodificacion especulativa. Con 2,27 mil millones de parametros y pesos en safetensors de 4,6 GB, el checkpoint es compatible con precision bf16/fp16 (el tamano encaja con ~2,27 B parametros a 16 bits mas ficheros auxiliares).

No hay datos sobre el corpus de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de ajuste supervisado, RLHF, DPO u otras. Tampoco se documenta si el modelo es un ajuste fino de un checkpoint Qwen 3.5 base, un merge o un entrenamiento desde cero. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto autoregresiva: capacidad esperable por su naturaleza de modelo de lenguaje, aunque no hay evaluacion publicada que la cuantifique.
- Razonamiento y matematicas: no disponible; no se documentan modos de pensamiento ni etiquetas think.
- Generacion de codigo: no disponible; no hay evidencia publicada de soporte para lenguajes de programacion concretos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el Hub no declara idiomas.
- Vision, audio u otras modalidades: no disponible; las etiquetas del repositorio no incluyen modalidades adicionales.
- Contexto largo: no disponible; no se especifica la ventana de contexto.

## Casos de uso

Dado que no hay documentacion tecnica ni evaluaciones publicadas, los casos de uso se plantean como escenarios plausibles para un modelo de ~2,3 B parametros en formato safetensors, sujetos a validacion previa por parte del usuario.

- Experimentacion e investigacion academica: el tamano de 2,27 B permite cargar el modelo en una unica GPU de consumo para estudiar comportamientos de la familia Qwen 3.5 o comparar variantes derivadas, sin necesidad de infraestructura de centro de datos.
- Prototipado rapido de asistentes conversacionales: al caber en VRAM reducida, es util para validar pipelines de generacion de texto en local antes de migrar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: despliegue en estaciones de trabajo con una RTX 4090 o similar, donde un modelo de 2,27 B en bf16 ocupa aproximadamente 4,5-5 GB de VRAM.
- Ajuste fino ligero (LoRA/QLoRA): el checkpoint en safetensors es un punto de partida razonable para experimentos de fine-tuning con adaptadores de bajo rango sobre dominios especificos, siempre que se respete la licencia (no disponible) y se verifique el linaje.
- Evaluacion comparativa de checkpoints de la comunidad: util como referencia en estudios sobre modelos derivados de Qwen 3.5 publicados por usuarios independientes.
- Integracion en demos educativas: para explicar el ciclo de vida de un modelo en Hugging Face (carga con transformers, tokenizacion, inferencia) con un checkpoint manejable en tamano.

No se recomienda su uso en produccion sin antes obtener la licencia, la model card completa y evaluaciones de calidad, seguridad y sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 4,5-5,5 GB solo para pesos, mas overhead de activaciones y cache KV (dependiente del contexto, no disponible).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,3-2,8 GB; en 4 bits: aproximadamente 1,2-1,6 GB. Estas cifras son estimaciones basadas en el numero de parametros, no en conversiones publicadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4). Para cuantizacion 4/8 bits, GPUs con 4-6 GB podrian ser suficientes.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y GPUs Apple Silicon con memoria unificada de 8 GB o mas.
- Opciones de despliegue: al estar en safetensors, es compatible con transformers y, si la arquitectura qwen3_5 esta soportada en las librerias de inferencia habituales, con vLLM y TGI. Para llama.cpp/Ollama seria necesaria una conversion a GGUF no publicada en el repositorio.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No hay datos de benchmarks ni especificaciones detalladas del modelo que permitan una comparativa rigurosa. A modo orientativo, se compara con modelos de tamano similar de la familia Qwen y alternativas abiertas de ~2-3 B parametros, indicando solo lo que se conoce publicamente de cada uno:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chefir-1.1-Pro-2301 | ~2,27 B | no disponible | no disponible | Hugging Face (vnillix) |
| Qwen2.5-3B | ~3,1 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun Qwen) | Hugging Face (Qwen) |
| Llama-3.2-3B | ~3,2 B | 128.000 tokens (segun Meta) | Llama 3.2 Community License | Hugging Face (Meta) |
| Gemma-2-2B | ~2,6 B | 8.192 tokens (segun Google) | Gemma Terms of Use | Hugging Face (Google) |

Los datos de los modelos de referencia provienen de documentacion publica conocida; los de Chefir-1.1-Pro-2301 son los unicos verificables en el Hub y carecen de contexto, licencia y benchmarks declarados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluacion de sesgos publicada.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni model card, no es posible estimar su fiabilidad factual.
- Limitaciones de contexto o idioma: no disponible; no se declara ventana de contexto ni idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no esta declarada en el Hub, por lo que no se puede asumir uso comercial permitido. Es imprescindible contactar con el autor o consultar el repositorio antes de cualquier despliegue productivo.
- Linaje incierto: la etiqueta `qwen3_5` sugiere derivacion de Qwen 3.5, pero no se documenta si es un ajuste fino, un merge o un entrenamiento propio; esto afecta a las obligaciones de atribucion y a la compatibilidad de licencias.
- Ausencia de model card: no hay informacion sobre datos de entrenamiento, proceso de alineamiento ni evaluaciones de seguridad.
- Adopcion minima: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Repositorio reciente: creado y actualizado el mismo dia (2026-12-23), sin historial de versiones que permita evaluar su mantenimiento.
- Para produccion: no se recomienda su uso sin una evaluacion propia de calidad, seguridad y cumplimiento legal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vnillix/Chefir-1.1-Pro-2301
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
