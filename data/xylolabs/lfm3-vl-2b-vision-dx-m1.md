# Xylolabs/LFM3-VL-2B-Vision-DX-M1

## Resumen

LFM3-VL-2B-Vision-DX-M1 es un paquete de cuantización INT8 en formato DXNN v9 publicado por Xylolabs para la torre de visión y el proyector multimodal de LiquidAI/LFM3-VL-2B, pensado para ejecutarse en aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo de lenguaje completo: codifica imágenes de 384x384 píxeles en 144 embeddings de 2048 dimensiones, con un consumo en memoria residente de 0,178 GiB y una latencia de 879,24 ms en pared (186,73 ms en el firmware de la NPU) medidos sobre una tarjeta M.2 DX-M1.

La relevancia de esta publicación está en que permite desplegar la parte visual de un modelo de 2B parámetros en hardware de borde con NPU dedicada, con una fidelidad de coseno media de 0,996611 frente al modelo en FP32, y dejando espacio en la NPU para el paquete complementario correspondiente al modelo de lenguaje (LFM3-VL-2B-DEEPX). El paquete ocupa 0,2 GB en el repositorio y se distribuye bajo la licencia LFM Open License v1.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de visión y proyector multimodal de LFM3-VL-2B (transformer de visión con patch size 16), empaquetados como grafos DXNN v9 |
| Parametros totales | No disponible en la información proporcionada (el modelo base es de 2B parámetros en total, repartidos entre torre de visión y LM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el paquete solo cubre la codificación de imagen) |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | Paquete DXNN v9 compuesto por `pack` y `graphs` (59 grafos con `S = 16`), con código C++ de ejemplo (`src/lfm3vl_vit.cpp`) para dx-open-runtime |

## Arquitectura y entrenamiento

El artefacto contiene exclusivamente la torre de visión y el proyector multimodal del modelo LiquidAI/LFM3-VL-2B, convertidos a formato DXNN v9 y cuantizados a INT8 para ejecutarse sobre las NPU DEEPX DX-M1. La entrada es un tensor de parches de forma `[576, 768]` derivado de una imagen RGB de 384x384 con patch size de 16, y la salida son 144 embeddings de 2048 dimensiones. El paquete se compila y ejecuta con `lfm3vl_vit` sobre `dxm1-open 3.0.0` (firmware 2.7.6) usando el repositorio dx-open-runtime (checkout `cpp-runtime-3.2.2`).

No se proporcionan detalles sobre los datos de entrenamiento del modelo base en la información disponible: no hay número de tokens, composición del dataset, ni mención de etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica del modelo original más allá de la propia cuantización a INT8 y el empaquetado en grafos DXNN para NPU.

## Capacidades

- Codificación de imágenes RGB de 384x384 píxeles en representaciones vectoriales de 144 embeddings por imagen de 2048 dimensiones.
- Cuantización INT8 con fidelidad de coseno media de 0,996611 frente a FP32 (rango 0,995032-0,997674 por imagen) sobre 4 imágenes de validación de COCO.
- Ejecución en hardware NPU DEEPX DX-M1 con memoria residente de 0,178 GiB y throughput de 1,14 imágenes por segundo.
- Compatibilidad con el runtime de código abierto dx-open-runtime y el conjunto de herramientas dx-open-suite.
- No es un modelo generativo por sí mismo: no realiza generación de texto, razonamiento, tool calling ni agentes. Esas capacidades dependen del modelo de lenguaje asociado (LFM3-VL-2B-DEEPX), no incluido en este paquete.

## Casos de uso

- Inferencia de visión en dispositivos de borde con NPU: el paquete ocupa 0,178 GiB de memoria residente en la NPU DX-M1, lo que permite desplegar la torre de visión en tarjetas M.2 de bajo consumo para sistemas embebidos o cámaras inteligentes.
- Sistemas de búsqueda visual embebidos: los 144 embeddings de 2048 dimensiones por imagen se pueden indexar y comparar por similitud coseno para recuperación de imágenes en bases de datos locales, con 1,14 imágenes/s de tasa de ingestión.
- Pipelines multimodales en producción junto a LFM3-VL-2B-DEEPX: la codificación de la imagen se realiza en la NPU y los embeddings resultantes alimentan al modelo de lenguaje, formando un sistema VLM completo sin salir del acelerador.
- Automatización industrial con visión artificial: la codificación reproducible a INT8 (coseno 0,996611 frente a FP32) permite clasificar o agrupar imágenes de inspección en tiempo cuasi-real dentro de una cadencia de ~0,88 s por imagen.
- Prototipado de aplicaciones VLM en hardware DX-M1: el ejemplo C++ incluido (`lfm3vl_vit.cpp`) sirve como punto de partida para integrar la torre de visión en aplicaciones propias compiladas con dx-open-runtime.
- Evaluación comparativa entre NPU: los datos publicados junto al paquete (latencia, memoria, coseno por imagen) permiten comparar el rendimiento de DX-M1 frente a otras NPU en tareas equivalentes de codificación visual.

