# onepiece1999/StatePlay

## Resumen

StatePlay es un modelo del mundo (world model) condicionado por estado y acción, especializado en la generación de vídeo mecánicamente consistente para *Street Fighter III*. Lo desarrolla el usuario onepiece1999 y se distribuye como un único fichero de pesos (`StatePlay.safetensors`) sobre el que se construye un pipeline de difusión image-to-video. Su particularidad es que, además de predecir fotogramas de vídeo, predice conjuntamente cinco variables de estado del juego: el temporizador, la salud de ambos jugadores y las barras de habilidad (skill meters) de ambos jugadores.

El modelo parte del modelo base Wan-AI/Wan2.2-TI2V-5B, un modelo de difusión de vídeo de aproximadamente 5.000 millones de parámetros, y se afina sobre un dataset propio (onepiece1999/StatePlay-Dataset) con secuencias de Street Fighter III anotadas con acciones y estados. La arquitectura emplea dos ramas de transformer (una visual y otra de estado) que comparten atención conjunta, de forma que la predicción de píxeles y la de variables de juego se condicionan mutuamente.

Es relevante para investigación en modelado de mundo, generación de vídeo condicionada por acciones y agentes de juego, porque demuestra que un modelo de difusión de vídeo puede mantener coherencia con la lógica interna de un videojuego de lucha (temporizador, salud, medidores) a lo largo de 101 fotogramas. El repositorio ocupa 11,5 GB y acumula 262 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con rama visual y rama de estado, atención conjunta compartida; derivado de Wan2.2-TI2V-5B |
| Parametros totales | no disponible (modelo base Wan2.2-TI2V-5B de ~5B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (generación de 101 fotogramas por defecto) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 para inferencia) |
| Idiomas soportados | no disponible (prompts de texto, presumiblemente inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (fichero único `StatePlay.safetensors`) |

## Arquitectura y entrenamiento

StatePlay se construye sobre Wan2.2-TI2V-5B y reutiliza su VAE de vídeo (`Wan2.2_VAE.pth`) y su codificador de texto T5/UMT5-XXL. La innovación arquitectónica es la separación en dos ramas de transformer: una rama visual que predice los latentes de vídeo y una rama de estado que predice las cinco variables de juego normalizadas (temporizador, salud de ambos jugadores y medidores de habilidad de ambos jugadores). Ambas ramas comparten atención conjunta y se condicionan sobre el fotograma inicial, el prompt de texto y la secuencia de acciones. El código de inferencia expone esta separación en `stateplay/models/dit.py`.

El entrenamiento se realiza a resolución 480×832 y 101 fotogramas, con tasa de aprendizaje 5e-5, muestreo de estado en modo `end`, guardado cada 500 pasos y checkpoint publicado en el paso 40.000. Se inicializa desde los tres shards del DiT de Wan2.2-TI2V-5B y se afina sobre el dataset StatePlay-Dataset (subconjunto SF3). La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; tampoco se documentan innovaciones como decodificación especulativa o atención lineal. En inferencia se usan por defecto 30 pasos de denoising, CFG de texto 5.0, CFG de estado/acción 1.0 y semilla 2.

## Capacidades

- Generación de vídeo image-to-video condicionada por una imagen inicial y una secuencia de acciones.
- Predicción conjunta de cinco variables de estado del juego: temporizador, salud de jugador 1, salud de jugador 2, medidor de habilidad de jugador 1 y medidor de habilidad de jugador 2.
- Condicionamiento por prompt de texto (a través del codificador UMT5-XXL).
- Condicionamiento por secuencia de acciones leída desde ficheros Parquet.
- Generación de 101 fotogramas por defecto con 30 pasos de denoising.
- Salida de un MP4 junto con un fichero `_state.txt` con las predicciones de estado.
- Soporte de ejecución por lotes sobre los ocho ejemplos incluidos y de selección de ejemplos concretos.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en world models para videojuegos: simular la evolución de un combate de Street Fighter III a partir de un fotograma y una secuencia de acciones, evaluando la coherencia entre píxeles y variables de estado.
- Generación de datos sintéticos para entrenamiento de agentes: producir clips con estados anotados (temporizador, salud, medidores) que sirvan como datos aumentados para políticas de juego.
- Evaluación de consistencia mecánica: comparar el estado predicho por el modelo con el estado real de una partida para medir la fidelidad del world model.
- Prototipado de herramientas de análisis de gameplay: generar visualizaciones contrafactuales de un combate cambiando la secuencia de acciones de entrada.
- Docencia y divulgación sobre difusión de vídeo: los ocho ejemplos incluidos y el pipeline público permiten demostrar generación image-to-video condicionada por acciones en un entorno reproducible.
- Investigación en atención conjunta multimodal: estudiar cómo una rama de estado discreto influye en la rama visual dentro de un DiT de difusión.
- Pruebas de pipelines de inferencia: servir como caso de estudio para despliegues de difusión de vídeo de ~5B con VAE y codificador de texto separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU con soporte de bfloat16 y CUDA; el modelo se ejecuta en bfloat16.
- VRAM estimada: no disponible de forma explícita. El repositorio pesa 11,5 GB, por lo que se requiere al menos una GPU con memoria suficiente para cargar los pesos del DiT, el VAE y el codificador de texto UMT5-XXL en bfloat16; en la práctica, GPUs de 24 GB o más son el punto de partida razonable, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponibles en la información. El script de entrenamiento admite múltiples GPUs mediante `CUDA_VISIBLE_DEVICES` (el ejemplo usa cuatro).
- No se confirma que quepa en GPU de consumo; el tamaño del repo y la necesidad de cargar VAE y codificador de texto sugieren que una RTX 4090 (24 GB) podría ser el límite inferior, pero no está verificado.
- Opciones de despliegue: pipeline propio (`stateplay/pipeline.py`), CLI (`stateplay/cli.py`) y scripts `scripts/inference.sh` y `scripts/run_examples.sh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión de vídeo en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatePlay | ~5B (base Wan2.2-TI2V-5B) | 101 fotogramas por defecto | Imagen + texto + acciones + estado | no disponible | Hugging Face (onepiece1999/StatePlay) |
| Wan2.2-TI2V-5B | ~5B | no disponible | Imagen + texto | no disponible en la información | Hugging Face (Wan-AI/Wan2.2-TI2V-5B) |
| Wan2.1-T2V-1.3B | ~1,3B | no disponible | Texto | no disponible en la información | Hugging Face (Wan-AI/Wan2.1-T2V-1.3B) |

La comparación se limita a los modelos base citados en la model card; no se dispone de datos de benchmarks ni de otros world models comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en Street Fighter III; no se documenta generalización a otros juegos o dominios visuales.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- No se documentan sesgos conocidos, pero al entrenarse sobre un único videojuego puede heredar sesgos visuales y de dinámica de ese título.
- Riesgo de alucinación: como modelo generativo de difusión, puede producir fotogramas visualmente plausibles pero inconsistentes con el estado predicho; la coherencia entre rama visual y rama de estado no está cuantificada en la información disponible.
- No se documentan limitaciones de idioma; los prompts de texto se procesan con UMT5-XXL, pero no se especifica qué idiomas están soportados.
- El checkpoint publicado corresponde al paso 40.000; no se informa de la curva de entrenamiento ni de la calidad en pasos posteriores.
- Requiere descargar por separado el VAE y el codificador de texto del modelo base, además del tokenizador de Wan2.1-T2V-1.3B, lo que añade complejidad de despliegue.
- La información sobre VRAM, latencia y throughput no está disponible, lo que dificulta planificar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onepiece1999/StatePlay
- Página del proyecto: https://jimntu.github.io/stateplay_page/
- Paper: https://arxiv.org/abs/2607.26754
- Código: https://github.com/Jimntu/StatePlay
- Dataset: https://huggingface.co/datasets/onepiece1999/StatePlay-Dataset
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modelo auxiliar (tokenizador): https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
