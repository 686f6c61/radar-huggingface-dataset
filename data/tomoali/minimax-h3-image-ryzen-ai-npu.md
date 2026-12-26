# Tomoali/MiniMax-H3-Image-ryzen-ai-npu

## Resumen

MiniMax-H3-Image-ryzen-ai-npu es un port no oficial de MiniMax-H3-Image (modelo texto-a-imagen de MiniMax) que ejecuta la inferencia sobre la NPU XDNA 2 de los procesadores AMD Ryzen AI. Lo publica el usuario Tomoali en Hugging Face y el codigo de ejecucion vive en un repositorio de GitHub del mismo autor. El objetivo es llevar un modelo de difusion de gran tamano a hardware de consumo con NPU integrada, cuantizando las proyecciones lineales a int4 y compilando los grafos de atencion para los kernels de la NPU.

El paquete de pesos ocupa 21,81 GB y se organiza en directorios separados para el DiT (50 capas de diffusion transformer), el VAE (24 capas de decodificador), el refiner de tokens y las proyecciones que corren en CPU. La generacion por defecto es de 1024x1024 y, con el generador actualizado, admite hasta 4.194.304 pixeles (2048x2048, 2688x1536, 1536x2688). Ademas se anaden mejoras como cache de embeddings de prompt, carga paralela de sesiones y un modo experimental de imagen-a-imagen.

Es relevante porque demuestra que un modelo de difusion de ultima generacion puede ejecutarse sin GPU dedicada en un portatil o mini-PC con Ryzen AI, a costa de tiempos de generacion de varios minutos y de requerir Windows 11 y Ryzen AI Software 1.8.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) de 50 capas con VAE de 24 capas decodificador y refiner de tokens; atencion compilada para NPU XDNA 2 |
| Parametros totales | no disponible (el repo pesa 21,81 GB en int4 y el setup descarga 56,04 GB adicionales de text encoder, tokenizer y VAE original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto de texto declarada) |
| Tipos de cuantizacion | int4 asimetrico en las cuatro proyecciones lineales de cada capa DiT y VAE, con entradas y salidas en bf16; tensores de refiner en dtypes originales |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement (etiquetada como "other") |
| Formato de pesos | ONNX (runtime onnxruntime), grafos compilados para NPU y tensores en disco; manifiesto JSON con SHA256 |

## Arquitectura y entrenamiento

El modelo base es MiniMax-H3-Image, un diffusion transformer para generacion de imagenes. Este port mantiene la arquitectura pero adapta el recorrido de inferencia: las cuatro proyecciones lineales de cada una de las 50 capas del DiT y de las 24 capas del VAE se cuantizan a int4 asimetrico con entradas y salidas bf16, y las proyecciones del DiT se dividen por anchura y se rellenan con ceros hasta formas que soportan los kernels de la NPU. La atencion del DiT usa un marco de 1.280 filas hasta 1.024 tokens de imagen y uno de 4.352 filas compartido por las 50 capas para lienzos mayores, con normalizacion Q/K en CPU; tres llamadas DynamicDispatch cubren las 56 cabezas. El decodificador del VAE trabaja por teselas solapadas de 256x256 (25 teselas a 1024x1024, 121 a 2048x2048) y calcula la atencion en CPU.

En el lado de CPU se ejecuta el text encoder (capas 0-49 en streaming) y el refiner de tokens; el VAE encoder original se usa solo para el modo imagen-a-imagen en CPU. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base recibio RLHF o DPO. Las innovaciones destacables del port son la comparticion de un grafo de atencion entre las 50 capas, la carga paralela de cuatro sesiones de proyeccion y un modo de cache de embeddings de prompt reutilizable entre semillas y tamanos.

## Capacidades

- Generacion de imagenes texto-a-imagen con salida por defecto de 1024x1024.
- Generacion nativa de hasta 4.194.304 pixeles: 2048x2048, 2688x1536 y 1536x2688.
- Modo `-Quality2K` para renderizar cerca de 4 MP y reescalar a una salida menor.
- Imagen-a-imagen experimental con `-InitImage` y `-Strength`, mediante seis niveles de ruido y el VAE encoder original en CPU; sin mascara ni condicionamiento por imagen de referencia separada.
- Cache opcional de embeddings de prompt (`-TextCache`) reutilizables entre semillas y tamanos de imagen.
- Integracion con ComfyUI mediante nodos personalizados del autor.
- Ejecucion en la NPU XDNA 2 de Ryzen AI, con el resto del grafo repartido entre CPU y NPU.
- No se documentan capacidades de tool calling, razonamiento, codigo, matematicas, audio ni modo thinking: es un modelo exclusivamente de imagen.

## Casos de uso

- Generacion de ilustraciones en portatil sin GPU: un Ryzen AI 7 PRO 350 con NPU XDNA 2 produce un PNG de 1024x1024 en 3 min 20 s con prompt cacheado, lo que permite generar lotes nocturnos o bajo demanda en un equipo de trabajo sin tarjeta grafica.
- Creacion de fondos y banners de alta resolucion: el generador admite lienzos de hasta 4.194.304 pixeles (2048x2048 o formatos apaisados/verticales como 2688x1536) sin reescalado posterior, adecuado para cabeceras web y material de marketing.
- Variaciones de estilo sobre imagenes existentes: el modo `-InitImage` con `-Strength` permite transformar una imagen de entrada en una version acuarela o pintada seleccionando uno de seis niveles de ruido, util para prototipado visual rapido.
- Automatizacion de pipelines en ComfyUI: los nodos personalizados permiten insertar MiniMax-H3-Image en flujos de trabajo existentes con el resto de nodos de la interfaz, manteniendo la configuracion de los workflows previos.
- Experimentacion academica con hardware de bajo consumo: el paquete permite reproducir inferencias de un DiT de gran tamano en un entorno Windows 11 sin GPU externa, con manifiesto de SHA256 y revisiones fijadas para trazabilidad.
- Generacion de tarjetas y carteles con texto: los ejemplos publicados (carteles de pizarra de cafeteria, carteles de estacion, tarjetas de cumpleanos) muestran el modelo generando rotulos legibles a 1024x1024 y 2048x2048.
- Pruebas de cuantizacion int4 para NPU: el reparto de capas y los grafo compartidos sirven de referencia para desarrolladores que quieran portar otros modelos de difusion a XDNA 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta tiempos de generacion, no metricas de calidad como FID o CLIP score.