## Benchmarks y rendimiento

Resultados medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `lfm3vl_vit` sobre `dxm1-open 3.0.0`, sobre 4 imágenes de validación de COCO (384x384, 10 ejecuciones cronometradas):

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 0,178 GiB (59 grafos con `S = 16`) |
| Latencia de codificación de imagen (384x384) | 879,24 ms en pared (186,73 ms en firmware NPU) |
| Throughput | 1,14 imagenes/s |
| Coseno medio de los embeddings de 4 imagenes frente a FP32 | 0,996611 (rango 0,995032-0,997674 por imagen) |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un paquete de cuantización de una torre de visión y no de un modelo completo.

## Requisitos de hardware

- VRAM/NPU: 0,178 GiB de memoria residente en la NPU DX-M1 para la torre de visión y el proyector; no requiere GPU en el host para la inferencia, solo el runtime C++.
- Acelerador recomendado: DEEPX DX-M1 en formato M.2 (PCIe Gen3 x4), con firmware 2.7.6 o superior.
- Cabe en GPU de consumo: no aplica; el paquete está diseñado para NPU DX-M1, no para GPU.
- Opciones de despliegue: dx-open-runtime (`cpp-runtime-3.2.2`), compilando `src/lfm3vl_vit.cpp` con `g++ -O3 -std=c++20 -march=native -fopenmp`; el modelo se descarga con `hf download Xylolabs/LFM3-VL-2B-Vision-DEEPX`.
- Latencia y throughput: 879,24 ms por imagen en pared, 186,73 ms en firmware NPU, 1,14 imágenes/s, medidos sobre Ryzen 5 9600X con las condiciones arriba indicadas.
- Espacio en disco: el repositorio ocupa 0,2 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-VL-2B-Vision-DX-M1 (este) | Paquete DXNN v9 INT8 de la torre de visión | No disponible (base de 2B) | No aplica (imagen) | 1,14 imagenes/s en DX-M1; coseno 0,996611 vs FP32 | LFM Open License v1.0 | Hugging Face (0 descargas, 0 likes) |
| LiquidAI/LFM3-VL-2B | Modelo base VLM | 2B | No disponible | No disponible | LFM Open License v1.0 | Hugging Face |
| Xylolabs/LFM3-VL-2B-DEEPX | Paquete DXNN del modelo de lenguaje complementario | No disponible | No disponible | No disponible | LFM Open License v1.0 | Hugging Face |

No se dispone de información sobre otros paquetes de cuantización comparables en la información proporcionada; la comparativa se limita al modelo base y al paquete complementario del mismo autor.

## Limitaciones y advertencias

- El paquete cubre solo la torre de visión y el proyector; sin el paquete del modelo de lenguaje (LFM3-VL-2B-DEEPX) no produce texto ni razonamiento.
- Depende de hardware específico DEEPX DX-M1 y del runtime dx-open-runtime; no es portable a GPU ni a otros NPU sin recompilación.
- La fidelidad frente a FP32 se ha medido sobre solo 4 imágenes de COCO, por lo que la generalización del coseno de 0,996611 a otros dominios no está verificada.
- Sesgos conocidos del modelo base no disponibles en la información proporcionada.
- Riesgo de alucinación o degradación de representaciones fuera de la resolución 384x384 no evaluado; la entrada exige exactamente 384x384 RGB con patch size 16.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE del repositorio antes de desplegar en producción.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd. según el propio autor.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de adopción en producción.
- El ID del repositorio (`LFM3-VL-2B-Vision-DX-M1`) no coincide con el nombre que aparece en la model card (`LFM3-VL-2B-Vision-DEEPX`); conviene verificar cuál es el identificador canónico antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Paquete complementario del modelo de lenguaje: https://huggingface.co/Xylolabs/LFM3-VL-2B-DEEPX
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-vl-2b-vision-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- README del paquete (BENCHMARKS.md): https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DX-M1/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DX-M1/blob/main/NOTICE
