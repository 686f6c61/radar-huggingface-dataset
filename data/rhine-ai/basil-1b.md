# Rhine-AI/basil-1b

## Resumen

Basil-1B es un modelo de lenguaje de difusión de aproximadamente 1.000 millones de parámetros (1.000.251.680 exactos según los pesos en safetensors), entrenado desde cero por Rhine AI Lab en la Universidad de Basilea. No es un transformer autorregresivo al uso: emplea difusión de bloques con estado uniforme (block diffusion, tamaño de bloque 32) sobre una arquitectura de transformer con profundidad en bucle (looped transformer). Resuelve el problema de generar texto de forma no secuencial, refinando bloques de tokens en paralelo, lo que permite un throughput muy superior al de la decodificación autorregresiva token a token.

El modelo está especializado en matemáticas y código, y se distribuye como checkpoint base post-entrenado. Según la model card, alcanza un 49,71 % de media en GSM8K, MATH-500, MBPP y HumanEval a 1.185 tok/s en una H200 con FP8, un rendimiento equiparable a Gemma-3-1B y LLaDA-8B pero entrenando con aproximadamente 89.000 millones de tokens, al menos 22 veces menos que los modelos comparados. Es relevante ahora porque demuestra que un modelo de difusión de texto pequeño y entrenado con un presupuesto de cómputo reducido puede competir en razonamiento matemático y código con modelos autorregresivos consolidados, con una ventaja clara de velocidad.

La relevancia práctica está en su velocidad de decodificación y en su modo de razonamiento explícito (etiquetas think). El modelo solo declara soporte de inglés y su licencia no está especificada en la información disponible, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad en bucle (looped transformer) y difusión de bloques de estado uniforme (uniform-state block diffusion), tamaño de bloque 32 |
| Parametros totales | 1.000.251.680 |
| Parametros activos | No aplica (no es MoE); cada pasada ejecuta 29 bloques con 1B de parámetros |
| Longitud de contexto | 4.864 tokens (max_seq en el ejemplo de inferencia) |
| Tipos de cuantizacion | BF16 y FP8 estático por tensor (float8_e4m3fn, con lm_head en BF16); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina dos ideas. Por un lado, un transformer con profundidad en bucle: un preludio de 2 bloques, un núcleo de 5 bloques reutilizado hasta 4 veces y una coda de 7 bloques, de modo que cada pasada forward ejecuta 29 bloques con 1.000 millones de parámetros. Por otro, difusión de bloques con estado uniforme y tamaño de bloque 32: cada bloque comienza como tokens aleatorios y se refina en paralelo, mientras los bloques anteriores permanecen fijos y se cachean. Esto permite generar varios tokens por pasada en lugar de uno solo, lo que explica las velocidades de decodificación reportadas.

El entrenamiento se realizó desde cero, sin pesos preentrenados en ninguna parte de su linaje, sobre aproximadamente 89.000 millones de tokens en unas 1.900 horas de GPU. El post-entrenamiento emplea métodos propios: RL con GDSD (arXiv:2605.29398) y destilación temporal autoinducida (Temporal Self-Distillation, TSD, arXiv:2609.15177), esta última aplicada al checkpoint hermano basil-1b-tsd. La model card no detalla la composición exacta del dataset ni si hubo fases adicionales de SFT o DPO más allá de lo indicado.

## Capacidades

