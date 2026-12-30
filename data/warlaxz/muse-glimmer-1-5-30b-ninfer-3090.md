# WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090

## Resumen

Muse Glimmer 1.5 30B NInfer 3090 es un artefacto de inferencia empaquetado por WarlaxZ que contiene el modelo multimodal Muse Glimmer 1.5 30B de Meta, en su checkpoint cuantizado con entrenamiento consciente de cuantización (INT4) y con el vision tower de 50 capas incluido, lo que permite entrada de texto e imagen. El paquete no es un checkpoint de Transformers ni un GGUF: usa el formato nativo `.ninfer` del fork de NInfer para RTX 3090 mantenido en ashalliants/ninfer-3090, e incorpora el drafter DFlash2 de Meta para decodificación especulativa con verificación en árbol.

Su relevancia práctica radica en que demuestra inferencia multimodal de un modelo denso de 30B con cuantización INT4 en una única RTX 3090 de 24 GB: 162,5 tok/s en chat con DFlash2 (frente a 49,2 tok/s sin él), 253,1 tok/s en código, un prefill de 2,61k tok/s y una ventana de contexto de 262.144 tokens con la caché KV `k8i4` por defecto. La licencia es Apache 2.0 y el modelo base es `meta-models/Muse-Glimmer-1.5-30B-INT4`, publicado el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`MuseGlimmerForConditionalGeneration`), con vision tower de 50 capas y drafter DFlash2 de 5 capas |
| Parametros totales | 30B (texto) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (caché KV `k8i4` por defecto); 142.336 tokens con DFlash2 activado |
| Tipos de cuantizacion | Pesos de texto INT4 (originales de Meta, reempaquetados en superbloques GGML Q4_K sin redondeo adicional); embeddings en BF16; drafter con proyecciones Q4_K, Q4 y Q8; vision tower en BF16; caché KV `k8i4` (claves INT8, valores INT4 empaquetados y rotados) o BF16 exacta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato nativo de NInfer, fork de RTX 3090); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros alineado para generación condicional de texto e imagen. Meta almacena cada matriz de texto como códigos uint4 con una escala FP16 y un offset FP16 por cada 256 valores; el convertidor reempaqueta cada grupo en un superbloque GGML Q4_K manteniendo los códigos intactos, de modo que los pesos conservan la precisión con la que fueron entrenados. La divergencia KL del camino de decodificación frente a un forward en FP32 con NumPy de los pesos INT4 de Meta es 0,0008, con un 97,85% de coincidencia en el token de mayor probabilidad sobre 1.024 tokens de prosa en inglés.

El paquete añade el drafter DFlash2 de Meta, de 5 capas, cuantizado desde su versión BF16 a Q4_K/Q8 y compatible con el mismo kernel int8 de tensor cores que las proyecciones de verificación del modelo objetivo. La decodificación especulativa emplea 15 borradores, adaptación a 7, copias n-gram y verificación en árbol; el drafter solo propone y el modelo objetivo verifica cada token, por lo que afecta a la velocidad y no al contenido generado. La cuantización INT4 proviene de un proceso de quantization-aware training de Meta. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El prefill se ejecuta en bloques de 4.096 tokens con cuBLAS int8 y rotación de Hadamard por bloques.

## Capacidades

- Generación de texto conversacional multirruso, con plantilla de chat incluida.
- Modelo de lenguaje con modo de razonamiento configurable: el benchmark de chat usa ocho prompts con el modo de pensamiento desactivado ("thinking-off", etiquetas think desactivadas).
- Procesamiento de imagen: el vision tower de 50 capas codifica imágenes y el motor lo mantiene en RAM, tomando VRAM prestada durante la codificación. Requiere la versión v0.28.1 o superior del fork para imágenes.
- Generación de código: el caso medido es un parser ISO 8601 con tests, con 253,1 tok/s.
- Ventana de contexto larga: hasta 262.144 tokens con caché `k8i4`.
- Decodificación especulativa con DFlash2 y verificación en árbol, con 32% de borradores aceptados y 4,16 tokens por ronda en el benchmark de chat.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-step en la información disponible.

## Casos de uso

- Asistente de chat en local sobre una RTX 3090: con la caché `k8i4` y DFlash2 se obtienen 162,5 tok/s y 262.144 tokens de contexto, suficiente para mantener sesiones conversacionales largas sin depender de la nube.
- Generación de código en editores o pipelines: el modelo alcanza 253,1 tok/s en código estructurado, el escenario donde más beneficia la decodificación especulativa, y se puede servir localmente con el binario de NInfer.
- Descripción y consulta de imágenes: el artefacto `glimmer15-vision.ninfer` incluye el vision tower en BF16 y permite responder preguntas sobre imágenes (pipeline `image-text-to-text`) en una sola GPU de 24 GB.
- Procesamiento de documentos extensos: una ventana de 262.144 tokens permite analizar informes, transcripciones o repositorios completos en una única pasada, con un prefill de 2,61k tok/s a 4,5K y 17K tokens.
- Análisis de código de larga extensión: el contexto de 262.144 tokens y el throughput en código lo hacen adecuado para revisión de ficheros fuente extensos o tareas de comprensión de repositorios.
- Despliegue en infraestructura con GPU de consumo: el paquete está optimizado para la RTX 3090 y evita los requisitos de VRAM de un checkpoint BF16 de 30B, lo que permite servir el modelo en bastidores con GPUs de 24 GB.
- Investigación en cuantización e inferencia: el repositorio incluye `glimmer15.ninfer.conversion.json`, el informe del convertidor con cada objeto, su origen, formato y método, útil para reproducir o auditar la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de rendimiento medidos en una RTX 3090 (24 GB, límite de 315 W, Linux sobre WSL, una petición, KV en BF16, decodificación greedy, sin throttling térmico) son:

