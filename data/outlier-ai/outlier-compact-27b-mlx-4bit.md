# Outlier-Ai/Outlier-Compact-27B-MLX-4bit

## Resumen

Outlier-Compact-27B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.6-27B, publicada por Outlier-Ai en formato MLX para su ejecucion en Apple Silicon (M1, M2, M3, M4). El modelo cuenta con 26.895.998.464 parametros totales (segun los safetensors del repositorio) y un tamano de repositorio de 15,2 GB, lo que lo situa en la gama de modelos densos de ~27B optimizados para inferencia local en macOS.

La relevancia de esta ficha es limitada por su propio estado: el autor la marca explicitamente como "deprecated" y "superseded". Se trata de un artefacto de investigacion de una linea anterior de Outlier, no del producto recomendado actualmente. La model card indica que no se distribuye en la aplicacion Outlier y que los numeros internos citados no provienen de sus pruebas de release. El modelo base es Qwen3.6-27B, del que hereda la arquitectura transformer y el soporte multilingue en 15 idiomas.

Para desarrolladores e investigadores, este checkpoint resulta util unicamente como referencia historica o para reproducibilidad de experimentos. Para uso en produccion, el propio autor redirige a las versiones vigentes (Nano 4B, Core 27B, Vision 35B-A3B). La licencia es Apache 2.0, lo que permite uso comercial, pero la falta de benchmarks verificados y su condicion de artefacto de investigacion desaconsejan su adopcion en entornos productivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.6-27B); no se detalla en la model card |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit); tamano de repo 15,2 GB |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo unico documentado es que se trata de una cuantizacion en 4 bits del modelo base Qwen/Qwen3.6-27B, realizada con la libreria MLX de Apple para su ejecucion en hardware Apple Silicon. El tag `qwen3_5` en los metadatos sugiere una variante de la familia Qwen 3.5/3.6, pero no se especifica la innovacion tecnica concreta.

El autor advierte que este repositorio es un artefacto de investigacion que "puede contener adaptadores experimentales, overlays o variantes de cuantizacion que no llegaron al producto final", y que cualquier afirmacion tecnica de revisiones anteriores de la model card debe considerarse provisional. No se dispone de informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Soporte multilingue en 15 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Inferencia local y offline en Apple Silicon (M1, M2, M3, M4) mediante MLX.
- Ejecucion on-device sin conexion a red.
- Capacidades de razonamiento y codigo: no documentadas explicitamente en la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado local en macOS: desarrolladores que quieran experimentar con un modelo de ~27B cuantizado en 4 bits en un Mac con Apple Silicon, sin depender de servicios en la nube, pueden cargar este checkpoint con MLX para pruebas de concepto.
- Reproducibilidad de experimentos: investigadores que necesiten reproducir resultados de la linea anterior de Outlier pueden usar este artefacto como referencia historica, tal y como indica el autor.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de la cuantizacion 4-bit MLX frente al modelo base Qwen3.6-27B en tareas de generacion de texto.
- Procesamiento de texto multilingue offline: al soportar 15 idiomas, puede emplearse en entornos sin conectividad para tareas de traduccion o resumen en esos idiomas, siempre con validacion previa.
- Educacion y formacion: sirve como ejemplo practico de despliegue de modelos cuantizados en Apple Silicon para cursos o talleres sobre IA local.
- Base para fine-tuning experimental: al ser Apache 2.0 y estar en safetensors, puede servir como punto de partida para adaptaciones experimentales, aunque el autor desaconseja su uso productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los numeros citados en revisiones anteriores eran de experimentos internos y no de pruebas de release, y no se incluyen tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio pesa 15,2 GB en 4-bit, por lo que se necesita al menos ~16 GB de memoria unificada para cargar los pesos, mas overhead para el contexto y el runtime de MLX.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4), segun los tags del modelo. No esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer hardware: si, en Macs con 16 GB o mas de memoria unificada; se recomienda 24 GB o 32 GB para contextos largos.
- Opciones de despliegue: libreria MLX de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato MLX no es compatible directamente con ellos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Outlier-Compact-27B-MLX-4bit | ~26,9B | no disponible | MLX 4-bit | Apache 2.0 | Deprecated (artefacto de investigacion) |
| Outlier-Core-27B-MLX-4bit | no disponible | no disponible | MLX 4-bit | no disponible | Tier por defecto actual |
| Outlier-Quick-26B-MLX-4bit | no disponible | no disponible | MLX 4-bit | no disponible | Distribuido en la app |
| Qwen/Qwen3.6-27B (base) | ~27B | no disponible | safetensors | no disponible | Modelo base original |

La comparativa se limita a los modelos de la misma familia Outlier y al modelo base, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros autores. El propio autor recomienda migrar a Outlier-Core-27B como tier por defecto.

## Limitaciones y advertencias

- Modelo marcado como "deprecated" y "superseded" por el propio autor: no es la descarga recomendada ni se distribuye en la aplicacion Outlier.
- Artefacto de investigacion: puede contener adaptadores u overlays experimentales no validados en produccion.
- Sin benchmarks verificados: los numeros de revisiones anteriores eran de experimentos internos, no de pruebas de release.
- Solo para Apple Silicon: el formato MLX no es portable a GPU NVIDIA/AMD ni a la mayoria de frameworks de servidor.
- Contexto maximo no documentado: riesgo de comportamientos inesperados en conversaciones largas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe validarse en cualquier uso real.
- Sesgos: no documentados; al heredar el modelo base Qwen3.6-27B, podria arrastrar sesgos de sus datos de entrenamiento, no especificados.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validacion y el estado deprecated desaconsejan su uso en produccion.
- La model card incluye enlaces promocionales y de afiliacion (outlier.host, oferta de Black Friday) que no deben interpretarse como recomendacion tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Compact-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Tier actual Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Tier actual Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Tier multimodal Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B MLX: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B MLX: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del autor: https://outlier.host/
- Los resultados de busqueda web sobre outlier.ai y outlier.org corresponden a entidades distintas (red de expertos y plataforma educativa) y no estan relacionados con este modelo.
