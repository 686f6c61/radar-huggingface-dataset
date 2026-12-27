# PurpleYoba/qwen4-35b-a3b-dcf-gsq-rco-q4-k-s

## Resumen

Qwen4 35B A3B DCF · GSQ-RCO Q4_K_S es una combinacion experimental de pesos derivada de la familia Qwen4 (etiqueta `qwen4exp`), publicada por el usuario PurpleYoba. Se construye a partir de dos linajes: la edicion reconstruida de DealignAI sobre pesos de precision completa, fusionada con la actualizacion entrenada de Cyber-Frost 35B, y la cuantizacion mixta GSQ-RCO de ISTA-DASLab en formato Q4_K_S. El resultado es un checkpoint en GGUF listo para llama.cpp con comportamiento "uncensored", es decir, con los rechazos conversacionales de la edicion Cyber-Frost excluidos del merge.

La nomenclatura indica un modelo de arquitectura Mixture-of-Experts con 35B de parametros totales y en torno a 3B activos por token (A3B), aunque el autor no publica verificacion del recuento y advierte explicitamente que no se infieran tamanos de pesos ni de VRAM a partir de esa cifra. El repositorio ocupa 39,3 GB en total; los dos shards obligatorios suman 32.421.294.560 bytes (30,19 GiB).

Su relevancia es acotada y de nicho: es un artefacto de investigacion sobre fusion de ediciones y cuantizacion mixta, con solo comprobaciones de integridad de ficheros y una prueba corta de decodificacion en CPU. No hay benchmarks, no hay evaluacion de tasa de rechazo ni de calidad de razonamiento, y no se ha validado con decodificacion especulativa. La licencia DealignAI Community Model License v0.3 restringe la inferencia alojada por terceros, incluidos demos publicos gratuitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Qwen4, etiqueta `qwen4exp`); detalles finos no disponibles |
| Parametros totales | 35B segun nomenclatura del autor; recuento no verificado (el autor advierte de no inferir tamano de pesos) |
| Parametros activos | ~3B segun nomenclatura (A3B); no verificado |
| Longitud de contexto | No disponible; el autor indica que el contexto maximo usable es desconocido |
| Tipos de cuantizacion | Q4_K_S en la builds principal (asignacion mixta de ISTA: de 123 matrices de expertos, 91 IQ4_XS, 22 Q4_K, 8 de tres bits K, 2 de dos bits K); tensores densos en Q8_0; tabla de embeddings en IQ4_NL (Unsloth); ficheros opcionales en BF16 y F16 |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | `dealignai-community-model-license-v0.3` (campo `other`); upstream Apache 2.0 |
| Formato de pesos | GGUF (shards de llama.cpp); ficheros opcionales `mmproj-BF16.gguf` para vision y drafter MTP/DFlash2 en BF16 |

## Arquitectura y entrenamiento

El modelo es un merge de tres contribuciones: los pesos cuantizados GSQ-RCO de ISTA-DASLab (Qwen4-35B-A3B), la reconstruccion de la edicion de DealignAI sobre pesos de precision completa (DCF) y la actualizacion entrenada de Cyber-Frost 35B. En 45 tensores solapados, los autores proyectaron la actualizacion entrenada fuera de las direcciones de la edicion, de modo que la edicion de rechazo de Cyber-Frost queda excluida. No hubo entrenamiento adicional sobre esta build concreta: es un merge con recuantizacion selectiva.

El reparto de tensores es explicito: se copiaron los 250 tensores densos editados en Q8_0 desde DCF sin un paso de redondeo posterior, y se mantuvieron 661 tensores byte a byte desde el Q4_K_S de ISTA, incluidos los expertos enrutados y la cabeza MTP. El tokenizador y la plantilla de chat tambien proceden de ISTA. Se reutilizo la calibracion GSQ-RCO original sin nueva busqueda sobre DCF. La decodificacion especulativa no esta soportada de forma verificada: hay drafteres opcionales (MTP de Unsloth, DFlash2 de Blackfrost AI), pero el autor no los ha probado con esta build. Tampoco hay datos publicados sobre composicion del dataset de entrenamiento, tokens vistos ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional; la model card declara `conversational` y una plantilla de chat heredada de ISTA.
- Razonamiento y codigo: esperables por su linaje Qwen4, pero sin evaluacion publicada en esta build.
- Capacidad multimodal opcional: los ficheros `mmproj-BF16.gguf` y su alternativa F16 habilitan vision con un runtime compatible.
- Decodificacion especulativa opcional: cabeza MTP embebida y drafteres externos (MTP de Unsloth, DFlash2, Q4_K_M de RadixArk) para runtimes que soporten `qwen4exp`.
- Comportamiento "uncensored": la edicion de rechazo de Cyber-Frost queda excluida del merge, aunque la tasa de rechazo real es desconocida.
- Soporte de tool calling, uso de agentes, capacidades multilingues y modo de pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre fusion de modelos: el modelo sirve para estudiar como se comporta un merge que proyecta la actualizacion entrenada fuera de las direcciones de una edicion, con los 45 tensores solapados como objeto de analisis. Es adecuado porque los autores documentan el procedimiento y las runas de verificacion de hashes.
- Evaluacion de cuantizacion mixta GSQ-RCO: permite comparar la asignacion de ISTA (91 IQ4_XS, 22 Q4_K, 8 de tres bits K, 2 de dos bits K en las matrices de expertos) frente a alternativas uniformes midiendo perplejidad por tensor.
- Pruebas de decodificacion especulativa: valida la compatibilidad de la cabeza MTP embebida y de drafteres externos (MTP de Unsloth, DFlash2) en buildes de llama.cpp con soporte `qwen4exp`. El autor advierte de que no esta probado.
- Experimentos de alineacion y seguridad: analisis de comportamiento de un modelo con los rechazos conversacionales editados, siempre en entorno aislado y con revision humana de las salidas.
- Despliegue local en llama.cpp para pruebas de inferencia en CPU o GPU de gama alta: los shards (30,19 GiB) caben en una GPU de 48 GB o superior y en configuraciones de RAM amplia para servidor local.
- Evaluacion multimodal opcional: con `mmproj-BF16.gguf` y un runtime compatible se pueden probar tareas de vision sin tocar los pesos principales.
- Auditoria de integridad de artefactos: el repositorio incluye `build.json` con hashes SHA-256 de los 911 tensores, los shards y los ficheros auxiliares, util como caso de estudio de trazabilidad de releases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no se conocen tasa de rechazo, uso de herramientas, calidad de razonamiento, throughput, contexto maximo usable ni rendimiento de decodificacion especulativa, y que los resultados publicados de los modelos donantes no demuestran el rendimiento de esta build.

