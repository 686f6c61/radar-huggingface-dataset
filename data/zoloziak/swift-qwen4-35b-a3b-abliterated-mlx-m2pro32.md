# zoloziak/Swift-Qwen4-35B-A3B-Abliterated-mlx-m2pro32

## Resumen

Swift-Qwen4-35B-A3B-Abliterated-mlx-m2pro32 es una cuantización MLX creada por el usuario zoloziak a partir de andrewting/Swift-Qwen4-35B-A3B-Abliterated, una variante "abliterated" (sin comportamiento de rechazo) del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token con 256 expertos por capa. El modelo original es un finetune orientado a eficiencia de tokens; la versión abliterated elimina la negativa a responder manteniendo, según el editor del modelo base, la capacidad prácticamente intacta (84,65 % frente a 84,70 % en su conjunto de pruebas privado).

La aportación específica de esta ficha es una receta de cuantización mixta diseñada para caber y funcionar en un Apple M2 Pro con 32 GB de memoria unificada. En lugar de una cuantización uniforme a 4 bits, asigna 8 bits a las capas sensibles (atención, embeddings, router, experto compartido, cabeza MTP, lm_head), 4 y 5 bits a los expertos dispersos y deja la torre de visión en BF16, logrando 36,2 GB de pesos con una media de 5,17 bits por peso.

Es relevante porque ilustra una técnica práctica de cuantización consciente de la sensibilidad por tensor para modelos MoE en Apple Silicon, y porque el modelo base presume de una métrica poco habitual en ablations: una tasa de rechazo de 0/57 con pérdida de capacidad mínima medida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (código `qwen4_moe`, 256 expertos por capa, 8 activos a la vez, experto compartido y embedding n-gram) |
| Parámetros totales | 35B (etiqueta del nombre; recuento no verificado) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX mixta: 4 bits (group size 64) en `gate_proj`/`up_proj` de expertos; 5 bits (group size 64) en `down_proj` de expertos; 4 bits (group size 32) en shards de embedding n-gram; 8 bits (group size 128) en experto compartido; 8 bits (group size 64) en cabeza MTP, router, atención, embeddings y `lm_head`; BF16 sin cuantizar en la torre de visión. Media: 5,17 bits por peso |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 894 módulos cuantizados, 36,2 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Cada capa contiene 256 expertos, de los que se activan 8 simultáneamente, e incluye un experto compartido, un router, un embedding n-gram y una cabeza MTP (multi-token prediction). La variante "Swift" es un finetune del Qwen4-35B-A3B orientado a eficiencia de tokens; posteriormente andrewting aplicó una edición "abliterated" que elimina el comportamiento de rechazo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La receta de cuantización de esta versión no es uniforme. El autor razona que una cuantización 4-bit homogénea desperdicia presupuesto de bits: los tensores que determinan la calidad (atención, embeddings, router, experto compartido y cabeza MTP) quedan empobrecidos mientras se gastan los mismos bits en 10.240 expertos dispersos de los que solo se activan 8 a la vez. Para compensarlo, aplica 8 bits a las clases sensibles, 5 bits a `down_proj` de expertos, 4 bits a `gate_proj`/`up_proj` de expertos y a los shards de embedding n-gram, y mantiene la torre de visión en BF16. Los detalles están en `recipe-m2pro32.json` y en los overrides por tensor de `config.json` (894 módulos cuantizados).

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B con ~3B activos por token.
- Capacidad de visión gracias a la torre de visión, que se conserva en BF16 sin cuantizar.
- Soporte de tool calling y formato de llamada a herramientas según la arquitectura del modelo base (el evaluación local de formato de tool-call está pendiente según el autor).
- Idoneidad para tareas de agente y razonamiento multi-paso (también pendiente de evaluación local según el autor).
- Comportamiento "abliterated": la variante base reporta 0/57 rechazos en el conjunto de prueba privado del editor frente a 84,65 % de capacidad (vs. 84,70 % del modelo sin editar sobre 636 ítems).
- Multilingüe: no disponible (los idiomas no se especifican en la información proporcionada; el autor menciona evaluación de eslovaco pendiente).

## Casos de uso

