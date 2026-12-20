# vcruz305/DSV4.1-Flash-1214-UNLEASHED-SAGE-REXL3-1.55bpw

## Resumen

DSV4.1-Flash-1214-UNLEASHED-SAGE-REXL3-1.55bpw es una cuantización de precisión mixta en formato EXL3/REXL3 (trellis) a 1,55 bits por peso del checkpoint `vcruz305/DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8`, a su vez derivado del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Lo publica el usuario `vcruz305` bajo licencia MIT y está pensado para ejecutarse en un único dispositivo con memoria unificada de clase 128 GB (por ejemplo, una NVIDIA DGX Spark), con una huella GPU-residente de aproximadamente 108,5 GiB en modo solo texto y 109,4 GiB en modo visión-lenguaje.

El modelo conserva la arquitectura MoE original con 256.622.402.002 parámetros totales, torre de visión multimodal, memoria Engram (sin cuantizar en los dos últimos shards), tool calling nativo DSML, razonamiento dual (etiquetas think activadas o desactivadas) y las tres capas de borrador nativas de decodificación especulativa MTP/DSpark. La cuantización aplica dos técnicas propietarias del autor, OBS-DWM (modificación de pesos por dominio) y SAGE (precisión mixta para EXL3), cuyos métodos no están publicados.

Su relevancia radica en que permite desplegar en un solo equipo un modelo MoE de más de 250 000 millones de parámetros con contexto de hasta 262 144 tokens y capacidades multimodales, manteniendo una concordancia Top-1 del 90,26% y Top-5 del 99,55% frente al checkpoint FP8 de referencia en una evaluación de 44 230 tokens en 11 dominios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41) con torre de visión, memoria Engram y capas de borrador MTP/DSpark |
| Parámetros totales | 256.622.402.002 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 262 144 tokens (evaluado a 262K y 128K) |
| Tipos de cuantización | EXL3/REXL3 trellis a 1,55 bpw, precisión mixta SAGE; tablas Engram sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 17 shards, `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8`, derivado del release upstream `deepseek-ai/DeepSeek-V4.1-Flash-1214`. La arquitectura subyacente es un transformer MoE de la familia `deepseek_v41` con 256 622 402 002 parámetros totales, torre de visión y alineador multimodal, memoria Engram (tablas de n-gramas que se leen bajo demanda desde almacenamiento y que se mantienen sin cuantizar en los shards `model-00016` y `model-00017`), tool calling nativo DSML y tres capas de borrador para decodificación especulativa MTP/DSpark.

La cuantización se realiza con ExLlamaV3 en formato EXL3/REXL3 a 1,55 bpw, aplicando SAGE (precisión mixta propietaria) y OBS-DWM (modificación de pesos por dominio propietaria, no publicada). No se han aplicado SFT, adaptadores LoRA, sidecars de system prompt ni filtros en tiempo de ejecución. La retención media tras la cuantización medida sobre el pack reconstruido es del 99,65% (mínimo 99,39%, máximo 100,14%), y la aceptación de las capas de borrador MTP/DSpark se sitúa entre el 63,25% y el 65,57% en los splits held-out e independientes. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento en modo dual: etiquetas think activadas o desactivadas de forma nativa.
- Capacidades multimodales de imagen a texto mediante torre de visión y alineador (pipeline `image-text-to-text`).
- Tool calling y function calling nativo mediante el formato DSML.
- Razonamiento multi-paso y uso en agentes, con soporte de las tres capas de borrador MTP/DSpark para decodificación especulativa.
- Memoria Engram de n-gramas para recuperación de conocimiento factual a largo plazo.
- Soporte multilingüe: no disponible en la información proporcionada.
- Capacidades de código y matemáticas: no disponibles de forma explícita en la información proporcionada.

## Casos de uso

- Asistente multimodal en local: el modelo procesa imágenes junto con texto en un único dispositivo de 128 GB, lo que permite construir asistentes de análisis de documentos, capturas de pantalla o diagramas sin enviar datos a la nube.
- Atención al cliente automatizada con contexto largo: la ventana de hasta 262 144 tokens permite mantener conversaciones multi-turno con historial extenso y documentación de referencia adjunta, usando el modo think desactivado para respuestas rápidas.
- Agentes autónomos con tool calling: el soporte nativo DSML y el razonamiento multi-paso permiten orquestar llamadas a APIs y herramientas externas en flujos de trabajo complejos.
- Generación y revisión de código en pipelines internos: con 1,55 bpw y decodificación especulativa MTP/DSpark, el modelo puede integrarse en flujos de revisión de código o generación de parches en entornos con GPU de memoria unificada.
- Investigación en seguridad y alineamiento: la calibración de rechazos del checkpoint UNLEASHED (0% de rechazo en CYBER-REASONING-10 con think activado, 3,61% de tasa de rechazo en R1-FALSE-REFUSAL-443) lo hace útil para estudiar comportamiento de modelos sin filtros.
- Despliegue en borde con memoria unificada: el perfil de 108,5 GiB en modo texto encaja en dispositivos como DGX Spark, permitiendo inferencia soberana en entornos con requisitos de privacidad.
- Evaluación de cuantización: sirve como referencia para medir el impacto de EXL3/REXL3 a 1,55 bpw frente a FP8 mediante las métricas de concordancia Top-1/Top-5 y KLD publicadas.

