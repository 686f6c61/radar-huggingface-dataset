# robotdad/telltale-ettin-400m-v1

## Resumen

Telltale Ettin 400M v1 es un modelo de clasificación de tokens (token classification) desarrollado por robotdad, concebido como herramienta de investigación para detectar evidencia de procedencia en textos en inglés: pasajes escritos por humanos, generados por IA o de autoría mixta. No es un detector de IA de propósito general, sino un instrumento experimental para estudiar escritura humana y generada, con un checkpoint concreto (encoder-ettin-mixed-v3-c-epoch-1) y su runtime de puntuación documental.

El modelo parte del encoder `jhu-clsp/ettin-encoder-400m` (familia ModernBERT, 394,8 millones de parámetros) y le añade una cabeza lineal de dos clases directamente sobre los estados ocultos finales del encoder, sin la cabeza no lineal adicional que usa la clasificación de tokens estándar de ModernBERT. La salida es una etiqueta por token (clase 0 = humano, clase 1 = IA) que el runtime agrega a palabras, promedia entre ventanas y reduce a una puntuación documental mediante un umbral retenido.

Es relevante ahora porque aborda el problema de la autoría mixta (texto parcialmente humano y parcialmente generado), un escenario que los detectores binarios de documento completo no cubren bien, y porque publica explícitamente sus límites: los scores son evidencia sin calibrar, no probabilidades de que una persona haya usado IA. Su licencia MIT y su tamaño contenido lo hacen fácil de desplegar, aunque el autor lo restringe a investigación y educación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base Ettin 400M) con cabeza lineal de 2 clases sobre estados ocultos finales |
| Parámetros totales | 394.783.746 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en FP32 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32), con código de modelado propio (`modeling_telltale.py`) |
| Pipeline | token-classification |
| Tamaño del repo | 1,6 GB |
| Dimensión oculta | 1024 |
| Clases de salida | 2 (0 = humano, 1 = IA) |
| Umbral documental retenido | 0.999836535297546 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo del encoder Ettin 400M (ModernBERT). La cabeza es una capa lineal `Linear(hidden_size 1024, classes 2)` aplicada directamente sobre los estados ocultos finales del encoder, sustituyendo la cabeza no lineal que ModernBERT usa por defecto en token classification; el autor advierte que cambiar esa arquitectura altera el detector. El checkpoint publicado se inicializa desde el encoder del epoch 2 del modelo B (descartando su cabeza binaria de pasaje) y corresponde al epoch 1 del entrenamiento mixto C. Se almacenan los pesos completos del encoder y la cabeza en FP32, sin optimizador, estado RNG ni ejemplos de entrenamiento.

El entrenamiento se realizó sobre una colección limitada de escritura en inglés que incluye pasajes humanos, generados y mixtos, según indica la model card. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación destacable no está en la arquitectura sino en el pipeline de inferencia: agregación de scores de subwords a palabras, promedio de evidencia entre ventanas solapadas y selección del máximo score de palabra cubierta como puntuación del documento, con un umbral fijado para la decisión "IA detectada". El código de modelado se registra para las clases Auto de Hugging Face y requiere `trust_remote_code=True`.

## Capacidades

- Clasificación de tokens a nivel de subword con dos clases (humano / IA) en textos en inglés.
- Detección de procedencia en pasajes de autoría mixta, no solo en documentos íntegramente generados.
- Puntuación documental agregada mediante ventanas solapadas y umbral calibrado para la decisión final.
- Localización de evidencia: resaltado de caracteres y palabras que contribuyen a la puntuación.
- Integración con las clases Auto de Transformers mediante código propio incluido en el repo.
- Runtime de puntuación documental y aplicación web/API asociados en el repositorio del proyecto.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre detección de autoría mixta: usar el modelo para estudiar cómo se distribuye la evidencia de IA dentro de un documento y comparar con anotaciones humanas, aprovechando la granularidad por token y el resaltado.
- Análisis forense de corpus académicos: aplicar el runtime de puntuación documental a colecciones de textos para generar señales de procedencia que luego un investigador contrasta manualmente, nunca como decisión automática.
- Evaluación de generadores: medir qué proporción de pasajes producidos por distintos modelos de lenguaje activan la evidencia de IA, usando el umbral retenido como criterio reproducible.
- Estudio de escritura asistida: analizar textos donde se sospecha colaboración humano-IA y localizar los tramos con mayor evidencia generada para su revisión cualitativa.
- Docencia e investigación en lingüística computacional: emplear el modelo como ejemplo didáctico de arquitectura encoder con cabeza lineal y de los problemas de calibración en detección de IA.
- Construcción de pipelines de investigación reproducibles: desplegar el modelo con el runtime incluido en el repo y fijar la revisión del checkpoint para garantizar resultados estables entre experimentos.
- Análisis de datos sintéticos: filtrar o etiquetar corpus sintéticos en inglés para estudios de calidad de datos, siempre con revisión humana de las señales.

