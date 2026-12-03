# nvidia/MiniMax-H3-FP8

## Resumen

NVIDIA MiniMax-H3 FP8 es la versión cuantizada a FP8 del modelo MiniMax-H3 de MiniMax, un sistema generativo omni-modal que produce vídeo con audio estéreo nativo a partir de una descripción textual. La cuantización la ha realizado NVIDIA con su herramienta Model Optimizer (nvidia-modelopt v0.49.0rc0) y se distribuye en formato Diffusers bajo la licencia NVIDIA Open Model Agreement, adicionalmente sujeta a la MiniMax H3 Community License del modelo original.

El repositorio contiene únicamente la pipeline text-to-video-and-audio (T2VA), con el transformador H3-Omni-Transformer cuantizado a FP8; el codificador de texto, los VAE de vídeo y audio y los schedulers son idénticos al repositorio original. Las variantes FL2VA y Ref2VA (first-last frame y reference-to-video) no están incluidas. El modelo base emplea el codificador H3-Encoder, que reutiliza los pesos preentrenados de Qwen3-VL-32B.

Con 33.122.992.896 parámetros reales en el transformador (de los cuales unos 13B corresponden a ramas AdaLN) y un repositorio de 127,9 GB, el modelo está pensado para desarrolladores que quieran desplegar generación de vídeo con audio pre-cuantizada en infraestructura NVIDIA Blackwell, evitando el coste de cuantizar ellos mismos el modelo BF16 completo. La salida por defecto es vídeo de 4 a 15 segundos a 24 FPS con lado corto de 768 píxeles y audio estéreo a 32 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (H3-Omni-Transformer); codificador de texto basado en Qwen3-VL-32B |
| Parametros totales | 33.122.992.896 (unos 13B en ramas AdaLN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (transformador H3-Omni-Transformer); resto de componentes en precisión original |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model Agreement, sujeta además a MiniMax H3 Community License |
| Formato de pesos | safetensors (formato Diffusers) |
| Tamano del repositorio | 127,9 GB |
| Version del modelo | FP8 1.0, cuantizado con nvidia-modelopt v0.49.0rc0 |
| Modalidades de entrada | Texto (string 1D) |
| Modalidades de salida | Vídeo MP4 y audio WAV |
| Resolucion y duracion de salida | 4-15 s a 24 FPS, lado corto 768 px por defecto; audio estéreo 32 kHz |
| Runtime soportado | TensorRT-LLM |
| Hardware compatible | NVIDIA Blackwell (B300, GB300) |
| Sistema operativo | Linux |
| Fecha de publicacion | 1 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo se basa en el H3-Omni-Transformer de MiniMax-H3, un transformer que genera de forma conjunta fotogramas de vídeo y audio estéreo sincronizado. El codificador de texto H3-Encoder parte de los pesos preentrenados de Qwen3-VL-32B, lo que aporta comprensión multimodal y multilingüe al proceso de condicionamiento textual. La variante FP8 solo modifica el transformador principal; los VAE de vídeo y audio, el codificador de texto y los schedulers conservan la precisión del modelo original.

No se dispone de información sobre el dataset de entrenamiento original: la model card declara que la modalidad, el método de recolección, el etiquetado y el tamaño de los datos de texto, imagen, vídeo y audio son "undisclosed". Lo que sí se documenta es el proceso de calibración de la cuantización: se partió de más de un millón de clips de vídeo con captions del dataset VideoUFO, se seleccionaron 64 captions, se reescribieron con un LLM al formato de prompt estructurado de MiniMax-H3 y se generaron clips de 5 segundos con el modelo BF16. Sobre esas generaciones se capturaron las entradas del transformador en 8 niveles de ruido distribuidos a lo largo del schedule de 50 pasos de muestreo, lo que suma 512 pasadas del transformador para calibrar los rangos de cuantización.

La evaluación de la cuantización se realizó con 48 prompts text-to-video-and-audio (24 centrados en calidad visual y 24 en calidad de audio) del conjunto H3 acceleration arena, generando cada prompt una vez con el modelo BF16 y otra con el FP8, con la misma semilla (42), a 1344×768, 124 fotogramas (unos 5 segundos) a 24 FPS y 50 pasos de muestreo con audio. La comparación fue de preferencia humana ciega por pares.

## Capacidades

- Generación de vídeo a partir de texto con audio estéreo nativo sincronizado (text-to-video-and-audio).
- Generación de audio asociado a la escena: sonido ambiente, efectos y música descritos en el prompt.
- Control de escenas cinematográficas mediante prompts estructurados: movimiento de cámara, iluminación, renderizado de texto en pantalla y sonido.
- Comprensión de prompts en lenguaje natural a través de un codificador basado en Qwen3-VL-32B.
- Salidas de 4 a 15 segundos a 24 FPS con resolución configurable (lado corto de 768 px por defecto; la evaluación se hizo a 1344×768).
- No incluye soporte de tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de medios, no un LLM conversacional.
- No incluye las variantes de imagen a vídeo (FL2VA) ni de referencia a vídeo (Ref2VA).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeo de 5 a 15 segundos con audio estéreo a 32 kHz en una sola pasada, adecuado para anuncios para redes sociales donde el sonido ambiente y la música forman parte del mensaje.
- Previsualización de storyboards: un equipo de producción puede convertir descripciones textuales de planos (movimiento de cámara, iluminación) en clips de 5 segundos para validar decisiones antes del rodaje.
- Creación de contenido para vídeojuegos: generación de cinemáticas breves o material de ambiente con audio sincronizado, integrable en pipelines de contenido multimedia.
- Prototipado rápido de ideas creativas: la versión FP8 reduce los requisitos de memoria frente al BF16, lo que permite iterar con más prompts por GPU en la fase de exploración creativa.
- Generación de material audiovisual para entornos de realidad virtual o aumentada: clips cortos en bucle con audio espacial estéreo para escenas de 360 grados.
- Docencia y demostraciones de IA generativa: al estar pre-cuantizado y listo para TensorRT-LLM en Blackwell, se puede desplegar en un entorno controlado para mostrar generación conjunta de vídeo y audio sin montar un pipeline de cuantización propio.
- Integración en sistemas de producción multimedia: al distribuirse en formato Diffusers con el transformador ya en FP8, encaja en pipelines existentes basados en Diffusers sin reentrenar ni recalibrar.

## Benchmarks y rendimiento

La model card describe una evaluación de preferencia humana ciega por pares sobre 48 prompts (24 de calidad visual, 24 de calidad de audio), comparando BF16 frente a FP8 con semilla 42, 1344×768, 124 fotogramas, 50 pasos y audio. Sin embargo, en la información proporcionada no se incluyen los resultados numéricos de esa comparación.

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aplican a este modelo; no hay cifras de FVD, CLIP score ni métricas de audio).

