# tejadabheja/Looped-Qwen3.8-27B-DioLLLE8-1M-MLX

## Resumen

Looped-Qwen3.8-27B-DioLLLE8-1M-MLX es una adaptación para Apple Silicon del modelo Qwen3.8-27B, publicada por el usuario tejadabheja. El modelo parte del trabajo de Jason Titus (sliderforthewin/Looped-Qwen3.8-27B), que añade un adaptador de profundidad latente recurrente sobre las capas 24 a 51 del transformer original, y lo combina con una compresión agresiva de pesos basada en rotaciones ortogonales de ángulo irracional (Diophantine Butterfly) y una caché KV cuantizada a 3 bits sobre retícula E₈ con soporte declarado de hasta 1.000.000 de tokens.

La propuesta central es reducir un modelo denso de aproximadamente 54 GB en BF16 a unos 13,43 GiB en formato MLX, de modo que pueda ejecutarse en Macs de 24 y 32 GB de memoria unificada. Además del ahorro de memoria, incorpora razonamiento latente configurable en tiempo de inferencia (T=1, T=2 o T=3 pasadas por el bloque recurrente, equivalentes a 64, 80 y 96 capas efectivas), guiado contrastivo de estados ocultos (LoopCD-Hidden) y decodificación especulativa con una cabeza MTP comprimida a 4 bits.

Es relevante ahora porque demuestra una vía práctica para ejecutar modelos de razonamiento de gran tamaño en hardware de consumo de Apple, combinando técnicas de cuantización no trivial, decodificación especulativa sin pérdida y control dinámico del cómputo de inferencia. La licencia es Apache-2.0, aunque el adaptador recurrente original de Jason Titus se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con adaptador de profundidad latente recurrente (looped transformer) sobre capas 24..51; bloque recurrente gated_workspace v3.1 con LoRA Rank-64 |
| Parametros totales | 3.903.921.664 (según safetensors del repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens (caché KV Nested-E₈ a 3 bits) |
| Tipos de cuantizacion | 4-bit en atención, GatedDeltaNet, embeddings/LM-head y capas recurrentes 24..51; 3-bit MSE-grid en MLPs no recurrentes (0..23, 52..63); cabeza MTP a 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador original de Jason Titus bajo MIT) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.8-27B, un transformer denso, al que se le incorpora el adaptador recurrente v3.1 de Jason Titus (ckpt_200.safetensors, 239,8 MiB en BF16). Este adaptador reinyecta las capas 24 a 39 en un espacio de trabajo recurrente aprendido, de forma que una pasada adicional (T=2) produce 80 capas efectivas y dos pasadas adicionales (T=3) producen 96, sin incrementar la memoria de parámetros. Sobre esta base se aplica LoopCD-Hidden, una técnica de decodificación contrastiva sobre estados ocultos que combina la pasada profunda con una referencia más superficial (h_cd = (1 + ω) h_T − ω h_ref) para amplificar la señal de razonamiento.

