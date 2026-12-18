# Profundal/Wind-Flame-2.0

## Resumen

Wind-Flame-2.0 es un modelo de lenguaje de difusión enmascarada (masked diffusion) de aproximadamente 0,9 mil millones de parámetros, desarrollado por North-ML (publicado bajo el perfil Profundal en Hugging Face) y entrenado desde cero sobre la arquitectura propietaria X5 / Aurora-State. A diferencia de los modelos autorregresivos convencionales, su objetivo de entrenamiento consiste en rellenar cualquier posición enmascarada en cualquier orden, lo que lo convierte en un modelo base de tipo fill-mask en lugar de un generador secuencial.

El modelo se publica exclusivamente como checkpoint de preentrenamiento, sin ajuste supervisado (SFT) ni refuerzo (RL), y con un presupuesto de entrenamiento de unos 48.100 millones de tokens, es decir, aproximadamente 53 tokens por parámetro. Esa cifra está muy por debajo de los billones de tokens empleados en los modelos pequeños actuales, y sus resultados en benchmarks lo reflejan: en tareas de conocimiento apenas supera el azar. Por tanto, debe interpretarse como un punto de partida arquitectónico y de entrenamiento para continuar el preentrenamiento, no como un asistente terminado.

Su relevancia radica en la combinación de arquitectura híbrida (atención completa intercalada con mezcladores recurrentes X5, routing con compuertas, un bloque en bucle con mezcla de expertos y un lector de recuperación externa) con un paradigma de difusión enmascarada, una línea de investigación activa para modelos de lenguaje no autorregresivos.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido X5 / Aurora-State: 27 bloques, ancho 1.536; atención completa en bloques 5, 11, 17 y 23; mezcladores recurrentes X5 con memoria de recuerdo en el resto; routing con compuertas en bloques 3, 6, 7, 9, 13, 15, 19, 20, 21 y 25 (capacidad 0,375); bloques 7–10 en bucle con MoE de 8 expertos top-1; pre-paso "seek" y autocondicionamiento |
| Parámetros totales | 895 millones (cargado); 936.694.954 según metadatos del Hub |
| Parámetros activos | No disponible (MoE top-1 de 8 expertos solo en los bloques 7–10 del bucle; no se detalla el recuento activo) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible (pesos nativos en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), con código de entrenamiento en `code/` y `model_args.txt` para construir el modelo; librería pytorch |

## Arquitectura y entrenamiento

El modelo consta de 27 bloques de ancho 1.536. Solo cuatro bloques (5, 11, 17 y 23) emplean atención completa; el resto usa mezcladores recurrentes X5 con una memoria de recuerdo, lo que reduce el coste cuadrático de la atención. Diez bloques incorporan routing con compuertas (capacidad 0,375) y los bloques 7 a 10 forman un bucle con una mezcla de expertos de 8 expertos y selección top-1. Además, incluye un pre-paso denominado "seek", autocondicionamiento, un lector en el bloque 12 para un almacén de recuperación externa (no incluido, de unos 8 GB) y embeddings de tokens tomados de SmolLM2-360M mediante una proyección aprendida.

El objetivo de entrenamiento es difusión enmascarada: el modelo rellena posiciones enmascaradas en cualquier orden, no solo al final del texto. Se entrenó desde cero durante aproximadamente 48.100 millones de tokens (paso 91.791 × 524.288 tokens) con una mezcla de web, código y matemáticas, usando un plan de tasa de aprendizaje WSD con un anneal final. El hardware fueron 8 GPU H100 en precisión mixta, con pesos almacenados en bf16. El tokenizador es el de SmolLM2 (49.152 tokens).

## Capacidades

- Generación de texto mediante relleno de huecos (fill-mask): completa texto y hechos sencillos, por ejemplo "The capital of France is Paris. The capital of Germany is Berlin. The capital of Italy is" produce " Rome. The capital of Japan is Tokyo".
- Razonamiento y conocimiento factual: muy limitados; en tareas de conocimiento los resultados están cerca del azar.
- Código y matemáticas: capacidad débil según la propia model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: edición de texto en cualquier tramo de un documento (no solo al final) gracias al paradigma de difusión enmascarada; lector para almacén de recuperación externa en el bloque 12 (el almacén no se distribuye); sin modo de razonamiento explícito ni formato de chat.

## Casos de uso

