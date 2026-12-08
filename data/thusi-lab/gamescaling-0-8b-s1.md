# THUSI-Lab/GameScaling-0.8B-S1

## Resumen

GameScaling-0.8B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de IA de Honkai de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de las Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B, orientado a la investigación sobre el escalado de agentes encarnados (embodied agents) en entornos de videojuegos mediante preentrenamiento continuado.

El modelo forma parte de la familia GameScaling, que incluye variantes de 0.8B, 2B, 9B y 27B de parámetros en dos configuraciones (S1 y S3). El objetivo declarado es estudiar cómo el preentrenamiento continuado sobre datos de distintos mundos virtuales mejora la capacidad de un agente para interpretar observaciones visuales de un juego y emitir acciones de teclado y ratón. La relevancia actual reside en su enfoque: usar videojuegos como banco de pruebas escalable para agentes encarnados, un área con creciente interés en la investigación de IA.

Con 1.107.265.600 parámetros reales (según safetensors) y un pipeline multimodal, el modelo se posiciona como una pieza pequeña y ligera dentro de la familia, adecuada para experimentación e iteración rápida. La longitud de contexto, la composición exacta del dataset y los detalles de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5; detalles no disponibles |
| Parametros totales | 1.107.265.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 2.2 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B mediante ajuste fino, según la relación `base_model_relation: finetune` declarada en la model card. La etiqueta `qwen3_5` confirma la familia arquitectónica, y el pipeline image-text-to-text indica que procesa tanto imágenes como texto, lo que es coherente con un agente que recibe fotogramas del juego como observación. No se dispone de detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

En cuanto al entrenamiento, la model card menciona "continued pre-training" (preentrenamiento continuado) sobre datos de videojuegos, con etiquetas como `gamescaling`, `game-agent`, `embodied-agent` y `keyboard-mouse`. Esto sugiere que el modelo fue expuesto a datos de interacción en entornos virtuales (posiblemente pares observación-acción), pero no se especifica el número de tokens, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan las innovaciones técnicas empleadas. La información disponible es insuficiente para caracterizar el proceso de entrenamiento más allá de lo indicado.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text), lo que permite interpretar observaciones visuales de un juego.
- Agente encarnado en videojuegos: diseñado para emitir acciones de teclado y ratón (tags `keyboard-mouse`, `game-agent`), orientado a la interacción con entornos virtuales.
- Preentrenamiento continuado en dominios de juego: las etiquetas `gamescaling` y `continued-pretraining` indican especialización en datos de múltiples mundos virtuales.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a agentes, pero sin detalles sobre planificación multi-paso.
- Capacidades multilingües: solo inglés (`language: en`).
- Capacidades especiales: no se mencionan modos de pensamiento (thinking), audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Investigación en agentes encarnados: el modelo sirve como banco de pruebas para estudiar cómo el preentrenamiento continuado en videojuegos afecta a la capacidad de un agente de interpretar observaciones visuales y emitir acciones. Su tamaño reducido (1.1B) permite iterar rápidamente en experimentos académicos.
- Automatización de pruebas en videojuegos: un agente basado en este modelo podría generar secuencias de teclado y ratón para probar mecánicas de juego de forma automática, reduciendo la necesidad de testers humanos en fases tempranas.
- Generación de datos sintéticos de interacción: el modelo puede producir trayectorias de acciones a partir de fotogramas, útiles para aumentar datasets de entrenamiento de agentes más grandes.
- Prototipado de asistentes in-game: integrado en un bucle de inferencia, podría ofrecer ayuda contextual al jugador interpretando la pantalla y sugiriendo acciones, aunque su contexto y capacidades no están detallados.
- Educación e investigación en IA multimodal: adecuado para demostraciones en cursos o laboratorios sobre modelos image-text-to-text de bajo coste computacional.
- Evaluación comparativa de escalado: al existir variantes de 0.8B, 2B, 9B y 27B, este modelo permite estudiar el efecto del tamaño en tareas de agente dentro de una misma familia.
- Experimentación con despliegue ligero: su tamaño (repo de 2.2 GB) facilita pruebas en entornos con recursos limitados, aunque no se especifican requisitos exactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~1.1B parámetros en fp16 requiere aproximadamente 2.2 GB solo para pesos, más memoria para activaciones y KV cache; en cuantización de 8 bits rondaría 1.1 GB y en 4 bits unos 0.6 GB, pero estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para experimentación a mayor escala, pero no hay recomendaciones oficiales.
- ¿Cabe en consumer GPU? Probablemente sí, dado el tamaño del repo (2.2 GB), aunque no se confirma.
- Opciones de despliegue: la librería declarada es `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GameScaling-0.8B-S1 | 1.107.265.600 | no disponible | apache-2.0 | Hugging Face | Finetune de Qwen3.5-0.8B para agentes en juegos |
| GameScaling-0.8B-S3 | no disponible | no disponible | apache-2.0 | Hugging Face | Variante S3 de la misma familia |
| GameScaling-2B-S1 | no disponible | no disponible | apache-2.0 | Hugging Face | Variante de 2B |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | no disponible | Hugging Face | Modelo base generalista |

No se dispone de datos de rendimiento para comparar. Las alternativas dentro de la propia familia GameScaling (0.8B-S3, 2B-S1, 2B-S3, 9B-S1, 9B-S3, 27B-S1) son los comparadores más directos, pero sus especificaciones no están en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse sobre datos de videojuegos, podría heredar sesgos de esos entornos, pero no se documentan.
- Riesgo de alucinación: no evaluado en la información proporcionada; como modelo generativo, es plausible, pero no hay datos.
- Limitaciones de contexto o idioma: solo soporta inglés (`language: en`); la longitud de contexto no está disponible, lo que impide evaluar su idoneidad para conversaciones largas.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con atribución; sin embargo, al ser un finetune de Qwen3.5-0.8B, conviene verificar la licencia del modelo base (no disponible en la información).
- Caveats para producción: no hay benchmarks, ni detalles de entrenamiento, ni requisitos de hardware oficiales. El modelo está orientado a investigación (`THUSI-Lab`), no a producción. Su tamaño reducido puede limitar la calidad en tareas complejas. La model card está incompleta (cortada en la información proporcionada), por lo que podrían faltar advertencias adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- GitHub: https://github.com/THUSI-Lab/GameScaling
- Project page: https://gamescaling.github.io
- Daily Paper: https://huggingface.co/papers/2610.28698
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
