# qwegnai/Qwen3.8-27B-DFlash2-hq4g32

## Resumen

Qwen3.8-27B-DFlash2-hq4g32 es un paquete de pesos cuantizados del modelo borrador (draft model) DFlash 2, diseñado para acelerar la decodificación especulativa del modelo objetivo Qwen3.8-27B. Lo publica el usuario qwegnai y deriva del modelo base incoai/Qwen3.8-27B-DFlash2, un drafter de 1,92 mil millones de parámetros con arquitectura de difusión por bloques de 5 capas. El paquete está empaquetado en el contenedor propietario QWP1 del motor de inferencia Qwegn, un runtime en Swift y Metal 4 para Apple Silicon, y no es un checkpoint en safetensors, GGUF ni MLX.

El modelo resuelve un problema muy concreto: la decodificación autoregresiva token a token de un modelo grande de 27B está limitada por el ancho de banda de memoria en Apple Silicon. DFlash 2 propone bloques de tokens candidatos que el modelo objetivo verifica en paralelo, elevando el rendimiento de decodificación de 31,2 a 87,7 tokens por segundo en CLI y hasta 154,2 tokens por segundo en streaming de servidor sobre un Apple M5 Max. Es relevante ahora porque demuestra que la decodificación especulativa con borradores especializados y cuantización agresiva de 4 bits puede multiplicar por 2,8–4,9 el throughput en hardware de consumo de gama alta.

La cuantización HQ4_G32_M5 emplea una rotación ortonormal de Walsh-Hadamard por grupos de 32 pesos, almacenando códigos de 4 bits con escala y sesgo en FP16, lo que resulta en 6,11 bits por parámetro en total y un paquete de 1,37 GiB. El drafter tiene contexto nativo para un objetivo de 262K tokens, aunque el propio drafter no lleva LSA (Latent Sparse Attention); es el modelo objetivo quien la incorpora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2, drafter de difusión por bloques de 5 capas con atención/MLP convolucionales y selector de candidatos |
| Parametros totales | 1,92 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | diseña para un objetivo de 262K tokens; contexto nativo del drafter no disponible |
| Tipos de cuantizacion | HQ4_G32_M5 (4 bits con rotación Walsh-Hadamard por grupos de 32, escala y sesgo FP16) + BF16; 6,11 bits/parámetro |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa basado en difusión por bloques (block-diffusion) de 5 capas, con kernels convolucionales de atención y MLP y un selector de candidatos. Genera bloques cortos de tokens candidatos cerca de la posición actual, que el modelo objetivo Qwen3.8-27B verifica en paralelo. El 89,9% de los parámetros corresponde a proyecciones del drafter cuantizadas en HQ4_G32_M5, mientras que el 10,1% restante (codebooks del selector de candidatos y proyecciones de los kernels convolucionales) permanece en BF16 porque la precisión de aceptación de borradores depende de ellos.

La cuantización HQ4_G32_M5 aplica una transformación rápida de Walsh-Hadamard a las activaciones dentro de los kernels GEMV/GEMM, evitando un buffer de pesos desempaquetados. La rotación mezcla cada grupo de 32 pesos para que un valor atípico grande no dicte la escala de los otros 31, manteniendo bajo el error de 4 bits sin datos de calibración. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto como modelo borrador para decodificación especulativa de Qwen3.8-27B.
- Aceleración de decodificación mediante propuesta y verificación de bloques de tokens candidatos.
- Selección de candidatos mediante un selector dedicado con codebooks en BF16.
- Soporte de decodificación especulativa con ventana configurable (por ejemplo, `--dflash-window 4`).
- Integración con el motor Qwegn para servir modelos con KV cache en q4 y LSA en el objetivo.
- No es un modelo autónomo de propósito general: no se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo propias.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: cargar el drafter junto al objetivo Qwen3.8-27B en Qwegn para elevar la decodificación de 31,2 a 87,7 tok/s en CLI, adecuado para desarrolladores que trabajan en un Mac con memoria unificada.
- Servicio de streaming de baja latencia: usar el drafter en modo servidor para alcanzar 154,2 tok/s en streaming, útil para asistentes conversacionales que requieren respuestas token a token fluidas.
- Evaluación de modelos de 27B en estaciones de trabajo: permite iterar sobre prompts largos con TTFT en caché caliente de 7–29,3 ms a 65,5K tokens, reduciendo el tiempo de espera en pruebas de investigación.
- Prototipado de pipelines de generación de código: el objetivo Qwen3.8-27B con decodificación especulativa puede usarse para completar código en local, con la ventaja de throughput multiplicado por 2,8–4,9 respecto a la decodificación serie.
- Despliegue en entornos con memoria unificada limitada: el paquete de 1,37 GiB en HQ4 reduce el espacio ocupado frente a los 3,85 GB en BF16, permitiendo cargar el drafter junto al objetivo en configuraciones de 128 GB.
- Experimentación con decodificación especulativa: sirve como caso de estudio de cuantización de 4 bits con rotación Hadamard fusionada en kernels y de verificación de bloques en un runtime Metal.

