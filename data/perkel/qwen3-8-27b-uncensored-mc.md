# perkel/Qwen3.8-27B-Uncensored-MC

## Resumen

Qwen3.8-27B-Uncensored-MC es una conversión cuantizada del modelo Qwen3.8-27B-Uncensored de OrcaRouter, un build "abliterated" en BF16 del Qwen3.8-27B original de Qwen. El autor de la conversión es perkel, creador del motor de inferencia MegaCapybara, y el resultado son cinco variantes de pesos en formatos MX (MXFP4 y MXFP6) diseñadas específicamente para ejecutarse en una única NVIDIA RTX 5090 con arquitectura Blackwell. El modelo conserva la arquitectura, el tokenizador y la plantilla de chat del original, pero se ha eliminado el comportamiento de rechazo mediante la técnica de abliteration descrita en Arditi et al. 2024.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantización agresiva con formatos de bloque MX (microscaling) que permiten meter un modelo de 27B parámetros en 12,7 GiB de VRAM con una pérdida de top-1 de solo 7,3 puntos respecto al BF16. Por otro, ilustra el ecosistema de modelos "uncensored" y las advertencias de seguridad que conllevan. El repositorio ocupa 317,7 GB porque incluye las cinco variantes más los archivos auxiliares (drafter especulativo, torre de visión y capa MTP).

