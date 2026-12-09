# ununununununununununununununununununun/MiniMax-H3-Image-Philattice

## Resumen

MiniMax-H3-Image Philattice es una cuantizacion del modelo de difusion text-to-image MiniMaxAI/MiniMax-H3-Image, publicada por el usuario ununununununununununununununununununun. El trabajo aplica el metodo de cuantizacion de pesos Philattice, desarrollado por Kiryl Zmitrovich, que combina un flujo base de 4 bits con un flujo residual de baja profundidad para comprimir el transformador de difusion (DiT) del modelo original. El resultado son tres niveles de cuantizacion (Standard, Light y Compact) que reducen el DiT desde 17,55 GiB hasta 12,89 GiB, permitiendo ejecutar un modelo de 33,1 mil millones de parametros en un Mac de Apple Silicon con 16 GB de memoria unificada.

La relevancia de esta publicacion radica en que demuestra una via practica para llevar modelos de generacion de imagen de gran escala a hardware de consumo, concretamente portatiles Apple con chip M-series. El truco central es el streaming por bloques del DiT desde el SSD: cada bloque de pesos se lee de disco, se descomprime en la GPU mediante un decodificador Metal y se ejecuta en MLX en int8, de modo que la memoria residente nunca necesita contener el modelo completo. Esto se integra con ComfyUI a traves del nodo Philattice · MiniMax-H3 (MLX).

La ficha describe tanto el modelo base (MiniMax-H3-Image) como el paquete de pesos cuantizados, sus requisitos de hardware y las restricciones de licencia, que son especialmente severas en cuanto a territorio y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con AdaLN; modelo base MiniMax-H3-Image |
| Parametros totales | 33,1 mil millones en el DiT (~20 mil millones de pesos tras el plegado de AdaLN) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | Philattice Standard (7,5 bits/peso), Light (6,5 bits/peso), Compact (5,5 bits/peso); int8 en ejecucion MLX |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3-Image Community License Agreement (license_name: minimax-h3-image-community) |
| Formato de pesos | safetensors cuantizados para MLX; paquetes Philattice para el nodo ComfyUI |
| Tamano del repo | 73,5 GB |
| Biblioteca | MLX |
| Pipeline | text-to-image |
| Modelo base | MiniMaxAI/MiniMax-H3-Image (revision 8ced6006...) |
| Hardware objetivo | Apple Silicon, desde 16 GB de memoria unificada |

## Arquitectura y entrenamiento

El modelo subyacente es un diffusion transformer (DiT) de 33,1 mil millones de parametros que genera imagenes a partir de texto. La cuantizacion Philattice no reentrena el modelo: opera sobre los pesos ya entrenados de MiniMax-H3-Image. El metodo emplea una cuantizacion de retícula de doble flujo (dual-stream lattice quantization): un flujo base de 4 bits mas un flujo residual de baja profundidad, lo que da lugar a tres niveles de precision efectiva (7,5, 6,5 y 5,5 bits por peso). Tras el plegado de las capas AdaLN, el DiT efectivo ronda los 20 mil millones de pesos.

La innovacion operativa es el diseno orientado a streaming. El DiT se lee del SSD bloque a bloque, un decodificador Metal desempaqueta cada bloque en la GPU y MLX lo ejecuta en int8. Esto desacopla el tamano del modelo de la memoria residente y permite que un Mac de 16 GB ejecute un modelo que, de otro modo, no cabria. El nodo ComfyUI ofrece ademas un modo opcional `kernels=msl` (int8, Apple silicon) que acelera el DiT entre un 17 y un 21 por ciento en 1024² y 2048², con salida identica bit a bit. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) en el pipeline de difusion.
- Resoluciones de salida verificadas en los benchmarks: 512², 768², 1024², 1280² y 2048².
- Ejecucion en Apple Silicon con memoria unificada de 16 GB mediante streaming del DiT desde disco.
- Integracion con ComfyUI a traves del nodo Philattice · MiniMax-H3 (MLX).
- Modo opcional de kernels MSL (int8) para acelerar el DiT en GPU Apple.
- Soporte de multiples niveles de cuantizacion (Standard, Light, Compact) para ajustar precision, tamano en disco y velocidad.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplicable (modelo de generacion de imagen).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es exclusivamente text-to-image.

