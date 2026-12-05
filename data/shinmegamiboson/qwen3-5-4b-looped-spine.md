# shinmegamiboson/Qwen3.5-4B-Looped-Spine

## Resumen

Qwen3.5-4B Looped Spine es un cartucho de razonamiento iterativo desacoplado publicado por el usuario shinmegamiboson bajo licencia Apache 2.0. No es un modelo completo, sino un conjunto de pesos auxiliares de 362,9 millones de parametros (726 MB en BF16) que se acoplan a la base congelada Qwen/Qwen3.5-4B para convertirla en un modelo de razonamiento con multiples pasadas por token (K = 2, 4, 6, 8). La idea central es que la primera pasada ejecuta la base intacta al 100% y las pasadas adicionales solo recorren una "espina dorsal" de razonamiento de 7 capas Full-Attention y 13.800 neuronas SwiGLU, omitiendo las 24 capas DeltaNet y los MLP factuales de la nube.

El modelo aborda el problema del coste de test-time compute en modelos pequenos: en lugar de generar trazas de razonamiento largas y propensas a bucles de repeticion, el cartucho permite reutilizar computo interno por token con un coste mucho menor. Segun la model card, sobre 343 problemas de razonamiento con etiquetas think, supera a la base intacta con significacion estadistica en K = 4 (74,05% frente a 69,68%, McNemar exacto p = 0,0237) y en K = 6 (73,47%, p = 0,0410), reduciendo tokens por problema resuelto entre 2,3 y 4,0 veces.

