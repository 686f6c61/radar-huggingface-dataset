# netprojects/WeMM-Ecom-9B-MLX-8bit

## Resumen

WeMM-Ecom-9B-MLX-8bit es la conversión a MLX en cuantización de 8 bits del modelo WeMM-Ecom-9B, desarrollado por Tencent (WeChat Vision) y afinado a partir de Qwen3.5. Se trata de un modelo visión-lenguaje especializado en comercio electrónico que procesa imágenes de producto, múltiples imágenes simultáneas y vídeo junto con instrucciones de texto, tanto en chino como en inglés. La conversión la publica NetProjects (Internet Projects Ltd), un tercero no afiliado a Tencent ni a Alibaba.

El modelo original resuelve tareas típicas del sector e-commerce: generación de títulos y descripciones de producto, extracción de atributos, comparación entre listados y razonamiento visual sobre imágenes o vídeo. Incorpora modo de razonamiento híbrido: el pensamiento está activado por defecto y puede desactivarse por petición mediante el parámetro `enable_thinking`, lo que permite alternar entre un modo instructivo directo y un modo con cadena de razonamiento.

Esta variante concreta está pensada para Apple Silicon: los pesos están cuantizados a 8 bits con cuantización afín y tamaño de grupo 64, ocupan 10,4 GB y se cargan con la librería mlx-vlm. Según las mediciones del conversor, este build reproduce el siguiente token de los pesos bf16 originales en el 99,1 % de las posiciones evaluadas, con una KL media de 0,0008 frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (derivada de Qwen3.5, familia qwen3_5) con codificador visual incluido |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, tamaño de grupo 64 (existen builds de 6 y 4 bits del mismo autor) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es WeMM-Ecom-9B de Tencent, un modelo visión-lenguaje construido mediante ajuste fino supervisado sobre Qwen3.5 de Alibaba Cloud. La arquitectura es un transformer multimodal con codificador visual que acepta una o varias imágenes, vídeo y texto en la misma conversación, y que mantiene el tokenizador, la plantilla de chat y los ficheros de procesador originales de Tencent sin modificaciones. El modelo incorpora razonamiento híbrido: un modo con pensamiento activado por defecto y un modo instructivo sin pensamiento, seleccionable por petición.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card original de Tencent, que esta ficha no reproduce. La conversión a MLX sí está documentada con rigor: se verificaron los tamaños y hashes SHA-256 de todos los ficheros del repositorio original (revisión `9761812`), se comparó la salida del modelo cuantizado contra los pesos bf16 originales cargados en mlx-vlm sobre 10 prompts cortos en inglés y chino (4 con pensamiento activado y 6 desactivado, 345 posiciones evaluadas con teacher forcing) y se probaron casos con una imagen de producto, con pensamiento activado y con dos imágenes comparadas.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes y vídeo.
- Comprensión de imágenes de producto: identificación del artículo, color, precio y atributos visibles.
- Comparación entre varias imágenes en una misma petición (por ejemplo, dos listados del mismo producto en colores distintos).
- Procesamiento de vídeo junto con texto.
- Modo de razonamiento híbrido: pensamiento activado por defecto, desactivable por petición con `enable_thinking`.
- Generación de contenido comercial: títulos de producto, descripciones y puntos de venta.
- Conversación multi-turno con plantilla de chat de Qwen.
- Capacidades multilingües limitadas a chino e inglés.
- Servido mediante API compatible con OpenAI a través de `mlx_vlm.server`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Generación de títulos y descripciones de producto: a partir de una foto de producto, el modelo produce un título corto y varios puntos de venta; el modo instructivo (pensamiento desactivado) minimiza latencia y el modo con pensamiento mejora la coherencia en catálogos complejos.
- Extracción de atributos de catálogo: identificación de color, tipo de artículo y precio visible en la imagen para poblar fichas de producto de forma semiautomática, como demuestra la prueba del conversor con una camiseta azul y una etiqueta de 99 yuanes.
- Detección de duplicados y comparación de listados: con dos imágenes en la misma petición, el modelo explica las diferencias entre dos publicaciones del mismo producto, útil para control de calidad de marketplace.
- Moderación y revisión de contenido visual de e-commerce: análisis de imágenes y vídeo de producto para verificar que la descripción coincide con lo mostrado.
- Asistentes de atención al cliente con soporte visual: el usuario envía una foto de su pedido y el modelo responde en chino o inglés sobre el estado o las características del artículo.
- Análisis de vídeo promocional: revisión de vídeos de producto para extraer información textual o comprobar la presencia de elementos clave.
- Prototipado local en Mac: gracias a la conversión MLX, permite desarrollar y validar flujos multimodales de e-commerce en un portátil Apple Silicon sin depender de infraestructura GPU en la nube.

