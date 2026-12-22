# vlevy26/asmg-probe-qwen3-0.6b

## Resumen

`vlevy26/asmg-probe-qwen3-0.6b` es un ajuste fino mediante LoRA de `Qwen/Qwen3-0.6B` publicado por el usuario vlevy26. Su tarea es muy concreta: dado el censo de ficheros de un repositorio de codigo fuente, devuelve una lista JSON de capacidades que ese repositorio ejercita (por ejemplo, "REST API route handlers"), cada una con un peso (`weight`), una puntuacion de destilabilidad (`distillable`) y ficheros de evidencia citados. Es el estudiante "Initial Probe" del proyecto ASMG (Adaptive Specialized Model Graph), un grafo de modelos pequenos especializados que se cargan bajo demanda con un presupuesto de memoria.

El modelo se destilo a partir de `openai/gpt-oss-120b` (Apache-2.0) para poder ejecutar la sonda en local en lugar de llamar a una API. No es un modelo de proposito general: solo conoce el formato de prompt de la sonda y los prompts deben generarse con los constructores del proyecto (`asmg/chunk_probe.py`). El repositorio incluye el adaptador PEFT (39 MB), la fusion en bf16 (1,1 GB) y una version cuantizada a 4 bits para `mlx-lm` (331 MB), que es la variante evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B) con adaptador LoRA |
| Parametros totales | 0,6 mil millones en el modelo base; 10,1 M entrenables en el adaptador (1,67 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso secuencias de hasta 8704 tokens |
| Tipos de cuantizacion | 4 bits (MLX); bf16 en la fusion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT y fusion bf16); formato MLX cuantizado a 4 bits |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B` y anade un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y aplicado a todas las capas lineales. El entrenamiento empleo 407 repositorios publicos de GitHub (licencia MIT, entre 300 y 5000 estrellas) como conjunto de entrenamiento con 3486 filas, 48 repositorios de validacion con 411 filas y 43 repositorios reservados para test. Las etiquetas las genero `openai/gpt-oss-120b`, con una sonda por fragmento de directorio (unos 5k tokens de prompt) y una generacion de fusion posterior, verificando que cada capacidad citase un fichero real.

La configuracion de entrenamiento fue: learning rate 2e-4 con schedule coseno y 3 % de warmup, batch efectivo de 16 (1 x 16 de acumulacion), 2 epocas (436 pasos) y longitud maxima de secuencia de 8704 tokens sin descartar ejemplos. El entrenamiento completo llevo unos 59 minutos en una A100 de 80 GB. Las perdidas finales fueron 0,867 en entrenamiento y 0,848 en evaluacion, sin signos de sobreajuste. El conjunto de datos no se ha publicado porque contiene extractos de repositorios de terceros.

## Capacidades

- Analisis de repositorios: lee el censo de ficheros de un repositorio y produce una lista JSON de capacidades ejercitadas por el codigo, con peso, puntuacion de destilabilidad y ficheros de evidencia.
- Generacion de texto estructurado en JSON restringida al formato de prompt de la sonda.
- Procesamiento en dos etapas: una generacion por fragmento de directorio y una generacion de fusion sobre las salidas de los fragmentos.
- Razonamiento sobre evidencia: cada capacidad se conserva solo si cita un fichero real del repositorio.
- No soporta tool calling, function calling, agentes genericos, vision, audio ni modo de razonamiento extendido.
- Multilingue: no disponible; el prompt y las etiquetas estan en ingles.

## Casos de uso

- Enrutamiento de modelos especializados en ASMG: la sonda clasifica un repositorio y decide que modelos pequenos del grafo cargar bajo un presupuesto de memoria, gracias a su salida con pesos y puntuaciones de destilabilidad.
- Analisis estatico de repositorios en local: permite obtener un inventario de capacidades sin enviar codigo a una API externa, usando la variante de 4 bits en Apple silicon.
- Priorizacion de destilacion: la puntuacion `distillable` de cada capacidad orienta que partes del repositorio merecen convertirse en modelos especializados.
- Auditoria de cumplimiento de alcance: la lista de capacidades con ficheros de evidencia sirve como punto de partida para revisar que hace un repositorio de terceros.
- Investigacion sobre grafos adaptativos de modelos: el artefacto permite reproducir la sonda inicial del proyecto ASMG con un modelo de 0,6B en lugar de un modelo de 120B.
- Evaluacion comparativa de destilacion: util como referencia para medir la calidad de estudiantes mas pequenos frente a un profesor de 120B en una tarea concreta.

## Benchmarks y rendimiento

Evaluacion de la variante MLX de 4 bits sobre los primeros 10 repositorios reservados de test, comparando la lista fusionada con la etiqueta de `gpt-oss-120b` mediante un juez LLM (`google/gemma-4-31b-it`):

| Metrica | Valor |
|---|---|
| Repositorios con etiqueta parseable | 10 / 10 |
| Capacidades del estudiante presentes en la lista del profesor | 0,79 |
| Capacidades del profesor presentes en la lista del estudiante | 0,82 |
| Error de peso (menor es mejor) | 0,140 |
| Error de destilabilidad (menor es mejor) | 0,075 |
| Solapamiento top-3 | 0,77 |

Caveats declarados por el autor: muestra de solo 10 repositorios (el solapamiento por repositorio oscilo entre 0,38 y 1,00); la referencia es la salida de otro modelo, no verdad de referencia, y el juez tambien es un LLM; el error de destilabilidad esta favorecido porque el profesor puntua la mayoria de capacidades como altamente destilables (media aproximada de 0,75); solo se evaluo la variante MLX de 4 bits; no hay comparacion directa con el estudiante anterior de 1,5B etiquetado con Haiku porque el profesor y el juez son distintos; los 33 repositorios de test restantes no se puntuaron.

## Requisitos de hardware

- VRAM estimada: unos 0,3 GB para la variante MLX de 4 bits (331 MB en disco) y unos 1,2 GB para la fusion bf16 (1,1 GB en disco); el adaptador LoRA solo ocupa 39 MB adicionales sobre el modelo base.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; para la variante MLX se requiere Apple silicon.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM para la variante bf16, y en equipos Apple con unos 0,5 GB de memoria unificada para la variante de 4 bits.
- Opciones de despliegue: `mlx-lm` para la variante de 4 bits (metodo documentado); PEFT con `transformers` para el adaptador; tambien es posible cargar la fusion bf16 con `transformers`. No hay datos de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo llevo unos 59 minutos en una A100 de 80 GB, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asmg-probe-qwen3-0.6b | 0,6B (10,1 M entrenables) | no disponible | Sonda de capacidades sobre repositorios | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | Modelo base de proposito general | Apache-2.0 | Hugging Face |
| openai/gpt-oss-120b | 120B | no disponible | Profesor que genera las etiquetas | Apache-2.0 | Hugging Face |

No hay datos de comparacion con otros estudiantes de la misma tarea: el autor indica que no existe comparacion directa con el estudiante anterior de 1,5B etiquetado con Haiku porque el profesor y el juez son distintos.

## Limitaciones y advertencias

- Entrenado y evaluado solo en la tarea de sonda sobre repositorios publicos de GitHub; no es un modelo de proposito general.
- Los prompts deben generarse con los constructores del proyecto (`asmg/chunk_probe.py`); los prompts libres estan fuera de distribucion.
- Los nombres de capacidades son de forma libre y los pesos son estimaciones del modelo: heuristica para enrutamiento, no medidas.
- Las etiquetas provienen de un unico profesor LLM y heredan sus sesgos.
- Hay que verificar los ficheros citados contra el repositorio antes de usarlos.
- La evaluacion se hizo con una muestra pequena (10 repositorios) y con un juez LLM, no con verdad de referencia.
- Solo se evaluo la variante MLX de 4 bits; el adaptador y la fusion bf16 no se puntuaron por separado.
- El conjunto de datos de entrenamiento no se ha publicado por contener extractos de repositorios de terceros, lo que limita la reproducibilidad.
- Licencia Apache-2.0, compatible con uso comercial, pero el modelo base y el profesor tambien son Apache-2.0; no se declaran restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vlevy26/asmg-probe-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor de etiquetas: https://huggingface.co/openai/gpt-oss-120b
- Juez de evaluacion: https://huggingface.co/google/gemma-4-31b-it