- Generación de texto en inglés con modo de razonamiento explícito: en modo think el modelo razona dentro de etiquetas think antes de responder; en modo no-think la respuesta se prefija con un bloque think vacío.
- Razonamiento matemático: resolución de problemas de matemáticas de nivel escolar y de competición evaluados en GSM8K y MATH-500.
- Generación de código: síntesis de funciones y resolución de problemas de programación evaluados en MBPP y HumanEval.
- Decodificación especulativa sin pérdida (modo lossless) y modos acelerados con gating (gated_of, self_of) que sacrifican una fracción mínima de precisión por velocidad.
- Procesamiento por lotes continuo (continuous batching) con hasta 13.460 tok/s en FP8 con batch size 64 en una H200.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Generación de código en pipelines de CI/CD: el modelo puede resolver problemas de programación tipo HumanEval y MBPP, y su throughput de más de 1.000 tok/s en FP8 permite integrarlo en flujos de generación y verificación de parches donde la latencia por petición es crítica.
- Tutoría matemática automatizada: con GSM8K en torno al 72 % y MATH-500 en torno al 47 %, es adecuado para generar soluciones paso a paso de problemas de secundaria y primeros cursos universitarios, usando el modo think para exponer el razonamiento.
- Evaluación sintética de benchmarks de razonamiento: su velocidad permite generar grandes volúmenes de soluciones candidatas para técnicas de best-of-N o verificación, con lotes continuos de hasta 64 peticiones en una sola H200.
- Prototipado de investigación en modelos de difusión de texto: al ser un checkpoint pequeño, entrenado desde cero y con código de inferencia público, sirve como base para experimentar con decodificación por bloques, decodificación especulativa y destilación temporal.
- Servicio de completado de código de baja latencia: con contexto de 4.864 tokens y más de 1.000 tok/s, puede atender autocompletado en editores o entornos de desarrollo donde el coste por token generado importa.
- Generación de datos sintéticos para ajuste fino: su throughput alto y su competencia en matemáticas y código lo hacen útil para producir pares pregunta-respuesta a escala en inglés, siempre que se filtre la calidad de las salidas.
- Despliegue en una sola GPU para demostraciones y pruebas internas: el checkpoint cabe en una H200 en FP8 y en BF16, lo que simplifica entornos de evaluación sin infraestructura distribuida.

## Benchmarks y rendimiento

Resultados de la model card sobre los splits completos de test (GSM8K 1.319, MATH-500 500, MBPP 500, HumanEval 164; 2.483 preguntas en total), zero-shot, 1x H200, batch size 1, FP8 estático por tensor con lm_head en BF16:

| Punto de operacion | Modo | Precision | GSM8K | MATH-500 | MBPP | HumanEval | Media | tok/s |
|---|---|---|---|---|---|---|---|---|
| Un token por pasada (referencia) | stepwise | bf16 | ~73 % | ~46 % | ~35 % | ~45 % | ~50,00 % | ~330 |
| Especulativo sin perdida | lossless | bf16 | 72,7 % | 44,2 % | 36,4 % | 46,3 % | 49,91 % | 651 |
| Especulativo sin perdida | lossless | fp8 | 73,5 % | 46,0 % | 35,2 % | 45,1 % | 49,97 % | 749 |
| Gated-OF sin tokens libres | gated_of_nofree | fp8 | 72,0 % | 47,8 % | 34,2 % | 45,1 % | 49,78 % | 1.111 |
| Gated-OF con tokens libres (recomendado) | gated_of | fp8 | 71,6 % | 47,6 % | 37,0 % | 42,7 % | 49,71 % | 1.185 |

Comparativas declaradas en la model card:

| Modelo | Tipo | Media | tok/s |
|---|---|---|---|
| Basil-1B (gated_of, FP8) | Difusion | 49,71 % | 1.185 |
| Gemma-3-1B | Autorregresivo | 48,2 % | No disponible |
| SmolLM2-1.7B | Autorregresivo | 36,1 % | No disponible |
| Llama-3.2-1B | Autorregresivo | 34,5 % | 888 |
| OLMo-2-1B | Autorregresivo | 32,5 % | No disponible |
| DiffusionGemma-26B | Difusion | No disponible | 1.171 |
| LLaDA-8B | Difusion | No disponible | 148-164 |
| Dream-7B | Difusion | No disponible | 96 |

Con el checkpoint basil-1b-tsd se reportan puntos adicionales: BF16 prefix_eb con 50,93 % a 903 tok/s, FP8 gated_of con 48,68 % a 1.318 tok/s y FP8 self_of con 47,10 % a 1.459 tok/s.

## Requisitos de hardware

