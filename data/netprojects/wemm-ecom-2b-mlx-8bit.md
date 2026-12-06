# netprojects/WeMM-Ecom-2B-MLX-8bit

## Resumen

WeMM-Ecom-2B es un modelo de visión-lenguaje especializado en comercio electrónico desarrollado por Tencent (WeChat Vision), afinado a partir de Qwen3.5. Lee imágenes de producto, varias imágenes simultáneamente y vídeo junto con texto, en chino e inglés, y resuelve tareas típicas de catálogo y atención al cliente: generación de títulos y descripciones, extracción de atributos, comparación de listados y respuesta a preguntas sobre productos.

La ficha que nos ocupa es la conversión a MLX de 8 bits publicada por NetProjects (Internet Projects Ltd), no el modelo original. Empaqueta los pesos de `tencent/WeMM-Ecom-2B` (revisión `6ae63ec`) en formato MLX con cuantización afina de 8 bits y grupo de 64, incluye el codificador visual y ocupa 2,7 GB en disco. Está pensada para ejecutarse en Apple Silicon mediante `mlx-vlm` y `mlx-lm`, con servidor compatible con la API de OpenAI.

El interés de esta build es práctico: permite desplegar un VLM de 2.213.241.664 parámetros en un Mac con memoria unificada modesta (3,5 GB de pico en la prueba de imagen) manteniendo un 98,3 % de coincidencia en el siguiente token respecto a los pesos bf16 originales y un KL medio de 0,0010. El modelo base incorpora modo híbrido de razonamiento: el pensamiento está desactivado por defecto (Instruct Mode) y se activa por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia Qwen3.5), codificador visual incluido; identificador interno `qwen3_5` |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afina, group size 64 (esta build); existe build MLX de 4 bits del mismo autor |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 2,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un VLM construido sobre Qwen3.5 de Alibaba Cloud, con un codificador visual que procesa imágenes y vídeo y un decodificador de lenguaje que recibe las representaciones visuales junto con el texto. Soporta entradas de una o varias imágenes en la misma petición y entradas de vídeo. El modo de razonamiento es híbrido: por defecto responde en modo instructivo y, si se activa `enable_thinking`, emite primero un bloque de razonamiento (etiquetas think) y después la respuesta.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card remite a la ficha original de Tencent para el método. La conversión de NetProjects no reentrena nada: verifica que todos los ficheros del modelo original coinciden en tamaño y SHA-256, cuantiza los pesos a 8 bits y conserva sin cambios el tokenizer, la plantilla de chat y los ficheros del procesador. La validación se hizo con 10 prompts cortos en inglés y chino (4 con pensamiento activado, 6 desactivado) y 353 posiciones forzadas por profesor, midiendo acuerdo del siguiente token y divergencia KL frente a los pesos bf16.

## Capacidades

- Comprensión de imágenes de producto: identificación de categoría, color, precio visible y otros atributos textuales en la imagen.
- Razonamiento sobre múltiples imágenes en una misma petición, útil para comparar variantes o listados distintos.
- Comprensión de vídeo junto con texto.
- Generación de texto comercial: títulos de producto, descripciones y puntos de venta.
- Modo de razonamiento conmutables por petición mediante `enable_thinking` (Instruct Mode por defecto).
- Conversación multi-turno con plantilla de chat compatible con `mlx-vlm`.
- Servicio mediante API compatible con OpenAI a través de `mlx_vlm.server`.
- Capacidades multilingües limitadas a chino e inglés.
- No se documenta soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Generación de fichas de producto: a partir de una foto, el modelo produce un título corto y tres puntos de venta; el ejemplo de la model card lo ejecuta con `mlx_vlm.generate` sobre una imagen local, adecuado para prellenar catálogos antes de revisión humana.
- Extracción de atributos para catálogo: identificación de color, tipo de prenda y precio a partir de la imagen, como se comprobó con la camiseta azul de precio ¥99, para poblar campos estructurados de un PIM.
- Comparación de listados duplicados: con dos imágenes en la misma petición y pensamiento activado, el modelo explica diferencias entre variantes (por ejemplo, la misma camiseta en azul y en verde), útil en moderación de marketplace.
- Atención al cliente sobre producto: responder preguntas del comprador en chino o inglés adjuntando la foto del artículo, con el servidor OpenAI-compatible de `mlx_vlm.server` como backend.
- Análisis de vídeo de producto: revisión de clips de demostración para extraer descripciones o detectar discrepancias con la ficha, gracias al soporte de entrada de vídeo.
- Prototipado local en Mac: evaluación de un VLM de comercio electrónico en un portátil Apple Silicon sin GPU dedicada, con 3,5 GB de pico en pruebas de imagen, antes de decidir un despliegue mayor.
- Generación de contenido multilingüe zh/en para marketplaces transfronterizos, aprovechando que el modelo maneja ambos idiomas de forma nativa.

