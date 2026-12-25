# semihbceylan/SBC-Bilge-9B-Instruct-MLX-2bit

## Resumen

SBC-Bilge-9B-Instruct-MLX-2bit es una cuantizacion a 2 bits en formato MLX del modelo de chat en turco SBC-Bilge-9B-Instruct, a su vez ajustado a partir de Bilge-9B-Base, desarrollado por TUBITAK BILGEM. El objetivo concreto de esta variante es ofrecer una version que quepa en la memoria de dispositivos Apple con poca RAM, donde la version de 3 bits (4,2 GB) no entra. El autor la publica como trabajo comunitario independiente, sin vinculo ni aprobacion de TUBITAK BILGEM.

El repositorio ocupa 3,7 GB y, segun la model card, en un Mac consume como maximo unos 4,4 GB de memoria en conversaciones cortas, con una velocidad aproximada de 27 tokens por segundo en un chip M4. La contrapartida es una perdida de calidad alta: el propio autor documenta errores en aritmetica simple (120 - 35 + 18 resuelto como 113 en lugar de 103) y recomienda usar la version de 3 bits o el GGUF Q4_K_M si la memoria lo permite. La perplejidad medida sobre texto de Wikipedia en turco es de 19,41 frente a 17,76 de la version de 3 bits.

El modelo esta orientado exclusivamente al turco, se distribuye bajo la licencia bilge-community-1.0 con una politica de uso aceptable asociada y se ejecuta mediante la libreria mlx-lm de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun los tags del repositorio); detalles de capas y atencion no disponibles |
| Parametros totales | 9B nominales segun el nombre del modelo; recuento no verificado y no disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2 bits mixta: pesos en 2 bits, un subconjunto de capas sensibles y la capa de salida en 6 bits (esquema `mixed_2_6`, tamano de grupo 64) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License) mas Acceptable Use Policy |
| Formato de pesos | MLX (safetensors), libreria mlx |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Bilge-9B-Base ni de su ajuste instruct SBC-Bilge-9B-Instruct: no se especifican numero de capas, dimensiones, mecanismo de atencion ni datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO). Los tags del repositorio apuntan a la familia Qwen3, pero no hay confirmacion tecnica en la model card.

Lo que si se documenta es el proceso de cuantizacion de esta variante: los pesos se cuantizan a 2 bits con excepciones en 6 bits para capas sensibles y la capa de salida, con un tamano de grupo de 64. El redondeo se pondera mediante una imatrix calculada sobre texto de Wikipedia en turco, lo que sesga la preservacion de precision hacia la distribucion linguistica del turco. El resultado es un fichero MLX estandar de 3,7 GB, disenado para caber en Apple Silicon con memoria limitada.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco, con formato instruct/chat.
- Razonamiento basico y matematicas simples, aunque con fiabilidad reducida en esta cuantizacion: la model card documenta fallos en operaciones aritmeticas elementales.
- Capacidad multilingue limitada al turco; no se declara soporte de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- Ejecucion local en dispositivos Apple mediante mlx-lm, incluida la interfaz de chat por linea de comandos.

## Casos de uso

- Chat local en Mac con poca RAM: el modelo permite mantener conversaciones en turco en equipos Apple donde la version de 3 bits no cabe en memoria, con un consumo maximo observado de unos 4,4 GB y unos 27 tokens por segundo en un M4.
- Prototipado rapido de asistentes en turco: util para probar flujos conversacionales o prompts en turco sin depender de servicios en la nube, aceptando la perdida de calidad a cambio de la ligereza.
- Pruebas de concepto de despliegue MLX: sirve para validar pipelines con mlx-lm y el comando de chat antes de pasar a una cuantizacion de mayor precision.
- Generacion de texto creativo o borradores en turco en entornos sin conexion, donde la precision factual no es critica.
- Evaluacion comparativa de cuantizaciones: este repositorio y su version de 3 bits permiten medir el impacto de bajar de 3 a 2 bits en perplejidad (17,76 frente a 19,41) y en tareas concretas.
- Educacion y experimentacion con cuantizacion mixta e imatrix: el esquema `mixed_2_6` con grupo 64 y la ponderacion por imatrix en turco son un ejemplo documentado de tecnica de compresion aplicada a un modelo de 9B.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la perplejidad sobre texto de Wikipedia en turco:

| Version | Tamano | Perplejidad (menor es mejor) |
|---|---|---|
| MLX 3-bit | 4,2 GB | 17,76 |
| MLX 2-bit (este repositorio) | 3,7 GB | 19,41 |

La model card advierte de que estos valores no son directamente comparables con los del repositorio GGUF. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio pesa 3,7 GB; en Mac, la model card reporta un uso maximo de aproximadamente 4,4 GB en conversaciones cortas.
- GPU recomendadas: hardware Apple Silicon (la model card cita un M4 con unos 27 tokens por segundo); no se documentan GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con al menos unos 5 GB de memoria unificada disponible; no se indica compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: mlx-lm (`pip install mlx-lm` y `mlx_lm.chat --model semihbceylan/SBC-Bilge-9B-Instruct-MLX-2bit`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: aproximadamente 27 tokens por segundo en un M4 Mac, segun la model card.
- iPhone: la model card indica que esta version aun no se ha probado en iPhone.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SBC-Bilge-9B-Instruct-MLX-2bit (este) | 9B nominales (no verificado) | No disponible | Perplejidad 19,41 en Wikipedia turca | bilge-community-1.0 | MLX, 3,7 GB |
| SBC-Bilge-9B-Instruct-MLX-3bit | 9B nominales (no verificado) | No disponible | Perplejidad 17,76 en Wikipedia turca | bilge-community-1.0 | MLX, 4,2 GB |
| SBC-Bilge-9B-Instruct-GGUF (Q4_K_M) | 9B nominales (no verificado) | No disponible | No comparable directamente segun la model card | bilge-community-1.0 | GGUF |
| Bilge-9B-Base (TUBITAK BILGEM) | 9B nominales | No disponible | No disponible | No disponible en la informacion proporcionada | Modelo base original |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Perdida de calidad alta reconocida por el autor: la cuantizacion a 2 bits provoca errores en aritmetica simple, como resolver 120 - 35 + 18 como 113 en lugar de 103.
- Perplejidad de 19,41 frente a 17,76 de la version de 3 bits sobre Wikipedia turca; el autor recomienda usar la version de 3 bits o el GGUF Q4_K_M si la memoria lo permite.
- Riesgo de alucinacion incrementado por la cuantizacion agresiva; no se han publicado evaluaciones de fidelidad factual.
- Cobertura linguistica limitada al turco; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas.
- Licencia bilge-community-1.0 con Acceptable Use Policy: es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial o redistribucion.
- Trabajo comunitario independiente: no esta afiliado ni respaldado por TUBITAK BILGEM.
- Sin probar en iPhone segun la model card.
- Compatibilidad restringida al ecosistema MLX de Apple; no hay pesos GGUF ni safetensors estandar para otros runtimes en este repositorio.
- Sin datos publicados de tool calling, agentes ni contexto largo; no debe asumirse su funcionamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-MLX-2bit
- Modelo base del ajuste instruct: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct
- Version MLX 3-bit: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-MLX-3bit
- Version GGUF Q4_K_M: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF
- Bilge-9B-Base (TUBITAK BILGEM): https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