## Requisitos de hardware

- VRAM estimada: los dos shards obligatorios suman 32.421.294.560 bytes (30,19 GiB). El autor pide memoria adicional para contexto y buffers del runtime; no da una cifra cerrada.
- GPU recomendadas: no disponible. Por tamano, cabria en GPU de 48 GB o superiores (A6000, L40S, A100 80 GB, H100) sin garantia de rendimiento documentada.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB con los shards completos; requeriria descarga a RAM del sistema o cuantizacion adicional no disponible en este repo.
- Opciones de despliegue: llama.cpp con soporte `qwen4exp`; el autor ofrece el comando `llama-server -m <shard-00001> --host 127.0.0.1`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: solo consta una prueba breve de decodificacion en CPU con llama.cpp `4066b9d4`, sin especulacion, en la que una continuacion greedy de "The capital of France is" produjo "Paris" en 32 tokens. No hay medidas de velocidad.
- Vision: requiere `mmproj-BF16.gguf` o su alternativa F16; la decodificacion especulativa requiere elegir un unico metodo y un drafter compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| PurpleYoba/qwen4-35b-a3b-dcf-gsq-rco-q4-k-s (esta build) | 35B A3B (no verificado) | No disponible | DealignAI Community v0.3 | GGUF, sin benchmarks |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B A3B (no verificado) | No disponible | No disponible en la informacion | GGUF, donante de 661 tensores |
| PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl (DCF) | 35B A3B (no verificado) | No disponible | No disponible en la informacion | GGUF, donante de los 250 tensores densos |
| DealignAI/Qwen4-35B-A3B-UNCENSORED-GGUF | 35B A3B (no verificado) | No disponible | No disponible en la informacion | GGUF upstream de la edicion |
| Blackfrost-AI/Cyber-Frost-35B | 35B A3B (no verificado) | No disponible | No disponible en la informacion | Base de la actualizacion entrenada |

No hay datos de rendimiento comparado entre estos modelos en la informacion disponible, por lo que no es posible ordenar la comparativa mas alla de la procedencia de cada tensor.

## Limitaciones y advertencias

- Validacion minima: la build solo ha pasado comprobaciones de ficheros y una decodificacion corta en CPU. Su tasa de rechazo, calidad de razonamiento, uso de herramientas, throughput, contexto maximo y decodificacion especulativa son desconocidos.
- Riesgo de salida danina o incorrecta: el autor advierte de que puede generar salidas incorrectas o peligrosas, especialmente relevante al tratarse de una edicion "uncensored". Recomienda revisar los comandos generados antes de ejecutarlos.
- Recuento de parametros no verificado: el nombre indica 35B A3B, pero el propio autor advierte de no inferir tamano de pesos ni VRAM de esa cifra.
- Procedencia y reproducibilidad: el registro de la build se reconstruyo a partir del log de trabajo tras un fallo en la carga inicial; los hashes publicados coinciden con los registrados, pero el proceso no fue lineal.
- Compatibilidad de runtime: requiere una build de llama.cpp con soporte `qwen4exp`. Los drafteres MTP/DFlash2 no se han probado con este modelo.
- Reutilizacion de calibracion: se empleo la calibracion GSQ-RCO de ISTA sin busqueda nueva sobre DCF, por lo que la asignacion de bits por tensor no esta optimizada para esta fusion.
- Datos ausentes: no hay informacion publicada sobre idiomas soportados, sesgos, composicion del dataset de entrenamiento ni contexto maximo.
- Licencia restrictiva: la DealignAI Community Model License v0.3 reserva la inferencia alojada por terceros, incluidos los demos publicos gratuitos. La redistribucion debe conservar la licencia y el registro de release, la licencia upstream Apache 2.0 y la atribucion de DFlash2. El uso comercial esta sujeto a esos terminos, no disponibles en detalle en la informacion proporcionada.
- Este modelo no ha sido producido ni respaldado por los autores upstream (ISTA-DASLab, DealignAI, Blackfrost AI, Unsloth).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-dcf-gsq-rco-q4-k-s
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Reconstruccion DCF: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl
- Edicion original de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Cyber-Frost 35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter DFlash2 de Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Modelo Qwen4-35B-A3B de Unsloth (drafter MTP): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revision concreta de ISTA usada: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/5b8788d17dd22efd7ba0b78c05ac2d02ce35a121
- Utilidades gufo-org (conversion de drafteres): https://huggingface.co/gufo-org
