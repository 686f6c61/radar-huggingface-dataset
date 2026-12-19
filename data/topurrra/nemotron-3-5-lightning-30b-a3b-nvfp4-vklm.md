# Topurrra/Nemotron-3.5-Lightning-30B-A3B-NVFP4-VKLM

## Resumen

Nemotron-3.5-Lightning-30B-A3B-NVFP4-VKLM es una conversion comunitaria del checkpoint NVIDIA Nemotron-3.5-Lightning-30B-A3B-NVFP4 al formato `.vklm`, un contenedor propietario del runtime vkllm desarrollado por Topurrra. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de tipo Nemotron H, con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del nombre. La conversion mantiene los pesos NVFP4 originales empaquetados y no incluye adaptadores SoloSpec ni modelo draft externo.

El objetivo de esta publicacion es permitir la ejecucion del modelo en CPU sin GPU NVIDIA ni CUDA, mediante un runtime que interpreta el formato NVFP4 en hardware convencional. La libreria vkllm es experimental y esta en version candidata 1.9.0-rc.1, con soporte para Windows x64, Linux x64 y builds ARM64. El paquete descargable ocupa 18,90 GB, que corresponde unicamente al peso de los pesos; la memoria RAM adicional para contexto, estado recurrente y buffers de trabajo no esta cuantificada.

La relevancia de esta ficha es limitada pero concreta: se trata de una conversion independiente, sin descargas ni valoraciones registradas en Hugging Face en el momento de la consulta, y con paridad de salida, velocidad y memoria pico aun sin verificar frente al modelo original. Es util para quien quiera evaluar el runtime vkllm o ejecutar un MoE de 30B en CPU, pero no debe considerarse una distribucion de referencia de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Nemotron H |
| Parametros totales | 30.000 millones (segun nomenclatura 30B) |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, pesos empaquetados originales de NVIDIA) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | `.vklm` (contenedor v4 con pesos NVFP4 empaquetados) |
| Tamano del paquete | 18,90 GB |
| Libreria de inferencia | vkllm 1.9.0-rc.1 (experimental) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4, revision bee7596271d1495f6992ae224aefde4410e816b8 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Nemotron H de NVIDIA, un transformer con capas de mezcla de expertos y componentes recurrentes, segun se deduce del nombre del tag `nemotron_h` y de la mencion en la model card a "recurrent layers" que permanecen en CPU durante la inferencia. El modelo base emplea cuantizacion NVFP4, un formato de 4 bits con escalas de bloque disenado por NVIDIA para acelerar la inferencia en GPUs Blackwell y posteriores. La conversion a `.vklm` repackea el checkpoint en un contenedor nuevo, cambia el layout de tensores y anade metadatos de runtime propios.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta conversion no documenta innovaciones tecnicas adicionales mas alla del propio formato vkllm. Tampoco se incluye el adaptador SoloSpec ni un modelo draft externo, por lo que no hay decodificacion especulativa configurada en este paquete.

## Capacidades

- Generacion de texto autoregresiva en modo chat y en modo de respuesta unica (flag `-p` con longitud `-n`).
- Conversaciones multi-turno con comandos `/reset` y `/exit` en el cliente de linea de comandos de vkllm.
- Ejecucion en CPU sin GPU NVIDIA ni CUDA, con opcion de descargar la proyeccion final de vocabulario a GPU via Vulkan (`--gpu-head 1`).
- Soporte de arquitectura MoE con capas recurrentes, lo que reduce el coste por token al activar solo una fraccion de los parametros.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no enumera idiomas.

## Casos de uso