## Benchmarks y rendimiento

La model card de esta build no reproduce cifras numéricas de benchmarks; remite a las tablas del modelo original de Tencent, publicadas como imágenes. Los únicos datos numéricos propios de la conversión son los de fidelidad frente a los pesos bf16:

| Metrica | MLX 8 bits | MLX 4 bits |
|---|---|---|
| Tamano en disco | 2,7 GB | 1,7 GB |
| Mismo siguiente token que el original bf16 | 98,3 % | 92,1 % |
| KL medio frente al original | 0,0010 | 0,0808 |
| Memoria pico, prueba de imagen | 3,5 GB | 2,6 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible para esta build.

## Requisitos de hardware

- VRAM o memoria unificada: 3,5 GB de pico en la prueba de imagen con la build de 8 bits; 2,6 GB con la de 4 bits.
- Hardware objetivo: Apple Silicon con MLX (probado en MacBook Pro M5 Max de 128 GB con mlx 0.32.4 y mlx-vlm 0.7.11).
- GPU NVIDIA: no es el destino de esta build; para CUDA habría que usar los pesos originales de Tencent.
- Cabe en cualquier Mac Apple Silicon con al menos unos 4-5 GB de memoria libre para la build de 8 bits; la de 4 bits está pensada para equipos con menos memoria.
- Despliegue: `mlx-vlm` (CLI y API Python), `mlx_vlm.server` con API compatible con OpenAI, y etiquetas que mencionan `mlx-lm` y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-2B (MLX 8 bits, esta ficha) | 2,21 B | no disponible | zh, en | Apache-2.0 | MLX, Apple Silicon |
| WeMM-Ecom-2B (MLX 4 bits, mismo autor) | 2,21 B | no disponible | zh, en | Apache-2.0 | MLX, Apple Silicon, 1,7 GB |
| tencent/WeMM-Ecom-2B (original bf16) | 2,21 B | no disponible | zh, en | Apache-2.0 | Pesos originales, referencia de calidad |
| Qwen3.5 (modelo base) | no disponible | no disponible | no disponible | Apache-2.0 (según NOTICE) | Diversos formatos |

No se dispone de datos de rendimiento comparado entre estas variantes más allá de la fidelidad frente al bf16 indicada arriba.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no hay soporte documentado de castellano.
- Especializado en comercio electrónico: su comportamiento fuera de ese dominio no está validado.
- Riesgo de alucinación en la lectura de precios, atributos o textos pequeños dentro de imágenes; conviene verificar contra la fuente.
- La cuantización a 8 bits introduce una divergencia pequeña pero no nula (98,3 % de acuerdo en el siguiente token); para evaluación de calidad estricta, usar los pesos bf16 originales.
- Longitud de contexto no documentada; no planificar conversaciones largas sin medir el comportamiento real.
- No se documenta soporte de tool calling ni de function calling.
- Build no oficial de Tencent: publicada por NetProjects, sin afiliación con Tencent ni Alibaba; la licencia Apache-2.0 se hereda del modelo original y el fichero `LICENSE` es el de Tencent.
- Uso comercial permitido por Apache-2.0, pero revisar la sección de terceros relativa a Qwen3.5 (Alibaba Cloud) incluida en el `LICENSE`.
- Solo para Apple Silicon; no utilizable directamente en CUDA sin reconvertir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeMM-Ecom-2B-MLX-8bit
- Build MLX de 4 bits: https://huggingface.co/netprojects/WeMM-Ecom-2B-MLX-4bit
- Modelo original de Tencent: https://huggingface.co/tencent/WeMM-Ecom-2B
- Perfil del autor de la conversión: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
