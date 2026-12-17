# netprojects/Loyal-6GB-MLX-1.75bit

## Resumen

Loyal-6GB-MLX-1.75bit es un reempaquetado sin pérdida de netprojects/Loyal-6GB-MLX (revisión `9741db5c`), un modelo ternario de LoyalAI (original LoyalAI/loyal-6gb) orientado a Apple Silicon mediante la librería mlx-ternary-pack. El modelo original almacena sus pesos ternarios como códigos de 2 bits; este repack los empaqueta a 5 pesos por byte (1,75 bits por peso incluyendo la escala de grupo en fp16), reduciendo el tamaño de los ficheros de pesos de 8,34 GB a 6,82 GB.

No se ha recuantizado nada: los pesos empaquetados son exactamente los originales y, según el autor, los primeros 32 tokens greedy coinciden con el modelo original en ambos modos de carga. La relevancia de esta ficha es práctica: permite ejecutar un modelo ternario de aproximadamente 6 GB de pesos en memorias unificadas de Apple Silicon con menor huella de memoria, a costa de requerir un loader específico (mlx-ternary-pack) en lugar de mlx-lm estándar.

La información disponible no detalla arquitectura, número de parámetros, contexto ni idiomas del modelo base; esta ficha marca esos datos como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ternario; pesos de -1, 0 o +1 por escala de grupo) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternaria empaquetada a 1,75 bits por peso (5 pesos por byte, escala de grupo fp16); 400 capas empaquetadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería MLX; requiere mlx-ternary-pack) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí se especifica es el esquema de cuantización: cada peso empaquetado es -1, 0 o +1 multiplicado por una escala por grupo, almacenado a 5 pesos por byte con escala fp16, lo que da 1,75 bits por peso. El repack mantiene 400 capas empaquetadas y no altera los valores de los pesos.

La innovación técnica del repo es exclusivamente de empaquetado y carga: mlx-ternary-pack añade un loader que permite dos modos. En `--mode small` los pesos permanecen empaquetados en memoria y la decodificación rinde aproximadamente el 90-95 % de la velocidad del 2-bit estándar; en `--mode fast` los pesos se desempaquetan a 2-bit MLX estándar al cargar, con velocidad y memoria del 2-bit original. El autor reporta que los primeros 32 tokens greedy coinciden con el modelo original en ambos modos.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, etiqueta `conversational`).
- Ejecución en Apple Silicon mediante MLX.
- Dos modos de carga con el mismo conjunto de ficheros: `small` (menor memoria) y `fast` (velocidad estándar).
- Servidor compatible con la API de OpenAI mediante `mlx-ternary-pack server`.
- Interfaz de línea de comandos para generación (`generate`) y chat (`chat`).
- Soporte de tool calling, agentes, razonamiento, visión, audio o modo de pensamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el repack reduce los ficheros de pesos de 8,34 GB a 6,82 GB, lo que permite cargar el modelo en equipos Apple Silicon con menos RAM disponible que el build 2-bit original.
- Servicio local compatible con OpenAI: `mlx-ternary-pack server --port 8080` expone una API compatible con OpenAI para integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Prototipado de chat en terminal: el subcomando `chat` permite conversaciones interactivas sin infraestructura adicional.
- Evaluación de modelos ternarios en investigación: al no recuantizar, los resultados de calidad del modelo original son aplicables, lo que facilita reproducir experimentos con menor huella de disco.
- Despliegue en entornos con almacenamiento restringido: la reducción del 20 % en el tamaño de los ficheros de pesos es útil en imágenes de contenedor o equipos con poco espacio.
- Integración en pipelines MLX personalizados: `mlx_ternary_pack.patch_mlx_lm()` permite cargar el modelo desde código Python con `mlx_lm.load`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la velocidad relativa de decodificación en modo `small`, aproximadamente el 90-95 % de la velocidad del 2-bit estándar, y la coincidencia de los primeros 32 tokens greedy con el modelo original.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros de pesos ocupan 6,82 GB; el modo `small` mantiene los pesos empaquetados en memoria (menor huella), mientras que el modo `fast` requiere la memoria del 2-bit original (8,34 GB de pesos).
- GPU recomendadas: Apple Silicon exclusivamente (etiqueta `apple-silicon`, librería MLX); no hay soporte documentado para GPU NVIDIA.
- Cabe en consumer GPU: no aplica; está pensado para memoria unificada de Mac.
- Opciones de despliegue: mlx-ternary-pack (CLI `generate`, `chat` y `server` compatible con OpenAI); mlx-lm y mlx-vlm estándar no pueden cargar la carpeta sin el loader adicional.
- Latencia y throughput: no disponible; solo se indica la velocidad relativa del modo `small` frente al 2-bit estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Loyal-6GB-MLX-1.75bit | no disponible | no disponible | ~90-95 % velocidad 2-bit en modo `small` | apache-2.0 | Hugging Face, requiere mlx-ternary-pack |
| netprojects/Loyal-6GB-MLX (2-bit) | no disponible | no disponible | velocidad estándar 2-bit | apache-2.0 | Hugging Face, MLX estándar |
| LoyalAI/loyal-6gb (original) | no disponible | no disponible | no disponible | apache-2.0 (según el repack) | no disponible |

No se dispone de datos de otros modelos ternarios comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere mlx-ternary-pack: mlx-lm y mlx-vlm estándar no cargan esta carpeta por sí solos.
- Exclusivo de Apple Silicon: no hay soporte documentado para CUDA ni para otras plataformas.
- El modo `small` reduce la velocidad de decodificación al 90-95 % del 2-bit estándar.
- El recuento de parámetros del repo no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- Licencia apache-2.0 según los metadatos; el repo conserva los ficheros de licencia y aviso originales de LoyalAI.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del repack.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Loyal-6GB-MLX-1.75bit
- Modelo base: https://huggingface.co/netprojects/Loyal-6GB-MLX
- Repositorio mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- NetProjects: https://netprojects.com
