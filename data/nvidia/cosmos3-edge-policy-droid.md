# nvidia/Cosmos3-Edge-Policy-DROID

## Resumen

Cosmos3-Edge-Policy-DROID es un modelo de política robótica (policy model) desarrollado por NVIDIA como variante post-entrenada del modelo base Cosmos3-Edge, perteneciente a la familia Cosmos 3 de modelos del mundo omnimodales para Physical AI. El modelo recibe instrucciones en lenguaje natural junto con observaciones visuales de la plataforma robótica DROID y genera trayectorias de acción para tareas de manipulación y control, lo que lo sitúa en el ámbito de los "world action models" orientados a robótica encarnada.

La arquitectura subyacente es un Mixture-of-Transformers (MoT) con dos torres complementarias: una transformer autorregresiva para generación de tokens discretos (texto) y una transformer de difusión para generación multimodal continua (imagen, vídeo, audio y acciones). El checkpoint cuenta con aproximadamente 3.860 millones de parámetros (4B según la model card) y un límite de 4096 tokens de texto, con soporte de entrada de imagen y vídeo a resoluciones de 256p y 480p.

Su relevancia actual radica en que ofrece un modelo de política preentrenado y listo para uso comercial y no comercial sobre el robot DROID, reduciendo la barrera para experimentar con control robótico basado en instrucciones en lenguaje natural dentro del ecosistema Cosmos de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT): transformer autorregresiva + transformer de difusión |
| Parametros totales | 3.859.003.312 (4B segun model card) |
| Parametros activos | no disponible (no es MoE; es MoT) |
| Longitud de contexto | 4096 tokens de texto; acción de 16 a 400 fotogramas de vídeo; máximo 5 fotogramas de vídeo de entrada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (indexado en 7 shards para el transformer, más VAE, vision encoder y sound tokenizer) |

## Arquitectura y entrenamiento

Cosmos3-Edge-Policy-DROID se construye sobre el framework Cosmos y emplea una arquitectura Mixture-of-Transformers con dos torres: una autorregresiva que genera texto mediante decodificación next-token estándar y una transformer de difusión que sintetiza las modalidades no textuales (imagen, vídeo, audio y acciones) mediante denoising iterativo. Esta separación permite modelar modalidades heterogéneas en un único marco preservando el mecanismo de generación más adecuado para cada una.

El modelo es una variante post-entrenada del base Cosmos3-Edge, especializada para la plataforma robótica DROID con entradas de acción de 8 dimensiones (estado/control por fotograma: posiciones de articulaciones, estado del gripper, pose de cámara). La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye componentes auxiliares como un VAE, un vision encoder y un sound tokenizer, coherentes con la naturaleza omnimodal de la familia Cosmos 3.

## Capacidades

- Generación de trayectorias de acción robótica para la plataforma DROID (8D) a partir de instrucciones de lenguaje y observaciones visuales.
- Comprensión multimodal de entradas: texto (string), imagen (jpg, png, jpeg, webp), vídeo (mp4) y trayectorias de acción (json, lista 1D).
- Generación de salidas multimodales: imagen, vídeo, acción y texto.
- Procesamiento de vídeo de entrada a 256p y 480p con relaciones de aspecto 16:9, 4:3, 1:1, 3:4 y 9:16, hasta 5 fotogramas.
- Entrada de acción con secuencias de 16 a 400 fotogramas.
- Modelado de mundo físico orientado a robótica, conducción autónoma y espacios inteligentes (smart spaces).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking o vision/audio especial: no disponible en la información proporcionada (el modelo incluye componentes de audio en el repositorio, pero no se detalla su uso en esta variante de política).

## Casos de uso