## Benchmarks y rendimiento

El model-index de la model card declara el modelo "Telltale Ettin 400M v1" pero no incluye resultados (`results: []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos FP32 de 394,8 M de parámetros: aproximadamente 1,58 GB (1,47 GiB).
- El proceso de exportación/paridad del autor alcanzó un pico de 1,80 GB de memoria GPU asignada por PyTorch y 5,31 GiB de RSS en host; son medidas específicas del proceso, no mínimos universales.
- GPU NVIDIA con 6-8 GB de VRAM y 16 GB de RAM de sistema: objetivo cómodo estimado para ventanas de inferencia de 200 palabras (no medido en GPU de consumo).
- GPU NVIDIA con 4 GB de VRAM: plausible con lotes pequeños, no probado.
- CPU con 16 GB de RAM: el tamaño del modelo es manejable, pero el throughput requiere medición; el wrapper documental actual exige CUDA.
- Apple Silicon/MPS: requiere adaptación del backend y comprobaciones numéricas; no probado.
- Entorno validado: NVIDIA DGX Spark (GB10 Grace Blackwell, 128 GB de memoria unificada), Python 3.12.3, Torch 2.14.1+cu130, Transformers 5.14.1, safetensors 0.8.0, huggingface-hub 1.33.0.
- Solo la ruta CUDA/BF16/SDPA está cualificada en el umbral retenido; otros dispositivos, precisiones, padding o batching pueden alterar la evidencia cerca del umbral.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y el runtime del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras de latencia en dispositivos de consumo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de detección de texto generado por IA, por lo que la comparación cuantitativa no está disponible. A nivel estructural, el modelo se diferencia de clasificadores binarios de documento completo por su granularidad por token y su soporte de autoría mixta, y de detectores basados en modelos generativos grandes por su tamaño reducido (394,8 M de parámetros) y su licencia MIT.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telltale Ettin 400M v1 | 394,8 M | No disponible | Token classification (humano/IA) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Restringido por el autor a investigación y educación; no debe usarse para calificar o sancionar a estudiantes, determinar faltas académicas, autenticar procedencia literaria ni tomar decisiones de publicación, empleo o formales sobre personas.
- Puede marcar falsamente escritura humana y pasar por alto escritura de IA.
- Los scores son evidencia de modelo sin calibrar, no probabilidades de que una persona haya usado IA; el umbral retenido no convierte la salida en probabilidad calibrada.
- La cobertura de caracteres resaltados no es la proporción real de texto escrito por IA ni una probabilidad de autoría.
- La ausencia de evidencia detectada no prueba origen humano.
- Los resaltados localizan evidencia pero no explican la causa lingüística.
- Entrenado y evaluado sobre una colección limitada de escritura en inglés; los resultados pueden no generalizar a otros autores, géneros, generadores o condiciones de escritura.
- Solo soporta inglés.
- Los resultados reportados describen el estudio del autor y no han sido validados de forma independiente como precisión de producción.
- El uso de `trust_remote_code=True` requiere inspeccionar `modeling_telltale.py` y fijar la revisión del modelo descargado.
- Cambiar la arquitectura (por ejemplo, sustituir la cabeza lineal por la de ModernBERT estándar) altera el detector.
- El wrapper documental actual requiere CUDA; el comportamiento en otros backends no está cualificado.
- Licencia MIT: permite uso comercial según los términos, pero las restricciones éticas del autor sobre el uso del modelo deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robotdad/telltale-ettin-400m-v1
- Archivos y versiones: https://huggingface.co/robotdad/telltale-ettin-400m-v1/tree/main
- Licencia MIT: https://huggingface.co/robotdad/telltale-ettin-400m-v1/blob/main/LICENSE
- Web del proyecto Telltale: https://robotdad.github.io/telltale/
- Repositorio fuente: https://github.com/robotdad/telltale
- Guía rápida de la app: https://github.com/robotdad/telltale/blob/main/docs/QUICKSTART.md
- Runbook de despliegue de agentes: https://github.com/robotdad/telltale/blob/main/docs/AGENT-DEPLOYMENT.md
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Paper de referencia (arXiv:2507.11412): https://arxiv.org/abs/2507.11412
