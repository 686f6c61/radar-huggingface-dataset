# Xylolabs/LFM3-VL-2B-Vision-DX-M1

## Resumen

LFM3-VL-2B-Vision-DX-M1 es un paquete de cuantizacion INT8 en formato DXNN v9 para la torre de vision y el proyector multimodal de LiquidAI/LFM3-VL-2B, publicado por Xylolabs. No es un modelo completo, sino el componente de vision del modelo multimodal de 2.000 millones de parametros de LiquidAI, empaquetado para ejecutarse sobre aceleradores DEEPX DX-M1 mediante el runtime dx-open-runtime.

El paquete codifica imagenes de 384x384 píxeles en 144 embeddings de vision de 2048 dimensiones, con un consumo de memoria residente de 0,178 GiB en la NPU DX-M1. Esta diseñado para convivir en la misma tarjeta con el componente de lenguaje LFM3-VL-2B-DEEPX, del mismo autor.

Su relevancia radica en que permite desplegar inferencia multimodal en hardware de borde especializado (NPU de bajo consumo) sin renunciar a una fidelidad numerica cercana al modelo original en FP32 (coseno medio de 0,9966). El repositorio ocupa 0,2 GB y se distribuye bajo la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) con proyector multimodal, cuantizado a INT8 (DXNN v9); patch size 16, entrada 384x384 (576x768 parches), salida 144 embeddings de 2048 dimensiones |
| Parametros totales | No disponible (el paquete cubre solo la torre de vision y el proyector de LFM3-VL-2B, de 2B parametros en conjunto) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplicable a la torre de vision; el modelo base LFM3-VL-2B no especifica contexto en la informacion disponible |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Pack DXNN v9 con graficos compilados para DX-M1; runtime dxrt / dx-open-runtime (C++20) |

## Arquitectura y entrenamiento

El paquete contiene la torre de vision de LFM3-VL-2B convertida a grafos DXNN v9 (59 grafos con S = 16) para ejecutarse en la NPU DEEPX DX-M1. La entrada es un tensor de parches de dimensiones [576, 768], correspondiente a una imagen RGB de 384x384 con patch size 16. La salida son 144 embeddings de vision de 2048 dimensiones, que alimentan al componente de lenguaje LFM3-VL-2B-DEEPX.

No se dispone de informacion sobre los datos de entrenamiento originales del modelo base LFM3-VL-2B (numero de tokens, composicion del dataset, uso de RLHF o DPO). El proceso de cuantizacion propietario de Xylolabs no detalla la tecnica exacta empleada, aunque el repositorio de la organizacion hace referencia a tensix-bfp-gptq. Si se reporta que la cuantizacion conserva un coseno medio de 0,996611 frente a FP32 en cuatro imagenes de validacion de COCO.

## Capacidades

- Codificacion de imagenes RGB de 384x384 en embeddings de vision de 144x2048.
- Extraccion de representaciones visuales para modelos vision-lenguaje (alimenta a LFM3-VL-2B-DEEPX).
- Ejecucion en NPU DEEPX DX-M1 con baja huella de memoria (0,178 GiB residentes).
- Compatibilidad con el runtime C++ dx-open-runtime (tags: dxrt, deepx, dx-m1, dxnn).
- No incluye generacion de texto, tool calling, agentes ni capacidades multilingues: esas funciones corresponden al modelo de lenguaje emparejado.
- No dispone de modo thinking ni de entrada de audio.

## Casos de uso