- Despliegue local en MacBook Pro con Apple M2 Pro de 32 GB: esta cuantización está dimensionada para ese equipo concreto, con el conjunto de trabajo en memoria y los expertos en frío paginados desde SSD, lo que permite ejecutar un MoE de 35B en un portátil sin VRAM discreta.
- Prototipado de agentes con llamada a herramientas en local: el modelo soporta tool calling y razonamiento multi-paso, útil para desarrollo en portátil sin depender de la nube.
- Investigación sobre cuantización consciente de sensibilidad: el repositorio incluye `recipe-m2pro32.json` y overrides por tensor que sirven como referencia reproducible para estudiar cuantizaciones mixtas en MoE.
- Experimentos de eliminación de rechazos (abliteration) y su efecto en la calidad: el modelo base documenta una evaluación de rechazos y capacidad que permite analizar el compromiso entre alineación y utilidad.
- Tareas multimodales en local: al conservar la torre de visión en BF16, es adecuado para descripción de imágenes o preguntas visuales en un entorno de escritorio.
- Evaluación de modelos MoE en MLX: sirve como caso de estudio de rendimiento, latencia y paginación de SSD en Apple Silicon (aunque los datos de rendimiento están pendientes de medir).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta cuantización; el autor indica explícitamente que la evaluación local (tareas de agente, calibración, eslovaco, formato de tool-call, tok/s, paginación de SSD) está pendiente y que no reclama cifras hasta medirlas.

Único dato numérico aportado, correspondiente al modelo base abliterated (prueba sellada del editor, 636 ítems):

| Métrica | Modelo base abliterated | Modelo sin editar |
|---|---|---|
| Rechazos | 0/57 | no disponible |
| Capacidad | 84,65 % | 84,70 % |

## Requisitos de hardware

- Unidad de memoria unificada objetivo: Apple M2 Pro con 32 GB; el repositorio ocupa 36,2 GB (5,17 bits por peso), con conjunto de trabajo en RAM y expertos en frío paginando desde SSD.
- GPU recomendadas: Apple Silicon (MTL) con 32 GB de memoria unificada para esta receta concreta; para modelos comparables de 35B se recomendarían GPUs con ≥ 24-48 GB de VRAM según cuantización, aunque no hay datos específicos publicados para esta versión.
- Compatibilidad con GPU de consumo: diseñada para Apple Silicon de 32 GB; no hay datos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: MLX, concretamente `mlx-vlm` >= 0.8.6 (incluye el código del modelo `qwen4_moe`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles (el autor indica que la medición de tok/s y paginación de SSD está pendiente).

## Comparativa con modelos similares

No se dispone de datos comparativos contrastados para esta cuantización concreta. Referencias dentro de la misma familia:

| Modelo | Formato | Tamaño | Bits por peso | Licencia | Notas |
|---|---|---|---|---|---|
| zoloziak/Swift-Qwen4-35B-A3B-Abliterated-mlx-m2pro32 | MLX safetensors | 36,2 GB en repo | 5,17 media (mixta) | Apache 2.0 | Cuantización específica para M2 Pro 32 GB |
| andrewting/Swift-Qwen4-35B-A3B-Abliterated | safetensors | no disponible | no disponible | Apache 2.0 | Modelo base abliterated del que deriva |
| Qwen4-35B-A3B | safetensors | no disponible | no disponible | no disponible | Arquitectura MoE de 35B/~3B activos de la que parte Swift |

## Limitaciones y advertencias

- La cuantización está dimensionada para Apple Silicon (M2 Pro 32 GB); su comportamiento en otras plataformas o GPUs no está documentado.
- La evaluación local está pendiente: no hay cifras de tok/s, latencia ni calidad tras la cuantización.
- El modelo base es "abliterated", lo que implica ausencia deliberada de mecanismos de rechazo; el riesgo de generar contenido inapropiado o no seguro aumenta y se recomienda filtrar en producción.
- Riesgo de alucinación inherente a modelos de este tamaño y a la cuantización mixta en tensores sensibles (aunque los 8 bits se aplican precisamente a las capas críticas).
- Idiomas soportados no disponibles; el autor menciona evaluación de eslovaco pendiente, pero no hay confirmación multilingüe.
- Longitud de contexto no disponible.
- Licencia Apache 2.0 heredada del modelo base; se recomienda revisar los términos de los modelos upstream (Qwen4, Swift, abliterated) antes de uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.
- Repositorio con 0 descargas y 0 me gusta: no hay evidencia de uso o validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zoloziak/Swift-Qwen4-35B-A3B-Abliterated-mlx-m2pro32
- Modelo base: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Librería de ejecución: mlx-vlm (requiere >= 0.8.6)
- Receta de cuantización: `recipe-m2pro32.json` (incluido en el repositorio)
- Configuración con overrides: `config.json` (incluido en el repositorio)
