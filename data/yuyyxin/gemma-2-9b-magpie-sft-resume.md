# Yuyyxin/Gemma-2-9B-Magpie-SFT-Resume

## Resumen

`Yuyyxin/Gemma-2-9B-Magpie-SFT-Resume` es un punto de control intermedio (training checkpoint) publicado por el usuario Yuyyxin, resultado de un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base `google/gemma-2-9b`. El objetivo del repositorio no es distribuir un modelo listo para producción, sino permitir la reanudación exacta de un entrenamiento interrumpido en el paso 1300 de un plan de 2678 pasos (dos épocas), conservando optimizador, planificador, estados RNG y entorno de software.

El SFT se realizó con el conjunto de datos `Magpie-Align/Magpie-Pro-MT-300K-v0.1` (versión fijada): 299.699 ejemplos tras filtrar uno, con 346.604.521 tokens y 42.848 paquetes empaquetados (binpack) a longitud 8192. La arquitectura subyacente es Gemma 2 9B (transformer decoder-only con atención alterna local/global y logits soft-capping), con 9.000 millones de parámetros y 8192 tokens de contexto heredados del base.

Es relevante ahora porque documenta una práctica poco frecuente: publicar un snapshot reanudable completo (pesos, optimizador de 22,59 GiB, datos, código y archivo de entorno) en lugar de solo los pesos finales. El repositorio ocupa 48,8 GB y exige hardware de gama alta (la ejecución original registró 81,12 GiB de VRAM en BF16), por lo que está orientado a equipos que quieran reproducir o continuar el entrenamiento, no a la inferencia ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tipo `gemma2`, familia Gemma 2) |
| Parametros totales | 9.000 millones (modelo base `google/gemma-2-9b`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (longitud de entrenamiento; heredada del base) |
| Tipos de cuantizacion | No disponible en el repositorio; los pesos se guardan en BF16. El base soporta cuantización posterior (GGUF, int8, 4 bits) mediante ecosistemas externos |
| Idiomas soportados | No disponible (el repositorio no declara lista de idiomas; el dataset Magpie-Pro-MT es multilingüe) |
| Licencia | Gemma Terms of Use (licencia `gemma`, con política de usos prohibidos) |
| Formato de pesos | safetensors (4 shards en `checkpoint-1300/`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-9b`, un transformer decoder-only denso de 9.000 millones de parámetros con ventana de contexto de 8192 tokens, atención alternada entre capas locales y globales, soft-capping de logits y normalización RMSNorm. El ajuste fino supervisado se ejecutó sobre `Magpie-Pro-MT-300K-v0.1` (299.699 ejemplos, 346.604.521 tokens) con longitud máxima 8192, empaquetado binpack, 1339 pasos por época y 2 épocas (2678 pasos totales). Se usó la plantilla de chat `gemma` con system prompt vacío.

El proceso es de SFT de parámetros completos (no LoRA) en BF16 con FlashAttention, gradient checkpointing (`use_reentrant=False`) y optimizador `paged_adamw_8bit`, pico de learning rate 2e-5, planificador cosine con 100 pasos de warmup, weight decay 0, batch efectivo de 32 paquetes (micro-batch 1, acumulación 32), semillas 42. El entrenamiento original se detuvo con código 143 en el paso 1302 (última escritura completa en el paso 1300); loss registrada 0,3823 y precisión de tokens 0,8686 en el paso 1300, con validación en el paso 1072 (loss 0,4230, token accuracy 0,8555). El repositorio incluye un `restore.sh` y un `resume.sh` que verifican SHA-256 de 49 GB, 464 tensores y 136 paquetes Python antes de reanudar.

## Capacidades

- Generación de texto en inglés y otros idiomas (heredada del base y del dataset Magpie multilingüe; lista exacta no disponible).
- Razonamiento conversacional y respuesta a instrucciones, gracias al SFT sobre instrucciones Magpie.
- Generación de código y matemáticas (capacidad heredada del base; el SFT no la altera sustancialmente).
- Diálogo multi-turno con contexto de hasta 8192 tokens.
- Capacidad de reanudación de entrenamiento (checkpoint completo con optimizador, planificador y RNG).
- Las etiquetas think no aparecen en la información disponible.
- No se documentan tool calling, function calling, agentes ni capacidades de visión/audio específicas en este repositorio.

## Casos de uso

- Reproducción de investigación de SFT: continuar el entrenamiento desde el paso 1300 hasta el 2678 con reproducibilidad exacta (semillas 42, planificador cosine) para estudiar el impacto de las dos épocas sobre Magpie-Pro-MT-300K.
- Ablación de hiperparámetros: comparar el efecto de learning rate, warmup o tamaño de batch reanudando desde un checkpoint consistente sin tener que repetir 59 horas de entrenamiento.
- Estudio de estabilidad numérica: analizar la coincidencia de loss entre el paso 1300 y el 1302, y cómo la recuperación exacta de estado del optimizador influye en la dinámica posterior.
- Pipeline de evaluación diferida: obtener el modelo final tras completar los 1378 pasos restantes y evaluar en MMLU, GSM8K o HumanEval antes de decidir un despliegue.
- Generación de un SFT propio a partir de Gemma 2 9B: usar `checkpoint-1300` como punto de partida validado y reanudar con un dataset distinto si se modifica el script.
- Auditoría de reproducibilidad: el repositorio guarda `SHA256SUMS`, `counts.json`, `effective.json`, `plan.json` y `environment.json` para verificar que un entorno de terceros reproduce exactamente el mismo entrenamiento.
- Inferencia exploratoria del checkpoint (no recomendado para producción): cargar los pesos en BF16 para validar calidad intermedia antes de completar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento:

| Metrica | Paso 1300 | Paso 1302 |
|---|---:|---:|
| Loss | 0,38234988 | 0,39640754 |
| Token accuracy | 0,86857046 | 0,86294926 |
| Learning rate | 1,108e-5 | 1,106e-5 |
| Gradient norm | 1,03125 | 0,984375 |
| Tiempo acumulado | 59 h 43 min 22 s | 59 h 49 min 30 s |

La última validación completa se registró en el paso 1072 (loss 0,423042, token accuracy 0,855509). No hay comparativas publicadas con MMLU, GSM8K ni HumanEval.

## Requisitos de hardware

- VRAM para inferencia: no documentada en el repositorio. El base Gemma 2 9B en BF16 ocupa aproximadamente 18-20 GiB (pesos más overhead); en cuantización 8 bits ~10-12 GiB; en 4 bits ~6-7 GiB.
- VRAM para reanudar el entrenamiento: la model card registra 81,12 GiB de pico en una GPU con BF16; recomienda tarjeta de 96 GB (H100, H200, A100 80 GB podría quedar justa).
- GPU recomendadas para entrenamiento: NVIDIA H100 96 GB, H200, A100 80 GB (con margen escaso).
- GPU de consumo: no cabe para reanudar el entrenamiento. Para inferencia del base en 4 bits caben RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs de 16 GB en cuantización más agresiva.
- CPU y memoria: al menos 8 núcleos y 128 GB de RAM para descomprimir, empaquetar y leer 22,59 GiB de estado del optimizador.
- Disco: 200 GiB recomendados (repositorio 48,8 GB + entorno + cachés + nuevos checkpoints).
- Opciones de despliegue: para reanudar entrenamiento, el repositorio incluye scripts propios (`restore.sh`, `resume.sh`) con Python 3.12.3, PyTorch 2.8.0+cu128, ms-swift 4.6.1, Transformers 4.57.1, FlashAttention 2.8.3, bitsandbytes 0.48.2. Para inferencia del base son aplicables vLLM, llama.cpp, Ollama o TGI con cuantización GGUF/AWQ/GPTQ.
- Latencia y throughput: no disponibles. El repo reporta 59 h 43 min para 1300 pasos con batch efectivo 32 y longitud 8192, lo que da una referencia de ~165 segundos por paso en la GPU original.

## Comparativa con modelos similares

No disponible para comparativas directas publicadas sobre este checkpoint. La referencia técnica más próxima es el modelo base original y el propio nombre lo sitúa en la categoría Gemma 2 9B.

| Modelo | Parametros | Contexto | Licencia | Uso principal |
|---|---|---|---|---|
| `google/gemma-2-9b` (base) | 9B | 8192 | Gemma Terms | Base para fine-tuning e inferencia general |
| `google/gemma-2-9b-it` | 9B | 8192 | Gemma Terms | Chat ajustado oficialmente por Google |
| `Yuyyxin/Gemma-2-9B-Magpie-SFT-Resume` | 9B | 8192 | Gemma Terms | Checkpoint SFT intermedio, reanudable |

El repositorio no proporciona una comparativa cuantitativa con `gemma-2-9b-it` ni con otros modelos de 9B (como Llama 3.1 8B o Mistral 7B), por lo que el rendimiento relativo no se puede afirmar sin evaluación propia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1300 de 2678): no es un modelo final y su calidad no está validada más allá de las métricas de entrenamiento (loss 0,3823 y token accuracy 0,8686).
- Alucinaciones: esperables en cualquier modelo de su tamaño sin etapa específica de RLHF/DPO (no se documenta RLHF o DPO en el SFT, solo SFT supervisado).
- Sesgos: no se documenta análisis de sesgo. El dataset Magpie-Pro-MT es generado sintéticamente por modelos y puede arrastrar sesgos de esos modelos.
- Idioma: no hay lista explícita de idiomas soportados; el dataset es multilingüe pero no se reporta evaluación por idioma.
- Licencia Gemma: uso y redistribución restringidos por los Gemma Terms of Use y la política de usos prohibidos; la redistribución obliga a incluir la licencia y el aviso.
- Carga de entrenamiento: reanudar exige ~81 GiB de VRAM y ~200 GiB de disco; errores por mismas rutas, incompatibilidad de extensiones compiladas (glibc, CUDA 12.8) o directorios preexistentes (`outputs/resumed`) están documentados.
- No se incluye el Python ni el driver NVIDIA: la máquina host debe aportar la toolchain compatible.
- Las métricas del paso 1302 son solo de log; el último check-point íntegro es el 1300 y los pasos 1301 y 1302 se repiten al reanudar.
- Uso de `database`/datos: el dataset Magpie-Pro-MT tiene su propia licencia y debe revisarse antes de redistribuir o reentrenar.
- No se aporta información sobre cuantizaciones listas ni sobre integración con vLLM/llama.cpp en el repositorio.

## Enlaces

- Repositorio principal: https://huggingface.co/Yuyyxin/Gemma-2-9B-Magpie-SFT-Resume
- Modelo base: https://huggingface.co/google/gemma-2-9b
- Modelo base ajustado oficialmente: https://huggingface.co/google/gemma-2-9b-it
- Dataset utilizado: https://huggingface.co/datasets/Magpie-Align/Magpie-Pro-MT-300K-v0.1 (versión fijada `3c3045600d578b8f37413924b1b3bf117929755e`)
- Gemma Terms of Use: archivo `Gemma-Terms.txt` en el repositorio
- Política de usos prohibidos: https://ai.google.dev/gemma/prohibited-use
- Archivos internos relevantes: `SHA256SUMS`, `checkpoint-1300/trainer_state.json`, `logs/logging.jsonl`, `counts.json`, `effective.json`, `plan.json`, `args.json`, `environment.json`, `environment/requirements.txt`, `datasets/manifest.json`, `code/run_sft.py`, `restore.sh`, `resume.sh`
- No se encontraron papers, blogs ni demos adicionales en la información disponible.