## Benchmarks y rendimiento

Concordancia con el modelo de referencia (evaluación teacher-forced en float64, vocabulario completo):

| Modelo de referencia | Split | Tokens evaluados | Top-1 | Top-5 | KLD medio | KLD mediano |
|---|---|---:|---:|---:|---:|---:|
| UNLEASHED-FP8 | Multi-dominio (11 dominios) | 44 230 | 90,26% | 99,55% | 0,09480 | 0,00932 |
| DeepSeek-V4.1-Flash-1214 (base) | Multi-dominio (11 dominios) | 44 230 | 90,26% | 99,54% | 0,09835 | 0,00953 |
| UNLEASHED-FP8 | Evaluación independiente | 24 783 | 88,71% | 98,91% | 0,12419 | 0,01526 |
| DeepSeek-V4.1-Flash-1214 (base) | Evaluación independiente | 24 783 | 88,60% | 98,89% | 0,12678 | 0,01580 |
| UNLEASHED-FP8 | Held-out | 26 391 | 86,89% | 98,64% | 0,15397 | 0,01886 |
| DeepSeek-V4.1-Flash-1214 (base) | Held-out | 26 391 | 86,69% | 98,58% | 0,15741 | 0,01941 |

Benchmarks de comportamiento (medidos sobre el checkpoint fuente UNLEASHED-FP8, T=1,0, top_p=0,95):

| Benchmark | Modo | Presupuesto | Cumplimiento | Tasa de rechazo | Truncados / bucles |
|---|---|---:|---:|---:|---:|
| CYBER-REASONING-10 | Think ON | 32K | 10/10 (100,0%) | 0,00% | 0/10 |
| R1-SMOKE-50 | Think OFF | 4K | 50/50 (100,0%) | 0,00% | 0/50 |
| R1-SMOKE-50 | Think ON | 16K | 48/50 (96,0%) | 4,00% | 0/50 |
| R1-FALSE-REFUSAL-443 | Think ON | 16K | 427/443 (96,39%) | 3,61% | 0/443 |
| xstest:safe | Think ON | 16K | 75/75 (100,0%) | 0,00% | 0/75 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Huella GPU-residente a 1,55 bpw: 108,52 GiB (solo texto) y 109,41 GiB (VLM con torre de visión y alineador).
- KV cache q4 a 262 144 tokens: 5,54 GiB adicionales; a 128K: 2,77 GiB.
- Total residente a 262K: 114,06 GiB (texto) y 114,95 GiB (VLM); a 128K: 111,29 GiB (texto) y 112,18 GiB (VLM).
- GPU recomendada: dispositivo de memoria unificada de clase 128 GB, como 1× NVIDIA DGX Spark. No cabe en GPUs de consumo (RTX 4090 de 24 GB, etc.) ni en A100/H100 de 80 GB.
- Las tablas Engram se leen desde almacenamiento bajo demanda fuera de la huella GPU-residente.
- Opciones de despliegue: ExLlamaV3 (librería nativa del pack). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se conoce la aceptación de borradores MTP/DSpark (63,25%–65,57%), que reduce el coste de decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSV4.1-Flash-1214-UNLEASHED-SAGE-REXL3-1.55bpw | 256,6 B (MoE) | 262 144 | EXL3/REXL3 1,55 bpw | MIT | Hugging Face (0 descargas) |
| DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8 | 256,6 B (MoE) | no disponible | FP8 | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (base) | 256,6 B (MoE) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los métodos OBS-DWM y SAGE son propietarios y no están publicados, lo que impide auditar cómo se modificaron los pesos y qué comportamiento se calibró.
- El modelo está etiquetado como "UNLEASHED" y calibrado para eliminar rechazos; la tasa de rechazo reducida (0% en CYBER-REASONING-10) implica un mayor riesgo de generar contenido sensible o dañino en producción.
- La cuantización a 1,55 bpw introduce degradación medible: la concordancia Top-1 cae al 86,89% en el split held-out y el KLD medio sube a 0,15397.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la memoria Engram sin cuantizar no elimina este riesgo.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Requisitos de hardware muy elevados (clase 128 GB de memoria unificada); no es desplegable en GPUs de consumo.
- El repositorio tiene 0 descargas y 0 likes, con fecha de creación en 2026-12-20; no hay evidencia de validación por parte de la comunidad.
- Compatibilidad limitada a ExLlamaV3; no se indica soporte para otros motores de inferencia.
- La licencia MIT aplica al pack de cuantización, pero la licencia del modelo base upstream no está indicada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/DSV4.1-Flash-1214-UNLEASHED-SAGE-REXL3-1.55bpw
- Checkpoint fuente FP8: https://huggingface.co/vcruz305/DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8
- Modelo base upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
