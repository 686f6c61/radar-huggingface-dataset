# THUSI-Lab/GameScaling-0.8B-S3

## Resumen

GameScaling-0.8B-S3 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por THUSI-Lab (colaboración entre miHoYo Honkai AI R&D Team, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, NUS y la Universidad de Pekín) y presentado en el artículo "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds" (ICLR 2027). Se trata de un ajuste fino por preentrenamiento continuado (*continued pretraining*) sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a construir agentes encarnados capaces de operar videojuegos mediante entradas de teclado y ratón.

El modelo resuelve un problema concreto: dotar a un modelo pequeño (aproximadamente 1.100 millones de parámetros según los metadatos del Hub) de la capacidad de interpretar observaciones visuales de entornos de juego y emitir acciones de control (teclado y ratón) de forma conversacional. La variante S3 corresponde a una de las etapas o escalas del proyecto GameScaling, que publica modelos de 0.8B, 2B, 9B y 27B en dos configuraciones (S1 y S3).

Su relevancia radica en que demuestra que el preentrenamiento continuado sobre datos de múltiples mundos virtuales permite obtener agentes encarnados competitivos con modelos de menos de 1.000 millones de parámetros, lo que facilita el despliegue en entornos con recursos limitados. La licencia Apache 2.0 y el formato estándar de transformers/safetensors favorecen su adopción tanto en investigación como en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen/Qwen3.5-0.8B; detalles internos de capas y atención no disponibles |
| Parametros totales | 1.107.265.600 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada; pesos en safetensors (tamaño del repo: 2,2 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de la familia Qwen3.5, y se somete a preentrenamiento continuado (*continued pretraining*) sobre datos procedentes de diversos mundos virtuales, según indica la model card. El pipeline declarado es image-text-to-text, lo que confirma que el modelo acepta observaciones visuales (capturas de pantalla de juegos) junto con instrucciones textuales y genera respuestas de texto que codifican acciones de teclado y ratón.

La innovación principal del proyecto GameScaling es precisamente el uso de preentrenamiento continuado a gran escala sobre entornos de juego heterogéneos para construir agentes encarnados, en lugar de entrenar desde cero o depender exclusivamente de ajuste supervisado. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada. Tampoco se especifican innovaciones concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de diálogo multi-turno (etiqueta "conversational").
- Comprensión de imágenes y texto (pipeline image-text-to-text): interpretación de observaciones visuales de entornos de juego.
- Generación de acciones de control de teclado y ratón (etiquetas "keyboard-mouse" y "game-agent").
- Comportamiento como agente encarnado (*embodied agent*) en mundos virtuales.
- Razonamiento multi-paso implícito en la toma de decisiones secuencial dentro de juegos.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de tool calling, function calling, visión general fuera de juegos, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de pruebas de videojuegos: el modelo puede actuar como agente que juega partidas y detecta regresiones visuales o de jugabilidad, ya que procesa capturas de pantalla y emite eventos de teclado y ratón.
- Investigación en agentes encarnados: sirve como línea base reproducible de 0.8B parámetros para comparar estrategias de preentrenamiento continuado en entornos virtuales.
- Prototipado de asistentes de juego: integrado en un bucle de observación-acción, puede generar tutoriales o guiar a jugadores noveles mostrando secuencias de control.
- Generación de datos sintéticos de interacción: el agente puede registrar trayectorias (pantalla + acción) para entrenar otros modelos de imitación o políticas de refuerzo.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de ~1.100 millones de parámetros, cabe en GPUs de consumo y permite inferencia local para demos interactivas.
- Evaluación comparativa de modelos pequeños en tareas de control: su licencia Apache 2.0 y formato transformers facilitan su inclusión en benchmarks internos de agentes de juego.
- Educación e investigación académica: útil para estudiar cómo el preentrenamiento continuado sobre múltiples mundos virtuales transfiere habilidades entre juegos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño de parámetros (~1,1B), en precisión completa (FP32) rondaría los 4,4 GB, en FP16/BF16 unos 2,2 GB y en cuantización de 4 bits aproximadamente 0,6-0,8 GB, aunque estos valores son estimaciones generales y no datos oficiales del modelo.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 en cuantizaciones bajas; para FP16 se requeriría al menos una GPU con 4-8 GB de VRAM.
- Cabe en GPU de consumo: previsiblemente sí, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: transformers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-0.8B-S3 | ~1,1B | No disponible | Imagen-texto-a-texto (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible | Imagen-texto-a-texto | No disponible en la información | Hugging Face |
| GameScaling-0.8B-S1 | ~1,1B (misma familia) | No disponible | Imagen-texto-a-texto (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| GameScaling-2B-S3 | ~2B (misma familia) | No disponible | Imagen-texto-a-texto (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |

La comparación con alternativas externas de la misma categoría (agentes encarnados multimodales de menos de 2B parámetros) no está disponible en la información proporcionada. Dentro de la propia familia GameScaling, la variante S3 se distingue de S1 por la etapa de entrenamiento, aunque la model card no detalla las diferencias concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al estar entrenado sobre datos de videojuegos, es previsible un sesgo hacia dominios de juego y una transferencia limitada a tareas generales.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo generativo de 0.8B, puede producir acciones o descripciones incorrectas.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está disponible, lo que impide garantizar el manejo de historiales largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Caveats para producción: el modelo está especializado en agentes de juego y no debe asumirse su rendimiento en tareas generales de visión o texto; la ausencia de benchmarks publicados impide validar su calidad frente a alternativas; el tamaño del repo (2,2 GB) sugiere pesos en precisión alta, por lo que habrá que cuantizar para despliegues ligeros.
- No se documentan mecanismos de seguridad, filtros de contenido ni procedimientos de evaluación de riesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Artículo arXiv principal: https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