## Benchmarks y rendimiento

La model card de esta conversión remite a las tablas de benchmarks de Tencent en la model card original, publicadas como imágenes (comparativas de e-commerce y generales, en modo instructivo y con pensamiento), pero no incluye los valores numéricos en texto. No se han publicado resultados de benchmarks en la información disponible.

Sí hay métricas de fidelidad de la cuantización frente a los pesos bf16 originales, medidas por el conversor:

| Build | Tamano | Mismo siguiente token que el original bf16 | KL media vs original | Memoria pico (prueba con imagen) |
|---|---|---|---|---|
| MLX 6 bits (recomendado) | 8,2 GB | 98,0 % | 0,0043 | 8,7 GB |
| MLX 8 bits (este build) | 10,4 GB | 99,1 % | 0,0008 | 10,8 GB |
| MLX 4 bits | 6,0 GB | 94,2 % | 0,0517 | 6,6 GB |

## Requisitos de hardware

- Memoria pico medida para este build: 10,8 GB en una prueba con imagen sobre un MacBook Pro M5 Max de 128 GB.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA ni CUDA.
- En Macs con memoria unificada de 16 GB o más cabe con holgura; el build de 6 bits (8,7 GB de pico) es la opción recomendada para equipos de 16 GB y el de 4 bits (6,6 GB) para Macs con menos memoria.
- Despliegue: `mlx-vlm>=0.7.11` para CLI y Python, y `mlx_vlm.server` para una API compatible con OpenAI. La model card menciona además lm-studio y mlx-lm en las etiquetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-9B-MLX-8bit (este) | 9,41 B | no disponible | Visión-lenguaje e-commerce, MLX 8 bits | Apache-2.0 | Hugging Face, solo Apple Silicon |
| tencent/WeMM-Ecom-9B (original) | 9 B | no disponible | Visión-lenguaje e-commerce, bf16 | Apache-2.0 | Hugging Face |
| netprojects/WeMM-Ecom-9B-MLX-6bit | 9,41 B | no disponible | Misma conversión, 6 bits | Apache-2.0 | Hugging Face |
| netprojects/WeMM-Ecom-9B-MLX-4bit | 9,41 B | no disponible | Misma conversión, 4 bits | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks numéricos para comparar el rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Solo soporta chino e inglés; no hay soporte declarado de castellano.
- Es una conversión de terceros (NetProjects), no oficial de Tencent; los resultados pueden diferir de los pesos originales, aunque la fidelidad medida es alta (99,1 % de coincidencia en el siguiente token).
- Exclusivo para Apple Silicon con MLX; no se puede desplegar en vLLM, TGI ni GPU NVIDIA con este formato.
- La cuantización a 8 bits introduce una desviación pequeña pero no nula respecto al modelo bf16 (KL media de 0,0008).
- No se detallan en la información disponible los sesgos del modelo base, las tasas de alucinación ni las limitaciones de contexto; conviene consultar la model card original de Tencent.
- El modelo está especializado en e-commerce; su rendimiento fuera de ese dominio no está documentado.
- Aunque la licencia es Apache-2.0, el fichero LICENSE es el de Tencent sin modificar e incluye la sección de terceros de Qwen3.5; conviene revisarlo antes de un uso comercial.
- La fecha de creación del repositorio (noviembre de 2026) y las referencias a un MacBook Pro M5 Max indican que se trata de un artefacto muy reciente; la validación en producción es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeMM-Ecom-9B-MLX-8bit
- Modelo base original: https://huggingface.co/tencent/WeMM-Ecom-9B
- Build de 6 bits: https://huggingface.co/netprojects/WeMM-Ecom-9B-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/WeMM-Ecom-9B-MLX-4bit
- Perfil del conversor en Hugging Face: https://huggingface.co/netprojects
- Sitio del conversor: https://netprojects.com