## Casos de uso

- Generacion de imagenes en un MacBook Air M5 de 16 GB: el caso de uso central del paquete. El streaming por bloques permite generar imagenes de 1024² en unos 33 segundos y de 2048² en unos 105 segundos sin necesidad de GPU dedicada.
- Prototipado rapido en ComfyUI: el nodo Philattice · MiniMax-H3 (MLX) permite encadenar el modelo en flujos de trabajo de ComfyUI con nodos de preprocesado y postprocesado, aprovechando la integracion nativa con MLX en Apple Silicon.
- Iteracion de prompts con presupuesto de memoria limitado: la cuantizacion Compact (12,89 GiB en disco) permite mantener el modelo en un portatil mientras se prueban variaciones de prompt, sin depender de una estacion de trabajo con GPU de 24 GB o mas.
- Generacion de imagenes de alta resolucion en equipos de diseno con hardware Apple: la resolucion 2048² se completa en torno a 105 segundos en el M5 Air, lo que hace viable la generacion de material grafico en un portatil fanless.
- Investigacion sobre cuantizacion de modelos de difusion: los tres niveles Philattice y los datos de PSNR frente a bf16 (46,5 dB en Standard, 38,7 dB en Compact) sirven como referencia para estudiar el compromiso entre compresion y fidelidad en DiT.
- Evaluacion de metodos de streaming de pesos desde SSD: el paquete documenta con detalle el comportamiento del limite entre lectura de disco y computo GPU (aproximadamente 900-950 px en el M5 Air), util para quienes disenan sistemas de inferencia con memoria restringida.
- Despliegue de demostraciones locales sin conexion: al ejecutarse integramente en el dispositivo, permite montar demos de generacion de imagen que no envian prompts a servicios externos.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en un MacBook Air M5 con 16 GB:

| Metrica | Philattice Standard | Philattice Compact | Anionex INT8-ConvRot |
|---|---|---|---|
| Pesos DiT en disco | 17,55 GiB | 12,89 GiB | 19,54 GiB |
| 1024² extremo a extremo | 33,8 s | 33,3 s | 34,0 - 34,7 s |
| 2048² extremo a extremo | 107,2 s | 105,5 s | 117,0 s |
| PSNR vs bf16 (teacher-forced) | 46,5 dB | 38,7 dB | 49,1 dB |

Comparativa del modo `kernels=msl` frente a `standard` (sesion intercalada, portatil sobre hielo para evitar el limite de potencia SMC):

| Tamano | DiT standard | DiT msl | Nota |
|---|---|---|---|
| 768² (4 + 3 ejecuciones) | 18,72 ± 0,04 s | 18,78 ± 0,03 s | iguales; el ahorro no aparece |
| 1024² (2 + 2 ejecuciones) | 26,17 ± 0,13 s | 20,49 ± 0,04 s | msl ~28 % mas rapido |

