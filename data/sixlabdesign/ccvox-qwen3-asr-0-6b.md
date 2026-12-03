# SIXlabdesign/ccvox-qwen3-asr-0.6b

## Resumen

ccvox-qwen3-asr-0.6b es una réplica (mirror) y redistribución cuantizada del modelo Qwen3-ASR-0.6B, desarrollado originalmente por el equipo Qwen (Alibaba Cloud, Tongyi Lab). El modelo resuelve el problema de reconocimiento automático del habla (ASR) de extremo a extremo: un codificador de audio alimenta un modelo de lenguaje Qwen3 que escribe directamente la transcripción, con puntuación, sin necesidad de un decodificador CTC separado. El repositorio lo mantiene SIXlabdesign para ccVox, una aplicación nativa de dictado para macOS que ejecuta el modelo con MLX sobre Apple Silicon.

La arquitectura combina un encoder de audio con features de estilo Whisper (128 bins log-mel, ventana de 25 ms, salto de 10 ms) y un backbone de lenguaje Qwen3 de 0,6 mil millones de parámetros. El modelo original maneja 30 idiomas y 22 dialectos chinos, con buen rendimiento en habla mixta chino-inglés, y acepta contexto de texto libre (por ejemplo, listas de nombres propios o terminología) que utiliza durante la transcripción. Esta réplica añade una variante cuantizada a 8 bits en MLX, reduciendo el peso de unos 1,9 GB a unos 840 MB.

La relevancia actual reside en su despliegue local en hardware de consumo Apple: el modelo corre en un Apple M3 con latencias de 310-490 ms por frase de 4-8 segundos de audio, lo que lo hace viable para dictado en tiempo real en un portátil sin GPU dedicada. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de audio + modelo de lenguaje Qwen3 (ASR de extremo a extremo) |
| Parámetros totales | 0,6 mil millones (modelo base Qwen3-ASR-0.6B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 (original sin modificar); 8 bits MLX affine con grupos de 64 (resto bfloat16) |
| Idiomas soportados | 30 idiomas y 22 dialectos chinos (según la model card del original); tags del repo: zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); `original/` con nombres de clave de Qwen y layout de convolución PyTorch; `8bit/` con nombres MLX, convoluciones channels-last y capa de salida atada a los embeddings |

## Arquitectura y entrenamiento

El modelo sigue un diseño de ASR de extremo a extremo: un codificador de audio transforma la señal en representaciones que consume un modelo de lenguaje Qwen3, que genera la transcripción directamente como texto, incluyendo puntuación. Las features de audio son de estilo Whisper: 128 bins log-mel, ventana de 25 ms y salto de 10 ms. El prompt utiliza la plantilla de chat de Qwen, con el contexto de texto libre en el turno de sistema y el audio en el turno de usuario; la respuesta sigue el formato `language Chinese<asr_text>…`. El tokenizador es el BPE byte-level de Qwen2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación destacable de esta réplica concreta es la cuantización MLX: cuantización afín de todas las capas lineales y de embeddings con grupos de 64, implementada en `Tools/qwen3-asr/quantize.py` del repositorio de ccVox. La implementación en Swift del runtime (`Packages/Qwen3ASR`) se validó contra la implementación de referencia `mlx-qwen3-asr`, obteniendo texto idéntico en las frases de prueba para ambas variantes.

## Capacidades

- Reconocimiento automático del habla con transcripción puntuada directamente, sin post-procesado separado.
- Soporte de 30 idiomas y 22 dialectos chinos según la model card del modelo original.
- Buen rendimiento en habla mixta chino-inglés (code-switching).
- Aceptación de contexto de texto libre (listas de nombres, términos técnicos, vocabulario) que el modelo consulta al escribir la transcripción.
- Salida con etiqueta de idioma detectado (`language Chinese`) seguida del texto transcrito.
- Ejecución local en Apple Silicon mediante MLX.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Dictado en tiempo real en macOS: la aplicación ccVox integra el modelo con MLX para transcribir voz a texto sobre Apple Silicon con latencias de 310-490 ms por frase de 4-8 segundos, adecuado para escritura por voz en el portátil.
- Transcripción de reuniones bilingües chino-inglés: el modelo maneja code-switching con una tasa de error de caracteres del 1,6-2,4 % en las pruebas del autor, útil para actas de reuniones con participantes que alternan idiomas.
- Reconocimiento con vocabulario específico de dominio: al aceptar contexto de texto libre en el turno de sistema, se le puede pasar una lista de nombres propios, marcas o términos técnicos para mejorar la transcripción de jerga especializada.
- Subtitulado y transcripción de contenido multimedia en local: al ejecutarse sin conexión en hardware Apple, permite procesar audio privado sin enviarlo a servicios en la nube.
- Prototipado de interfaces de voz: desarrolladores que necesiten un ASR ligero (0,6B) para experimentar con asistentes por voz o comandos hablados en entornos macOS pueden usar la variante de 8 bits (840 MB) como base.
- Aplicaciones de accesibilidad: dictado para usuarios con movilidad reducida en Mac, con la ventaja de que el modelo corre localmente y no requiere red.
- Investigación en ASR multilingüe: la disponibilidad de pesos originales byte a byte y una variante cuantizada permite comparar el efecto de la cuantización en la precisión del reconocimiento.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones del autor sobre 10 frases dictadas en chino y 10 en chino-inglés mixto, un hablante, Apple M3, vocabulario como contexto y activaciones float16. El autor advierte que con solo 10 frases, un carácter de error mueve la tasa unos 0,8 puntos porcentuales.