- Manipulación robótica con el robot DROID: dado un comando en lenguaje natural ("recoge la taza roja") y las observaciones visuales de las cámaras, el modelo genera la trayectoria de acción 8D (articulaciones, gripper, pose) para ejecutar la tarea. Es su caso de uso principal y el único soportado de forma nativa por la dimensionalidad de entrada.
- Investigación en aprendizaje de políticas encarnadas: sirve como punto de partida post-entrenado para fine-tuning sobre nuevas tareas o entornos DROID, aprovechando el modelo base Cosmos3-Edge.
- Evaluación de modelos del mundo para Physical AI: permite comparar la calidad de las trayectorias generadas frente a políticas clásicas o basadas en imitación en tareas de pick-and-place.
- Simulación y planificación en entornos industriales: al aceptar vídeo e imagen de entrada, puede utilizarse para generar secuencias de acción condicionadas a observaciones en configuraciones de fábrica o laboratorio.
- Generación de datos sintéticos de acción para aumento de dataset: las trayectorias generadas pueden emplearse como datos adicionales en pipelines de entrenamiento de otras políticas, siempre que se validen físicamente.
- Prototipado rápido de control por lenguaje natural: integrado en un bucle de control con el robot DROID, permite demostrar interacción humano-robot sin entrenar una política desde cero.
- Investigación en modelos omnimodales: al compartir arquitectura con la familia Cosmos 3, sirve para estudiar la transferencia entre generación de vídeo/imagen y generación de acciones dentro de un mismo marco MoT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,2 GB en safetensors; con pesos en fp16/bf16 se requiere aproximadamente 8 GB solo para parámetros, más overhead de VAE, vision encoder, sound tokenizer y buffers de difusión. Se estima un mínimo práctico de 16-24 GB de VRAM para inferencia funcional, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, GPUs de datacenter como A100 o H100 son adecuadas; GPUs consumer de gama alta (RTX 4090 con 24 GB) podrían ser suficientes para inferencia en precisión reducida, sin confirmación oficial.
- ¿Cabe en GPU consumer? Probablemente en RTX 4090 (24 GB) y modelos con 24 GB o más, sujeto a verificación; no confirmado por el autor.
- Opciones de despliegue: la librería indicada es `cosmos` (librería propia de NVIDIA), no se mencionan vLLM, llama.cpp, Ollama ni TGI. El despliegue estándar sería mediante el repositorio oficial github.com/nvidia/cosmos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La familia Cosmos 3 incluye otros checkpoints (Cosmos3-Edge base y variantes de ejemplo), pero no se detallan sus especificaciones en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmos3-Edge-Policy-DROID | 4B (3,86B reales) | 4096 tokens texto; 16-400 frames acción | OpenMDW 1.1 | Hugging Face |
| Cosmos3-Edge (base) | no disponible | no disponible | no disponible | Hugging Face (colección Cosmos3) |
| Alternativas de política robótica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización limitada: la entrada de acción solo está soportada para la plataforma DROID (8D); no es un modelo de propósito general para otros robots sin reentrenamiento.
- Límites de entrada: texto máximo de 4096 tokens, vídeo de hasta 5 fotogramas y resoluciones de 256p/480p; no admite escala de grises (solo RGB sRGB de 8 bits por canal).
- Idiomas soportados no declarados: no se puede garantizar el comportamiento en castellano u otros idiomas distintos del inglés sin evaluación previa.
- Riesgo de alucinación y errores físicos: como modelo generativo de acciones, puede producir trayectorias no ejecutables o inseguras; requiere validación en simulación y supervisión humana antes de uso real en robots.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre datos de robótica DROID puede heredar sesgos de las condiciones de captura (iluminación, objetos, entornos de laboratorio).
- Licencia OpenMDW 1.1: permite uso comercial y no comercial según la model card, pero conviene revisar los términos completos en openmdw.ai/license/1-1/ antes de producción.
- Sin benchmarks publicados: no hay métricas de éxito en tareas de manipulación que permitan estimar el rendimiento real.
- Ecosistema propietario: depende de la librería `cosmos` de NVIDIA y del repositorio oficial; no hay soporte declarado en frameworks de inferencia estándar.
- Fecha de publicación futura en la model card (07/20/2026): conviene verificar la versión y el estado del checkpoint antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Código: https://github.com/nvidia/cosmos
- White paper: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Web oficial: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Framework Cosmos: https://github.com/nvidia/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
