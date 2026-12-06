# Quat3rnion/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es un repositorio reservado por el usuario Quat3rnion para alojar futuras cuantizaciones en formato Basalt del modelo Qwen4-35B-A3B en su variante "abliterated" (con los mecanismos de rechazo suavizados o eliminados). El modelo base original es Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. La variante intermedia es Quat3rnion/Qwen4-35B-A3B-BF16-abliterated, que constituye la fuente prevista de los pesos.

Es importante subrayar que, en el momento de redactar esta ficha, el repositorio no contiene pesos del modelo. La model card indica explicitamente que el trabajo de cuantizacion Basalt esta programado despues del lanzamiento de la version nativa Strata, y que solo se publicaran builds que superen las comprobaciones estructurales y de ejecucion en tiempo de inferencia. Por tanto, se trata de un placeholder de publicacion, no de un artefacto listo para usar.

La relevancia de este repositorio es, por ahora, prospectiva: documenta la intencion de ofrecer una cuantizacion Basalt del modelo abliterated, lo que interesara a quienes experimentan con variantes sin censura sobre arquitecturas MoE de Qwen. Cualquier dato de rendimiento, contexto o capacidades debe referenciarse al modelo base Qwen4-35B-A3B, ya que no se aportan mediciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun tags del repositorio; detalles de capas no disponibles |
| Parametros totales | 35B (deducido de la nomenclatura "35B") |
| Parametros activos | 3B (deducido de la nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Basalt (formato propio); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (formato propio del autor); pesos no publicados aun |
| Modelo base | Quat3rnion/Qwen4-35B-A3B-BF16-abliterated (derivado de Qwen/Qwen4-35B-A3B) |
| Libreria | basalt |
| Estado del repositorio | Reservado; sin pesos disponibles |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original, que por la nomenclatura corresponde a un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. No se dispone de informacion detallada sobre el numero de capas, dimension del modelo, numero de expertos, atencion (completa o lineal) ni estrategia de enrutamiento en la informacion proporcionada.

El proceso de "abliteration" aplicado en la variante BF16 intermedia consiste en una edicion de pesos orientada a reducir o eliminar los comportamientos de rechazo aprendidos durante el alineamiento. Segun la model card, esta edicion se realizo con la herramienta Model Brewery del mismo autor. No se especifican los datos de entrenamiento originales de Qwen4-35B-A3B (numero de tokens, composicion del corpus, fases de RLHF/DPO) ni los detalles tecnicos del proceso de abliteration (direcciones de rechazo, capas afectadas, intensidad). La cuantizacion Basalt no es un merge y, segun el autor, no cuantiza directamente el checkpoint original, sino que parte de la variante BF16 editada.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la informacion disponible.
- Capacidades multilingues: no disponibles; el modelo base Qwen suele ser multilingue, pero no se confirma para esta variante.
- Comportamiento sin censura: la abliteration busca reducir los rechazos del modelo alineado, lo que puede permitir respuestas a solicitudes que el modelo original declinaria.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Estado actual: el repositorio no contiene pesos, por lo que ninguna de estas capacidades es verificable en esta build.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: la variante abliterated permite estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo, comparando respuestas con la version original de Qwen4-35B-A3B. Requiere esperar a la publicacion de pesos.
- Evaluacion de tecnicas de cuantizacion: el formato Basalt, al ser propio del autor, puede emplearse para analizar compromisos entre tamano, velocidad y fidelidad respecto al checkpoint BF16, una vez disponibles los builds.
- Experimentacion con arquitecturas MoE en hardware limitado: con 3.000 millones de parametros activos, una cuantizacion agresiva podria permitir probar el modelo en GPUs de consumo, aunque no se confirman niveles ni requisitos.
- Desarrollo de pipelines de generacion de texto sin restricciones de contenido: para casos donde el modelo alineado resulta demasiado restrictivo en tareas legitimas (por ejemplo, redaccion de ficcion o simulacion de dialogos adversarios), sujeto a las advertencias eticas y legales.
- Benchmarking comparativo de variantes abliterated: util para estudiar la degradacion de capacidades (matematicas, codigo, seguimiento de instrucciones) tras la edicion de pesos.
- Reproducibilidad de builds: dado que el autor solo publica builds que pasan comprobaciones estructurales y de runtime, el repositorio puede servir como referencia de un proceso de publicacion con validacion previa, aunque hoy no haya artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni mediciones propias, y la model card no incluye tablas de MMLU, HumanEval, GSM8K ni similares. Cualquier cifra del modelo base Qwen4-35B-A3B deberia consultarse en su repositorio oficial, no en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible, al no existir pesos ni niveles de cuantizacion publicados. Como referencia teorica, un modelo de 35B en BF16 requiere aproximadamente 70 GB solo para pesos; una cuantizacion de 4 bits rondaria los 18-20 GB, pero esto es una estimacion generica no confirmada para Basalt.
- GPU recomendadas: no disponible. Para el modelo base en BF16 se requeririan GPUs de 80 GB (A100, H100) o multi-GPU; para cuantizaciones de 4 bits podria bastar una RTX 4090 (24 GB), sin confirmacion.
- Cabe en GPU de consumo: no confirmado; depende de los niveles Basalt que se publiquen.
- Opciones de despliegue: la libreria indicada es basalt; no se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI. Existen repositorios separados en GGUF y Strata del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Basalt | 35B | 3B | no disponible | Apache 2.0 | Sin pesos publicados |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | no disponible | no disponible | Modelo base de referencia |
| Qwen4-35B-A3B-BF16-abliterated | 35B | 3B | no disponible | no disponible | Variante intermedia editada |
| Qwen4-35B-A3B-abliterated-GGUF | 35B | 3B | no disponible | no disponible | Release separada en GGUF |

La comparativa se limita a las variantes del mismo linaje porque no se dispone de datos de rendimiento que permitan contrastar con modelos de otros fabricantes. No disponible informacion sobre alternativas de la misma categoria con mediciones verificables.

## Limitaciones y advertencias

- Repositorio vacio: no contiene pesos; no es usable para inferencia en el momento de esta ficha.
- Fecha de disponibilidad incierta: el trabajo Basalt esta programado despues del lanzamiento de Strata, sin plazo publicado.
- Abliteration: la eliminacion de mecanismos de rechazo puede aumentar la probabilidad de contenido danino, sesgado o inseguro; requiere filtros y supervision adicionales en produccion.
- Alucinacion: no hay datos especificos, pero es un riesgo inherente a los modelos generativos; la edicion de pesos podria alterar la calibracion del modelo base.
- Idiomas y contexto: no confirmados; no debe asumirse el comportamiento del modelo original sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe evaluar el cumplimiento de las condiciones del modelo base y de las normativas aplicables al contenido generado.
- Formato propietario: Basalt no es un estandar abierto conocido; la portabilidad a otros runtimes no esta garantizada.
- Sin benchmarks ni validacion externa: no hay evidencia publica de calidad, por lo que no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base intermedio (BF16 abliterated): https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GGUF: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF
- Release Strata: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Strata
- Herramienta Model Brewery: https://github.com/Quat3rnion/model-brewery
