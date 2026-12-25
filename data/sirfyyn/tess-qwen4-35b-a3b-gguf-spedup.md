# sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp

## Resumen

Tess v2 (SpedUp) es una cuantización GGUF optimizada de Swift-Qwen4-35B-A3B, un modelo Qwen4 de 35.896.231.808 parámetros con arquitectura MoE (mezcla de expertos) afinado por ukisai y cuantizado por sirfyyn para su uso en una única GPU de consumo de 32, 24 o 16 GB. El modelo está diseñado específicamente para flujos de trabajo con agentes: incorpora un LoRA entrenado sobre trazas de agentes y herramientas puntuadas con 4 o 5 sobre 5 por un juez, además de conversaciones en alemán.

La propuesta principal es el rendimiento: el autor reporta 360 tok/s en una tarjeta de 32 GB, 357 tok/s en 24 GB y 131 tok/s en 16 GB en tareas de agente, aproximadamente el doble de velocidad que llama.cpp con una cuantización equivalente de unsloth. Incluye decodificación especulativa mediante un cabezal draft MTP v3, una tabla n-gram (PLE) en BF16 cargada por mmap desde NVMe y soporte de visión mediante un proyector multimodal separado.

Es relevante ahora porque demuestra que es posible ejecutar un MoE de ~35.900 millones de parámetros con capacidades de razonamiento, visión y uso de herramientas en hardware de consumo, manteniendo una divergencia KL medida frente al modelo original (0,0226 con el receta de calidad y 0,0676 con el archivo por defecto de 16 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal (linear attention), expertos compartidos y cabezal MTP (multi-token prediction) |
| Parámetros totales | 35.896.231.808 |
| Parámetros activos | No disponible |
| Longitud de contexto | 65.536 tokens (64k, según la receta de 16 GB); no se especifica para las demás |
| Tipos de cuantización | `g23-hc16` con redondeo aprendido (archivo de 32 GB); `iq4xs-r6-hc16` con redondeo aprendido (archivo de 24 GB); cuantización donante `D` (archivo de 16 GB); tabla PLE en BF16; proyector de visión en BF16 |
| Idiomas soportados | No disponibles (el README menciona conversaciones en alemán en los datos de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños de archivo: 22,95 GiB (24.640.475.328 B) para 32 GB; 19,06 GiB (20.461.275.328 B) para 24 GB; 14,47 GiB (15.537.914.112 B) para el archivo principal de 16 GB; 38,1 GiB (40.960.920.384 B) para la tabla PLE en BF16 y 0,8 GiB (902.822.112 B) para el proyector de visión. Tamaño total del repositorio en Hub: 60,6 GB.

## Arquitectura y entrenamiento

El modelo parte de Swift-Qwen4-35B-A3B (ukisai, Apache-2.0), un Qwen4-35B-A3B post-entrenado que difiere del Qwen4 original únicamente en los pesos de atención y que, según el autor, razona aproximadamente la mitad de tiempo: en sus tareas de agente, los tokens de think se reducen un 50 % y el tiempo por respuesta un 29 % frente a Tess v1. Sobre esa base se aplicó un LoRA sobre atención, atención lineal y el experto compartido, entrenado con trayectorias de agentes y uso de herramientas filtradas por un juez (puntuación 4 o 5 sobre 5), conversaciones en alemán y respuestas generadas por DeepSeek-V4.1-Flash (MIT), posteriormente fusionado en los pesos.

La cuantización no es genérica: los tipos de tensor se eligen por tamaño de tarjeta según mediciones de divergencia KL, con redondeo aprendido para los archivos de 32 y 24 GB. El decodificado especulativo se apoya en un cabezal MTP v3 (más borradores aceptados desde FLE 2.1.0) y una tabla n-gram PLE en BF16 que se lee desde disco por mmap; el autor recomienda almacenarla en un NVMe rápido. En Linux con GPU NVIDIA Blackwell (sm_120) los kernels Basalt de FLE aceleran decode, draft y, en 24 y 32 GB, también el prefill.

## Capacidades

- Generación de texto conversacional multi-turno con bloque de razonamiento (etiquetas think).
- Razonamiento extendido: el autor recomienda mantener el thinking activado (LiveCodeBench: 52 con thinking frente a 26 sin thinking).
- Capacidades de agente y uso de herramientas: el LoRA se entrenó sobre trazas de agentes y tool calling.
- Razonamiento multi-paso y tareas de agente con herramientas, el escenario para el que fue optimizado el modelo.
- Visión (image-text-to-text) mediante el proyector multimodal `mmproj-Qwen4-35B-A3B-BF16.gguf`; en 24 y 16 GB la visión se ejecuta en CPU.
- Decodificación especulativa integrada (MTP v3) para acelerar la generación.
- Multilingüe: el README cita alemán en el entrenamiento; el conjunto completo de idiomas no está disponible.

## Casos de uso

- Automatización de agentes con herramientas: el modelo fue entrenado con trazas de agentes puntuadas por un juez y soporta ciclos multi-paso de tool calling; con 64k de contexto puede mantener el estado de una tarea larga con múltiples llamadas a herramientas.
- Asistentes de código en local: con LiveCodeBench de 52 con thinking activado, es adecuado para generar y revisar código en una estación de trabajo con una RTX 5090 o RTX 4090, sin depender de la nube.
- Atención al cliente automatizada: conversaciones multi-turno con 64k de ventana de contexto que permiten arrastrar historial de cliente y documentación de producto en una sola sesión.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite procesar capturas, diagramas o formularios escaneados junto a texto, con la visión en CPU en tarjetas de 24 y 16 GB.
- Investigación académica sobre cuantización: los valores de divergencia KL publicados (0,0226 con la receta de calidad, 0,0676 con el archivo de 16 GB por defecto) permiten estudiar el compromiso entre compresión y fidelidad en MoE.
- Inferencia de baja latencia en entornos locales: los 360 tok/s en decode sobre 32 GB lo hacen viable para aplicaciones interactivas que exigen respuestas rápidas sin infraestructura de servidor.
- Despliegue en estaciones con 16 GB: la receta de 16 GB, con parte de los expertos en RAM y 64k de contexto, cabe en tarjetas de gama media junto con el monitor.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Decode en tareas de agente, 32 GB | 360 tok/s | Linux, FLE 2.1.0, RTX 5090 / RTX PRO 4500 Blackwell |
| Decode en tareas de agente, 24 GB | 357 tok/s | Linux, FLE 2.1.0, RTX 4090 / RTX 3090 |
| Decode en tareas de agente, 16 GB | 131 tok/s | Linux, FLE 2.1.0, expertos parcialmente en RAM |
| Prefill en RTX PRO 2000, 16 GB por defecto | 1.256 tok/s | Receta `tess-35b-a3b-16gb` |
| Prefill en RTX PRO 2000, 16 GB calidad | 749 tok/s | Receta `tess-35b-a3b-16gb-quality` |
| Divergencia KL, 16 GB por defecto | 0,0676 | Frente a los pesos BF16 originales |
| Divergencia KL, 16 GB calidad | 0,0226 | Frente a los pesos BF16 originales |
| LiveCodeBench, thinking activado | 52 | Frente a 46 de Tess v1 |
| LiveCodeBench, thinking desactivado | 26 | Frente a 36 de Tess v1 |
| Tokens de think (tareas de agente) | −50 % | Frente a Tess v1 |
| Tiempo por respuesta (tareas de agente) | −29 % | Frente a Tess v1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son mediciones del autor sobre sus propias tareas de agente y LiveCodeBench.

## Requisitos de hardware

- VRAM: 32 GB (archivo de 32 GB, todo en tarjeta), 24 GB (archivo de 24 GB, visión en CPU), 16 GB (archivo de 16 GB con parte de los expertos en RAM, visión en CPU, 64k de contexto). La receta de calidad en 16 GB usa el archivo de 24 GB con los expertos enrutados en RAM y necesita 48 GB o más de RAM de sistema.
- GPU recomendadas: RTX 5090 y RTX PRO 4500 Blackwell para 32 GB; RTX 4090 y RTX 3090 para 24 GB; cualquier GPU de 16 GB para la receta básica. Las mediciones del autor usan una RTX PRO 2000 para prefill.
- Cabe en GPU de consumo: sí, en RTX 5090, RTX 4090, RTX 3090 y tarjetas de 16 GB con al menos 32 GB de RAM de sistema.
- RAM y almacenamiento: mínimo 32 GB de RAM para las recetas de 32, 24 y 16 GB; NVMe rápido imprescindible para la tabla n-gram PLE de 38,1 GiB que se lee por mmap.
- Despliegue: FLE 2.1.0 con FLE Link (`flelink run tess-35b-a3b`, `-24gb`, `-16gb`, `-16gb-quality`) o llama-server con `--recipe`. Los kernels Basalt solo funcionan en Linux con NVIDIA Blackwell (sm_120); en otras GPU y en Windows FLE calcula sin esa aceleración.
- Latencia y throughput: 360 tok/s en 32 GB, 357 tok/s en 24 GB, 131 tok/s en 16 GB en decode; el prefill varía entre 749 y 1.256 tok/s según la receta en una RTX PRO 2000. Con monitor conectado a la GPU de 24 GB, parte de los expertos de ocho capas se mueve automáticamente a RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess v2 SpedUp (este) | 35.896.231.808 | 65.536 | 360 tok/s en 32 GB; LiveCodeBench 52 con thinking | Apache-2.0 | Hugging Face, GGUF |
| Tess v1 (FLE-GGUF) | Mismo base Qwen4-35B-A3B | No disponible | LiveCodeBench 46 con thinking; 29 % más lento por respuesta en agente | Apache-2.0 | Hugging Face |
| Tess v2 SpedUp Abliterated | Mismo base | No disponible | No disponible | No disponible | Hugging Face |
| Swift-Qwen4-35B-A3B (base) | Mismo | No disponible | Pensamiento ~50 % más corto que Qwen4-35B-A3B | Apache-2.0 | Hugging Face |
| Cuantización de unsloth del mismo tamaño | 35B-A3B | No disponible | El autor afirma ~2× más lento que este modelo en llama.cpp | No disponible | No disponible |

## Limitaciones y advertencias

- Es una cuantización con pérdida de un modelo afinado: no equivale a Qwen4 ni a Swift en BF16. Las divergencias KL publicadas son 0,0676 (receta de 16 GB por defecto) y 0,0226 (receta de calidad), y el autor advierte de que el modelo se aleja de sus propios pesos BF16.
- Mantener el thinking activado: entrenado con bloque de razonamiento, con thinking desactivado responde sin procesar el problema y empeora (LiveCodeBench 26 frente a 52). El autor no recomienda desactivarlo; las recetas de FLE Link lo dejan activo.
- Riesgo de alucinación y sesgos: no hay informes publicados de sesgos ni de tasas de alucinación; al tratarse de un modelo post-entrenado con datos sintéticos de DeepSeek-V4.1-Flash y datos en alemán, puede heredar sesgos de esas fuentes.
- Idiomas: el conjunto exacto de idiomas no está documentado; el entrenamiento adicional incluye alemán, y el rendimiento fuera del inglés y el alemán no está medido.
- Dependencia de hardware y kernel: la aceleración Basalt requiere Linux y GPU NVIDIA Blackwell (sm_120); en Windows y otras GPU el rendimiento cae. La tabla PLE de 38,1 GiB exige NVMe rápido, y la receta de calidad exige 48 GB de RAM.
- Gestión de memoria: con monitor conectado a una GPU de 24 GB, parte de los expertos de ocho capas se mueve a RAM, lo que puede alterar el rendimiento observado.
- Licencia Apache-2.0: permite uso comercial, pero procede del modelo base (ukisai) y del cuantizador en el Hub; verificar el cumplimiento con la licencia del Qwen4 original si se redistribuye.
- Modelo base y cuantización mantenidos por autores individuales (sirfyyn, ukisai) en lugar de un laboratorio grande: el soporte y las actualizaciones pueden ser limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Tess v1: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Tess v2 Abliterated: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- FLE 2.1.0 (releases): https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.1.0
- Instalador de FLE: https://flelink.run/install.sh
- Proyector de visión de referencia: https://huggingface.co/bartowski/Qwen4-35B-A3B- (enlace truncado en la información disponible)
