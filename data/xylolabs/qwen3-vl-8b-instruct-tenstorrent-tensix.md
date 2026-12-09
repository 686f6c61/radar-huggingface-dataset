# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-8B-Instruct-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El objetivo no es ofrecer un modelo nuevo, sino permitir el despliegue del modelo original de 8 mil millones de parámetros en hardware NPU de Tenstorrent mediante cuantización de bloque en formatos bfloat4 y bfloat8, reduciendo el peso empaquetado de los pesos a 7,15 GB.

El modelo base es un transformer denso de tipo vision-language que procesa entradas de imagen y texto y genera texto. Mantiene las capacidades del Qwen3-VL original: contexto nativo de 256K tokens ampliable a 1M, comprensión de vídeo de larga duración, OCR multilingüe, grounding espacial 2D/3D y operación como agente visual sobre interfaces gráficas. La cuantización aplicada afecta a las capas MLP (bfloat4) y de atención (bfloat8), manteniendo el resto en bf16.

La relevancia de esta ficha radica en que es una de las pocas publicaciones que lleva un VLM de 8B al ecosistema Tenstorrent con una degradación medida y documentada (KL medio de 0,0253 frente a BF16). Está pensada para equipos que ya trabajan con NPUs de Tenstorrent y necesitan inferencia multimodal sin depender de GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-language (Qwen3-VL) |
| Parametros totales | 8 mil millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M (modelo base) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b), bfloat8_b en atención, resto bf16 |
| Idiomas soportados | en, ko (declarados en la model card); el modelo base soporta más idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso con codificador visual y fusión texto-imagen. Incorpora Interleaved-MRoPE, que asigna frecuencias completas a lo largo del tiempo para mejorar la comprensión de secuencias de vídeo largas, y un esquema de contexto nativo de 256K tokens expandible a 1M. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento ni de la composición del dataset del modelo original.

La contribución de Xylolabs es exclusivamente de cuantización: aplica GPTQ con formatos de bloque bfloat4 y bfloat8 sobre las capas MLP y de atención, respectivamente, dejando el resto de pesos en bf16. El resultado se empaqueta para Tensix y se valida con dos scripts incluidos (`pack_tensix.py` y `verify_grid.py`, de tensix-bfp-gptq v0.1.0). La model card reporta una divergencia media KL de 0,0253 respecto a BF16 para el conjunto empaquetado de 7,15 GB; una actualización de noviembre de 2026 redujo esa KL desde 0,0318 y aumentó el tamaño de 6,40 a 7,15 GB al pasar a una mezcla distinta en las capas MLP.

## Capacidades

- Generación de texto e imagen-a-texto: descripción, respuesta a preguntas visuales y diálogo multimodal multi-turno.
- Razonamiento multimodal en STEM y matemáticas, con análisis causal y respuestas basadas en evidencia visual.
- Comprensión de vídeo de larga duración con indexación a nivel de segundo, gracias al contexto extendido.
- OCR en 32 idiomas, robusto ante baja iluminación, desenfoque, inclinación y caracteres poco frecuentes o antiguos.
- Grounding espacial 2D y 3D: posiciones de objetos, puntos de vista y oclusiones, orientado a IA encarnada.
- Agente visual: reconocimiento de elementos de GUI de PC y móvil, comprensión de funciones e invocación de herramientas.
- Generación de código visual: diagramas Draw.io y HTML/CSS/JS a partir de imágenes o vídeos.
- Reconocimiento visual amplio: personajes, productos, monumentos, flora y fauna.
- Capacidades de agente multi-paso y tool calling heredadas del modelo base.
- Modo thinking disponible en la familia Qwen3-VL (la variante Instruct prioriza respuestas directas).

## Casos de uso