| Prueba | Sin DFlash2 | Con DFlash2 |
|---|---:|---:|
| Chat: 8 prompts thinking-off, 1.024 tokens | 49,2 tok/s | 162,5 tok/s (32% de borradores aceptados, 4,16 tokens por ronda) |
| Código: parser ISO 8601 con tests, 1.536 tokens | No disponible | 253,1 tok/s (252,5 en una segunda pasada) |
| Prefill a 4,5K tokens | 2,61k tok/s | 2,52k tok/s |
| Prefill a 17K tokens | 2,61k tok/s | 2,55k tok/s |
| Contexto máximo (launcher por defecto, `k8i4`) | 262.144 tokens | 142.336 tokens |

Además, la caché `k8i4` (claves INT8, valores INT4 rotados y empaquetados) ocupa espacio para 2,5 veces más tokens que BF16 y su token de mayor probabilidad coincide con el de la caché BF16 el 97,4% de las veces sobre 18.423 tokens de texto.

## Requisitos de hardware

- GPU probada: una RTX 3090 de 24 GB funciona con el artefacto completo; el vision tower reside en RAM y toma VRAM prestada durante la codificación.
- VRAM del artefacto: `glimmer15-vision.ninfer` ocupa 21,83 GiB (23.441.319.168 bytes) y `glimmer15.ninfer` 18,25 GiB (solo texto). El repositorio completo suma 43,0 GB.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB con la configuración del launcher. No se dispone de datos para otras GPU de consumo.
- GPU profesionales: no disponible.
- Opciones de despliegue: exclusivamente el fork ashalliants/ninfer-3090 con soporte de Muse Glimmer (versión v0.28.1 o superior para imágenes). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers, y las builds sin las proyecciones Q4_K del drafter rechazan el artefacto al arrancar.
- Latencia y throughput: los valores tabulados arriba (162,5 y 253,1 tok/s de decodificación, 2,61k tok/s de prefill). El rendimiento de DFlash2 depende de la previsibilidad del texto: gana más en código y respuestas estructuradas, y menos en prosa abierta.
- Variables de entorno: `NINFER_KV_DTYPE=bf16` restaura la caché exacta a cambio de menos contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B NInfer 3090 (este) | 30B denso | 262.144 tokens (`k8i4`) | 162,5 tok/s chat y 253,1 tok/s código en RTX 3090 | Apache 2.0 | `.ninfer`, solo fork NInfer 3090 |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B denso | No disponible | No disponible | No disponible en la información provideda | Checkpoint original de Meta; no es ejecutable directamente con NInfer sin conversión |
| Muse-Glimmer-1.5-30B-assistant (DFlash2) | 5 capas (drafter) | No disponible | No disponible | No disponible | Drafter original de Meta; en este paquete va cuantizado |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La caché `k8i4` es ligeramente con pérdida: la coincidencia del token de mayor probabilidad con BF16 es del 97,4% sobre 18.423 tokens de texto. Para exactitud y menos contexto puede usarse `NINFER_KV_DTYPE=bf16`.
- Con DFlash2 activado el contexto máximo baja de 262.144 a 142.336 tokens según los valores del launcher.
- El artefacto exige una build concreta del fork ashalliants/ninfer-3090 con soporte de Muse Glimmer y de las proyecciones Q4_K del drafter; otras builds lo rechazan al arrancar. No funciona con Transformers, llama.cpp, Ollama ni vLLM.
- Los pesos de texto provienen de un checkpoint INT4 de Meta, por lo que arrastran la pérdida de precisión original del quantization-aware training, además de la conversión de contenedor (sin redondeo adicional de códigos).
- El vision tower en BF16 reside en RAM y pide VRAM prestada, lo que introduce un pico de memoria durante la codificación de imágenes.
- Los idiomas soportados no están documentados y las mediciones de calidad de tokens coincidentes se hicieron sobre prosa en inglés.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K) ni evaluación de sesgos o tasas de alucinación en la información disponible.
- El rendimiento de la decodificación especulativa es variable: la ganancia depende de la previsibilidad del texto generado.
- La licencia Apache 2.0 se indica sobre el artefacto; no se detalla en la información disponible la licencia del modelo base de Meta.

## Enlaces

- [Hugging Face: WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090](https://huggingface.co/WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090)
- [Repositorio del motor: ashalliants/ninfer-3090](https://github.com/ashalliants/ninfer-3090)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Checkpoint INT4: meta-models/Muse-Glimmer-1.5-30B-INT4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4)
- [Drafter DFlash2: meta-models/Muse-Glimmer-1.5-30B-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant)
- [Informe de conversión glimmer15.ninfer.conversion.json](https://huggingface.co/WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090/blob/4100f4710509a898dd6334d93e4192b214dd37da/glimmer15.ninfer.conversion.json)