## Benchmarks y rendimiento

Mediciones sobre Apple M5 Max (Mac17,6, 128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s), macOS 26+, `llmprobe v0.6.16–v0.6.17`, `--kv-mode q4 --temperature 0`, con objetivo qwegnai/Qwen3.8-27B-QWP_4.

| Metrica | Resultado |
|---|---|
| Prefill con drafter cargado | 832 tok/s (pico 869; 1.043 tok/s objetivo a 4K) |
| TTFT en frío | 94 ms |
| TTFT con caché de prompt caliente | 7–29,3 ms (2,23M–2,33M tok/s a 65,5K) |
| Decodificación serie del objetivo | 31,2 tok/s |
| Decodificación especulativa (DFlash 2) | 154,2 tok/s en servidor; 87,7 tok/s en CLI (256 tok); 83,8 tok/s en v0.20.5; 2,8×–4,9× respecto a serie |
| Escaneo nominal de pesos del drafter (estimado) | 1,47 GB en HQ4_G32_M5 frente a 3,85 GB en BF16 |
| Escaneos completos de pesos por segundo (solo ancho de banda) | 398 en HQ4 frente a 152 en BF16 |

Los resultados de contexto corto provienen de cargas de trabajo distintas; el TTFT en frío y el de caché caliente no forman una ratio controlada sobre el mismo prompt. Las ejecuciones especulativas de contexto corto usan Variational MTP-3 (margen 2,5, suelo de probabilidad 0,2, drafting híbrido) o DFlash 2 para la fila del drafter. La aceptación variacional puede alterar la salida respecto a la decodificación greedy exacta. La evaluación de código, cuando se muestra, usa 50 tareas HumanEval y 50 MBPP con razonamiento desactivado. Los resultados varían según carga y temperatura. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este drafter en la información disponible.

## Requisitos de hardware

- VRAM/memoria: paquete mapeado de 1,37 GiB, más buffers del runtime y KV cache; todas las mediciones reportadas usan un Mac de 128 GB de memoria unificada.
- GPU recomendadas: Apple M5-class (Apple10) para habilitar la ruta de prefill NAX con tensores cooperativos; macOS 26+ en Apple Silicon.
- No cabe en GPU de consumo NVIDIA ni en GPUs de escritorio convencionales: el formato QWP1 solo carga en Qwegn sobre Apple Silicon.
- Opciones de despliegue: exclusivamente el motor Qwegn (v0.23.0+ para el paquete; la model card menciona también Qwegn 0.8.0 o superior en requisitos). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT en frío de 94 ms, TTFT en caché caliente de 7–29,3 ms a 65,5K tokens, decodificación especulativa de 87,7 tok/s en CLI y 154,2 tok/s en servidor en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DFlash2-hq4g32 (este) | 1,92 B (drafter) | diseña para objetivo de 262K | 87,7 tok/s CLI; 154,2 tok/s servidor en M5 Max | Apache 2.0 | solo Qwegn / Apple Silicon |
| Qwen3.8-27B-DFlash2 (base, BF16) | 1,92 B | diseña para objetivo de 262K | escaneo de pesos 3,85 GB; sin medición de velocidad pareada | Apache 2.0 | presumiblemente safetensors/otros |
| Qwen3.8-27B-QWP_4 (objetivo) | 27 B (aproximado por nombre) | 262K | 31,2 tok/s serie; prefill 1.043 tok/s a 4K | Apache 2.0 | solo Qwegn |
| Drafters especulativos genéricos (p. ej. EAGLE, Medusa) | variable | variable | no disponible | variable | ecosistemas estándar (vLLM, TGI) |

No se dispone de datos de benchmarks comparables publicados para alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo Qwen3.8-27B y el motor Qwegn para funcionar; no genera texto por sí solo de forma útil.
- Formato propietario QWP1: no es compatible con safetensors, GGUF ni MLX, lo que limita su uso a Apple Silicon y al runtime Qwegn.
- La aceptación variacional de la decodificación especulativa puede alterar la salida respecto a la decodificación greedy exacta, con posibles diferencias en la calidad del texto generado.
- El drafter no incorpora LSA; la atención dispersa latente recae en el modelo objetivo, por lo que no se reclama ningún resultado independiente de drafter a 1M de tokens.
- Los límites de ancho de banda de escaneo de pesos son analíticos y no equivalen a tasas de tokens de salida medidas.
- No se han publicado evaluaciones pareadas de calidad y velocidad entre HQ4 y BF16 para este drafter.
- Los resultados varían con la carga de trabajo y la temperatura del dispositivo.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de licencia más allá de Apache 2.0.
- El número de descargas (38) y de likes (0) indica una adopción muy temprana y escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-DFlash2-hq4g32
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
- Modelo objetivo mencionado: https://huggingface.co/qwegnai/Qwen3.8-27B-QWP_4