- Automatización de soporte técnico con capturas de pantalla: el modelo puede interpretar imágenes enviadas por el usuario junto con texto y responder en el mismo hilo, aprovechando el contexto largo para conversaciones multi-turno con historial visual extenso.
- Procesamiento de documentos escaneados: extracción de texto mediante OCR en 32 idiomas y reconstrucción de la estructura de documentos largos, adecuado para digitalización de archivos con baja calidad de escaneo.
- Agentes de automatización de escritorio: reconocimiento de elementos de interfaz y ejecución de acciones sobre GUIs de PC o móvil, útil en pruebas de regresión de aplicaciones y RPA.
- Análisis de vídeo de vigilancia o industrial: indexación a nivel de segundo sobre grabaciones de horas, permitiendo búsquedas semánticas dentro del vídeo sin recortar la secuencia.
- Generación de prototipos de interfaz: conversión de bocetos o capturas en HTML/CSS/JS o diagramas Draw.io para acelerar el diseño front-end.
- Inferencia en hardware Tenstorrent: despliegue en NPUs Wormhole o Blackhole en entornos donde no se quiere depender de GPU NVIDIA, con un peso empaquetado de 7,15 GB que cabe en memoria de acelerador de gama media.
- Robótica y visión encarnada: razonamiento espacial 3D y grounding de objetos para planificación de manipulación en entornos físicos.

## Benchmarks y rendimiento

La model card solo publica la métrica de fidelidad de la cuantización respecto a BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta versión cuantizada.

| Metrica | Valor |
|---|---|
| KL medio a BF16 | 0,0253 |
| Tamano empaquetado (bfp4) | 7,152 GB |
| Formato MLP | bfloat4_b |
| Formato atencion | bfloat8_b |
| Resto de capas | bf16 |

## Requisitos de hardware

- VRAM estimada: los pesos empaquetados ocupan 7,15 GB; la inferencia en BF16 con `device_map="auto"` requiere aproximadamente 16 GB de memoria, aunque el objetivo del artefacto es ejecutarse en NPU Tensix.
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole (Tensix NPU).
- GPU de referencia para validación: cualquier GPU con al menos 16 GB de VRAM para cargar el modelo en bf16 según el ejemplo de la model card.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 5080) para la variante en bf16.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), scripts propios de empaquetado Tensix (`pack_tensix.py`, `verify_grid.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-Tenstorrent-Tensix | 8B | 256K (1M ampliable) | Apache 2.0 | Hugging Face | Cuantizado BFP4/BFP8 para Tensix |
| Qwen3-VL-8B-Instruct (base) | 8B | 256K (1M ampliable) | Apache 2.0 | Hugging Face | Pesos originales en BF16 |
| Qwen2.5-VL-7B-Instruct | 7B | 128K | Apache 2.0 | Hugging Face | Generación anterior de la familia |
| Llama 3.2 11B Vision Instruct | 11B | 128K | Llama 3.2 Community License | Hugging Face | Restricciones de uso comercial |

La comparación con alternativas de la misma categoría se limita a datos de arquitectura y licencia; no hay benchmarks de tareas publicados para esta variante cuantizada que permitan una comparación de rendimiento directa.

## Limitaciones y advertencias

- La cuantización BFP4/BFP8 introduce una degradación medible (KL 0,0253 frente a BF16); en tareas de precisión como OCR de caracteres poco frecuentes o grounding fino puede acumular error.
- La model card solo declara inglés y coreano como idiomas soportados para esta variante, aunque el modelo base cubre más; el rendimiento en otros idiomas no está verificado.
- El artefacto está optimizado para NPUs Tensix; ejecutarlo en GPU requiere el ejemplo de transformers y no aprovecha el empaquetado específico.
- Riesgo de alucinación inherente a los VLM: puede describir elementos visuales inexistentes o inventar texto en imágenes de baja calidad.
- Sesgos del modelo base no documentados en la información proporcionada; se recomienda evaluar en el dominio de despliegue antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero los scripts de empaquetado (`pack_tensix.py`, `verify_grid.py`) tienen su propia licencia (CODE_LICENSE) que debe revisarse por separado.
- No se han publicado benchmarks de tareas para esta variante; la evaluación de calidad debe hacerse de forma empírica.
- El repositorio se actualizó en diciembre de 2026; conviene fijar la revisión concreta en producción para evitar cambios de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks de la variante: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
- Paper Qwen3-VL (referencia arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (referencia arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (referencia arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (referencia arXiv:2308.12966): https://arxiv.org/abs/2308.12966