- VRAM estimada: en BF16, unos 2 GB para los pesos (1.000 millones de parámetros a 2 bytes); en FP8, unos 1 GB para los pesos. El repo ocupa 4,0 GB, lo que sugiere pesos en BF16 más ficheros auxiliares. La memoria total necesaria para inferencia incluye caché de bloques y activaciones y no está cuantificada en la información disponible.
- GPU recomendadas: H200 para los puntos de rendimiento publicados. FP8 requiere arquitectura Hopper o Blackwell (SM90 o superior); BF16 funciona en cualquier GPU CUDA moderna.
- Cabe en GPU de consumo: sí en BF16, dado el tamaño de los pesos, aunque no se han publicado cifras de latencia ni de throughput para tarjetas como RTX 4090. Las velocidades reportadas corresponden a una H200.
- Opciones de despliegue: el repositorio oficial Rhine-AI-Lab/basil con el paquete basil_infer (comandos basil-infer y API Python SigmaFastBlockEngine, generate, load_basil_checkpoint). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.185 tok/s en el punto recomendado FP8 gated_of en una H200; hasta 13.460 tok/s en FP8 con batch size 64 en una H200 mediante batching continuo; 651 tok/s en BF16 lossless y 749 tok/s en FP8 lossless.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en los 4 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basil-1B | 1,0 B | 4.864 tokens | 49,71 % (FP8 gated_of) | No disponible | Hugging Face y GitHub |
| Gemma-3-1B | 1 B (aprox.) | No disponible | 48,2 % | No disponible en esta ficha | Público |
| LLaDA-8B | 8 B | No disponible | No disponible | No disponible en esta ficha | Público |
| Llama-3.2-1B | 1,2 B | No disponible | 34,5 % | Licencia comunitaria Llama | Público |
| SmolLM2-1.7B | 1,7 B | No disponible | 36,1 % | No disponible en esta ficha | Público |

La comparación directa con Gemma-3-1B y LLaDA-8B es la más relevante: Basil-1B iguala su precisión media con muchas menos horas de entrenamiento y con una velocidad de decodificación claramente superior a la de LLaDA-8B. Frente a Llama-3.2-1B y SmolLM2-1.7B, la ventaja en precisión es amplia, aunque conviene señalar que Llama-3.2-1B con un modelo draft EAGLE-3 alcanza 1.924 tok/s con un 36,5 % de precisión, más rápido pero menos preciso.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido, lo que bloquea su adopción en producción hasta aclararlo con el autor.
- Solo inglés: no hay soporte declarado de castellano ni de otros idiomas, por lo que no es adecuado para aplicaciones multilingües.
- Contexto corto: 4.864 tokens, insuficiente para tareas de contexto largo como análisis de documentos extensos o conversaciones muy prolongadas.
- Riesgo de alucinación: como todo modelo generativo, puede producir razonamientos matemáticos o código plausible pero incorrecto; los porcentajes de MBPP (34-37 %) y HumanEval (42-46 %) indican una tasa de fallo sustancial en código.
- Es un checkpoint base post-entrenado, no un modelo alineado para conversación: no se documentan salvaguardas, filtros de seguridad ni evaluación de sesgos.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en flujos que requieran interacción con herramientas externas.
- El rendimiento publicado se midió en una H200 con FP8; en GPU de consumo o en BF16 las cifras de velocidad pueden diferir notablemente y no se han publicado.
- El ecosistema de despliegue es propio (basil_infer): no hay integración documentada con vLLM, llama.cpp, Ollama o TGI, lo que aumenta el coste de integración.
- La información sobre composición del dataset de entrenamiento y sobre evaluación de sesgos no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rhine-AI/basil-1b
- Checkpoint TSD: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Blog del modelo: https://basil.rhinelab.ai
- Código de inferencia en GitHub: https://github.com/Rhine-AI-Lab/basil
- Laboratorio: https://rhinelab.ai
- Paper GDSD: https://arxiv.org/abs/2605.29398
- Paper Temporal Self-Distillation: https://arxiv.org/abs/2609.15177
