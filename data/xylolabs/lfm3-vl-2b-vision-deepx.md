# Xylolabs/LFM3-VL-2B-Vision-DEEPX

## Resumen

LFM3-VL-2B-Vision-DEEPX es un paquete de cuantizacion INT8 en formato DXNN v9 desarrollado por Xylolabs para el codificador visual (vision tower) y el proyector multimodal del modelo LiquidAI/LFM3-VL-2B. No es un modelo completo, sino el componente de vision encargado de transformar imagenes en embeddings que despues consume el modelo de lenguaje multimodal. Su objetivo es ejecutar la inferencia visual sobre aceleradores NPU DEEPX DX-M1 en lugar de GPU o CPU.

El paquete ocupa 0,2 GB en el repositorio y resuelve un problema concreto de despliegue en el borde: permite codificar imagenes de 384x384 en 144 embeddings de 2048 dimensiones con un consumo residente de 0,178 GiB en la NPU, dejando memoria libre para el componente de lenguaje LFM3-VL-2B-DEEPX. Es relevante para desarrolladores que quieran montar pipelines multimodales en hardware de bajo consumo (tarjetas M.2 DX-M1) sin depender de GPUs.

La versi贸n se publico el 14 de diciembre de 2026 y se actualizo el 22 de diciembre de 2026. Se distribuye bajo la licencia LFM Open License v1.0, heredada del modelo base, y esta destinada a entornos de inferencia en el borde con el runtime dx-open-runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (vision tower) + proyector multimodal del modelo LiquidAI/LFM3-VL-2B, compilado en grafo DXNN v9 |
| Parametros totales | no disponible (el paquete pesa 0,2 GB en INT8; corresponde solo al vision tower y al proyector) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (aplica al modelo de lenguaje base, no a este paquete) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponibles |
| Licencia | LFM Open License v1.0 (licencia "other", nombre lfm1.0) |
| Formato de pesos | DXNN v9 (pack y grafos para DEEPX DX-M1); tensor de entrada de parches [576, 768] en float32 |
| Resolucion de imagen | 384x384 RGB, patch size 16 |
| Salida | 144 embeddings de 2048 dimensiones |
| Memoria residente en NPU | 0,178 GiB (59 grafos con S = 16) |
| Runtime requerido | dx-open-runtime (rama cpp-runtime-3.2.2) |

## Arquitectura y entrenamiento

El paquete corresponde al vision tower y al proyector multimodal de LiquidAI/LFM3-VL-2B, cuantizados a INT8 y compilados como grafo DXNN v9 para la NPU DEEPX DX-M1. La entrada es un tensor de parches de 576x768 (imagen RGB de 384x384 con patch size 16) y la salida son 144 embeddings de 2048 dimensiones que se inyectan al modelo de lenguaje multimodal. No se ha publicado informacion sobre el entrenamiento del modelo base, los datos utilizados ni si hubo RLHF o DPO; la model card solo documenta el proceso de cuantizacion y compilacion.

La innovacion tecnica principal es la compilacion a grafos DXNN v9 con cuantizacion INT8 especifica para una NPU de borde, manteniendo una similitud coseno media de 0,996611 frente a FP32 en los embeddings de 4 imagenes de validacion de COCO. El paquete se compila como libreria C++ contra dx-open-runtime, con un script de compilacion basado en g++ con OpenMP, y se ejecuta mediante la herramienta lfm3vl_vit.

## Capacidades

- Codificacion de imagenes RGB de 384x384 en 144 embeddings de 2048 dimensiones.
- Generacion de embeddings visuales compatibles con el modelo de lenguaje LFM3-VL-2B-DEEPX para tareas multimodales.
- Ejecucion en hardware NPU DEEPX DX-M1 mediante el runtime dx-open-runtime.
- Cuantizacion INT8 con calidad cercana a FP32 (coseno medio 0,996611).
- Integracion mediante API C++ (lfm3vl_vit) con entrada de tensor de parches y salida de archivo float32.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision de alta resolucion ni audio en este paquete.

## Casos de uso

