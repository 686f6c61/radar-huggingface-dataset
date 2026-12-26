# RepublicOfKorokke/MiniCPM5-15B-A2.5B-oQ4e-fp16

## Resumen

MiniCPM5-15B-A2.5B-oQ4e-fp16 es una version cuantizada del modelo MiniCPM5-15B-A2.5B, preparada por el usuario RepublicOfKorokke para su ejecucion con la libreria MLX de Apple (pensada para chips Apple Silicon). El modelo base es una arquitectura MoE (Mixture of Experts) de 15.003 millones de parametros logicos, con una parte activa de aproximadamente 2,5B segun indica el nombre del checkpoint.

La version publicada aplica una cuantizacion de precision mixta con la herramienta oQ (oMLX v0.8.7, proyecto jundot/omlx), combinando capas en 4, 6 y 8 bits y un pequeno residuo en FP16. El resultado es un checkpoint de 8,395 GiB (9.014 GB) con una media efectiva de 4,807 bits por peso, lo que reduce de forma notable el espacio de almacenamiento respecto al modelo en precision completa.

Su relevancia es practica: permite ejecutar un modelo MoE de 15B en equipos con memoria unificada limitada, especialmente Mac con Apple Silicon, manteniendo una porcion mayoritaria de los pesos en 4 bits pero preservando ciertas capas en 6 y 8 bits para limitar la perdida de calidad. La informacion publicada por el autor es escasa en lo relativo a licencia, idiomas y capacidades, por lo que varios apartados de esta ficha quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformador con mezcla de expertos, tag minicpm5_moe) |
| Parametros totales | 15.003B (pesos logicos, segun la model card) |
| Parametros activos | Aproximadamente 2.5B (inferido del nombre del checkpoint; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 4-bit grupo 64 (90,582%), 6-bit grupo 64 (3,718%), 8-bit grupo 64 (5,640%) y FP16 (0,060%); media efectiva 4,807 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (tags: mlx, safetensors, quantized, 4-bit) |

## Arquitectura y entrenamiento

El checkpoint deriva de MiniCPM5-15B-A2.5B, un modelo de tipo Mixture of Experts identificado en los tags con la etiqueta minicpm5_moe. La model card solo documenta el proceso de cuantizacion, no los detalles de arquitectura interna (numero de capas, dimension oculta, numero de expertos, funcion de activacion ni mecanismo de atencion), ni los datos de entrenamiento, numero de tokens, composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica documentada es la cuantizacion de precision mixta realizada con oQ (oMLX v0.8.7). La mayoria de los pesos logicos (13.590B, 90,582%) se almacenan en affine 4-bit con grupo de 64, mientras que 0.558B (3,718%) se conservan en 6-bit y 0.846B (5,640%) en 8-bit; 0.009B (0,060%) permanecen en FP16. Esta distribucion busca reducir el coste en memoria manteniendo en mayor precision las capas mas sensibles, con un almacenamiento total de 8.395 GiB (9.014 GB) y una media efectiva de 4,807 bits por peso.

## Capacidades

- Generacion de texto: capacidad basica esperada de un modelo causal de lenguaje, aunque no confirmada en la informacion disponible.
- Razonamiento y matematicas: no disponible (no hay documentacion de la model card).
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se indican idiomas soportados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion optimizada en Apple Silicon mediante MLX: si, confirmado por la libreria y las etiquetas del repositorio.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint esta empaquetado en MLX safetensors y ocupa 8,395 GiB, por lo que puede cargarse en memoria unificada de equipos Mac con 16 GB o mas para ejecutar un modelo MoE de 15B en local.
- Prototipado de aplicaciones de lenguaje en entornos de desarrollo de Apple: usar MLX permite integrar el modelo en scripts Python o Swift sin depender de CUDA ni de infraestructura en la nube.
- Evaluacion comparativa de cuantizacion: al disponer de una distribucion de bits documentada (4/6/8/FP16), sirve como punto de partida para medir la degradacion de calidad frente al modelo en precision completa en tareas de generacion de texto.
- Despliegue en portatiles con recursos limitados: al estar la mayoria de los pesos en 4 bits, el consumo de memoria es compatible con equipos de gama de consumo, lo que facilita pruebas offline y demostraciones.
- Investigacion sobre modelos MoE cuantizados: el checkpoint permite estudiar el comportamiento de una mezcla de expertos con precision heterogenea, analizando que componentes conservan mayor precision y como afecta a la salida.
- Uso en pipelines de generacion de texto autoalojados: para equipos con memoria unificada suficiente, puede integrarse como servidor local de generacion de texto evitando el envio de datos a terceros, siempre que se verifiquen previamente la licencia y las capacidades reales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 8,395 GiB solo para los pesos del checkpoint; hay que anadir la memoria del contexto y de las estructuras intermedias, no cuantificada en la informacion disponible.
- GPU recomendadas: no disponible. El formato es MLX, disenado para Apple Silicon (series M), no para GPU NVIDIA.
- Compatibilidad con GPU de consumo: cabe en equipos Mac con memoria unificada de 16 GB o superior, segun el tamano del checkpoint; en GPU NVIDIA el uso de MLX no esta soportado de forma nativa.
- Opciones de despliegue: MLX (libreria indicada en el repositorio) y las herramientas del ecosistema oMLX/oQ para carga de modelos cuantizados; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-oQ4e-fp16 (este checkpoint) | 15.003B totales, ~2.5B activos | no disponible | no disponible | no disponible | Hugging Face, MLX |
| MiniCPM5-15B-A2.5B (modelo base) | 15B totales, ~2.5B activos | no disponible | no disponible | no disponible | no verificada en la informacion disponible |
| Otros modelos MoE de ~15B cuantizados a 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre el proceso de entrenamiento ni sobre evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado; la cuantizacion agresiva a 4 bits en el 90,582% de los pesos puede incrementar la degradacion de calidad respecto al modelo original, aunque no hay mediciones publicadas.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no esta indicada en la informacion disponible, por lo que debe verificarse antes de cualquier uso en produccion.
- Advertencia sobre el recuento de parametros: los 15.003B corresponden a pesos logicos de la model card; el alcance del recuento de parametros no esta verificado y el tamano de pesos o la VRAM no deben inferirse solo a partir de esa cifra.
- Repositorio con 0 descargas y 0 likes: es un checkpoint recien publicado por un usuario individual, sin validacion comunitaria ni evaluaciones independientes.
- La cuantizacion es especifica para MLX; no es directamente portable a otros runtimes sin reconversion.

## Enlaces

- Hugging Face: https://huggingface.co/RepublicOfKorokke/MiniCPM5-15B-A2.5B-oQ4e-fp16
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