- Preentrenamiento continuado: el uso principal recomendado por el autor es seguir entrenando el modelo con cientos de miles de millones de tokens adicionales, ya que el checkpoint actual solo ha visto unos 48.100 millones. Encaja en proyectos de investigación que quieran partir de una arquitectura híbrida difusión-recurrencia ya inicializada.
- Relleno de huecos en documentos (fill-in-the-middle): el modelo puede completar tramos enmascarados en cualquier posición de un texto, lo que sirve para tareas de edición y reparación de documentos donde no basta con continuar desde el final.
- Reescritura de tramos in situ: al ser un modelo de difusión enmascarada, puede reescribir cualquier segmento de un documento en su sitio, una capacidad útil tras un ajuste fino para tareas de edición.
- Investigación en arquitecturas híbridas: los mezcladores recurrentes X5, el bucle con MoE y el pre-paso "seek" lo convierten en una base para estudiar el equilibrio entre atención completa, recurrencia y routing en modelos de menos de 1.000 millones de parámetros.
- Reincorporación de un almacén de recuperación: el lector del bloque 12 está diseñado para conectarse a un almacén externo (no incluido, ~8 GB); un equipo puede reconstruir o sustituir ese almacén para evaluar el impacto de la recuperación en las métricas.
- Línea base para comparativas de difusión enmascarada: sirve como referencia reproducible (código de entrenamiento incluido) frente a modelos autorregresivos del mismo tamaño en estudios de fluidez y coherencia.
- Evaluación de cuantización y despliegue: al ser un modelo de 895 millones de parámetros en bf16, puede emplearse para probar pipelines de carga e inferencia sobre GPU CUDA con el código de investigación proporcionado.

## Benchmarks y rendimiento

Resultados del modelo base en zero-shot, con n = 500 por tarea (ruido aproximado de ±4 puntos):

| Tarea | Precisión | Azar |
|---|---|---|
| MMLU | 26,4 % | 25 % |
| ARC-Challenge | 22,0 % | 25 % |
| ARC-Easy | 46,0 % | 25 % |
| HellaSwag | 26,0 % | 25 % |

Solo ARC-Easy está claramente por encima del azar. Los benchmarks se midieron con el almacén de recuperación externa conectado.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 2 GB (el repositorio completo mide 2,0 GB); con cuantización a 8 bits rondaría 1 GB y a 4 bits unos 0,5 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: el script de carga requiere una GPU CUDA; el entrenamiento se hizo en 8× H100. Para inferencia, cualquier GPU CUDA con 4 GB o más de VRAM debería ser suficiente en bf16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, siempre que se disponga de al menos 4 GB de VRAM para los pesos en bf16 más el overhead.
- Opciones de despliegue: no hay soporte publicado para vLLM, llama.cpp, Ollama o TGI; la carga se realiza con PyTorch, Transformers y safetensors mediante `load_wind_flame.py`, que construye el modelo desde `code/` y `model_args.txt`. El tokenizador de SmolLM2 y el donante de embeddings SmolLM2-360M se descargan del Hub en el primer uso.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wind-Flame-2.0 | ~895 M | 2.048 | Difusión enmascarada, híbrido X5 | Apache-2.0 | Hugging Face, código de entrenamiento incluido |
| SmolLM2-360M | 360 M | No disponible en la información | Autorregresivo | Apache-2.0 | Hugging Face (donante de embeddings y tokenizador) |
| Modelos autorregresivos pequeños (~1B) | ~1 B | No disponible en la información | Autorregresivo | Variable | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a alternativas en la información proporcionada; la propia model card señala que los modelos de difusión enmascarada con este presupuesto de tokens suelen ir por detrás en fluidez respecto a modelos autorregresivos del mismo tamaño.

## Limitaciones y advertencias

- Sin ajuste de instrucciones ni formato de chat: no es un asistente y no responde a instrucciones conversacionales.
- Conocimiento factual muy limitado: MMLU 26,4 % y ARC-Challenge 22,0 %, cerca del azar; riesgo alto de alucinación en preguntas de conocimiento.
- Fluidez y corrección gramatical poco fiables: los modelos de difusión enmascarada con este presupuesto de tokens van por detrás de los autorregresivos equivalentes.
- Capacidad de código débil, según el propio autor.
- Solo inglés; no hay soporte multilingüe.
- Contexto corto: 2.048 tokens.
- El almacén de recuperación externa (~8 GB) no se distribuye; los benchmarks publicados se midieron con él conectado, por lo que no son reproducibles sin reconstruirlo.
- El código en `code/` es código de investigación compartido tal cual, no una librería pulida; la carga pasa por el constructor del script de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el tokenizador y los embeddings prestados provienen de SmolLM2 (Apache-2.0) y deben respetarse las condiciones del archivo `NOTICE`.
- Los metadatos del Hub indican 936.694.954 parámetros, mientras que la model card declara 895 millones "as loaded"; conviene verificar el recuento real al cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Profundal/Wind-Flame-2.0
- Tokenizador y donante de embeddings: SmolLM2 (Hugging Face, Apache-2.0), referenciado en la model card sin URL directa
- Paper, blog o demo adicionales: no disponible