Es relevante ahora porque demuestra una via practica de escalado de profundidad en inferencia sin reentrenar la base, con runtime propio (LookAtMyQuant) para MLX en Apple Silicon y CUDA en NVIDIA. El repositorio solo contiene el cartucho, el manifiesto y metadatos; el runtime resuelve Qwen/Qwen3.5-4B desde la cache local de Hugging Face y verifica el checksum SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet y Full-Attention; cartucho de razonamiento iterativo desacoplado (Looped Spine) sobre base congelada |
| Parametros totales | 362,9 M en el cartucho; la base Qwen/Qwen3.5-4B se mantiene congelada e intacta |
| Parametros activos | No aplica (no es MoE); en pasadas 2..K solo se activan 7 capas Full-Attention y 13.800 neuronas SwiGLU |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks usan presupuestos de 16.384 y 32.768 tokens de generacion) |
| Tipos de cuantizacion | No disponible; el cartucho se distribuye en BF16 (130 tensores BF16 + mix_scalar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (loop_cartridge.safetensors), mas manifest.json y metadatos de tokenizer/config |
| Tamano del repositorio | 0,7 GB |
| Runtime | LookAtMyQuant (lamq): runtime_mlx y runtime_cuda |
| Pasadas soportadas (K) | 2, 4, 6, 8 |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres bloques. La pasada 1 ejecuta las capas L0-L30 de Qwen/Qwen3.5-4B sin modificar (los 428 tensores base permanecen identicos bit a bit por SHA-256; con `--loop-passes 1` el comportamiento es exactamente el de la base). Las pasadas 2..K mezclan el estado oculto actual con el ancla guardada de la pasada 1 mediante un escalar aprendido (h_in = (1 - 0,243) * h_cur + 0,243 * h_pass1) y ejecutan solo la espina desacoplada: 7 capas Full-Attention en L3, L7, L11, L15, L19, L23 y L27, mas 13.800 neuronas SwiGLU del nucleo procedimental repartidas entre L2 y L30, omitiendo las 24 capas DeltaNet y aproximadamente 1.900 millones de neuronas MLP factuales. Cada pasada extra mantiene su propia cache KV ligera en las 7 capas Full-Attention. La salida (Coda en L31) ejecuta la capa 31 intacta, el RMSNorm final y la cabeza de lenguaje atada.

El entrenamiento consta de tres fases segun la model card. Primero, inicializacion de salida cero (o_proj = 0, down_proj = 0 en pasadas 2+) con perturbacion nula en el paso 0 y gradientes de ganancia 1,0 en el paso 1, sobre 7,37 millones de tokens unicos de razonamiento y web educativo con K = 4. Despues, retropropagacion truncada con profundidad aleatoria (K en {3, 4, 6, 8}, ultimas 3 pasadas diferenciables) durante 200 pasos sobre 3,28 millones de tokens no vistos, lo que hace decrecer monotonicamente la perplejidad retenida hasta K = 8. Por ultimo, aprendizaje por refuerzo verificable en politica con Dr.GRPO (limite de rollout de 8.192 tokens) durante 16 pasos equilibrados en tres dominios descontaminados (matematicas olimpicas y STEM cuantitativo, trazas de ejecucion de codigo CRUXEval-I/O y algoritmos Python con tests unitarios KodCode), con recompensas binarias 0/1, normalizacion por rollout, filtrado de bucles de repeticion y KL de referencia (beta = 0,05) anclada a la politica looped de warm-start con kl_ref <= 0,00245.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con etiquetas think activables por pasadas K.
- Razonamiento matematico de nivel olimpiada y STEM cuantitativo (evaluado en MATH-500 Level 5).
- Generacion de codigo Python y resolucion de problemas de programacion (HumanEval+).
- Trazado de ejecucion de codigo y razonamiento sobre estados intermedios (Python Code Execution Trace, CRUXEval-I/O).
- Escalado de profundidad en tiempo de inferencia: la precision mejora de K = 4 a K = 6 en matematicas y trazas de codigo.
- Reduccion de bucles de repeticion en trazas largas (de 11,7% a 0,8% en trazas de ejecucion de codigo a K = 4).
- Soporte nativo en runtimes MLX (Apple Silicon) y CUDA (NVIDIA) con decodificacion especulativa Shared-Pass-1.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido en produccion: el modelo puede resolver problemas de nivel competicion con trazas mas cortas (2,10x menos tokens por problema resuelto a K = 4 en MATH-500 Level 5), lo que reduce coste por consulta en entornos educativos o de investigacion.
- Generacion y verificacion de codigo en pipelines de CI/CD: con soporte de trazas de ejecucion y HumanEval+ al 78,66% a K = 4, puede integrarse como paso de sintesis y comprobacion de parches antes de ejecutar tests reales.
- Depuracion de codigo con trazas de ejecucion: la capacidad de razonar sobre estados intermedios (Python Code Execution Trace) permite explicar fallos paso a paso en herramientas de analisis estatico o asistentes de IDE.
- Evaluacion de test-time compute en investigacion: el cartucho permite comparar K = 2, 4, 6 y 8 sobre la misma base congelada, aislando el efecto de la profundidad iterativa sin reentrenar el modelo completo.
- Despliegue en Apple Silicon para prototipado: con 41,2 tok/s a K = 4 en un M5 Max (MLX) y trazas 2,3-4,0x mas cortas, es viable para asistentes locales de razonamiento en portatiles de gama alta.
- Servicio de razonamiento en GPU NVIDIA: en H100 SXM con runtime CUDA y decodificacion especulativa alcanza 89,1 tok/s, adecuado para endpoints de inferencia con requisitos de latencia moderada.
- Filtrado de bucles en generacion larga: util en aplicaciones donde la base tiende a repetir texto en contextos largos, ya que el cartucho reduce los bucles de repeticion hasta 15x en trazas de codigo.

## Benchmarks y rendimiento

Resultados de la model card sobre 343 problemas end-to-end con etiquetas think, mismos prompts, presupuestos de tokens (16.384 para HumanEval+; 32.768 para MATH-500 Level 5 y Python Code Execution Trace) y graders deterministas.

| Modelo | K | HumanEval+ (%) | MATH-500 L5 (%) | Python Code Trace (%) | Pooled (%) | McNemar p vs base | McNemar p vs control K=1 |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B intacto | 1 | 70,73 | 84,31 | 62,50 | 69,68 | — | 0,0086 |
| Control K=1 (mismos 7,37 M tokens) | 1 | 68,90 | 84,31 | 46,88 | 62,97 | 0,0086 | — |
| Looped Spine | 4 | 78,66 | 88,24 | 62,50 | 74,05 | 0,0237 | 2,6 x 10^-7 |
| Looped Spine | 6 | 75,61 | 90,20 | 64,06 | 73,47 | 0,0410 | 1,4 x 10^-5 |

Eficiencia a K = 4: tokens por problema resuelto 9.769 -> 3.771 en HumanEval+ (2,59x), 20.583 -> 9.813 en MATH-500 L5 (2,10x, 100% de trazas completadas, 0% de bucles) y 25.849 -> 6.528 en Python Code Execution Trace (3,96x, 100% de finalizacion, bucles reducidos de 11,7% a 0,8%). La entropia cruzada retenida en los tokens mas dificiles (top-25%) decrece monotonicamente hasta K = 8: 2,9539 -> 2,0845 en razonamiento de 2K, 2,6237 -> 1,8964 en 4K y 5,8372 -> 5,6535 en FineWeb-Edu 4K.

## Requisitos de hardware

- VRAM estimada: el cartucho ocupa 726 MB en BF16; a ello hay que sumar la base Qwen/Qwen3.5-4B (tamano exacto no disponible en la informacion proporcionada) y las caches KV de las 7 capas Full-Attention por cada pasada adicional.
- GPU recomendadas: NVIDIA H100 SXM validada (89,1 tok/s con CUDA, Triton DeltaNet fusionado y decodificacion especulativa Shared-Pass-1); Apple M5 Max validado con MLX (41,2 tok/s a K = 4, 39,1 tok/s a K = 6).
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; solo se documentan M5 Max y H100 SXM.
- Opciones de despliegue: runtime LookAtMyQuant (lamq) con runtime_mlx y runtime_cuda; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M5 Max, K = 4 alcanza 41,2 tok/s (0,81x de los 51,1 tok/s de K = 1) y K = 6 alcanza 39,1 tok/s (1,17x sobre K = 6 serie, 256/256 coincidencia greedy exacta). Combinado con trazas 2,3-4,0x mas cortas, K = 4 resuelve problemas de razonamiento aproximadamente 2x mas rapido en tiempo de reloj que la base intacta a K = 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento (pooled) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B Looped Spine (K = 4) | 362,9 M de cartucho + base 4B congelada | No disponible | 74,05% en 343 problemas | Apache 2.0 | Hugging Face, runtime lamq |
| Qwen/Qwen3.5-4B intacto | 4B | No disponible | 69,68% en 343 problemas | No disponible | Hugging Face |
| Control K=1 con mismos datos | 362,9 M de cartucho + base 4B congelada | No disponible | 62,97% en 343 problemas | Apache 2.0 | No distribuido publicamente |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada; la comparativa se limita a las variantes evaluadas por el autor.

## Limitaciones y advertencias

- El cartucho no es autonomo: requiere Qwen/Qwen3.5-4B en cache local o descarga en el primer arranque, y el runtime LookAtMyQuant para resolverlo y verificar el checksum.
- Los benchmarks se limitan a 343 problemas en tres tareas (HumanEval+, MATH-500 L5 y Python Code Execution Trace); no hay evaluacion en MMLU, GSM8K ni tareas multilingues.
- El rendimiento a K = 6 baja en HumanEval+ respecto a K = 4 (75,61% frente a 78,66%), por lo que la eleccion de K depende de la tarea.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de la comunidad.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; la base Qwen3.5-4B conserva sus pesos intactos, por lo que hereda sus sesgos y errores factuales.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue.
- Restricciones de licencia: Apache 2.0 en el cartucho, pero el uso comercial depende tambien de la licencia de la base Qwen/Qwen3.5-4B, no indicada en la informacion disponible.
- La inferencia con K > 1 requiere mantener caches KV adicionales en las 7 capas Full-Attention, lo que incrementa el consumo de memoria respecto a la base sola.
- El soporte se limita a los runtimes MLX y CUDA de LookAtMyQuant; no hay integracion documentada con ecosistemas estandar como vLLM, TGI o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Qwen3.5-4B-Looped-Spine
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
