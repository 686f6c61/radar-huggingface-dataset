# UniversalMetricMismatch/Qwen4-35B-A3B-V-CORE-L1

## Resumen

Qwen4-35B-A3B-V-CORE-L1 es una version comprimida del modelo MoE Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos, 256 expertos), publicada por el usuario UniversalMetricMismatch. La compresion se realiza mediante proyecciones autoduales sobre la red D4 (Z=24, Delta_V256=6.291456, Le_0=0.024), una tecnica de cuantizacion geometrica que el autor denomina "3.56x Geometric Quantization". Los routers MoE y las capas RMSNorm se mantienen en precision nativa.

El modelo es multimodal de tipo image-text-to-text y esta pensado para tareas de vision y lenguaje, con soporte declarado de ingles y ruso. Su relevancia practica es limitada: se trata de un experimento de cuantizacion geometrica con licencia CC BY-NC-ND 4.0 (no comercial, sin derivados), publicado en diciembre de 2026 y con solo 297 descargas.

El repositorio ocupa 32,0 GB en 33 shards en formato safetensors, con pesos en 8 bits y metadatos del Hub que indican 30.198.013.227 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 256 expertos |
| Parametros totales | 35B (30.198.013.227 segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion geometrica D4 (8-bit, "3.56x Geometric Quantization") |
| Idiomas soportados | Ingles, ruso |
| Licencia | CC BY-NC-ND 4.0 |
| Formato de pesos | safetensors (33 shards, 32 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos y 3.000 millones de parametros activos sobre 35.000 millones totales. La variante V-CORE-L1 no es un reentrenamiento: es una compresion post-entrenamiento mediante proyecciones sobre la red D4, una retícula autodual en cuatro dimensiones. El autor reporta los parametros Z=24, Delta_V256=6.291456 y Le_0=0.024 como caracteristicas de la proyeccion. Los routers de todos los expertos y las capas RMSNorm se conservan en precision nativa para preservar el enrutamiento.

No se dispone de informacion sobre el dataset de entrenamiento original de Qwen4-35B-A3B, el numero de tokens, ni si hubo RLHF o DPO. El autor menciona una prueba formal en Lean 4 de 120 modulos sin `sorry`, pero el enlace DOI aparece truncado en la model card y no es verificable. No se documenta ninguna innovacion adicional en decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Capacidades multilingues limitadas a ingles y ruso segun la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion geometrica: el modelo sirve como caso de estudio para investigadores que quieran medir la perdida de calidad de las proyecciones D4 frente al modelo base en tareas de vision-lenguaje.
- Investigacion academica no comercial: la licencia CC BY-NC-ND permite uso en estudios comparativos de compresion de modelos MoE, siempre que no se redistribuyan versiones modificadas.
- Analisis de imagenes con descripcion en ingles o ruso: el pipeline image-text-to-text permite generar descripciones o responder preguntas sobre imagenes en esos dos idiomas.
- Reproduccion de experimentos: el script `run_vcore.py` incluido en el repo facilita cargar el modelo con `transformers` y `accelerate` para replicar resultados del autor.
- Docencia sobre redes D4 y reticulos autoduales: el modelo ilustra de forma aplicada conceptos de geometria de reticulos en compresion de redes neuronales.
- Prototipado interno no comercial: equipos de investigacion pueden probar el modelo en entornos de laboratorio para comparar calidad frente a cuantizaciones estandar (GPTQ, AWQ).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 32 GB para cargar los 33 shards en 8 bits; con overhead de activaciones y cache KV, se recomienda 40-48 GB.
- GPU recomendadas: A100 40GB/80GB, H100, L40S. En consumer GPU solo cabe en configuraciones con 48 GB o mas (RTX A6000, RTX 6000 Ada); no cabe en RTX 4090 (24 GB) sin offloading a CPU.
- Opciones de despliegue: el autor proporciona `run_vcore.py` con `transformers` y `accelerate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de cuantizacion geometrica D4 no es compatible con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-V-CORE-L1 | 35B totales / 3B activos | no disponible | CC BY-NC-ND 4.0 | Hugging Face, 297 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Cuantizaciones estandar de Qwen4-35B-A3B (GPTQ/AWQ 8-bit) | 35B totales / 3B activos | no disponible | segun modelo base | Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones convencionales, ya que no se dispone de datos de rendimiento de ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-ND 4.0: prohibido el uso comercial y la distribucion de obras derivadas.
- La model card incluye la etiqueta `TDM-Reservation: 1` y `do-not-scrape`, que restringen el scraping automatizado para entrenamiento de IA sin permiso escrito.
- Al ser una cuantizacion geometrica no estandar, no es compatible con motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que complica el despliegue en produccion.
- Riesgo de degradacion de calidad frente al modelo base por la compresion D4; no hay benchmarks publicados que lo cuantifiquen.
- Solo se declaran ingles y ruso; el resto de idiomas no estan soportados oficialmente.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones publicadas.
- El enlace DOI de la prueba Lean 4 aparece truncado en la model card y no es verificable.
- El modelo tiene 0 likes y 297 descargas, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen4-35B-A3B-V-CORE-L1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ORCID del autor: https://orcid.org/0009-0005-2235-5464
