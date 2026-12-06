# netprojects/WeMM-Ecom-35B-A3B-MLX-6bit

## Resumen

WeMM-Ecom-35B-A3B-MLX-6bit es una conversión a formato MLX del modelo multimodal WeMM-Ecom-35B-A3B desarrollado por Tencent (WeChat Vision), un modelo de visión-lenguaje especializado en comercio electrónico y afinado a partir de Qwen3.5. Esta versión concreta la publica el usuario netprojects y está pensada para ejecutarse en Apple Silicon mediante la librería mlx-vlm, con los pesos cuantizados a 6 bits (afín, tamaño de grupo 64) y el codificador visual incluido.

El modelo resuelve tareas de comprensión y generación sobre imágenes de producto, múltiples imágenes simultáneas y vídeo combinados con texto, en chino e inglés. Es el miembro de tipo mezcla de expertos (MoE) de la familia: 35.107.181.936 parámetros totales con aproximadamente 3B activos por token, 40 capas, 256 expertos y 8 expertos activos por token.

Su relevancia radica en dos factores: por un lado, ofrece un rendimiento específico en dominios de e-commerce superior al de sus alternativas de la misma familia según las cifras de Tencent; por otro, esta conversión permite ejecutar un modelo de 35B con capacidades de visión y vídeo en un Mac con memoria unificada, algo que en formato bf16 resultaría inviable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión-lenguaje), basada en Qwen3.5; 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 35.107.181.936 |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits afín, tamaño de grupo 64 (existen builds de 4 y 8 bits del mismo autor) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), librería mlx |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con codificador visual, derivado de Qwen3.5 mediante fine-tuning por parte de Tencent (WeChat Vision). El modelo base emplea 40 capas con 256 expertos y 8 expertos activos por token, lo que da lugar a unos 3B parámetros activos sobre un total de 35B. Incorpora un codificador visual que procesa imágenes individuales, múltiples imágenes y vídeo, y un modo híbrido de razonamiento ("thinking") activado por defecto y desactivable por petición mediante el parámetro `enable_thinking`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card de esta conversión remite a la tarjeta original de Tencent para los detalles de método y entrenamiento. La conversión a MLX se realizó con mlx-vlm e incluye el codificador visual en todos los builds; los ficheros de tokenizer, plantilla de chat y procesador son los originales de Tencent sin modificar.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes de producto, múltiples imágenes y vídeo.
- Comprensión de imágenes de e-commerce: identificación de producto, color, precio, atributos y comparación entre listados.
- Modo de razonamiento híbrido: thinking activado por defecto y desactivable por petición con `enable_thinking`.
- Procesamiento de varias imágenes en una misma consulta (por ejemplo, comparar dos listados del mismo producto).
- Capacidades multilingües limitadas a chino e inglés.
- Generación de títulos de producto, descripciones y puntos de venta a partir de imágenes.
- Servicio mediante API compatible con OpenAI a través de `mlx_vlm.server`.
- No se ha documentado en la información disponible soporte explícito de tool calling, function calling ni de razonamiento agéntico multi-paso.

## Casos de uso

- Generación automática de fichas de producto: a partir de una foto, el modelo produce un título corto y tres puntos de venta, tal como se muestra en el ejemplo oficial de la model card; adecuado por su especialización en e-commerce y su capacidad de leer atributos visibles como color y precio.
- Comparación de listados duplicados: con dos imágenes en una misma consulta, el modelo puede determinar si dos anuncios corresponden al mismo producto y explicar las diferencias, gracias al soporte de múltiples imágenes.
- Moderación y control de calidad de catálogo: verificación de que las imágenes de producto coinciden con la descripción textual y detección de inconsistencias de color, modelo o precio.
- Análisis de vídeo de producto: descripción y extracción de información de vídeos demostrativos de producto combinados con texto, aprovechando la entrada de vídeo del modelo.
- Atención al cliente en comercio electrónico: respuestas multi-turno en chino o inglés sobre productos a partir de imágenes enviadas por el usuario, con modo instruct para respuestas rápidas y modo thinking para consultas complejas.
- Prototipado local en Apple Silicon: desarrollo y pruebas de pipelines de visión-lenguaje en un MacBook con memoria unificada, sin depender de GPU de datacenter, gracias al build de 6 bits (29,1 GB) y a la API compatible con OpenAI de `mlx_vlm.server`.
- Enriquecimiento de metadatos en pipelines internos: generación de etiquetas, categorías y descripciones a partir de imágenes de catálogo en flujos batch ejecutados localmente.

## Benchmarks y rendimiento

Tencent reporta, según la model card de esta conversión, que sobre 28 benchmarks de e-commerce en 8 escenarios la puntuación media de e-commerce de WeMM-Ecom-35B-A3B supera en +3,92 a Qwen3.5-35B-A3B, en +3,36 a Qwen3.6-35B-A3B y en +8,22 a MiniCPM-V-4.7-35B-A3B; en 64 benchmarks generales la puntuación general es +0,17 sobre Qwen3.5-35B-A3B. Las tablas detalladas por benchmark no están incluidas en el texto disponible (se referencian como imágenes en la tarjeta original).

