# ryugyosoft/Qwen4-35B-A3B-nf4-onw

## Resumen

Qwen4-35B-A3B-nf4-onw es una conversión cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Cloud, empaquetada por el usuario ryugyosoft para ejecutarse íntegramente en la NPU de Intel mediante el motor onw (una implementación propia que permite inferir LLM solo en NPU). El modelo base es un MoE de 35B parámetros totales con unos 3B activos por token, compuesto por 30 capas Gated DeltaNet y 10 capas de atención con puerta, 256 expertos de los que se activan 8 más un experto compartido, e incorpora las novedades de Qwen4: hiperconexiones (cuatro flujos residuales mezclados por capa) y embeddings n-gram.

La relevancia de esta ficha no está en el modelo base, sino en el formato: es una versión NF4 (cuantización de 4 bits con retícula normal) con GPTQ por filas, diseñada para que las matrices DeltaNet y del experto compartido se usen directamente en la NPU. Según el autor, NF4 en NPU solo es viable desde Lunar Lake (NPU 4000) en adelante; en Meteor Lake y Arrow Lake (NPU 3720) hay que usar la variante INT4. El repositorio ocupa 31,1 GB e incluye pesos, grafos compilables para NPU y una tabla n-gram de 11,5 GB.

El modelo soporta entrada de texto e imagen (ViT de 27 capas, 512×512 a 256 tokens) y está etiquetado en inglés y japonés. La licencia es Apache 2.0, heredada del modelo base. El autor reporta velocidades de 14–17 tok/s en NPU 5010 (Panther Lake) y 7,5–9,5 tok/s en NPU 4000 (Lunar Lake), con una divergencia KL de 0,088–0,089 frente al modelo original en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención con puerta, hiperconexiones (4 flujos residuales), embeddings n-gram, capa MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B por token (8 de 256 expertos + experto compartido) |
| Longitud de contexto | No disponible explícitamente; el autor menciona atención dispersa (QSA) más allá de 2.048 tokens y pruebas hasta 4.000 tokens |
| Tipos de cuantizacion | NF4 por filas con GPTQ (DeltaNet y experto compartido), INT4 asimétrico por filas con rotación Hadamard (expertos), INT8 (atención, hiperconexiones, salida), IQ4_NL (tabla n-gram) |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (grafos XML + bin), `experts.bin`, `ple_table.bin`, `shared.bin`, `vision.xml`; no safetensors ni GGUF nativo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido con 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención con puerta, organizado como MoE con 256 expertos y 8 activos más un experto compartido. Qwen4 añade dos innovaciones estructurales: hiperconexiones, que mantienen cuatro flujos residuales en paralelo y los mezclan en cada bloque mediante gates de bajo rango, y embeddings n-gram en la segunda capa, que consultan una tabla de 160 millones de filas indexada por hash de los 2–3 tokens anteriores y añaden 16 filas al residual. También incluye una capa MTP (multi-token prediction) que predice el token siguiente al siguiente para decodificación especulativa.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el material proporcionado. La conversión de ryugyosoft aplica GPTQ con unas 4.000 tokens de calibración (README y código de onwx) y rotación de entradas con matriz de Hadamard y signos aleatorios antes de la cuantización INT4 de los expertos, lo que según el autor reduce la KL de 0,154 a 0,077. La atención dispersa QSA aproxima la atención completa más allá de 2.048 tokens, con una divergencia KL de 0,007 frente a fp32 en pruebas hasta 4.000 tokens.

## Capacidades

- Generación de texto y razonamiento multi-turno en inglés y japonés.
- Comprensión de imágenes: el ViT de 27 capas procesa 512×512 píxeles en 256 tokens visuales.
- Llamada a herramientas (tool calling): el autor reporta 9/9 aciertos en Panther Lake y 8/9 en Lunar Lake en pruebas con dos herramientas en japonés e inglés, con y sin modo de razonamiento.
- Razonamiento multi-paso y modo de pensamiento (thinking): la model card menciona pruebas con "sin pensamiento / low / con pensamiento", lo que indica soporte de modos de razonamiento configurables.
- Decodificación especulativa mediante la capa MTP: predicción del siguiente token con tasas de acierto del 85 % en código, 70 % en inglés y 60 % en japonés.
- Embeddings n-gram para mejorar la coherencia local en secuencias de 2–3 tokens.
- API compatible con OpenAI en `http://localhost:8000/v1` para integración con clientes existentes.

## Casos de uso

