# Tomoali/MiniMax-H3-Image-ryzen-ai-npu

## Resumen

MiniMax-H3-Image-ryzen-ai-npu es un port no oficial del modelo de difusion MiniMax-H3-Image de MiniMaxAI, reempaquetado por Tomoali para ejecutarse sobre la NPU XDNA 2 de los procesadores AMD Ryzen AI. El modelo original es un generador texto-a-imagen y imagen-a-imagen basado en un transformer de difusion (DiT) de 50 capas con VAE de 24 capas de decodificador. Este port convierte las proyecciones lineales a int4 asimetrico y compila los grafos de atencion para las NPU Ryzen AI, reduciendo el peso del modelo a 21,81 GB de archivos ONNX.

El objetivo es permitir la generacion de imagenes de hasta 4.194.304 pixeles (2048x2048, 2688x1536, 1536x2688) en hardware de consumo con NPU integrada, sin necesidad de GPU dedicada. La salida por defecto es 1024x1024. El modelo usa el text encoder y el VAE originales de MiniMax, descargados aparte (56,04 GB adicionales), mientras que el DiT y el decodificador VAE se ejecutan parcialmente en la NPU y parcialmente en CPU.

Es relevante porque demuestra la viabilidad de ejecutar modelos de difusion de gran tamano en NPUs de portatiles Ryzen AI, un segmento tradicionalmente limitado a inferencia de modelos pequenos. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia es la MiniMax-H3-Image Community License Agreement, no una licencia open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de 50 capas con VAE de 24 capas de decodificador; proyecciones int4 asimetricas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | int4 asimetrico en proyecciones DiT y VAE; bf16 en entradas/salidas; tensores de escala en host |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement (other) |
| Formato de pesos | ONNX (onnxruntime); grafos compilados para NPU XDNA 2 |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image es un transformer de difusion con 50 capas en el DiT y un VAE con 24 capas de decodificador. En este port, las cuatro proyecciones lineales de cada capa DiT y VAE usan pesos int4 asimetricos con entradas y salidas en bf16. Las proyecciones del DiT se dividen por anchura y se rellenan con ceros hasta formas compatibles con los kernels de la NPU. La atencion del DiT usa un marco de 1.280 filas hasta 1.024 tokens de imagen; para lienzos mayores se usa un marco de 4.352 filas compartido entre las 50 capas, con normalizacion Q/K en CPU y tres llamadas DynamicDispatch para las 56 cabezas.

El text encoder (capas 0-49) y el token refiner se ejecutan en CPU por streaming. El decodificador VAE trabaja en teselas solapadas de 256x256 (25 teselas a 1024x1024, 121 a 2048x2048) y calcula su atencion en CPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la model card proporcionada. La innovacion tecnica destacable es la compilacion de grafos de atencion especificos para NPU y el uso de cache de embeddings de texto (`-TextCache`) para reutilizar prompts entre semillas y tamanos.

## Capacidades

- Generacion texto-a-imagen con salida por defecto de 1024x1024.
- Generacion de imagenes de hasta 4.194.304 pixeles (2048x2048, 2688x1536, 1536x2688) mediante rejilla latente mayor.
- Imagen-a-imagen experimental con `-InitImage` y `-Strength` para variaciones de imagen completa, usando el codificador VAE original en CPU y seleccionando uno de seis niveles de ruido.
- Modo `-Fast` que reduce copias y omite teselas de proyeccion vacias.
- Cache de embeddings de texto (`-TextCache`) para reutilizar prompts entre semillas y tamanos.
- Integracion con ComfyUI mediante nodos personalizados.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Sin capacidades de vision de entrada mas alla de la imagen inicial en imagen-a-imagen; no hay condicionamiento por mascara ni imagen de referencia separada.

## Casos de uso

- Generacion de ilustraciones para prototipos de producto: el modelo permite crear imagenes de 1024x1024 en un portatil Ryzen AI sin GPU dedicada, util para equipos de diseno que trabajan en local.
- Variaciones de imagen para iteracion creativa: con `-InitImage` y `-Strength` se pueden generar versiones de una imagen base (por ejemplo, un boceto a acuarela) seleccionando el nivel de ruido mas adecuado.
- Generacion de fondos y banners de alta resolucion: el soporte de 2048x2048 y formatos panoramicos (2688x1536) permite crear assets para web y presentaciones sin reescalado posterior.
- Flujos de trabajo en ComfyUI: los nodos personalizados permiten integrar el modelo en pipelines de generacion por lotes con otros modelos y utilidades de postproceso.
- Creacion de tarjetas y material grafico con texto renderizado: los ejemplos de la model card incluyen tarjetas con mensajes manuscritos, utiles para maquetas de marketing.
- Experimentacion con inferencia en NPU: investigadores pueden usar este port para estudiar el rendimiento de modelos de difusion en XDNA 2 y comparar con ejecuciones en GPU.
- Generacion de imagenes en entornos con restricciones de hardware: al no requerir GPU dedicada, encaja en portatiles de trabajo con Ryzen AI 7 PRO 350 y 32 GB de RAM.