- Analisis de imagenes en dispositivos de borde: el paquete codifica imagenes de 384x384 en embeddings que se pasan al modelo de lenguaje LFM3-VL-2B-DEEPX, todo sobre una NPU DX-M1 con menos de 0,2 GiB de memoria residente para la vision.
- Inspeccion visual de linea de produccion: con 1,14 imagenes/s y latencia de 879 ms por imagen, es adecuado para verificacion de etiquetas o defectos en cadenas de montaje con cadencia moderada.
- Sistemas de vision para camaras en vehiculos o robotica: la NPU DX-M1 de bajo consumo es apropiada para entornos con restriccion termica y energetica.
- Asistentes de accesibilidad en tiempo (no) real: descripcion de escenas capturadas por camara mediante la combinacion con el modelo de lenguaje.
- Clasificacion y recuperacion de imagenes: los embeddings de 144x2048 pueden usarse para indexacion semantica con similitud coseno.
- Prototipos de multimodalidad en entornos sin GPU: permite sustituir tarjetas graficas de consumo por una NPU dedicada manteniendo la fidelidad numerica (coseno 0,9966 vs FP32).
- Validacion de paridad numerica en pipelines de cuantizacion: el repositorio incluye BENCHMARKS.md para comparar cosenos y latencias por imagen.

## Benchmarks y rendimiento

Mediciones en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `lfm3vl_vit` sobre `dxm1-open 3.0.0`, en 4 imagenes de validacion de COCO (384x384, 10 ejecuciones cronometradas):

| Metric | Value |
| --- | ---: |
| Memoria residente DX-M1 | 0,178 GiB (59 grafos S = 16) |
| Latencia de codificacion de imagen (384x384) | 879,24 ms wall (186,73 ms con firmware de la NPU) |
| Rendimiento | 1,14 imagenes/s |
| Coseno medio de embeddings vs FP32 | 0,996611 (rango 0,995032-0,997674 por imagen) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Memoria residente: 0,178 GiB en la NPU DX-M1; el repo ocupa 0,2 GB en disco.
- Hardware objetivo: tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4). No se mencionan otras GPU; no se ha documentado soporte en A100, H100 o RTX 4090, ni compatibilidad con GPU de consumo.
- Requisitos de compilacion: g++ con C++20, `-march=native` y OpenMP sobre un host x86 (probado con Ryzen 5 9600X); el runtime dx-open-runtime debe estar en la version cpp-runtime-3.2.2.
- Opciones de despliegue: dxrt / dx-open-runtime exclusivamente; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 879,24 ms wall y 1,14 imagenes/s en DX-M1 con firmware 2.7.6 (186,73 ms de firmware de NPU).
- El paquete de vision esta pensado para ejecutarse junto a LFM3-VL-2B-DEEPX en la misma NPU, dejando memoria para el modelo de lenguaje.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (torres de vision cuantizadas para NPU de borde). Como referencia longitudinal, el modelo base LiquidAI/LFM3-VL-2B comparte arquitectura pero se distribuye en pesos originales sin cuantizar, no en DXNN v9, y no se han publicado datos comparativos directos en la informacion disponible.

## Limitaciones y advertencias

- El paquete solo contiene la torre de vision y el proyector; no genera texto por si mismo y requiere LFM3-VL-2B-DEEPX y dx-open-runtime para funcionar.
- La resolucion de entrada esta fijada en 384x384 con patch size 16; imagenes de mayor resolucion requieren redimensionado.
- El rendimiento (1,14 imagenes/s en DX-M1) es bajo frente a GPU; puede ser insuficiente para video o aplicaciones en tiempo real.
- La cuantizacion INT8 introduce una desviacion numerica frente a FP32 (coseno medio 0,9966, minimo 0,995032), que puede afectar a tareas sensibles.
- Licencia LFM Open License v1.0: conviene revisar sus terminos para uso comercial; la licencia se hereda del modelo base LiquidAI/LFM3-VL-2B.
- Proyecto comunitario de Xylolabs no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de esa compania.
- No se dispone de datos sobre sesgos del modelo base, idiomas soportados ni riesgo de alucinacion en la informacion disponible.
- Los benchmarks se han medido en 4 imagenes de COCO; la varianza en entornos de produccion puede ser mayor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio de liquidAI (commit de referencia): https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Modelo de lenguaje emparejado: https://huggingface.co/Xylolabs/LFM3-VL-2B-DEEPX
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-vl-2b-vision-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/main
- Archivo BENCHMARKS.md: BENCHMARKS.md (dentro del repositorio)