- Evaluacion del runtime vkllm en escritorio: un desarrollador puede descargar el paquete de 18,90 GB y lanzar el cliente en Windows o Linux con `--gpu 0` para medir latencia y consumo de RAM en CPU, sin necesidad de GPU NVIDIA. Es el caso de uso principal declarado por el autor.
- Pruebas de inferencia de un MoE de 30B en equipos sin CUDA: al mantener los pesos NVFP4 empaquetados y ejecutar las capas recurrentes, expertos y atencion en CPU, permite validar cargas de trabajo de generacion de texto en portatiles o servidores sin acelerador NVIDIA.
- Prototipado de asistentes conversacionales locales: el cliente incluye modo chat con `/reset` y `/exit`, adecuado para sesiones interactivas de prueba con el modelo antes de integrarlo en una aplicacion mayor.
- Generacion de respuestas puntuales en scripts: el flag `-p "..." -n 80` permite obtener una unica respuesta de longitud acotada, util para pruebas de humo, comparativas de prompts o generacion de texto corto en pipelines de evaluacion.
- Descarga parcial de la proyeccion de vocabulario a GPU: con `--gpu-head 1` se liberan 1,31 GiB de memoria de GPU para los pesos expandidos de la proyeccion final, lo que puede reducir el cuello de botella del sampler en equipos con GPU Vulkan compatible aunque no tengan CUDA.
- Investigacion sobre formatos de cuantizacion de 4 bits: el paquete conserva los pesos NVFP4 originales de NVIDIA, por lo que sirve para estudiar el comportamiento de NVFP4 fuera del ecosistema CUDA y comparar la salida con el checkpoint original cuando se publique una verificacion de paridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la memoria pico, la velocidad y la paridad de salida con el modelo original siguen sin verificar.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el paquete descargable ocupa 18,90 GB y se necesita RAM adicional para contexto, estado recurrente y buffers de trabajo, sin cifra publicada.
- VRAM para el modo `--gpu-head 1`: 1,31 GiB para los pesos expandidos de la proyeccion final de vocabulario, mas memoria de staging y del driver.
- GPU recomendadas: no se especifican; el modo por defecto es CPU y el modo GPU usa Vulkan, no CUDA, por lo que no se requiere una GPU NVIDIA concreta.
- Cabe en GPU de consumo: solo la proyeccion final de vocabulario se descarga a GPU; el resto del modelo permanece en CPU, por lo que no se plantea una ejecucion completa en GPU de consumo con este runtime.
- Opciones de despliegue: vkllm 1.9.0-rc.1 en Windows x64, Linux x64 y builds ARM64 desde GitHub Releases. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.vklm`.
- Latencia y throughput estimados: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Topurrra/Nemotron-3.5-Lightning-30B-A3B-NVFP4-VKLM | 30B totales, ~3B activos | no disponible | `.vklm` (NVFP4) | OpenMDW 1.1 | Conversion comunitaria para vkllm, ejecucion en CPU |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 | 30B totales, ~3B activos | no disponible | safetensors NVFP4 (segun checkpoint original) | OpenMDW 1.1 | Modelo base oficial de NVIDIA, revision bee7596271d1495f6992ae224aefde4410e816b8 |
| Otros MoE de ~30B con ~3B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa mas directa es con el checkpoint original de NVIDIA, del que esta publicacion es una conversion de formato. No se dispone de informacion sobre modelos alternativos de la misma categoria y tamano para establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Conversion comunitaria e independiente: no es una distribucion oficial de NVIDIA; el conversor repackea el checkpoint y modifica el layout de tensores y los metadatos de runtime, por lo que puede introducir diferencias respecto al original.
- Paridad de salida no verificada: la model card declara explicitamente que la paridad con el modelo original, la memoria pico y la velocidad siguen sin comprobar.
- Runtime experimental: vkllm 1.9.0-rc.1 es una version candidata y el soporte de la arquitectura Lightning esta marcado como experimental.
- Sin adaptador SoloSpec ni modelo draft: no hay decodificacion especulativa configurada, lo que limita el throughput en comparacion con despliegues que si la habilitan.
- Requisitos de memoria no cuantificados: los 18,90 GB son solo el tamano de descarga; la RAM necesaria para contexto, estado recurrente y buffers de trabajo no esta publicada.
- Idiomas no documentados: la model card no enumera idiomas soportados, por lo que no se puede asumir cobertura multilingue.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares para esta conversion.
- Restricciones de licencia: OpenMDW 1.1 con avisos de NVIDIA; deben revisarse los terminos del archivo LICENSE antes de uso comercial.
- Sesgos y riesgo de alucinacion: no documentados en la informacion proporcionada; al ser un modelo de 30B con 3B activos, cabe esperar el comportamiento tipico de un MoE de ese tamano, pero no hay datos especificos.
- Sin descargas ni valoraciones registradas en Hugging Face en el momento de la consulta, lo que reduce la evidencia comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Topurrra/Nemotron-3.5-Lightning-30B-A3B-NVFP4-VKLM
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Revision del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/tree/bee7596271d1495f6992ae224aefde4410e816b8
- Repositorio vkllm: https://github.com/Topurrra/vkllm
- Releases de vkllm: https://github.com/Topurrra/vkllm/releases/tag/v1.9.0-rc.1
- Guia de Nemotron Lightning en vkllm: https://github.com/Topurrra/vkllm/blob/v1.9.0-rc.1/docs/NEMOTRON_LIGHTNING.md
- Binario Windows x64: https://github.com/Topurrra/vkllm/releases/download/v1.9.0-rc.1/vkllm-windows-x64.exe
- Binario Linux x64: https://github.com/Topurrra/vkllm/releases/download/v1.9.0-rc.1/vkllm-linux-x64