| Comparación | Diferencia media reportada por Tencent |
|---|---|
| E-commerce (28 benchmarks) frente a Qwen3.5-35B-A3B | +3,92 |
| E-commerce (28 benchmarks) frente a Qwen3.6-35B-A3B | +3,36 |
| E-commerce (28 benchmarks) frente a MiniCPM-V-4.7-35B-A3B | +8,22 |
| General (64 benchmarks) frente a Qwen3.5-35B-A3B | +0,17 |

Fidelidad de la cuantización respecto a los pesos bf16 originales de Tencent (medida por el autor de la conversión):

| Build | Tamano | Mismo siguiente token que el original | KL media vs original | Memoria pico (prueba con imagen) |
|---|---|---|---|---|
| 6 bits (recomendado) | 29,1 GB | 98,8% | 0,0053 | 28,1 GB |
| 8 bits | 37,7 GB | 98,8% | 0,0026 | 36,2 GB |
| 4 bits | 20,4 GB | 94,5% | 0,0265 | 20,1 GB |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM/memoria estimada: 29,1 GB de pesos; memoria pico medida de 28,1 GB en la prueba con imagen sobre un MacBook Pro M5 Max de 128 GB. El build de 4 bits requiere 20,4 GB y el de 8 bits 36,2 GB.
- Hardware objetivo: Apple Silicon con memoria unificada; el autor validó el modelo en un MacBook Pro M5 Max (128 GB). Se necesita un Mac con al menos ~32 GB de memoria unificada para el build de 6 bits con margen, y ~24 GB para el de 4 bits.
- GPU NVIDIA: no aplicable directamente, ya que el formato es MLX; para CUDA habría que usar los pesos originales de Tencent u otra conversión.
- Despliegue: mlx-vlm (versión >= 0.7.11), con CLI `mlx_vlm.generate`, API Python y servidor `mlx_vlm.server` con API compatible con OpenAI. La model card menciona también lm-studio y mlx-lm entre las etiquetas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-35B-A3B-MLX-6bit (esta ficha) | 35B totales, ~3B activos | No disponible | Visión-lenguaje e-commerce, MLX 6 bits | Apache-2.0 | Hugging Face, 76 descargas |
| tencent/WeMM-Ecom-35B-A3B (original) | 35B totales, ~3B activos | No disponible | Visión-lenguaje e-commerce, bf16 | Apache-2.0 | Hugging Face |
| Qwen3.5-35B-A3B | 35B totales, ~3B activos | No disponible | Modelo base multimodal generalista | Apache-2.0 | Hugging Face |
| MiniCPM-V-4.7-35B-A3B | 35B totales, ~3B activos | No disponible | Visión-lenguaje | No disponible | Hugging Face |

Según las cifras de Tencent, WeMM-Ecom supera a Qwen3.5-35B-A3B en +3,92 puntos medios en e-commerce y en +0,17 en general, y a MiniCPM-V-4.7-35B-A3B en +8,22 en e-commerce. Los datos de contexto de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se ha documentado soporte de castellano ni de otros idiomas.
- Es un modelo especializado en e-commerce; su ventaja frente a Qwen3.5 en benchmarks generales es mínima (+0,17), por lo que no es la mejor opción para tareas generales fuera de dominio.
- Riesgo de alucinación inherente a los modelos de visión-lenguaje, especialmente en la lectura de precios, atributos o textos pequeños en imágenes; conviene validar las salidas en producción.
- La cuantización a 6 bits introduce una pequeña desviación respecto a los pesos originales (98,8% de coincidencia en el siguiente token, KL media 0,0053); el build de 4 bits baja al 94,5% y podría degradar tareas finas.
- El formato MLX limita su uso a Apple Silicon; no es desplegable directamente en GPU NVIDIA sin reconversión.
- No se dispone de información sobre sesgos específicos del modelo ni sobre la longitud máxima de contexto, lo que dificulta planificar cargas de contexto largo.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el fichero LICENSE de Tencent (con su sección de terceros para Qwen3.5) y el NOTICE que acredita a Tencent y al equipo de Qwen.
- La model card de esta conversión es del autor de la cuantización (netprojects), no de Tencent; los detalles de entrenamiento deben consultarse en la tarjeta original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeMM-Ecom-35B-A3B-MLX-6bit
- Modelo original de Tencent: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B
- Build de 8 bits: https://huggingface.co/netprojects/WeMM-Ecom-35B-A3B-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/WeMM-Ecom-35B-A3B-MLX-4bit
- Perfil del autor de la conversión: https://ne (enlace truncado en la model card)