- Asistente local en portátiles con Intel Core Ultra: el modelo corre íntegramente en NPU con un consumo de memoria de 6 GB en Lunar Lake (16 GB de RAM) o 23–26 GB en Panther Lake (64 GB), lo que permite un asistente conversacional privado sin GPU dedicada ni conexión a la nube.
- Procesamiento de documentos con imagen: gracias al ViT integrado, se pueden enviar capturas o escaneos (512×512) y pedir extracción de texto, resumen o respuesta a preguntas sobre el contenido visual, todo en local.
- Automatización de atención al cliente en japonés e inglés: el soporte de tool calling permite conectar el modelo a APIs internas (consultas de pedidos, estado de envío) y gestionar conversaciones multi-turno con contexto de hasta varios miles de tokens.
- Generación de código asistida en entornos sin GPU: con una tasa de acierto MTP del 85 % en código, el modelo puede integrarse en editores o pipelines de CI/CD mediante la API OpenAI-compatible para autocompletado y revisión de parches.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse solo en NPU y con pesos en local, es adecuado para sectores regulados (sanidad, legal, administración) donde no se permite enviar datos a servicios externos.
- Prototipado de agentes multi-paso: el modo de razonamiento y el tool calling permiten construir agentes que planifican, consultan herramientas y sintetizan respuestas, con latencias de 14–17 tok/s en Panther Lake.
- Investigación sobre cuantización en NPU: el repositorio sirve como referencia reproducible para estudiar el impacto de NF4 frente a INT4 en modelos MoE con DeltaNet, con métricas KL publicadas.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son métricas de calidad de cuantización y rendimiento de inferencia:

| Metrica | NPU 5010 (Panther Lake, 64 GB) | NPU 4000 (Lunar Lake, 16 GB) |
|---|---|---|
| Generación (chat) | 14–17 tok/s (INT4: 13–15) | 7,5–9,5 tok/s (INT4: 7–8,5) |
| Prompt de 2.000 tokens | ~15 s (~137 tok/s) | ~76 s (~26 tok/s) |
| KL vs. fp32 (texto) | 0,088 (INT4: 0,090) | 0,089 (INT4: 0,091) |
| Memoria de trabajo | 23–26 GB | ~6 GB (expertos: 4 GB en RAM) |
| Compilación inicial NPU | ~25 min | 8–13 min |
| Tool calling (2 herramientas, ja/en) | 9/9 | 8/9 |

## Requisitos de hardware

- NPU Intel obligatoria: Lunar Lake (NPU 4000) o Panther Lake (NPU 5010) en adelante; Meteor Lake y Arrow Lake (NPU 3720) no soportan NF4 y deben usar la variante INT4.
- RAM: 16 GB mínimo en Lunar Lake (con expertos en SSD), 24 GB o más para mantener expertos en memoria y activar MTP; 64 GB recomendado para Panther Lake.
- Almacenamiento: 31,1 GB de descarga (11,5 GB corresponden a la tabla n-gram), más espacio para la caché de compilación.
- No requiere GPU dedicada; la inferencia es exclusivamente en NPU.
- Sistemas operativos: Windows 11 o Ubuntu.
- Despliegue mediante el motor onw 3.8.0 o superior, con API OpenAI-compatible; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia de arranque: 25 min la primera compilación en Panther Lake, 8–13 min en Lunar Lake; arranques posteriores en decenas de segundos.
- Contexto: el uso de memoria crece ~10 MB por cada 1.000 tokens adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-nf4-onw (este) | 35B totales / ~3B activos | No disponible (QSA >2.048) | Apache 2.0 | Hugging Face, motor onw | Solo NPU Intel Lunar Lake+; NF4 |
| Qwen4-35B-A3B (base) | 35B / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Pesos completos; requiere GPU/CPU |
| Qwen4-35B-A3B-onw (INT4) | 35B / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Misma conversión en INT4; compatible con NPU 3720 |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Formato GGUF para llama.cpp; no NPU |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware muy específica: solo funciona en NPU Intel Lunar Lake o Panther Lake con el motor onw; no es portable a GPU, CPU genérica ni NPU de otros fabricantes.
- Idiomas limitados a inglés y japonés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización introduce divergencia frente a fp32 (KL 0,088–0,089), y el autor advierte que los prompts con definiciones de herramientas son unas 10 veces más sensibles a la cuantización que el texto plano, lo que puede degradar el tool calling en producción.
- El tool calling falló en 1 de 9 pruebas (japonés, sin razonamiento), lo que indica que no es fiable al 100 % en todos los modos.
- La atención dispersa QSA solo se validó hasta 4.000 tokens; no hay garantías de comportamiento en contextos más largos.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo en la información disponible.
- La primera compilación para NPU tarda hasta 25 minutos, lo que complica despliegues efímeros o contenedores.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validación comunitaria independiente de las métricas reportadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la tabla n-gram provienen de Qwen y Unsloth respectivamente; conviene verificar las condiciones de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-nf4-onw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante INT4 para NPU 3720: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
- Motor onw: https://huggingface.co/ryugyosoft/onw
- GGUF de Unsloth (origen de la tabla n-gram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
