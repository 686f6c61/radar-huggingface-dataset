# sebast242/Qwen4-35b-ud-iq4_xs_Looped

## Resumen

Qwen4-35b-ud-iq4_xs_Looped es un paquete de inferencia local para Windows publicado por el usuario sebast242, que combina la cuantizacion UD-IQ4_XS de los pesos del modelo Qwen4-35B-A3B (desarrollado por Qwen y cuantizado por Unsloth) con un adaptador de bucle denominado Strata Loop. El adaptador ejecuta el modelo en tres pasadas recurrentes cuando el razonamiento esta activado y en una sola pasada cuando esta desactivado. El kit no es un modelo nuevo en sentido estricto: es una distribucion empaquetada con instalador, motor CUDA y perfil de servidor listo para usarse con el cliente ShaetherLm o cualquier cliente compatible con la API local.

Su relevancia radica en que permite ejecutar un modelo de unos 35.000 millones de parametros totales con arquitectura MoE en una GPU de consumo como la RTX 5070 Ti de 16 GB de VRAM, gracias a la cuantizacion IQ4_XS (pesos de 32,0 GB / 29,8 GiB en dos shards GGUF), al uso de un motor CUDA específico y a la ventana de contexto configurable hasta 133K tokens segun la configuracion del mantenedor. El autor reporta aproximadamente 60 tokens por segundo en una ejecucion de tres pasadas en su hardware de referencia.