## Requisitos de hardware

- El repositorio ocupa 127,9 GB en safetensors; se necesita espacio en disco y memoria suficiente para cargar el transformador FP8 (33B parámetros) más el codificador Qwen3-VL-32B, los VAE de vídeo y audio y los schedulers.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, 33B parámetros en FP8 suponen unos 33 GB solo para los pesos del transformador, a los que hay que sumar el codificador de texto y los VAE.
- GPU recomendadas: NVIDIA Blackwell, concretamente B300 y GB300, según la model card. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- No se indica que quepa en GPU de consumo; la lista de microarquitecturas compatibles se limita a Blackwell de centro de datos.
- Opciones de despliegue: TensorRT-LLM es el runtime indicado; el formato es Diffusers, por lo que la pipeline se integra con la librería diffusers.
- Sistema operativo: Linux.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA MiniMax-H3 FP8 | 33,1B (transformador) | No disponible | Vídeo MP4 + audio WAV | NVIDIA Open Model Agreement + MiniMax H3 Community License | Hugging Face (nvidia/MiniMax-H3-FP8) |
| MiniMaxAI/MiniMax-H3 (BF16) | 33B (transformador) | No disponible | Vídeo + audio | MiniMax H3 Community License | Hugging Face (modelo base) |
| Otras alternativas de generación de vídeo con audio | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con el modelo base BF16 del que deriva: misma arquitectura y mismos componentes, con el transformador cuantizado a FP8 para reducir el coste de memoria e inferencia, a cambio de una posible pérdida de calidad evaluada mediante preferencia humana. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se incluye la pipeline T2VA; las variantes FL2VA (primer y último fotograma) y Ref2VA (referencia a vídeo) no están en este repositorio.
- La cuantización FP8 puede degradar la calidad respecto al BF16 original; la model card reporta una evaluación de preferencia humana, pero no se han facilitado los resultados numéricos.
- El modelo base declara los datos de entrenamiento como no divulgados, lo que impide auditar sesgos de contenido, representación demográfica o cobertura lingüística.
- Riesgo de alucinación visual y sonora: al ser un modelo generativo de medios, puede producir contenido incoherente con el prompt, artefactos en el renderizado de texto en pantalla o audio desincronizado.
- Idiomas soportados no disponibles; el rendimiento fuera del inglés no está documentado.
- Restricciones de licencia: el uso se rige por la NVIDIA Open Model Agreement y, adicionalmente, por la MiniMax H3 Community License; es necesario revisar ambas antes de un uso comercial.
- Compatibilidad de hardware muy restringida: solo se documenta NVIDIA Blackwell (B300, GB300) con TensorRT-LLM sobre Linux; no hay soporte declarado para generaciones anteriores ni para GPU de consumo.
- El modelo no es propiedad de NVIDIA: ha sido desarrollado por MiniMax y cuantizado por NVIDIA según los requisitos del tercero.
- La fecha de creación del repositorio (25 de noviembre de 2026) y la de publicación (1 de diciembre de 2026) son posteriores a la información de referencia disponible, por lo que conviene verificar posibles actualizaciones de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/MiniMax-H3-FP8
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- TensorRT-LLM: https://github.com/NVIDIA/TensorRT-LLM
- Dataset de calibración VideoUFO: https://huggingface.co/datasets/WenhaoWang/VideoUFO
- Prompts de evaluación (H3 acceleration arena): https://huggingface.co/spaces/multimodalart/h3-acceleration-arena/blob/main/prompts/prompts.json
