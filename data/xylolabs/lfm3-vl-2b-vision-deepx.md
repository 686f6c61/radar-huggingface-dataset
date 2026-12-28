# Xylolabs/LFM3-VL-2B-Vision-DEEPX

## Resumen

LFM3-VL-2B-Vision-DEEPX es un paquete de cuantizacion INT8 en formato DXNN v9 del torre de vision y del proyector multimodal del modelo LiquidAI/LFM3-VL-2B, publicado por Xylolabs. No se trata de un modelo de lenguaje completo, sino de un componente de inferencia optimizado para aceleradores NPU DEEPX DX-M1, pensado para ejecutarse con el runtime dx-open-runtime (dxrt) en entornos de borde.

El paquete codifica imagenes de 384x384 pixeles (tensor de parches de 576x768 con patch size 16) en 144 embeddings visuales de 2048 dimensiones, con un consumo de memoria residente en la NPU de 0,178 GiB. Esto deja espacio en el mismo acelerador para el modelo de lenguaje LFM3-VL-2B-DEEPX, permitiendo construir un pipeline multimodal completo completamente en NPU de borde.

Es relevante ahora porque demuestra la viabilidad de desplegar modelos de vision-lenguaje de 2B parametros en hardware NPU de bajo consumo (tarjeta M.2 DX-M1) con cuantizacion INT8 y una fidelidad frente a FP32 de 0,9966 de similitud coseno media en los embeddings, algo critico para aplicaciones de inspeccion visual, agentes autonomos y procesamiento de documentos en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Tower (ViT) + proyector multimodal del modelo base LiquidAI/LFM3-VL-2B, cuantizado a INT8 en formato DXNN v9 |
| Parametros totales | No disponible (repo de 0,2 GB; corresponde solo al componente de vision, no al modelo completo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (componente de vision; el contexto depende del modelo de lenguaje LFM3-VL-2B asociado) |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponibles (el componente de vision es independiente del idioma) |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | DXNN v9 (pack y graphs), con codigo C++ de ejemplo en src/lfm3vl_vit.cpp |

## Arquitectura y entrenamiento

El paquete contiene exclusivamente el Vision Tower y el proyector multimodal de LiquidAI/LFM3-VL-2B, compilados y cuantizados a INT8 para el formato DXNN v9 dirigido a NPUs DEEPX DX-M1. El Vision Tower procesa imagenes RGB de 384x384 con patch size 16, generando un tensor de parches de 576x768 que se transforma en 144 embeddings de 2048 dimensiones (es decir, un token visual por cada patch tras el pooling o proyeccion correspondiente).

La cuantizacion se ha validado frente al modelo en FP32: segun el autor, la similitud coseno media de los embeddings frente a FP32 es de 0,996611 (rango 0,995032-0,997674 por imagen) sobre 4 imagenes de validacion de COCO. El paquete se compila como 59 grafos con S=16 y requiere el runtime dx-open-runtime (rama cpp-runtime-3.2.2). No se detallan datos de entrenamiento propios, ya que se trata de una cuantizacion del modelo base de LiquidAI; no hay informacion sobre RLHF/DPO ni sobre datasets especificos de ajuste en el paquete.

## Capacidades

- Codificacion de imagenes RGB de 384x384 en 144 embeddings visuales de 2048 dimensiones.
- Integracion con el modelo de lenguaje LFM3-VL-2B-DEEPX para construir un pipeline multimodal completo (vision + texto) en la misma NPU DX-M1.
- Inferencia en hardware de borde con NPU DEEPX DX-M1 mediante el runtime dx-open-runtime (dxrt).
- Ejecucion con cuantizacion INT8 manteniendo alta fidelidad frente a FP32 (coseno medio 0,9966).
- Soporte de inferencia offline en dispositivo (no requiere GPU ni conexion a la nube).
- No incluye por si mismo generacion de texto, razonamiento, codigo ni tool calling: esas capacidades dependen del modelo de lenguaje emparejado.
- Capacidades multilingues: no disponibles en este componente.

## Casos de uso

- Inspeccion visual en fabrica: el paquete codifica imagenes de 384x384 en embeddings de 2048 dimensiones que se pueden pasar al modelo de lenguaje LFM3-VL-2B-DEEPX para detectar defectos o anomalias en linea de produccion, con toda la inferencia en una NPU DX-M1 de bajo consumo.
- Procesamiento de documentos en dispositivo: digitalizacion y comprension de formularios, facturas o etiquetas donde la imagen se codifica localmente y el modelo de lenguaje genera el texto estructurado, sin enviar datos a la nube por privacidad.
- Agentes autonomos embebidos: robots moviles o drones que necesitan interpretar su entorno visual en tiempo real con 1,14 imagenes/s, combinando la vision con el modelo de lenguaje en la misma NPU.
- Kioscos y terminales interactivos: atencion al publico con reconocimiento visual de productos, tarjetas o documentos, donde la latencia de 879 ms por imagen es aceptable para un flujo conversacional.
- Clasificacion y busqueda visual con embeddings: comparar embeddings de 144x2048 mediante similitud coseno para recuperacion de imagenes o agrupacion semantica en entornos sin GPU.
- Sistemas de vigilancia o monitorizacion energetica: analisis periodico de capturas de camara con una tasa de ~1 imagen por segundo, procesando localmente y alertando solo cuando el modelo de lenguaje detecta un evento relevante.
- Educacion y accesibilidad: aplicaciones que describen imagenes o leen texto en pantallas para usuarios con discapacidad visual, ejecutandose en un dispositivo de borde sin conectividad.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con lfm3vl_vit sobre dxm1-open 3.0.0, usando 4 imagenes de validacion de COCO (384x384, 10 ejecuciones cronometradas):

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 0,178 GiB (59 grafos S=16) |
| Latencia de codificacion de imagen (384x384) | 879,24 ms wall (186,73 ms NPU FW) |
| Throughput | 1,14 imagenes/s |
| Similitud coseno de embeddings (4 imagenes) vs FP32 | 0,996611 media (0,995032-0,997674 por imagen) |

No se publican resultados de benchmarks de tareas de vision-lenguaje (VQA, captioning, MMMU, etc.) en la informacion disponible, ya que el paquete cubre solo el componente de vision.

## Requisitos de hardware

- Hardware objetivo: NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 o compatible.
- Memoria residente en la NPU: 0,178 GiB para el componente de vision, segun datos del autor.
- No requiere GPU; el runtime dx-open-runtime (dx_open_rt.cpp) se compila con g++ -O3 -std=c++20 -fopenmp en el host (CPU x86_64, p. ej. Ryzen 5 9600X como referencia).
- No cabe en GPU de consumo: el despliegue es especifico para NPU DEEPX DX-M1. Para ejecucion en GPU consumer seria necesario usar el modelo base LiquidAI/LFM3-VL-2B en FP32/FP16/BF16 con vLLM o transformers, no este pack.
- Opciones de despliegue: dx-open-runtime (CPP, rama cpp-runtime-3.2.2), libreria dxrt, con codigo de ejemplo src/lfm3vl_vit.cpp; el modelo base puede desplegarse con frameworks estandar de Hugging Face.
- Latencia y throughput: 879,24 ms wall por imagen (186,73 ms de firmware NPU), 1,14 imagenes/s, para imagenes de 384x384.
- Para el pipeline completo es necesario tambien descargar y desplegar LFM3-VL-2B-DEEPX (el modelo de lenguaje), que consume el resto de la memoria disponible en la NPU.

## Comparativa con modelos similares

No disponible: no se han facilitado modelos comparables en la informacion proporcionada. Como referencia, el modelo base LiquidAI/LFM3-VL-2B es una alternativa de 2B parametros para vision-lenguaje ejecutable en GPU, pero no es un pack DXNN INT8 para NPU DX-M1 y sus datos tecnicos completos no se incluyen en esta ficha.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Vision-DEEPX (este) | No disponible (componente de vision de LFM3-VL-2B) | No disponible | DXNN v9 INT8 | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-VL-2B | No disponible en la info | No disponible | safetensors, etc. (no detallado) | LFM Open License v1.0 | Hugging Face |
| LFM3-VL-2B-DEEPX | No disponible en la info | No disponible | DXNN v9 | LFM Open License v1.0 | Hugging Face |

## Limitaciones y advertencias

- Este paquete solo cubre la Vision Tower y el proyector: no genera texto por si solo. Es obligatorio emparejarlo con LFM3-VL-2B-DEEPX u otro modelo de lenguaje compatible para obtener capacidades multimodales completas.
- El formato DXNN v9 y el runtime dxrt atan el modelo al hardware DEEPX DX-M1; no es portable a GPU, TPU u otras NPU sin recompilacion o conversion.
- La resolucion de entrada esta fijada en 384x384 con patch size 16 (576x768 parches, 144 embeddings de 2048 dimensiones); imagenes de otra resolucion requieren redimensionado previo, con posible perdida de detalle.
- Fidelidad frente a FP32: similitud coseno media de 0,9966 en 4 imagenes, pero la cuantizacion INT8 puede degradar tareas sensibles (OCR de texto pequeno, deteccion de detalles finos).
- Latencia de 879 ms wall por imagen (~1,14 img/s) limita aplicaciones de tiempo real estricto; el firmware NPU ocupa solo 186 ms, el resto es overhead de host/runtime.
- No hay datos publicados de benchmarks de tareas de vision-lenguaje end-to-end (VQA, MMMU, OCR) en la informacion disponible.
- Sesgos y alucinaciones: no documentados en la model card; heredados del modelo base LFM3-VL-2B.
- Licencia LFM Open License v1.0: permite uso comercial con condiciones; es necesario revisar LICENSE y NOTICE del paquete y del modelo base antes de usar en produccion.
- Proyecto comunitario independiente: no esta afiliado ni patrocinado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a dicha empresa.
- Repositorio recien creado (2014-12-14) con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Modelo de lenguaje emparejado: https://huggingface.co/Xylolabs/LFM3-VL-2B-DEEPX
- Guia del model zoo: https://modelzoo.xylolabs.com/m/lfm3-vl-2b-vision-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks: BENCHMARKS.md en el repositorio del paquete
- Benchmarks cruzados NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
