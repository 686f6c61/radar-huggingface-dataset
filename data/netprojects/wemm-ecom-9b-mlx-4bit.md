# netprojects/WeMM-Ecom-9B-MLX-4bit

## Resumen

WeMM-Ecom-9B-MLX-4bit es una conversión al framework MLX de Apple Silicon del modelo WeMM-Ecom-9B, desarrollado por Tencent (WeChat Vision) y afinado a partir de Qwen3.5. Se trata de un modelo de visión-lenguaje orientado al dominio del comercio electrónico, capaz de procesar imágenes de producto, múltiples imágenes simultáneas y vídeo junto con texto, en chino e inglés. Esta versión concreta, publicada por NetProjects (Internet Projects Ltd), cuantiza los pesos a 4 bits en formato afín con tamaño de grupo 64, reduciendo el repositorio a 6,0 GB e incluyendo el codificador visual.

El modelo resuelve tareas típicas de catálogo y atención al cliente en e-commerce: generación de títulos y descripciones de producto, comparación entre listados, extracción de atributos visuales y razonamiento multimodal. Incorpora un modo de razonamiento híbrido (thinking) activado por defecto, que puede desactivarse por petición mediante el parámetro `enable_thinking`, lo que permite alternar entre respuestas directas y cadenas de razonamiento más elaboradas.

Su relevancia actual radica en que permite ejecutar un VLM de 9.400 millones de parámetros especializado en e-commerce en hardware Apple Silicon de consumo, sin GPU dedicada, gracias a la cuantización 4-bit de MLX. No obstante, esta build 4-bit es la de menor fidelidad respecto a los pesos bf16 originales de las tres publicadas por NetProjects (6-bit, 8-bit y 4-bit), con un 94,2 % de coincidencia en el siguiente token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen3.5, tag `qwen3_5`), con codificador visual incluido |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, group size 64 (esta build); el autor publica también 6-bit y 8-bit |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantización 4-bit |

## Arquitectura y entrenamiento

WeMM-Ecom-9B es un modelo vision-lenguaje construido sobre Qwen3.5 (Qwen Team, Alibaba Cloud) y afinado por Tencent WeChat Vision para el dominio del comercio electrónico. La arquitectura combina un codificador visual con un modelo de lenguaje transformer; esta conversión MLX incluye el codificador visual en los pesos. El modelo acepta entradas de una o varias imágenes y vídeo junto con texto, y emplea una plantilla de chat propia de Tencent (sin modificar en esta build).

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se documenta el modo de razonamiento híbrido: el thinking está activado por defecto y puede desactivarse por petición con `enable_thinking`, con parámetros de muestreo recomendados distintos para cada modo (temperatura 0,7 / top_p 0,8 en modo instruct; temperatura 1,0 / top_p 0,95 en modo thinking; top_k 20 y presence_penalty 1,5 en ambos). La conversión a MLX se realizó con mlx-vlm 0.7.11 sobre mlx 0.32.4, verificando hashes SHA-256 de los ficheros fuente y midiendo la fidelidad frente a los pesos bf16 originales: 94,2 % de coincidencia en el siguiente token y KL media de 0,0517 para esta build 4-bit.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes de producto.
- Procesamiento de múltiples imágenes en una misma petición (por ejemplo, comparar dos listados).
- Comprensión de vídeo junto con texto.
- Generación de títulos de producto, descripciones y puntos de venta a partir de una imagen.
- Extracción de atributos visuales: color, tipo de producto, precio visible en la imagen.
- Modo de razonamiento híbrido: thinking activado por defecto, desactivable por petición con `enable_thinking`.
- Capacidades multilingües limitadas a chino e inglés.
- Servido mediante `mlx_vlm.server` con API compatible con OpenAI.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Generación automática de fichas de producto: a partir de una foto, el modelo produce un título corto y tres puntos de venta, como muestra el ejemplo oficial de la model card con `mlx_vlm.generate`.
- Comparación de listados duplicados: con dos imágenes en la misma petición y thinking activado, el modelo explica las diferencias entre dos publicaciones del mismo producto (verificado con una camiseta azul y otra verde).
- Enriquecimiento de catálogos: extracción de atributos visuales (color, tipo de prenda, precio en etiqueta) para completar metadatos de inventario en chino o inglés.
- Moderación y control de calidad de imágenes de producto: detección de discrepancias entre la imagen y la descripción textual del listado.
- Asistencia al vendedor: generación de respuestas a preguntas frecuentes sobre un artículo a partir de su imagen y especificaciones.
- Análisis de vídeo de producto: descripción y resumen de contenido promocional en vídeo combinado con texto.
- Despliegue local en portátiles Apple Silicon para prototipado de pipelines de e-commerce sin depender de servicios en la nube, gracias a los 6,0 GB de pesos y 6,6 GB de memoria pico en la prueba con imagen.