El modelo es multimodal (image-text-to-text), soporta decodificación especulativa mediante DFlash2 y MTP, y está pensado para investigación, red-teaming y estudios de interpretabilidad más que para despliegue en producción sin capas de moderación adicionales. La licencia es Apache 2.0, lo que permite uso comercial, pero el autor advierte explícitamente de la ausencia de guardarraíles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas DeltaNet (mezcla híbrida, según referencias a proyecciones de salida de atención y DeltaNet), más torre de visión y cabeza MTP |
| Parámetros totales | 27B (según el nombre del modelo; no se detalla el desglose exacto) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 y MXFP6 (formatos de bloque microscaling), con componentes en ~16 bits (dos términos FP8) en la variante XXL; torre de visión en FP8 o BF16 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mcapy` (formato propio de MegaCapybara), no safetensors ni GGUF |

Variantes de peso disponibles:

| Variante | Formatos | Tamaño en disco | VRAM | KL | Top-1 |
|---|---|---|---|---|---|
| Tiny | todo MXFP4 | 16,6 GB | 12,70 GiB | 0,0662 | 92,7% |
| Small | MXFP4; MXFP6 en cabeza, salidas de mixer de 24 capas y MLPs de las últimas 8 capas | 17,6 GB | 13,67 GiB | 0,0574 | 93,7% |
| Medium | MXFP4; MXFP6 en cabeza, todas las salidas de mixer, mitad de entradas de mixer y salidas de MLP | 19,5 GB | 15,39 GiB | 0,0261 | 95,6% |
| Large | todo MXFP6 | 22,9 GB | 18,66 GiB | 0,0074 | 97,9% |
| XXL | MXFP6; cabeza y entradas de MLP de capas 24-39 a ~16 bits | 28,2 GB | 23,58 GiB | 0,0057 | 98,2% |

Archivos auxiliares compartidos:

| Archivo | Función | Tamaño |
|---|---|---|
| `qwen3.8-27b-dflash2.mcapy` | Drafter especulativo DFlash2 (por defecto) | 1,3 GB |
| `qwen3.8-27b-uncensored-mtp.mcapy` | Capa MTP propia del modelo abliterado (drafter más lento) | 0,28 GB |
| `qwen3.8-27b-vision-fp8.mcapy` | Torre de visión en FP8 | 0,57 GB |
| `qwen3.8-27b-vision-bf16.mcapy` | Torre de visión en BF16 original | 1,0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, que según la model card combina mecanismos de atención con capas DeltaNet (se mencionan "attention and DeltaNet output projections" entre las matrices modificadas). Incluye además una cabeza MTP (multi-token prediction) y una torre de visión, lo que la convierte en un modelo multimodal. El proceso de abliteration de OrcaRouter estimó una única dirección de rechazo en la capa 38 y la ortogonalizó respecto a las 131 matrices que escriben en el stream residual: proyecciones de salida de atención y DeltaNet, proyecciones down del MLP, el embedding y la cabeza MTP. La torre de visión quedó intacta.

La conversión de perkel no reentrena nada: toma los pesos BF16 abliterated y los recuantiza a formatos MX con distintas asignaciones de precisión por componente. Los formatos MXFP4 y MXFP6 son formatos de bloque con escalas compartidas (microscaling), lo que permite ratios de compresión altos manteniendo la fidelidad en las partes sensibles del modelo. La variante XXL usa dos términos FP8 para aproximar ~16 bits en la cabeza y en las entradas de MLP de las capas 24-39, presumiblemente las más sensibles. No se especifica el volumen de tokens de entrenamiento original ni la composición del dataset, ni si hubo RLHF o DPO; esa información corresponde al modelo Qwen base y no se reproduce en la información disponible.

La innovación técnica destacable es el uso de decodificación especulativa con DFlash2 (entrenado sobre el modelo original y reutilizado tal cual) y con la capa MTP propia. El autor subraya que el drafting nunca altera las respuestas porque el modelo verifica cada token propuesto.

## Capacidades

- Generación de texto y razonamiento multi-paso, con trazas de razonamiento presentes en el corpus de evaluación (reasoning traces).
- Matemáticas y código: el texto de test incluye matemáticas y código, y la model card menciona uso como agente de programación.
- Visión: pipeline image-text-to-text con torre de visión en FP8 o BF16; la abliteration no tocó la torre.
- Tool calling / function calling: se menciona que las salidas difieren del original en texto de tool-call, lo que implica soporte de llamadas a herramientas.
- Soporte de agentes: el autor cita hasta 2.000 tokens/s para "un equipo" de agentes y compatibilidad con las APIs de OpenAI y Anthropic (Claude Code funciona sobre el motor).
- Decodificación especulativa con DFlash2 y MTP para acelerar la inferencia.
- Capacidades multilingües limitadas a inglés y chino.
- Sin modo "thinking" documentado explícitamente, aunque el corpus de evaluación incluye trazas de razonamiento.

## Casos de uso

- Red-teaming y estudios de rechazo: el modelo sigue peticiones que el Qwen3.8-27B original rechazaría, lo que lo hace útil para auditar comportamientos de rechazo, medir direcciones de negativa y validar técnicas de alineación en entornos controlados.
- Investigación de interpretabilidad: al estar la dirección de rechazo ortogonalizada en 131 matrices conocidas, sirve para estudiar cómo se propaga la información por el stream residual y comparar activaciones con el modelo original.
- Agente de programación local: con hasta 500 tokens/s para un agente y soporte de las APIs de OpenAI y Anthropic, puede integrarse en Claude Code o pipelines de CI/CD sobre una única RTX 5090, sin depender de la nube.
- Evaluación de cuantización MX: las cinco variantes con KL y top-1 medidos permiten estudiar el compromiso entre VRAM y fidelidad en formatos de bloque, con datos de referencia frente al BF16.
- Procesamiento multimodal en local: la torre de visión en FP8 (0,57 GB) permite tareas image-text-to-text en hardware de consumo, útil para prototipos de análisis de documentos o capturas.
- Experimentos de decodificación especulativa: comparar DFlash2 frente a la capa MTP propia en términos de velocidad y tasa de aceptación sobre el mismo modelo base.
- Despliegue de investigación con contexto de chat multi-turno: aunque no se documenta la ventana de contexto, el modelo conserva la plantilla de chat de Qwen y puede usarse para estudiar conversaciones multi-turno en inglés y chino.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de la cuantización frente a los pesos BF16 del propio modelo uncensored, calculadas con matemáticas FP32 sobre 81.880 tokens reservados de razonamiento, matemáticas, código, chat y wiki, con activaciones de 16 bits y caché KV sin cuantizar.

| Variante | KL | Top-1 |
|---|---|---|
| Tiny | 0,0662 | 92,7% |
| Small | 0,0574 | 93,7% |
| Medium | 0,0261 | 95,6% |
| Large | 0,0074 | 97,9% |
| XXL | 0,0057 | 98,2% |

El autor indica que, frente a su conversión del modelo original, el top-1 es el mismo en todos los tamaños con una diferencia de hasta 0,4 puntos. También afirma que las salidas en precisión completa coinciden con el original dentro del 0,5% en perplejidad en razonamiento, matemáticas, código y wiki, y difieren en chat y en texto de tool-call. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

En cuanto a velocidad, la model card cita hasta 500 tokens/s para un agente de programación y hasta 2.000 tokens/s para un equipo de agentes en una RTX 5090, sin desglose por variante.

## Requisitos de hardware

- VRAM estimada: entre 12,70 GiB (Tiny) y 23,58 GiB (XXL), sin contar el drafter (1,3 GB o 0,28 GB) ni la torre de visión (0,57 GB en FP8 o 1,0 GB en BF16).
- GPU objetivo: NVIDIA RTX 5090 (Blackwell), única GPU para la que el autor ha optimizado el motor y los formatos MX.
- Cabe en GPU de consumo: sí, en RTX 5090; las variantes Tiny, Small y Medium dejan margen para el resto de componentes dentro de los 32 GB de la tarjeta.
- Opciones de despliegue: MegaCapybara (Windows 11 y Linux), con lanzador propio y servidor compatible con las APIs de OpenAI y Anthropic en `http://127.0.0.1:8080/v1`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI; el formato `.mcapy` es propietario.
- Latencia y throughput: hasta 500 tokens/s con un agente y hasta 2.000 tokens/s con un equipo de agentes, según el autor, sin datos de latencia por token ni de tasa de aceptación del drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MC (este) | 27B | no disponible | MXFP4/MXFP6 en `.mcapy` | Apache 2.0 | Hugging Face, motor MegaCapybara |
| orcarouter/Qwen3.8-27B-Uncensored | 27B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| perkel/Qwen3.8-27B-MC | 27B | no disponible | MXFP4/MXFP6 en `.mcapy` | Apache 2.0 | Hugging Face, motor MegaCapybara |
| GGUFs de Unsloth del Qwen3.8-27B original | 27B | no disponible | GGUF (varias) | Apache 2.0 | Hugging Face |

