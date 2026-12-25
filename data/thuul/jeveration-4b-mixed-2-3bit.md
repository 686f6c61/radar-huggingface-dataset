# Thuul/Jeveration-4B-mixed-2-3bit

## Resumen

Jeveration-4B-mixed-2-3bit es una version cuantizada del modelo de generacion de imagenes texto-a-imagen Jeveration, publicado por el usuario Thuul sobre el modelo base linlinlinlinsdada/Jeveration y sobre el backbone Qwen/Qwen3.5-4B. El modelo original genera imagenes de 512 x 512 pixeles en una sola pasada de avance (*forward pass*) de un Qwen3.5-4B congelado con un adaptador LoRA, y esta variante reduce la descarga de 13,6 GB a 3,97 GB manteniendo los pesos en un rango mixto de 2 a 8 bits.

La cuantizacion es agresiva: el modelo de lenguaje Qwen3.5-4B se almacena a 3 bits (proyecciones up y down del MLP a 2 bits, embedding de tokens a 4 bits), el generador de Jeveration a 6 y 8 bits, y el adaptador LoRA a 8 bits, retrenado por destilacion contra el modelo original para compensar el efecto del backbone cuantizado. El decodificador de imagen se incluye a precision completa (float32), sin cambios respecto al original. El modelo es solo texto-a-imagen: no soporta imagen-a-imagen ni prediccion densa.

Su relevancia ahora es practica: demuestra un formato de pesos cuantizados (MLX affine layout, grupo 64) documentado en `FORMAT.md` y orientado a runtimes que calculen directamente sobre los pesos cuantizados. El ahorro de memoria solo se materializa con un motor de inferencia capaz de hacerlo (el motor de Thuul, no publico, con unos 3,4 GB residentes); el cargador PyTorch incluido expande los tensores y mantiene un pico de unos 28 GB, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-4B congelado con adaptador LoRA (rango 256) y generador de Jeveration; decodificador de imagen de 512 px |
| Parametros totales | No disponible de forma explicita (backbone Qwen3.5-4B de 4B mas adaptador LoRA y generador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: lineares del LM a 2/3 bits, embedding a 4 bits, generador a 6/8 bits, LoRA a 8 bits, decodificador en float32; layout MLX affine, grupo 64 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine layout) |

## Arquitectura y entrenamiento

Jeveration genera una imagen de 512 x 512 en un unico forward pass de Qwen3.5-4B congelado con un adaptador LoRA (rango 256), seguido de un decodificador de imagen y un tokenizador de imagenes TA-TiTok. En esta variante, los lineares del modelo de lenguaje se cuantizan a 3 bits (2 bits para las proyecciones up y down del MLP) y el embedding de tokens a 4 bits; el generador de Jeveration queda en 6 y 8 bits. El decodificador de imagen (`decoder512.pt`) se conserva a precision completa en float32 y es identico al original.

El adaptador LoRA se retreno por destilacion contra el modelo original para compensar el backbone cuantizado, y se almacena a 8 bits. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset. No se menciona uso de RLHF ni DPO. Como innovacion tecnica destaca el formato de pesos cuantizados documentado en `FORMAT.md` (layout MLX affine, grupo 64), pensado para que un runtime calcule directamente sobre los pesos cuantizados sin expandirlos.

## Capacidades