- Inferencia multimodal en el borde: el paquete codifica imagenes de 384x384 en 144 embeddings de 2048 dimensiones que se pasan a LFM3-VL-2B-DEEPX, permitiendo descripcion y respuesta visual en dispositivos sin GPU.
- Puntos de venta y retail inteligente: deteccion y descripcion de productos en camaras fijas con un consumo de 0,178 GiB en NPU y un rendimiento de 1,14 imagenes/s sostenible en tarjetas DX-M1.
- Vigilancia y analitica de video: procesamiento por fotograma clave a 1,14 imagenes/s para generar embeddings y consultar al modelo de lenguaje, adecuado por el bajo consumo y la latencia de 879 ms por imagen.
- Robots o drones con vision a bordo: la NPU DX-M1 reduce la dependencia de la GPU y el paquete de 0,2 GB cabe en almacenamiento flash del dispositivo.
- Clasificacion y busqueda de imagenes: los embeddings de 2048 dimensiones sirven para indexar imagenes de COCO o de dominio propio y realizar busqueda por similitud.
- Prototipado en entornos DEEPX: uso del pack y los grafos proporcionados para validar pipelines de vision antes de compilar modelos propios con DXNN.
- Kioscos de acceso o control documental: captura de imagen fija a 384x384 y consulta multimodal con memoria limitada en el dispositivo.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con lfm3vl_vit sobre dxm1-open 3.0.0, sobre 4 imagenes de validacion de COCO (384x384, 10 ejecuciones cronometradas):

| Metrica | Valor |
|---|---|
| Memoria residente en DX-M1 | 0,178 GiB (59 grafos S = 16) |
| Latencia de codificacion (384x384) | 879,24 ms wall (186,73 ms NPU FW) |
| Throughput | 1,14 imagenes/s |
| Coseno de embeddings vs FP32 (media) | 0,996611 |
| Coseno por imagen | 0,995032 - 0,997674 |

No se han publicado resultados de benchmarks de tareas de vision-lenguaje (VQA, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2) con firmware 2.7.6 o compatible.
- Memoria residente en la NPU: 0,178 GiB para el vision tower y el proyector (deja espacio para LFM3-VL-2B-DEEPX en la misma tarjeta).
- Host de referencia: Ryzen 5 9600X; no se especifican requisitos minimos de CPU o RAM del host.
- Conexion PCIe Gen3 x4 para la tarjeta DX-M1.
- No cabe en GPU consumer: el formato DXNN v9 esta dirigido a NPU DEEPX, no a GPU NVIDIA o AMD.
- Despliegue mediante dx-open-runtime (rama cpp-runtime-3.2.2) y la utilidad C++ lfm3vl_vit; no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros runtimes.
- Latencia y throughput medidos: 879,24 ms wall por imagen, 1,14 imagenes/s en DX-M1 con PCIe Gen3 x4.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros paquetes de vision para NPU en la informacion proporcionada. Se pueden usar como referencia estructural estos elementos:

| Paquete | Componente | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|
| Xylolabs/LFM3-VL-2B-Vision-DEEPX | Vision tower + proyector de LFM3-VL-2B | INT8 | NPU DEEPX DX-M1 | LFM Open License v1.0 |
| Xylolabs/LFM3-VL-2B-DEEPX | Modelo de lenguaje multimodal LFM3-VL-2B | no disponible | NPU DEEPX DX-M1 | no disponible |
| LiquidAI/LFM3-VL-2B | Modelo multimodal completo (base) | FP32/FP16 (no disponible) | GPU/CPU | LFM Open License v1.0 |

No se han encontrado modelos comparables de otros autores para NPU DEEPX en la informacion disponible.

## Limitaciones y advertencias

- Es un componente parcial: solo incluye el vision tower y el proyector, no el modelo de lenguaje. Requiere LFM3-VL-2B-DEEPX para generar respuestas multimodales.
- Resolucion fija de 384x384 con patch size 16; no hay soporte documentado para resoluciones mayores o dinamicas.
- Dependencia exclusiva del runtime dx-open-runtime (rama cpp-runtime-3.2.2) y de firmware DX-M1; no es portable a GPU, CPU ni otros aceleradores sin recompilacion.
- Licencia LFM Open License v1.0 (licencia "other"); es necesario revisar los terminos del archivo LICENSE y NOTICE antes de uso comercial.
- Los datos de rendimiento se han medido solo sobre 4 imagenes de COCO; no hay evaluacion en dominios distintos ni en tareas de VQA.
- No se documentan idiomas soportados ni sesgos conocidos en la model card.
- La similitud coseno frente a FP32 es 0,996611 de media; puede haber degradacion en tareas sensibles a detalles finos de la imagen.
- El proyecto es una iniciativa de la comunidad y no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha, por lo que su validacion en produccion es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Paquete de lenguaje complementario: https://huggingface.co/Xylolabs/LFM3-VL-2B-DEEPX
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-vl-2b-vision-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia LFM Open License v1.0: archivo LICENSE del repositorio en Hugging Face