| Medicion | Hardware | Resultado |
|---|---|---|
| 1024x1024, prompt cacheado | Ryzen AI 7 PRO 350 | 3 min 20 s |
| 2048x2048 nativo | Ryzen AI 7 PRO 350 | 8 min 35 s |

## Requisitos de hardware

- Windows 11 sobre procesador AMD Ryzen AI con NPU XDNA 2 y su driver.
- Ryzen AI Software 1.8.0, PowerShell 7, Git y una instalacion de conda.
- DLL de ONNX Runtime 1.27.0 de 64 bits, necesaria para la opcion experimental `-ParallelLoad`.
- Espacio en disco: 21,81 GB de archivos del modelo (el repo declara 20,7 GB) mas 56,04 GB de text encoder, tokenizer y VAE original descargados en el setup.
- No requiere GPU dedicada: la inferencia se reparte entre NPU (DiT y VAE decodificador) y CPU (text encoder, refiner, atencion del VAE y normalizacion Q/K).
- Memoria del sistema: no disponible.
- Opciones de despliegue: script `gen.ps1` del repositorio, nodos personalizados de ComfyUI y runtime onnxruntime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 3 min 20 s a 1024x1024 y 8 min 35 s a 2048x2048 con prompt cacheado; throughput no disponible.

## Comparativa con modelos similares

No se encuentran modelos comparables directamente en la informacion proporcionada: el port es especifico de NPU Ryzen AI y no hay datos del modelo base sin cuantizar ni de otros ports a XDNA 2.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-ryzen-ai-npu | no disponible | no disponible (imagen) | 3 min 20 s a 1024x1024 en NPU | minimax-h3-image-community-license-agreement | Hugging Face, uso en Windows 11 con Ryzen AI 1.8.0 |
| MiniMax-H3-Image (base) | no disponible | no disponible | no disponible | licencia comunitaria del modelo base | Hugging Face |
| Otros modelos de difusion ejecutados en NPU Ryzen AI | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un port no oficial del autor Tomoali; consultar el archivo NOTICE del repositorio para ver alcance y responsabilidades.
- Limitado a Windows 11 con NPU XDNA 2 y Ryzen AI Software 1.8.0; no funciona en Linux ni en GPU convencionales con este paquete.
- La licencia minimax-h3-image-community-license-agreement condiciona el uso comercial; revisar el archivo LICENSE antes de desplegar.
- El modo imagen-a-imagen es experimental, no admite mascaras ni condicionamiento por imagen de referencia separada y selecciona un nivel de ruido discreto entre seis.
- La opcion `-SharedAttention` cambia el redondeo de Q/K y puede alterar la imagen para la misma semilla; `-ParallelLoad` esta desactivada por defecto y requiere una DLL concreta.
- Riesgo de sesgo y alucinacion visual del modelo base: no hay informacion sobre composicion del dataset ni evaluaciones de seguridad.
- Tiempos de generacion de varios minutos por imagen, dependientes de la NPU y del cacheo de prompt.
- Idiomas soportados no disponibles; no se documenta calidad multilingue en la generacion de texto dentro de imagen.
- La atencion del VAE y parte de la normalizacion se ejecutan en CPU, lo que limita el rendimiento en procesadores con pocos nucleos.
- El primer calculo por encima de 1.048.576 pixeles construye localmente un grafo de atencion compartido y anade unos 54 MB de disco.
- El repositorio lleva 0 descargas y 1 like en el momento de la consulta: comunidad y soporte muy reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/Tomoali/MiniMax-H3-Image-ryzen-ai-npu
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Repositorio del generador: https://github.com/tomhda/minimax-h3-image-ryzen-ai-npu
- Instrucciones de instalacion: https://github.com/tomhda/minimax-h3-image-ryzen-ai-npu#install
- Benchmarks y grafos NPU: https://github.com/tomhda/minimax-h3-image-ryzen-ai-npu#measured
- Tamanos de imagen: https://github.com/tomhda/minimax-h3-image-ryzen-ai-npu#image-size
- Imagen-a-imagen experimental: https://github.com/tomhda/minimax-h3-image-ryzen-ai-npu#image-to-image
- Nodos de ComfyUI: https://github.com/tomhda/ComfyUI-tomhda-RyzenAI-NPU
- Workflows de ComfyUI: https://github.com/tomhda/ComfyUI-tomhda-RyzenAI-NPU#minimax-h3-image
- Commit de nodos actualizados: https://github.com/tomhda/ComfyUI-tomhda-RyzenAI-NPU/commit/3c26b54bf912073fab87d19fbc0b0186709aec13
- Ryzen AI Software 1.8.0: https://ryzenai.docs.amd.com/en/1.8/inst.html