En la sesion con hielo e intercalada, `msl` resulta entre un 17 y un 21 por ciento mas rapido en el DiT y alrededor de un 16 por ciento mas rapido extremo a extremo en 1024² y 2048², con salida identica bit a bit. El ahorro solo se manifiesta cuando el computo GPU supera el tiempo de lectura de pesos, lo que en el M5 Air ocurre aproximadamente a partir de 900-950 px. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo text-to-image.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en Apple Silicon (MacBook Air M5 verificado en la model card).
- VRAM estimada: no aplica directamente; el DiT se transmite desde el SSD y no reside completo en memoria.
- Almacenamiento: el repo ocupa 73,5 GB; el DiT empaquetado va de 12,89 GiB (Compact) a 17,55 GiB (Standard) en disco.
- GPU recomendadas: chips Apple M-series (M5 Air verificado); no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Apple Silicon con 16 GB; no hay datos para GPU NVIDIA de consumo.
- Opciones de despliegue: nodo ComfyUI Philattice · MiniMax-H3 (MLX), biblioteca MLX, decodificador Metal para desempaquetado de bloques.
- Latencia y throughput: 1024² en 33,3-33,8 s y 2048² en 105,5-107,2 s (extremo a extremo, M5 Air 16 GB); el paso del DiT requiere leer unos 18 GB de pesos desde SSD, aproximadamente 3,1 s por paso en el M5 Air con lecturas de fichero simples.
- Nota termica: el MacBook Air sin ventilador alcanza el limite de potencia SMC bajo carga sostenida, lo que reduce el reloj de la GPU; las cifras de aceleracion con `msl` se obtuvieron intercalando ejecuciones y con el portatil sobre hielo.

## Comparativa con modelos similares

| Modelo | Parametros DiT | Pesos en disco | 1024² | 2048² | PSNR vs bf16 | Licencia |
|---|---|---|---|---|---|---|
| Philattice Standard | 33,1B (~20B tras AdaLN) | 17,55 GiB | 33,8 s | 107,2 s | 46,5 dB | MiniMax-H3-Image Community |
| Philattice Compact | 33,1B (~20B tras AdaLN) | 12,89 GiB | 33,3 s | 105,5 s | 38,7 dB | MiniMax-H3-Image Community |
| Anionex INT8-ConvRot | 33,1B (~20B tras AdaLN) | 19,54 GiB | 34,0-34,7 s | 117,0 s | 49,1 dB | no disponible |

La comparativa se limita al unico competidor documentado en la model card (Anionex INT8-ConvRot, repositorio h3-image-mlx). Philattice Compact es el mas pequeno en disco y el mas rapido en 2048², mientras que Anionex ofrece mayor fidelidad (49,1 dB) a costa de mas memoria y menor velocidad en alta resolucion. No se dispone de comparaciones con otros modelos text-to-image de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion territorial severa: la licencia prohibe el uso en la Union Europea, el Reino Unido, Estados Unidos y la Republica de Corea. No descargar, usar ni redistribuir estos ficheros en esos territorios.
- Los pesos son Model Derivatives del modelo original y estan sujetos al MiniMax-H3-Image Community License Agreement y a su Acceptable Use Policy (Exhibit A).
- Prohibido usar los pesos o sus salidas para mejorar cualquier otro modelo de IA.
- Ofrecer un servicio alojado basado en estos pesos, o superar 1 millon de dolares de ingresos anualizados, requiere autorizacion escrita separada de MiniMax (seccion IV de la licencia).
- Los ficheros estan modificados: no son los pesos originales de MiniMax, sino una cuantizacion con perdida de fidelidad (PSNR de 38,7 dB en Compact frente a 46,5 dB en Standard).
- El rendimiento depende del SSD y del sistema termico: en equipos sin ventilador, el limite de potencia SMC puede reducir la GPU y alterar los tiempos.
- El modo `kernels=msl` solo aporta mejoras por encima de aproximadamente 900-950 px; por debajo, el tiempo lo domina la lectura de disco y el modo no aporta ventaja.
- No hay datos publicados sobre sesgos, tasas de alucinacion visual o calidad subjetiva de las imagenes generadas.
- El soporte de idiomas y la cobertura multilingue de los prompts no estan documentados.
- La integracion esta limitada a Apple Silicon y MLX; no se documenta soporte para CUDA ni para otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ununununununununununununununununununun/MiniMax-H3-Image-Philattice
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Nodo ComfyUI Philattice: https://github.com/unununununununun/comfyui-minimax-h3-philattice
- Implementacion Anionex (h3-image-mlx): https://github.com/Anionex/h3-image-mlx