El repositorio de Hugging Face enlaza los pesos originales cuantizados y un adaptador alojado en el espacio strata-engine, pero el componente operativo principal (instalador, motor y cliente) se distribuye fuera de Hugging Face, en las releases de GitHub de ShaetherLm y Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base Qwen4-35B-A3B; con adaptador Strata Loop de 3 pasadas recurrentes |
| Parametros totales | 35.000 millones (segun nombre del modelo base) |
| Parametros activos | 3.000 millones (indicado por el sufijo A3B en el modelo base) |
| Longitud de contexto | 133K tokens en la configuracion actual del mantenedor; perfil inicial del kit v1.0 de 121.856 tokens (119K); ajustable mediante START-OPTIONS.cmd |
| Tipos de cuantizacion | UD-IQ4_XS (GGUF, 2 shards, 32,0 GB / 29,8 GiB totales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y adaptador Loop); MIT (Strata); proprietary freeware (cliente ShaetherLm) |
| Formato de pesos | GGUF (shards IQ4_XS); adaptador Loop en safetensors (`Qwen4-35B-A3B-Loop.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El kit anade sobre los pesos cuantizados un adaptador `Qwen4-35B-A3B-Loop.safetensors` que implementa un mecanismo de bucle recurrente: con el razonamiento activado se realizan tres pasadas sobre la secuencia antes de producir la respuesta; con el razonamiento desactivado se ejecuta una sola pasada. El numero de pasadas es configurable (1, 2 o 3) desde `START-OPTIONS.cmd`, junto con el presupuesto de razonamiento, el presupuesto de respuesta, las reservas de memoria y la ventana de contexto.

Los pesos proceden de la cuantizacion UD-IQ4_XS de Unsloth, fijada en la revision `85a51187d937d87d799be9a10fa30732ee31432c`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo etapas de RLHF o DPO. El adaptador Loop se publica bajo Apache 2.0 y el motor Strata bajo MIT; el kit verifica tamanos y hashes SHA-256 tanto del instalador (46.960 bytes, SHA-256 `8e19d222381726d96b7aba277053bcff1e03b80535da6ae8f22be06b6ff5ddeb`) como de cada componente descargado.

## Capacidades

- Generacion de texto en ingles y otros idiomas segun el modelo base (los idiomas soportados no estan detallados en la informacion disponible).
- Razonamiento con etiquetas think en modo de tres pasadas recurrentes; el modo sin razonamiento ejecuta una sola pasada para reducir latencia.
- Presupuestos configurables de respuesta y de razonamiento desde el lanzador del kit.
- Integracion con clientes compatibles con la API local a traves de `http://127.0.0.1:8185/v1` usando el identificador `qwen4-35b-a3b-ud-iq4_xs`.
- Ejecucion local en Windows de 64 bits con GPU NVIDIA y controlador compatible con CUDA 13.
- Perfil de servidor generado automaticamente (`qwen4-iq4-xs-loop.json`) y parseo por el cliente ShaetherLm 1.7.0.
- No se ha documentado en el material disponible soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Razonamiento de multiples pasos con contexto largo: el adaptador Loop en tres pasadas refuerza tareas de razonamiento encadenado, y la ventana de hasta 133K tokens permite alimentar documentos completos en un solo prompt sin trocear el contexto.
- Asistente local de escritorio en Windows: mediante ShaetherLm o cualquier cliente compatible con la API local en `127.0.0.1:8185` se puede usar el modelo como asistente de codigo o redaccion sin acceder a la nube, con cuantizacion IQ4_XS apta para 16 GB de VRAM.
- Procesamiento de informes extensos: con la ventana configurable a 133K tokens se pueden analizar contratos, logs o informes largos en una sola inferencia, manteniendo el razonamiento en tres pasadas para respuestas justificadas.
- Base para aplicaciones multi-paso con razonamiento explicito: el control de las pasadas (1, 2 o 3) y del presupuesto de razonamiento permite ajustar el coste de latencia por caso de uso, activando bucles solo cuando la tarea lo requiere.
- Entorno de pruebas para comparar inferencia cuantizada vs. adaptador de bucle: el kit expone el menu de configuracion de pasadas, lo que permite evaluar el efecto del bucle sobre la calidad de la respuesta con un mismo servidor y los mismos pesos base.
- Sitio de demostracion y pruebas: el repositorio enlaza un Space de Hugging Face de ShaetherLm y una captura de pantalla del console de Strata ejecutando el kit, util para verificar el despliegue antes de instalarlo localmente.
- Reutilizacion de pesos ya descargados: si ya se dispone de los dos shards GGUF originales, se pueden reutilizar con `.\INSTALL.cmd -GGUFDirectory`, evitando descargar de nuevo los 32 GB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una observacion local de velocidad de generacion de aproximadamente 60 tokens por segundo en una ejecucion de tres pasadas sobre una RTX 5070 Ti de 16 GB, con 32 GB de RAM y SSD. No hay datos de MMLU, HumanEval, GSM8K ni comparativas estandarizadas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 32 GB en disco por los dos shards IQ4_XS (29,8 GiB); en GPU se recomienda al menos 16 GB de VRAM para la ventana configurada de 133K segun la configuracion del mantenedor, o menos si se reduce el contexto.
- GPU recomendada por el autor: NVIDIA GeForce RTX 5070 Ti de 16 GB como configuracion de referencia; tambien requiere controlador CUDA 13 compatible.
- GPU de consumo: cabe en la RTX 5070 Ti y presumiblemente en tarjetas NVIDIA de consumo con 16 GB o mas de VRAM, siempre que se reduzca la ventana de contexto por debajo de los 133K.
- Memoria del sistema: 32 GB de RAM y almacenamiento SSD; se recomienda disponer de alrededor de 60 GB libres en SSD para una instalacion nueva.
- Opciones de despliegue: motor Strata CUDA 13 (0.1.74) con Terminal 0.2.28 y Control 0.1.75.0; servidor local en `http://127.0.0.1:8185/v1`; cliente recomendado ShaetherLm 1.7.0 o cualquier cliente compatible con la API. El kit no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: alrededor de 60 tokens/s reportados por el mantenedor en tres pasadas; el tiempo total de respuesta depende del arranque, el preprocesado del prompt, la reutilizacion de cache y el hardware.
- Sistema operativo: Windows de 64 bits; no se documenta soporte para Linux o macOS en el material disponible.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35b-ud-iq4_xs_Looped | 35B / 3B (segun nombre) | 133K (config. mantenedor) | Apache 2.0 (pesos y adaptador) | GGUF + kit Windows en HG y GitHub | Cuantizacion IQ4_XS con adaptador Strata Loop |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin adaptador Loop ni cuantizacion IQ4_XS |
| LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA | no disponible | no disponible | Apache 2.0 | Hugging Face | Variante ablacionada del mismo autor |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B / 3B | no disponible | Apache 2.0 | Hugging Face | Pesos cuantizados en GGUF, sin el adaptador Loop de este kit |

El material disponible no aporta benchmarks que permitan comparar rendimiento entre estas variantes. Las diferencias documentadas se limitan a la presencia o ausencia del adaptador Loop, la cuantizacion y el kit de instalacion.

## Limitaciones y advertencias

- El kit esta disenado exclusivamente para Windows de 64 bits con GPU NVIDIA y controlador CUDA 13; no hay informacion de soporte en Linux o macOS.
- La ventana de 133K tokens es la configuracion observada por el mantenedor y no la configuracion por defecto del kit v1.0, que arranca a 121.856 tokens (119K); usar contextos mayores requiere hardware con VRAM suficiente y no esta garantizado en 16 GB.
- Las tres pasadas recurrentes del adaptador Loop multiplican el coste de inferencia; el modo sin razonamiento reduce a una pasada, lo que cambia el comportamiento del modelo.
- No se documentan idiomas soportados ni evaluaciones de sesgo o alucinacion en el material disponible.
- La licencia de los pesos y del adaptador Loop es Apache 2.0, pero el motor Strata es MIT y el cliente ShaetherLm usa una licencia proprietary freeware; conviene revisar la compatibilidad de la aplicacion cliente antes de integrarla en un producto comercial.
- El repositorio en Hugging Face tiene 0 descargas y 2 likes; la validacion comunitaria es practicamente inexistente y la instalacion es el unico mecanismo de distribucion documentado (instalador v1.0 no listado en la release principal de ShaetherLm, que debe descargarse por separado).
- La instalacion requiere aproximadamente 60 GB libres en SSD y conexion estable para descargar los dos shards de 32 GB; el instalador verifica tamanos y SHA-256, pero una interrupcion obliga a relanzarlo en la misma carpeta.
- La configuracion local usa una API accesible por HTTP en `127.0.0.1:8185` sin controles de acceso descritos; conviene aislar la interfaz en produccion.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/sebast242/Qwen4-35b-ud-iq4_xs_Looped
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion UD-IQ4_XS de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ4_XS
- Adaptador Strata Loop: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/blob/e41f3637798568c4e0f7844bf14c217bbbe0f69e/Qwen4-35B-A3B-Loop.safetensors
- Variante ablacionada del mismo autor: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA
- Release de ShaetherLm 1.7.0: https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.7.0
- Space de ShaetherLm: https://huggingface.co/spaces/sebast242/ShaetherLm
- Release de Strata con motor CUDA 0.1.74: https://github.com/Niko1221/Strata/releases/tag/v0.2.26
- Release de Strata con Terminal y Control: https://github.com/Niko1221/Strata/releases/tag/v0.2.28
- Imagen del console de Strata ejecutando el kit: https://raw.githubusercontent.com/sebast242-creator/ShaetherLm/main/images/Qwen4-35B-A3B-IQ4_XS_Strata%20LOOPED%20.png