- Generacion de imagenes 512 x 512 exclusivamente a partir de texto (text-to-image).
- Generacion en una sola pasada de avance del backbone con el adaptador LoRA.
- Distribucion de codigos de imagen mas cercana al original que un backbone cuantizado sin destilacion: KL del 45 % al 80 % respecto al modelo original, segun el conjunto de prompts y la implementacion.
- Carga mediante el cargador PyTorch incluido (`jeveration_loader.py`), que expande los tensores cuantizados y construye el pipeline original.
- No soporta tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Prototipado de generacion de imagenes en local: el modelo permita obtener imagenes 512 x 512 con un pipeline de PyTorch reduciendo la descarga de 13,6 GB a 3,97 GB, util en entornos con ancho de banda limitado.
- Evaluacion de formatos de cuantizacion: `FORMAT.md`, `golden_set.json` y `scan_prompts.json` permiten implementar y validar lectores del layout MLX affine con codigos superiores esperados.
- Investigacion sobre destilacion de adaptadores LoRA: el repositorio documenta la receta de cuantizacion (`quantization.json`, `lora_quantization.json`) y los cambios respecto al modelo original, util para estudios de compresion.
- Despliegue en servidores con espacio de disco restringido: la huella de descarga de 3,97 GB frente a 13,6 GB facilita almacenar y distribuir el modelo en repositorios o nodos con cuotas menores.
- Generacion de arte conceptual y prototipos visuales en ingles: el modelo produce imagenes de 512 x 512 a partir de prompts en ingles, adecuado para iterar ideas antes de pasar a modelos de mayor resolucion.
- Benchmarking de motores de inferencia cuantizada: el repositorio aporta figuras de referencia (0,40 s medianos por imagen 512 x 512 en un M4 Max con 128 GB en el motor de Thuul) para comparar runtimes que calculen sobre pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Como metricas propias del autor hay un registro de destilacion: la distancia KL de la distribucion de codigos respecto al original es del 45 % al 80 % de la de un backbone cuantizado equivalente con el adaptador original (45 % en el conjunto de validacion; 80 % en el conjunto de scan en el motor de Thuul). No se realizo un estudio de calidad perceptual de imagen.

## Requisitos de hardware

- VRAM estimada: unos 28 GB en PyTorch (28,2 GB de pico medidos en un Apple M4 Max, MPS, float32), similar al original (27,6 GB). Unos 3,4 GB residentes (proceso 4,8 a 5,2 GB) con un runtime que calcule sobre pesos cuantizados, cifras del motor de Thuul en Apple silicon.
- GPU recomendadas: no disponible; solo hay mediciones en Apple M4 Max (MPS y MLX).
- Cabida en GPU de consumo: no medido en Mac de 16 o 24 GB; con el cargador PyTorch incluido se requiere aproximadamente la misma memoria que el modelo original.
- Opciones de despliegue: cargador PyTorch incluido (`jeveration_loader.py`); no existe hoy ningun runtime publico que cargue estos ficheros cuantizados, aunque `FORMAT.md` describe el formato para escribir un lector.
- Latencia y throughput: 0,40 s medianos por imagen 512 x 512 en un M4 Max con 128 GB no silencioso, medido con el motor de Thuul.
- Dependencias adicionales no incluidas: tokenizador TA-TiTok (1,56 GB) y torre de texto CLIP (1,71 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Descarga |
|---|---|---|---|---|---|
| Thuul/Jeveration-4B-mixed-2-3bit | Backbone de 4B + LoRA + generador | No disponible | 2 a 8 bits mixta | Apache 2.0 | 3,97 GB |
| linlinlinlinsdada/Jeveration (original) | Backbone de 4B + LoRA + generador | No disponible | Precision original | No disponible | 13,6 GB en partes equivalentes (14,55 GB con ficheros completos) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No aplica | No disponible | Incluye torre de vision de 0,67 GB y capa de prediccion multi-token de 0,24 GB |

No hay modelos comparables de la misma categoria publicados en la informacion disponible.

## Limitaciones y advertencias

- Solo texto-a-imagen: no soporta imagen-a-imagen ni prediccion densa.
- El ahorro de memoria no se logra con el cargador PyTorch incluido, que expande los tensores cuantizados; solo un motor que calcule sobre pesos cuantizados lo aprovecha, y el de Thuul no es publico.
- No hay runtime publico que cargue los ficheros cuantizados; hoy hay que escribir un lector a partir de `FORMAT.md`.
- No se realizo estudio de calidad perceptual; los detalles difieren del original (por ejemplo, un girasol perdio su centro oscuro en las muestras).
- Las mediciones de memoria y latencia son de un Apple M4 Max con 128 GB no silencioso; no se midieron Macs de 16 o 24 GB.
- Soporte linguistico limitado a ingles (`language: [en]`).
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Restricciones de licencia: Apache 2.0, con avisos de terceros en `LICENSE.Qwen3.5-4B`, `NOTICE` y `THIRD_PARTY_NOTICES.md`; revisionar estos ficheros antes de uso comercial.
- El repositorio no incluye el tokenizador TA-TiTok ni la torre de texto CLIP, necesarios para ejecutar el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thuul/Jeveration-4B-mixed-2-3bit
- Modelo original Jeveration: https://huggingface.co/linlinlinlinsdada/Jeveration
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper referenciado en tags: https://arxiv.org/abs/2611.24738