La compresión DioLLLE8 aplica rotaciones ortogonales Butterfly64 con ángulo derivado de la proporción áurea (φ) antes de cuantizar, lo que reduce el error de redondeo acumulado en las pasadas recurrentes. La cuantización es mixta: 4-bit en los módulos sensibles y 3-bit con rejilla ajustada por MSE en los MLPs no recurrentes. La caché KV utiliza una retícula E₈ anidada a 3 bits que permite el contexto de 1M declarado. La decodificación especulativa combina una cabeza MTP de 4 bits (aceptación declarada del 95,9 % al 99,0 %) con un SuffixCopyDrafter de 3 a 5 gramos inspirado en tqllm, logrando una aceleración sin pérdida de 2,13x a 2,22x en decodificación greedy. No se detallan en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento en modo latente, con control del cómputo de inferencia mediante el parámetro T (1, 2 o 3 pasadas recurrentes).
- Razonamiento multi-paso interno sin necesidad de generar largas cadenas de texto visible; la model card reporta reducciones de 11,5x a 18,5x en tokens de pensamiento en problemas algorítmicos concretos.
- Modo de pensamiento con cierre controlado mediante `--thinking-budget` y cierre de `` sobre caché viva, sin re-prefill.
- Decodificación especulativa con cabeza MTP y drafter de sufijos, con aceleración declarada sin pérdida en modo greedy.
- Contexto largo de hasta 1.000.000 de tokens mediante caché KV Nested-E₈ a 3 bits.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento sobre código en local: el modelo puede depurar algoritmos sutiles (la model card cita el caso de relajación in-place de Bellman-Ford) aprovechando el bucle latente para reducir las cadenas de pensamiento visibles y resolver en menos tiempo de reloj.
- Asistente de programación en Mac de 24 o 32 GB: al ocupar 13,43 GiB en memoria unificada, permite mantener un modelo de 27B efectivo con contexto largo en un portátil Apple sin swap, adecuado para autocompletado y revisión de código.
- Análisis de documentos extensos: el contexto de 1M tokens con caché KV a 3 bits permite procesar libros, expedientes o bases de código completas en una sola ventana sin truncar.
- Razonamiento matemático y modular: el modo T=2 o T=3 permite asignar más cómputo latente a problemas que requieren varias etapas de deducción, ajustando el coste según la dificultad.
- Servicio de chat con latencia controlada: la decodificación especulativa con MTP y SuffixCopyDrafter ofrece entre 12,77 y 16,70 tok/s según T, suficiente para conversación interactiva en hardware de consumo.
- Investigación en arquitecturas looped: al ser un paquete MLX reproducible con adaptador, caché y drafter incluidos, sirve como banco de pruebas para estudiar profundidad latente, decodificación especulativa y cuantización rotacional.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre Apple Silicon, permite procesar datos sensibles sin salida a la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2 | 7,3993 |
| Perplejidad en código Python 3.12 | 1,6855 |
| SQNR cuantización 4-bit (atención, GatedDeltaNet, embeddings, capas 24..51) | 21,2–22,2 dB |
| Aceleración decodificación especulativa (greedy) | 2,13x–2,22x |
| Throughput T=1 (64 capas) | 16,70 tok/s |
| Throughput T=2 (80 capas efectivas) | 12,77 tok/s (1,70x más rápido que T=1 sin especulación) |
| Throughput T=3 (96 capas efectivas) | 9,79 tok/s |
| Aceptación de la cabeza MTP | 95,9 %–99,0 % |
| Reducción de tokens de pensamiento en bugs algorítmicos | 11,5x–18,5x (1.408 → 76 tokens) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 13,43 GiB de RAM unificada para los pesos base en MLX; 12,97 GiB de pesos base más 4,00 GiB adicionales para contexto de 1M tokens.
- Hardware objetivo: Apple Silicon con Metal, declarado compatible con Macs de 24 GB y 32 GB sin swap; la model card menciona aceleración en el Neural Accelerator de Apple M5.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que es específico de MLX y Metal.
- Opciones de despliegue: MLX con Metal; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,70 tok/s en T=1, 12,77 tok/s en T=2 y 9,79 tok/s en T=3, medidos en el hardware de referencia del autor (no especificado con detalle).
- El drafter de sufijos opera en menos de 0,02 ms según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Looped-Qwen3.8-27B-DioLLLE8-1M-MLX | 3,9B en safetensors (base 27B comprimida) | 1.000.000 | Apache-2.0 | safetensors MLX | Loop latente T=1/2/3, especulación MTP, caché E₈ 3-bit |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Apache-2.0 | safetensors | Modelo denso original sin bucle ni compresión DioLLLE8 |
| sliderforthewin/Looped-Qwen3.8-27B | 27B | no disponible | MIT (adaptador) | safetensors | Adaptador recurrente v3.1 original, sin compresión MLX ni caché de 1M |
| tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX | 35B totales (3B activos, MoE) | 1.000.000 | no disponible | safetensors MLX | Variante MoE del mismo autor, 51,3–53,4 tok/s en 13,27 GiB |

## Limitaciones y advertencias

- El paquete es exclusivo de Apple Silicon con MLX y Metal; no es ejecutable en GPUs NVIDIA, AMD ni en CPU convencional sin conversión adicional.
- La model card está redactada en gran parte por sistemas de IA según la propia divulgación del autor, y las cifras de rendimiento proceden de mediciones del autor sin verificación independiente publicada.
- No se especifican los idiomas soportados; el comportamiento multilingüe heredado de Qwen3.8-27B no está documentado en esta ficha.
- El contexto de 1M tokens requiere 4,00 GiB adicionales de memoria solo para la caché KV, lo que puede exceder la capacidad de equipos de 24 GB en configuraciones reales.
- La cuantización mixta a 3 y 4 bits introduce degradación medible (SQNR de 21,2–22,2 dB en los módulos a 4 bits); las perplejidades reportadas son del propio autor y no comparables directamente con las del modelo en BF16.
- El razonamiento latente con T=2 o T=3 reduce el throughput de forma notable (de 16,70 a 9,79 tok/s), por lo que el equilibrio entre calidad y latencia debe validarse en cada caso de uso.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; no se documentan evaluaciones de sesgo ni de seguridad.
- Aunque la licencia del paquete es Apache-2.0, el adaptador recurrente original se distribuye bajo MIT y conviene revisar las condiciones de ambos componentes antes de un uso comercial.
- No hay información sobre tool calling, agentes ni evaluación en benchmarks estándar, lo que limita la comparación objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tejadabheja/Looped-Qwen3.8-27B-DioLLLE8-1M-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador recurrente original: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Repositorio del adaptador: https://github.com/jasontitus/loopedqwen
- Repositorio tqllm: https://github.com/turbo-tan/tqllm
- Preprint DioLLLE8: https://huggingface.co/tejadabheja/DioLLLE8-Preprint
- Variante MoE del mismo autor: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX
- Paper citado sobre decodificación contrastiva en modelos looped: arXiv:2610.02185
