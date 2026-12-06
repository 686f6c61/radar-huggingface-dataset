# netprojects/WeMM-Ecom-2B-MLX-4bit

## Resumen

WeMM-Ecom-2B-MLX-4bit es una conversión a formato MLX y cuantización de 4 bits del modelo tencent/WeMM-Ecom-2B, un modelo visión-lenguaje especializado en comercio electrónico desarrollado por Tencent (WeChat Vision) y afinado a partir de Qwen3.5. La conversión la publica NetProjects (Internet Projects Ltd), un tercero no afiliado a Tencent ni a Alibaba, y está pensada específicamente para ejecutarse en Apple Silicon mediante la librería mlx-vlm. El modelo procesa imágenes de producto, varias imágenes simultáneas y vídeo junto con texto, en chino e inglés.

El modelo resuelve tareas típicas de catálogo y listado de productos: generación de títulos, extracción de atributos, comparación entre listados y descripción de diferencias visuales. Incorpora un modo de razonamiento híbrido: el pensamiento está desactivado por defecto (Instruct Mode) y se puede activar por petición mediante el parámetro enable_thinking, lo que permite equilibrar latencia y profundidad de razonamiento.

Con 2.213.241.664 parámetros y un peso de repositorio de 1,7 GB, esta build de 4 bits es la más pequeña de la familia publicada por NetProjects y está orientada a Macs con memoria limitada. La build de 8 bits del mismo autor se recomienda como opción principal por su mayor fidelidad a los pesos originales en bf16; la de 4 bits sacrifica algo de precisión a cambio de menor huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3.5 (familia qwen3_5), con encoder visual incluido; conversión MLX |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (affine), group size 64; existe build de 8 bits del mismo autor |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 (fichero LICENSE de Tencent, sin cambios, con sección de terceros para Qwen3.5) |
| Formato de pesos | safetensors en formato MLX; librería mlx |

## Arquitectura y entrenamiento

El modelo base es un vision-language de la familia Qwen3.5, afinado por Tencent (WeChat Vision) para el dominio del comercio electrónico. Incluye encoder visual y acepta entradas de una o varias imágenes y vídeo junto con texto. La conversión a MLX, realizada con mlx-vlm, preserva el encoder visual en todas las builds y mantiene sin cambios los ficheros de tokenizer, chat template y processor de Tencent. La cuantización aplicada es afín de 4 bits con group size 64, lo que reduce el peso a 1,7 GB.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La model card original de Tencent es la referencia para el método y los escenarios de entrenamiento. La innovación destacable de esta build es la verificación de fidelidad frente a los pesos originales en bf16: sobre 10 prompts cortos en inglés y chino (353 posiciones teacher-forced), la build de 4 bits coincide en el siguiente token con los pesos originales en el 92,1 % de los casos, con una KL media de 0,0808; la build de 8 bits alcanza el 98,3 % y una KL de 0,0010.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes y vídeo.
- Comprensión de imágenes de producto: identificación de objeto, color, precio y atributos visibles.
- Procesamiento de varias imágenes en una misma petición (por ejemplo, comparar dos listados).
- Entrada de vídeo junto con texto.
- Modo de pensamiento híbrido: Instruct Mode por defecto (sin razonamiento explícito) y Thinking Mode activable con enable_thinking, que razona antes de responder.
- Capacidades multilingües limitadas a chino e inglés.
- Servido mediante API compatible con OpenAI a través de mlx_vlm.server.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta soporte explícito de agentes multi-paso en la información disponible.

## Casos de uso