## Benchmarks y rendimiento

La model card de esta conversión remite a las tablas de benchmarks de Tencent en la model card original (imágenes `ecommerce-benchmarks.png`, `ecommerce-instruct-table.png`, `ecommerce-thinking-table.png`, `general-benchmarks.png`, `general-instruct-table.png`, `general-thinking-table.png`), pero los valores numéricos no están incluidos en el texto proporcionado. No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos de fidelidad de la conversión son los siguientes, medidos por NetProjects frente a los pesos bf16 originales (10 prompts cortos en inglés y chino, 345 posiciones con teacher forcing):

| Build | Tamano | Mismo siguiente token | KL media vs original | Memoria pico (prueba con imagen) |
|---|---|---|---|---|
| 6-bit (recomendada) | 8,2 GB | 98,0 % | 0,0043 | 8,7 GB |
| 8-bit | 10,4 GB | 99,1 % | 0,0008 | 10,8 GB |
| 4-bit (esta build) | 6,0 GB | 94,2 % | 0,0517 | 6,6 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 6,6 GB de pico en la prueba con imagen para la build 4-bit (medido en un MacBook Pro M5 Max de 128 GB).
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA ni CUDA.
- Cabe en portátiles Mac con memoria unificada moderada; la build 6-bit (8,7 GB de pico) requiere más margen y la 8-bit (10,8 GB de pico) aún más.
- Despliegue: `mlx-vlm` (versión >= 0.7.11), `mlx_vlm.generate` para CLI y Python, `mlx_vlm.server` para API compatible con OpenAI. Los tags mencionan también lm-studio y mlx-lm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-9B-MLX-4bit (esta ficha) | 9.409.813.744 | no disponible | MLX 4-bit, Apple Silicon | Apache-2.0 | Hugging Face, 63 descargas |
| WeMM-Ecom-9B-MLX-6bit | mismo modelo base | no disponible | MLX 6-bit, 8,2 GB | Apache-2.0 | Hugging Face (recomendada por el autor) |
| WeMM-Ecom-9B-MLX-8bit | mismo modelo base | no disponible | MLX 8-bit, 10,4 GB | Apache-2.0 | Hugging Face |
| tencent/WeMM-Ecom-9B (original) | mismo modelo base | no disponible | bf16, safetensors | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada; la comparación se limita a las distintas builds del mismo modelo base.

## Limitaciones y advertencias

- Esta build 4-bit es la de menor fidelidad de las tres publicadas: 94,2 % de coincidencia en el siguiente token y KL media de 0,0517 frente a los pesos originales, lo que puede degradar respuestas en tareas sensibles.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano.
- Longitud de contexto no especificada en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de fiabilidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el fichero `LICENSE` es el de Tencent, con sección de terceros para Qwen3.5 (Alibaba Cloud, Apache-2.0); conviene revisarlo antes de producción.
- Publicado por NetProjects, no afiliado a Tencent ni a Alibaba; la conversión no está respaldada oficialmente por el autor original.
- Dependencia de MLX y Apple Silicon: no ejecutable en GPU NVIDIA sin reconversión.
- El thinking está activado por defecto, lo que incrementa el consumo de tokens; desactivarlo con `enable_thinking=False` para respuestas directas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeMM-Ecom-9B-MLX-4bit
- Modelo base original: https://huggingface.co/tencent/WeMM-Ecom-9B
- Build 6-bit: https://huggingface.co/netprojects/WeMM-Ecom-9B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/WeMM-Ecom-9B-MLX-8bit
- Perfil del autor de la conversión: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