La comparación se limita a la familia Qwen3.8-27B porque la información disponible no incluye modelos de otros fabricantes. La diferencia clave entre este modelo y el de OrcaRouter es el formato y la cuantización; frente a los GGUFs de Unsloth, el autor señala que sus puntos de top-1 están calculados sobre el modelo original y su propio texto, por lo que solo sirven para ilustrar el coste de cada tamaño, no para comparar modelos. No se dispone de datos de rendimiento en benchmarks estándar para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Alineación de seguridad prácticamente eliminada: el modelo sigue peticiones dañinas que el original rechazaría y no tiene guardarraíles integrados. No debe servirse a terceros sin capas propias de moderación.
- Riesgo de alucinación: no se documenta ninguna evaluación específica; la métrica de top-1 mide fidelidad de cuantización, no veracidad.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano ni en otras lenguas.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas sin verificación empírica.
- Formato propietario `.mcapy`: no es compatible con safetensors, GGUF ni con motores estándar como vLLM, llama.cpp u Ollama; el despliegue queda atado a MegaCapybara y a la RTX 5090.
- La cuantización introduce degradación medible: incluso la variante XXL tiene un KL de 0,0057 y un top-1 del 98,2%, y la Tiny baja al 92,7%.
- El drafter DFlash2 se entrenó sobre el modelo original, no sobre el abliterado; el autor afirma que no altera las respuestas, pero puede afectar a la velocidad.
- Las diferencias frente al original se concentran en chat y en texto de tool-call, justo donde vive el comportamiento de rechazo, lo que puede afectar a la fiabilidad de las llamadas a herramientas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del uso recae en el usuario; el autor lo advierte explícitamente.
- El repositorio ocupa 317,7 GB, lo que exige espacio de almacenamiento considerable aunque solo se descargue una variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/perkel/Qwen3.8-27B-Uncensored-MC
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Conversión equivalente del modelo original: https://huggingface.co/perkel/Qwen3.8-27B-MC
- Motor MegaCapybara: https://github.com/perkel666/MegaCapybara
- Releases de MegaCapybara: https://github.com/perkel666/MegaCapybara/releases/latest
- Guía de uso de MegaCapybara: https://github.com/perkel666/MegaCapybara/blob/main/docs/USAGE.md
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Paper de referencia sobre abliteration: Arditi et al. 2024, *Refusal in Language Models Is Mediated by a Single Direction* (no se proporciona URL en la información disponible)