## Benchmarks y rendimiento

Los datos de rendimiento proporcionados corresponden a tiempos de ejecucion en un Ryzen AI 7 PRO 350 con 32 GB, driver 32.0.20102.4480, Ryzen AI Software 1.8.0 y modo de energia NPU por defecto. Cada medicion cubre una ejecucion de `cafe-board` con semilla 1234 y seis pasos, desde el procesamiento de texto hasta la salida PNG.

| Tamano | Cache de texto | Estandar | Fast | Tiempo ahorrado |
|---|---|---:|---:|---:|
| 1024x1024 | Off en ambos | 369,4 s | 334,1 s | 9,5% |
| 768x768 | Hit en ambos | 319,4 s | 257,0 s | 19,5% |
| 2048x2048 | Hit | No medido | 629,0 s | — |

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- Windows 11 sobre procesador AMD Ryzen AI con NPU XDNA 2 y su driver correspondiente.
- Ryzen AI Software 1.8.0.
- PowerShell 7, Git y una instalacion de conda.
- Espacio en disco: 21,81 GB para los archivos del port mas 56,04 GB para el text encoder, tokenizer y VAE originales de MiniMax (total aproximado de 77,85 GB).
- Memoria: el ejemplo de rendimiento usa 32 GB de RAM; no se especifica el minimo.
- No cabe en GPU consumer convencionales porque el diseno esta orientado a NPU; no se documenta soporte para CUDA, ROCm ni llama.cpp.
- Opciones de despliegue: scripts PowerShell (`setup.ps1`, `doctor.ps1`, `gen.ps1`) y nodos personalizados para ComfyUI.
- Latencia: 369,4 s para 1024x1024 en modo estandar y 334,1 s en modo Fast con seis pasos; 629,0 s para 2048x2048 en modo Fast con cache de texto.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion maxima | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-ryzen-ai-npu (este port) | no disponible | no aplica | 4.194.304 px | MiniMax-H3-Image Community License | Hugging Face, 0 descargas |
| MiniMax-H3-Image (original) | no disponible | no aplica | no disponible en la informacion | MiniMax-H3-Image Community License | Hugging Face (MiniMaxAI) |
| Otros ports NPU de difusion | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de especificaciones completas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Es un port no oficial; el autor lo indica explicitamente y remite a un aviso NOTICE.
- Requiere hardware muy especifico: Windows 11, NPU XDNA 2 y Ryzen AI Software 1.8.0; no funciona en GPU NVIDIA, AMD ROCm ni en CPU sola.
- La licencia MiniMax-H3-Image Community License Agreement no es open source estandar; hay que revisar sus terminos para uso comercial.
- El modelo base puede presentar sesgos en la generacion de imagenes (representacion de personas, culturas y estereotipos); no se documentan mitigaciones en la model card.
- Riesgo de alucinacion visual: el modelo puede generar texto ilegible o elementos incoherentes en las imagenes, especialmente en resoluciones altas.
- La funcionalidad imagen-a-imagen es experimental, sin condicionamiento por mascara ni imagen de referencia separada, y usa el codificador VAE original en CPU.
- El rendimiento es lento en comparacion con GPU dedicadas: varios minutos por imagen de 1024x1024.
- La primera ejecucion por encima de 1.048.576 pixeles compila un grafo de atencion compartido que anade unos 54 MB y tiempo adicional.
- No se dispone de informacion sobre idiomas soportados ni sobre el dataset de entrenamiento del modelo base.
- El repo tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tomoali/MiniMax-H3-Image-ryzen-ai-npu
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Repositorio del generador: https://github.com/tomhda/minimax-h3-image-ryzen-ai-npu
- Nodos ComfyUI: https://github.com/tomhda/ComfyUI-tomhda-RyzenAI-NPU
- Instalacion: https://github.com/tomhda/minimax-h3-image-ryzen-ai-npu#install
- Workflows ComfyUI: https://github.com/tomhda/ComfyUI-tomhda-RyzenAI-NPU#minimax-h3-image
- Benchmarks y grafos NPU: https://github.com/tomhda/minimax-h3-image-ryzen-ai-npu#fast-mode-and-2k-generation
- Documentacion Ryzen AI Software 1.8.0: https://ryzenai.docs.amd.com/en/1.8/inst.html
