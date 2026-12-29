# parksy1202/Qwen3.5-4B-distill-ALFWorld

## Resumen

Qwen3.5-4B-distill-ALFWorld es un conjunto de checkpoints experimentales publicados por el usuario parksy1202 sobre el modelo base Qwen/Qwen3.5-4B, destilados específicamente para la tarea ALFWorld (selección de acciones textuales a partir de observaciones en un entorno simulador de agentes embodied). El repositorio no contiene un modelo único, sino múltiples carpetas de checkpoints completos identificadas por experimento y época (por ejemplo, `m10/G-s42/epoch-04`), cada una de aproximadamente 9,10 GB.

El problema que aborda es el de la toma de decisiones secuenciales en texto dentro de ALFWorld: dado un estado y una observación del entorno, el modelo debe emitir la siguiente acción textual válida. Por el tipo de tarea, el interés principal es la investigación en agentes LLM con bucle de planificación de múltiples pasos y evaluación mediante un simulador externo compatible.

La relevancia actual es acotada y de carácter investigador: el repo es reciente (creado el 29 de diciembre de 2026), sin descargas ni "likes" registrados, sin licencia declarada y sin documentación de entrenamiento o benchmarks. El tamaño total del repositorio, 299,6 GB, refleja la acumulación de múltiples checkpoints completos en safetensors y no el tamaño de una única copia desplegable. El pipeline no está declarado y los idiomas y la licencia figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible; el nombre del modelo sugiere 4B parametros, sin confirmacion en la model card |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en precision completa, aprox. 9,10 GB por carpeta) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card remite a un archivo LICENSE del upstream sin especificar su contenido) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. El repositorio es una destilacion y ajuste fino sobre Qwen/Qwen3.5-4B, segun las etiquetas `distillation` y `alfworld` y los campos `base_model:Qwen/Qwen3.5-4B` y `base_model:finetune:Qwen/Qwen3.5-4B`. Se distribuyen checkpoints completos organizados por carpetas con estructura `m10/G-s42/epoch-04`, lo que sugiere al menos configuraciones de entrenamiento (`m10`), semillas o condiciones (`G-s42`) y epocas (`epoch-04`).

No se indica el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card solo advierte de que se trata de checkpoints de investigacion especificos de tarea, que las salidas pueden ser incorrectas y que el formato del prompt y el entorno de evaluacion influyen en los resultados. Tampoco se incluyen los datos de benchmark ni los harness de evaluacion.

## Capacidades

- Seleccion de acciones textuales a partir de observaciones en el entorno ALFWorld.
- Toma de decisiones secuenciales en bucle de multiples pasos, condicionada a un simulador externo compatible.
- Ajuste especifico de tarea sobre un modelo de 4B, orientado a investigacion en agentes.
- Hereda, en principio, las capacidades del modelo base Qwen3.5-4B en generacion de texto, aunque no se documentan en la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo "thinking", vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en agentes embodied textuales: utilizar los checkpoints seleccionados (`m10/G-s42/epoch-04`, etc.) como politica de decision en ALFWorld, integrantes de un bucle que lee la observacion del simulador y emite la siguiente accion textual.
- Evaluacion comparativa de tecnicas de destilacion: las distintas carpetas de checkpoint y epocas permiten comparar curvas de aprendizaje y estabilidad frente al modelo base.
- Estudio de sobreajuste a tarea: comparar el rendimiento de checkpoints fines de epoca frente a epocas tempranas en el mismo simulador.
- Reproducibilidad de experimentos: cada carpeta es un snapshot completo y descargable de forma aislada mediante `allow_patterns`, lo que facilita la replicacion de una configuracion concreta.
- Analisis de fallos en planificacion multi-paso: examinar donde el modelo emite acciones invalidas o no efectivas dentro del entorno.
- Base para ajustes posteriores: emplear un checkpoint como inicializacion para nuevas destilaciones o ajustes en tareas de agentes relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, un checkpoint completo de 9,10 GB sugiere pesos en precision bf16/fp16 de un modelo de aproximadamente 4B parametros; la inferencia en precision completa requeriria del orden de 9-10 GB solo para pesos, mas cache KV y overhead.
- GPU recomendadas: no disponibles. Con el tamano estimado, una GPU con 16-24 GB (por ejemplo, RTX 4090 o A100 40 GB) seria un objetivo razonable, sin confirmacion documentada.
- Cabe en consumer GPU: no disponible de forma explicita; probablemente si con cuantizacion, pero no hay checkpoints cuantizados publicados en el repo.
- Opciones de despliegue: la model card menciona `transformers` y un ejemplo de descarga con `huggingface_hub`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas y no hay GGUF disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-distill-ALFWorld (este) | ~4B (segun nombre del base) | no disponible | no disponible | no disponible | repo HF con checkpoints completos, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B (segun nombre del base) | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |
| Alternativas ALFWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

Alternativas especificas de la misma categoria no disponibles en la informacion proporcionada. La comparativa solo puede establecerse frente al modelo base, sin datos cuantitativos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El ajuste especifico sobre ALFWorld puede degradar capacidades generales del modelo base.
- Riesgo de alucinacion: la propia model card advierte de que las salidas pueden ser incorrectas.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no se declaran.
- Restricciones de licencia: la licencia del repo no esta declarada y la model card remite a un archivo LICENSE del upstream sin detallar su contenido; se debe revisar antes de cualquier uso comercial.
- Sin datos de entrenamiento ni benchmarks: no es posible verificar el rendimiento ni la procedencia de los datos.
- Dependencia del entorno: los resultados dependen del formato del prompt y del simulador de evaluacion; no se incluye harness ni benchmark.
- Repositorio de investigacion: 299,6 GB por la acumulacion de checkpoints completos; 0 descargas y 0 likes, sin mantenimiento documentado.
- Sin pipeline declarado en Hugging Face, lo que impide la carga directa mediante la API de pipelines sin especificar arquitectura y configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/parksy1202/Qwen3.5-4B-distill-ALFWorld
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Archivo de atribucion y modificaciones referenciado: ATTRIBUTION.md en el repositorio
- Archivo de licencia upstream referenciado: LICENSE en el repositorio
