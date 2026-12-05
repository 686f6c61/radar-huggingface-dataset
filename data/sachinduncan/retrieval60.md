# SachinDuncan/retrieval60

## Resumen

`SachinDuncan/retrieval60` es un repositorio de código que contiene una implementación propia de una arquitectura Perceiver orientada a tareas de recuperación (retrieval), publicada por el usuario SachinDuncan bajo licencia BSD-3-Clause. No se trata de un modelo entrenado ni de una release con pesos funcionales: la model card describe explícitamente el checkpoint `model.safetensors` como una inicialización válida para pruebas de humo (smoke tests), no como un modelo evaluado en benchmarks.

La relevancia de esta ficha es, por tanto, limitada y fundamentalmente metodológica. El repositorio sirve como punto de partida reproducible (configuración de arquitectura, receta de entrenamiento por defecto y script ejecutable) para quien quiera experimentar con Perceiver en recuperación multimodal, pero no ofrece capacidades de inferencia útiles tal cual. El tamaño declarado en safetensors es de 16.576 parámetros, lo que confirma que se trata de un esqueleto de inicialización y no de un modelo con capacidad funcional real.

No hay información sobre idiomas soportados, pipeline de Hugging Face, datasets de entrenamiento ni resultados de evaluación. Cualquier uso en producción requeriría entrenar el modelo desde cero con datos propios y validar su comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver (attention estándar, fusión con gated fusion, activación ReLU, normalización BatchNorm) |
| Parametros totales | 16.576 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (checkpoint de inicialización); código en Python (`run.py`) |

## Arquitectura y entrenamiento

La arquitectura es un Perceiver con atención estándar (no lineal ni aproximada), mecanismo de fusión mediante gated fusion, activación ReLU y normalización BatchNorm. La variante declarada es "xlarge" dentro de la escala definida por el autor, aunque el número real de parámetros del checkpoint (16.576) es muy reducido y no corresponde a un modelo de gran escala funcional. El repositorio incluye `config.json` con los ajustes de arquitectura y `training_args.json` con la receta de experimento por defecto: optimizador SGD con scheduler OneCycle.

No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. La model card indica de forma explícita que el checkpoint no ha sido entrenado ni auditado, y que la receta incluida son valores de partida, no evidencia de una ejecución completada. La guía de evaluación sugerida por el autor propone usar Flickr30k, reportar la métrica de la tarea en al menos tres semillas e incluir una línea base de capacidad equivalente.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No hay soporte declarado de tool calling ni function calling.
- No hay soporte declarado de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües.
- El modelo está orientado, por diseño y por los tags del repositorio, a tareas de recuperación (retrieval), pero no hay evidencia de que el checkpoint actual realice esta tarea de forma funcional.
- El artefacto principal es el código (`run.py`) con un ejemplo ejecutable de smoke test, no un modelo listo para inferencia.

## Casos de uso

- Punto de partida para investigación en arquitecturas Perceiver aplicadas a recuperación: el repositorio ofrece configuración y script para reproducir experimentos desde cero, útil en entornos académicos.
- Prototipado de pipelines de retrieval multimodal: se puede adaptar el código como base para experimentar con fusión de modalidades (texto-imagen) en tareas de búsqueda, siempre entrenando con datos propios.
- Pruebas de humo en CI: el checkpoint de inicialización permite validar que el código carga y ejecuta correctamente antes de lanzar entrenamientos costosos.
- Comparación de recetas de entrenamiento: `training_args.json` sirve como plantilla para barridos de hiperparámetros (SGD, OneCycle) en estudios controlados.
- Docencia y formación: ejemplo didáctico de implementación de Perceiver con configuración explícita y estructura reproducible.
- Base para evaluación en Flickr30k: el autor sugiere explícitamente este benchmark para validar cualquier checkpoint futuro entrenado a partir de este esqueleto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 16.576 parámetros el checkpoint cabe en cualquier GPU consumer, pero no es funcional para tareas reales.
- GPU recomendadas: no disponible (el modelo no está entrenado).
- Cabe en GPU consumer: sí, por tamaño, aunque sin utilidad práctica en su estado actual.
- Opciones de despliegue: no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la model card advierte que las APIs genéricas de carga automática requieren un adaptador explícito por ser una implementación propia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SachinDuncan/retrieval60 | 16.576 | no disponible | No (inicialización) | BSD-3-Clause | Hugging Face (repo de código) |
| CLIP (OpenAI) | ~150M (ViT-B/32) | 77 tokens de texto | Sí | MIT (pesos) | Hugging Face, uso amplio |
| BLIP-2 | ~1.1B-12B según variante | variable | Sí | BSD-3-Clause / MIT según variante | Hugging Face |
| Perceiver IO (DeepMind) | ~50M-1B+ | variable | Sí | Apache 2.0 | Repos oficiales y HF |

La comparación es asimétrica: los modelos alternativos son releases entrenadas y evaluadas, mientras que `retrieval60` es un esqueleto de implementación sin entrenamiento. No se dispone de datos de rendimiento del modelo del autor para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado; no produce resultados útiles en tareas de retrieval ni de otro tipo.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según reconoce la propia model card.
- No hay información sobre sesgos, alucinación ni comportamiento lingüístico, al no existir modelo funcional.
- No se documentan idiomas soportados ni límites de contexto.
- La licencia BSD-3-Clause permite uso comercial del código, pero deben revisarse por separado los términos de los datasets externos que se utilicen.
- Cualquier resultado obtenido con un checkpoint futuro entrenado a partir de este repositorio debe documentarse de forma separada de los valores por defecto aquí publicados.
- Las APIs genéricas de carga automática de Hugging Face no funcionan sin un adaptador explícito, lo que añade fricción de integración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SachinDuncan/retrieval60
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
