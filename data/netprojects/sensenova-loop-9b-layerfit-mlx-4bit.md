# netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit

## Resumen

SenseNova-Loop-9B-LayerFit-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo SenseNova-Loop-9B, un transformer con arquitectura de bucles (looped transformer) de 9.000 millones de parámetros y modo de razonamiento, desarrollado originalmente por SenseNova. La conversión la publica netprojects (Paris Michalas) para ejecución en Apple Silicon, aplicando una técnica propia denominada LayerFit que reparte el presupuesto de bits de forma no uniforme entre capas según su sensibilidad a la cuantización.

El resultado ocupa 6,4 GB en disco (el repositorio de Hugging Face mide 6,5 GB) e incluye la torre de visión en bfloat16 y la cabeza de borrador MTP para decodificación especulativa, por lo que conserva entrada de imagen y decodificación acelerada además de la generación de texto. Frente a la cuantización estándar a 4 bits del mismo tamaño, el autor reporta una concordancia Top-1 con bf16 del 89,1 % frente al 87,5 % y una divergencia KL de 0,0860 frente a 0,1081 (un 20 % menor).

Es relevante porque permite ejecutar un modelo de 9B con razonamiento y visión en Macs con 16 GB de memoria unificada usando `mlx-lm`, sin GPU dedicada, manteniendo la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con bucles) con bloques de atención lineal y atención, cabeza MTP de borrador y torre de visión; etiquetas del autor: `sensenova_loop`, `mhc`, `qwen3_5` |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esta build, LayerFit mixed-precision); el autor publica además builds de 3, 6, 8 bits y bf16 |
| Idiomas soportados | no disponible (la model card menciona pasajes de evaluación en varios idiomas sin listarlos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `vision.safetensors` en bfloat16 para la torre de visión |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de bucles (looped transformer): en lugar de apilar capas distintas, un bloque se reutiliza varias veces, lo que reduce el número de parámetros frente a un transformer convencional de profundidad equivalente. La model card cita además bloques de atención lineal, normas y routers de bucle mantenidos en float32, una torre de visión y una cabeza MTP (multi-token prediction) usada como borrador para decodificación especulativa. Las etiquetas del repositorio incluyen `mhc` y `qwen3_5`, sin más detalle sobre su significado en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación destacable de esta build concreta es LayerFit: un procedimiento de búsqueda por capa que mide la degradación de cada componente (atención, bloques de atención lineal, MLP de cada capa, embeddings y cabeza de salida) a baja precisión y asigna más bits donde más ayuda, dentro del mismo presupuesto de tamaño. La receta exacta está en `layerfit-recipe.json` dentro del repositorio.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`).
- Modo de razonamiento activable mediante `enable_thinking=True` en la plantilla de chat (etiquetas think).
- Entrada de imagen: la torre de visión se conserva en bfloat16; admite varias imágenes por petición con `--image` repetido.
- Decodificación especulativa mediante la cabeza MTP incluida en el paquete.
- Capacidades multilingües: la evaluación del autor usa pasajes en varios idiomas, aunque no se listan los idiomas soportados.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades de código y matemáticas: la model card reporta resultados en GSM8K (con razonamiento desactivado), lo que indica cierta competencia aritmética, sin más detalle.

## Casos de uso

- Asistente local en Mac con 16 GB: el modelo cabe en memoria unificada con el build de 4 bits (6,4 GB) y se sirve con `mlx_lm.server`, lo que permite un asistente conversacional privado sin conexión a servicios externos.
- Razonamiento con modo thinking en portátiles Apple Silicon: activando `enable_thinking=True` se obtienen respuestas con cadena de razonamiento para tareas de análisis, sin necesidad de GPU dedicada.
- Descripción y análisis de imágenes en local: con el runtime `sensenova-loop-mlx v0.3.0` y `scripts/generate_vision.py` se pueden procesar fotos (hasta ~1 MP por defecto) para descripción, extracción de información o preguntas sobre la imagen.
- Evaluación de técnicas de cuantización: el repositorio incluye la receta LayerFit y comparativas frente al build estándar de 4 bits, útil para investigadores que quieran reproducir o comparar esquemas de precisión mixta.
- Generación acelerada de texto en Apple Silicon: la cabeza MTP permite decodificación especulativa, reduciendo la latencia en generaciones largas frente a decodificación token a token.
- Despliegue de bajo coste en flotas de Macs: al ser Apache-2.0 y ejecutarse con `mlx-lm`, se puede integrar en entornos de desarrollo o CI sobre hardware Apple sin licencias adicionales.
- Prototipado de aplicaciones multimodales: combinar texto e imagen con un único paquete de 6,4 GB simplifica el despliegue en entornos con memoria limitada.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión (evaluados contra su build bf16, GSM8K con razonamiento desactivado, 30 ejemplos, en un MacBook Pro M5 Max el 27 de noviembre de 2026):

| Build (mismo tamaño) | Concordancia Top-1 con bf16 | Error KL | GSM8K (30) |
|---|---|---|---|
| 4-bit estándar (mismos bits por capa) | 87,5 % | 0,1081 | 29/30 |
| LayerFit 4-bit (esta build) | 89,1 % | 0,0860 (20 % menor) | 28/30 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: 6,4 GB de pesos en disco; el autor sugiere 16 GB de memoria unificada para esta build de 4 bits (la de 3 bits, 5,3 GB, cabe ajustada en 8 GB).
- Hardware objetivo: Apple Silicon (etiqueta `apple-silicon`); medido en un MacBook Pro M5 Max.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX está pensado para Apple Silicon; no disponible para CUDA.
- Despliegue: `mlx-lm>=0.32` con Python 3.11 o superior (`mlx_lm.load`, `mlx_lm.server --trust-remote-code`); para visión y decodificación MTP, el runtime `sensenova-loop-mlx v0.3.0` con `pillow`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia |
|---|---|---|---|---|
| SenseNova-Loop-9B-LayerFit-MLX-4bit (esta build) | 9B | no disponible | MLX 4-bit, Apple Silicon | Apache-2.0 |
| SenseNova-Loop-9B-MLX-4bit (build estándar del mismo autor) | 9B | no disponible | MLX 4-bit, Apple Silicon | Apache-2.0 |
| SenseNova-Loop-9B-LayerFit-MLX-3bit | 9B | no disponible | MLX 3-bit, Apple Silicon | Apache-2.0 |
| sensenova/SenseNova-Loop-9B (modelo base) | 9B | no disponible | bf16 original | Apache-2.0 |

La diferencia entre esta build y la estándar de 4 bits es la asignación no uniforme de bits: mismo tamaño (6,4 GB), mayor concordancia con bf16 (89,1 % frente a 87,5 %) y menor KL (0,0860 frente a 0,1081), a costa de 1 punto en GSM8K (28/30 frente a 29/30). No se dispone de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación respecto a bf16: el propio autor reporta un 89,1 % de concordancia Top-1, es decir, aproximadamente un 11 % de divergencia en la predicción del siguiente token.
- El rendimiento en GSM8K es ligeramente inferior al build estándar de 4 bits (28/30 frente a 29/30); no debe asumirse mejora uniforme en todas las tareas.
- El recuento de parámetros de 9B procede del nombre del modelo y no está verificado; no se debe inferir VRAM a partir de él.
- La entrada de imagen con el límite nativo de SenseNova (16,7 MP) requiere mucha más memoria; el valor por defecto limita cada imagen a ~1 MP.
- El formato MLX solo es utilizable en Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA en esta build.
- Requiere `trust_remote_code=True` y `mlx-lm>=0.32`, lo que implica ejecutar código del repositorio.
- No se listan los idiomas soportados ni la longitud de contexto; conviene validar ambos antes de usarlo en producción multilingüe o con documentos largos.
- Riesgo de alucinación y sesgos: no hay información publicada específica para este modelo; aplican los riesgos habituales de un modelo de 9B cuantizado.
- Licencia Apache-2.0: permite uso comercial, pero el autor de la conversión declara no estar afiliado a SenseNova y "LayerFit" es una marca registrada de NetProjects.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build estándar de 4 bits: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-4bit
- Build LayerFit de 3 bits: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-3bit
- Builds de 6 y 8 bits: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit y https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Colección de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Runtime para visión y MTP: https://github.com/internet-projects/sensenova-loop-mlx/releases/tag/v0.3.0
- Sitio del autor de la conversión: https://netprojects.com