| Variante | CER chino | CER mixto | Tiempo por frase (4-8 s de audio) |
|---|---|---|---|
| `original/` (bfloat16) | 0,0 % | 2,4 % | 490 ms |
| `8bit/` (MLX 8 bits) | 0,0 % | 1,6 % | 310 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech, Common Voice) en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco: la variante original ocupa unos 1,9 GB; la variante de 8 bits, unos 840 MB. El repositorio completo pesa 2,7 GB.
- Hardware objetivo: Apple Silicon (el autor reporta pruebas en Apple M3). El modelo está empaquetado para MLX, por lo que el hardware recomendado son chips Apple de la serie M.
- GPU dedicadas (A100, H100, RTX 4090): no se documenta soporte en la información disponible; el repo está orientado a MLX y macOS.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon, dado el tamaño reducido del modelo.
- Opciones de despliegue: MLX a través de la app ccVox (implementación Swift en `Packages/Qwen3ASR`) y la implementación de referencia `mlx-qwen3-asr`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 490 ms por frase con bfloat16 y 310 ms con 8 bits, para frases de 4-8 segundos de audio en un M3. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato/despliegue | Notas |
|---|---|---|---|---|---|
| ccvox-qwen3-asr-0.6b (este) | 0,6B | 30 idiomas + 22 dialectos chinos (según original) | Apache 2.0 | safetensors MLX, macOS | Mirror cuantizado para ccVox |
| Qwen/Qwen3-ASR-0.6B | 0,6B | 30 idiomas + 22 dialectos chinos | Apache 2.0 | safetensors (original) | Modelo base oficial de Qwen |
| ccvox-qwen3-asr-1.7b | 1,7B | no disponible | Apache 2.0 | safetensors MLX | Variante mayor del mismo autor |
| Whisper (OpenAI) | 0,039B-1,55B según variante | ~99 idiomas | MIT | múltiples (PyTorch, GGUF, etc.) | Referencia ASR; no se dispone de comparación numérica en la información |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte que se probó una cuantización a 4 bits y no se incluye: en el modelo de 1,7B a 4 bits, el sistema a veces respondía en inglés en lugar de transcribir el chino escuchado. Este riesgo de degradación por cuantización agresiva debe tenerse en cuenta.
- Las métricas de precisión provienen de solo 10 frases por categoría y un único hablante, por lo que no son estadísticamente representativas; el propio autor lo señala.
- Los tags del repositorio declaran solo zh y en, aunque la model card del original menciona 30 idiomas y 22 dialectos chinos; el soporte real de otros idiomas no está verificado en la información disponible.
- Riesgo de alucinación o de traducción en lugar de transcripción en condiciones de cuantización agresiva o audio ambiguo (documentado para el caso de 4 bits en el 1,7B).
- El despliegue documentado está limitado a MLX y Apple Silicon; no se garantiza funcionamiento en otras plataformas con estos pesos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es obra del equipo Qwen y este repositorio solo lo replica y cuantiza; conviene revisar la licencia del modelo base para cualquier obligación adicional.
- No se dispone de información sobre sesgos demográficos, acústicos o lingüísticos del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SIXlabdesign/ccvox-qwen3-asr-0.6b
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Variante de 1,7B del mismo autor: https://huggingface.co/SIXlabdesign/ccvox-qwen3-asr-1.7b
- Implementación de referencia MLX (`mlx-qwen3-asr`): mencionada en la model card, sin URL explícita en la información disponible
- Repositorio ccVox (contiene `Tools/qwen3-asr/quantize.py` y `Packages/Qwen3ASR`): mencionado en la model card, sin URL explícita en la información disponible