- Generación de títulos y fichas de producto: a partir de una foto de producto, el modelo produce un título corto y puntos de venta; encaja en pipelines de catalogación masiva en Mac.
- Extracción de atributos visuales: identificación de color, tipo de prenda y precio visible en la imagen, útil para enriquecer fichas de catálogo automáticamente.
- Comparación de listados duplicados: con dos imágenes en la misma petición, el modelo describe diferencias entre variantes del mismo producto, adecuado para detección de duplicados en marketplaces.
- Moderación y control de calidad de imágenes de vendedor: verificación de que la imagen coincide con la categoría y atributos declarados en el listado.
- Asistencia a atención al cliente: respuestas en chino o inglés sobre productos a partir de su imagen, con modo instruct para baja latencia.
- Análisis de vídeo de producto: descripción de contenido de vídeos cortos de demostración para generar metadatos o resúmenes.
- Prototipado local en Apple Silicon: desarrollo y pruebas de funcionalidades de visión-lenguaje sin depender de servicios en la nube, gracias al formato MLX y a la API compatible con OpenAI.

## Benchmarks y rendimiento

La model card de esta conversión remite a las tablas de benchmarks de Tencent en la model card original (imágenes de comparativas de comercio electrónico y generales, en modo Instruct y Thinking), pero no reproduce los valores numéricos. No se han publicado resultados de benchmarks numéricos en la información disponible.

Los únicos datos cuantitativos propios de esta build son las métricas de fidelidad frente a los pesos bf16 originales:

| Metrica | Build 4 bits | Build 8 bits |
|---|---|---|
| Coincidencia en siguiente token vs original bf16 | 92,1 % | 98,3 % |
| KL media vs original | 0,0808 | 0,0010 |
| Tamano | 1,7 GB | 2,7 GB |
| Memoria pico en prueba con imagen | 2,6 GB | 3,5 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 2,6 GB de pico en prueba con imagen para la build de 4 bits (3,5 GB para la de 8 bits).
- Hardware objetivo: Apple Silicon (Macs con chip M-series); probado en un MacBook Pro M5 Max de 128 GB con mlx 0.32.4 y mlx-vlm 0.7.11.
- Cabe en cualquier Mac con Apple Silicon y memoria suficiente para el sistema; la build de 4 bits está pensada para equipos con menos memoria.
- No está pensado para GPU NVIDIA ni CUDA; el formato es MLX.
- Despliegue: mlx-vlm (CLI mlx_vlm.generate y API Python), mlx_vlm.server con API compatible con OpenAI, y etiquetas que mencionan lm-studio y mlx-lm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/WeMM-Ecom-2B-MLX-4bit | 2,21 B | no disponible | MLX safetensors 4 bits | Apache-2.0 | Build de 4 bits para Apple Silicon, 92,1 % de coincidencia con bf16 |
| netprojects/WeMM-Ecom-2B-MLX-8bit | 2,21 B | no disponible | MLX safetensors 8 bits | Apache-2.0 | Build recomendada por el autor, 98,3 % de coincidencia, 2,7 GB |
| tencent/WeMM-Ecom-2B | 2,21 B | no disponible | bf16 (original) | Apache-2.0 | Modelo original de Tencent, referencia en bf16 |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se documenta soporte de castellano.
- La cuantización de 4 bits reduce la fidelidad: 92,1 % de coincidencia en siguiente token y KL media de 0,0808 frente al bf16 original, con posible degradación en tareas sensibles.
- Riesgo de alucinación en la descripción de atributos o precios no visibles en la imagen; conviene validar en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto no disponible; no se puede planificar el uso con documentos o conversaciones muy largas sin verificación.
- Diseñado para Apple Silicon; no apto para despliegue en GPU NVIDIA sin otra conversión.
- Licencia Apache-2.0 permite uso comercial, pero el fichero LICENSE es el de Tencent y la sección de terceros de Qwen3.5 debe respetarse; el autor de la conversión no está afiliado a Tencent ni a Alibaba.
- La model card original de Tencent es la fuente autoritativa para benchmarks, escenarios y método; esta build no reproduce sus cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeMM-Ecom-2B-MLX-4bit
- Modelo base original: https://huggingface.co/tencent/WeMM-Ecom-2B
- Build de 8 bits del mismo autor: https://huggingface.co/netprojects/WeMM-Ecom-2B-MLX-8bit
- Perfil del autor de la conversión: https://huggingface.co/netprojects
- Sitio del autor de la conversión: https://netprojects.com
