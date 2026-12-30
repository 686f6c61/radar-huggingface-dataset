# tsingzeyong/pi05_libero_long

## Resumen

Repositorio de inferencia del experimento LIBERO-Long, que combina la política π₀.₅ (Pi05) con dos profesores Cosmos (modelos del mundo) para entrenar mediante PPO mixto en la suite de robótica `libero_10`. Lo publica el usuario tsingzeyong y se apoya en los pesos SFT de RLinf-Pi05-LIBERO-SFT y en NVIDIA Cosmos-Predict2.5-2B como base del modelo del mundo. El repositorio incluye la política base one-shot sin modificar, dos checkpoints de política adaptados y dos checkpoints de profesores Cosmos, todos en `safetensors`.

La relevancia práctica está en que documenta una mejora sustancial en la tarea de manipulación robótica de horizonte largo: la política de época 50 alcanza 347/500 (69,4 %) de éxito en LIBERO-Long frente al 34,4 % (172/500) del baseline one-shot de cinco pasos de denoising, evaluado con señal de éxito físico y sin modelo del mundo en inferencia. El tamaño del repositorio es de 18,5 GB y la arquitectura combina un backbone visión-lenguaje (PaliGemma) con un experto de acciones y una cabeza lineal de valor, más un DiT Cosmos de 2B para predicción de vídeo condicionada a acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política tipo π₀.₅ (backbone visión-lenguaje PaliGemma + experto de acciones + cabeza de valor lineal) y un profesor DiT Cosmos-Predict2.5-2B dual-view |
| Parametros totales | No disponible (el profesor Cosmos tiene ~2B; el tamaño exacto de la política no se detalla) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints de política se publican en FP32 absoluto) |
| Idiomas soportados | No disponibles |
| Licencia | Component-specific licenses (`other`); componentes derivados de Gemma bajo Gemma Terms of Use §3.2; RLinf bajo Apache-2.0; Cosmos bajo términos propios de NVIDIA |
| Formato de pesos | `model.safetensors` + `config.json` por directorio; también `tokenizer.pth`, `cr1_empty_string_text_embeddings.pt`, `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El experimento reutiliza el checkpoint SFT de RLinf sobre LIBERO (`pi05_oneshot_base`) como política inicial y le aplica PPO mixto. La política π₀.₅ consta de un backbone visión-lenguaje congelado (tokenizador PaliGemma de Big Vision) y un experto de acciones entrenable junto con una cabeza de valor lineal; los checkpoints publicados guardan únicamente los valores absolutos FP32 de los parámetros entrenables, por lo que el backbone congelado debe cargarse desde el checkpoint base.

Los dos profesores Cosmos son DiT adaptados con EMA, con bloques de 12 acciones y 12 fotogramas RGB futuros emparejados, generados con 35 pasos del solver UniPC. El primer profesor (`cosmos_cycle_01_step_0500`) generó rollouts sintéticos durante el entrenamiento de la política publicada en la época 50 (actualización de optimizador 2.028). El segundo profesor (`cosmos_cycle_02_step_0400`) se adaptó después, a partir de una nueva recolección de 1.000 episodios de la política publicada (565 éxitos, sin ninguno en la tarea T8), dividida en 700 episodios de entrenamiento, 100 de validación y 200 de calibración. No hay datos publicados sobre número total de tokens de entrenamiento ni sobre el uso de RLHF/DPO.

## Capacidades

- Política de manipulación robótica condicionada a observaciones de cámara principal y de muñeca (dos vistas RGB de 256×512) y a comandos de acción de forma `[B, 12, 7]`.
- Predicción de 12 acciones futuras por paso y generación de 12 fotogramas RGB posteriores en los profesores Cosmos.
- Inferencia sin modelo del mundo: la política publicada se evalúa directamente con la señal física de éxito de LIBERO.
- Integración con código de proyecto RLinf y módulos de ejecución Cosmos preparados en el entorno local.
- No se documentan capacidades multilingües, tool calling, agentes genéricos, razonamiento en lenguaje natural ni visión general fuera del dominio robótico.

## Casos de uso

- Investigación en aprendizaje por refuerzo robótico: usar los checkpoints como punto de partida o de comparación en experimentos PPO mixto con profesores de mundo generativos.
- Reproducción del experimento LIBERO-Long: cargar `pi05_oneshot_base` y `pi05_epoch_0050` junto con el código de `long_test` para replicar la evaluación de 500 episodios con 50 estados iniciales por tarea.
- Generación de datos sintéticos de vídeo robótico: con `long12.distill.generate` y el profesor `cosmos_cycle_01_step_0500` para producir rollouts de 12 fotogramas a partir de anclas `[B, 256, 512, 3]` y comandos `[B, 12, 7]`.
- Entrenamiento de profesores de mundo adicionales: el segundo profesor sirve como referencia para adaptar DiT Cosmos sobre colecciones nuevas generadas por la política.
- Evaluación de robustez por tarea: la tabla publicada por tarea (T0–T9) permite analizar qué tareas (como T8, con 0 éxitos) requieren más datos o recompensas corregidas.
- Calibración de recompensas aprendidas: los 200 episodios de calibración y los 100 de validación del split documentan cómo se valida el profesor antes de usarlo en entrenamiento.
- Análisis de abstención en tareas de contacto: las advertencias del autor sobre predicciones de vídeo y recompensas erróneas en tareas de contacto y horizonte largo justifican estudiar mecanismos de descarte.

## Benchmarks y rendimiento

| Evaluación | Política época 50 | Baseline one-shot (5 pasos denoise) |
|---|---:|---:|
| LIBERO-Long, éxito total | 347/500 (69,4 %) | 172/500 (34,4 %) |
| T0 | 37/50 | no disponible |
| T1 | 47/50 | no disponible |
| T2 | 44/50 | no disponible |
| T3 | 48/50 | no disponible |
| T4 | 39/50 | no disponible |
| T5 | 49/50 | no disponible |
| T6 | 34/50 | no disponible |
| T7 | 40/50 | no disponible |
| T8 | 0/50 | no disponible |
| T9 | 9/50 | no disponible |

La evaluación usa la señal física de éxito de LIBERO con 50 estados iniciales por tarea, sin modelo del mundo en inferencia. Reutiliza estados iniciales para selección de modelo e incluye estados vistos en entrenamiento; no aísla el efecto causal de Cosmos. T4 y T8 se excluyeron de las actualizaciones PPO y no se atribuye ninguna puntuación de política al segundo profesor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 18,5 GB y la política se publica en FP32, mientras que el profesor DiT ronda 2B de parámetros.
- GPU recomendadas: no disponibles; el procedimiento exige un proceso con dispositivo CUDA asignado.
- Compatibilidad con GPU de consumo: no confirmada en la documentación.
- Opciones de despliegue: código propio del proyecto `long_test` sobre RLinf y módulos de ejecución Cosmos generados; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsingzeyong/pi05_libero_long | Política π₀.₅ + profesores Cosmos | ~2B (profesor) y política no detallada | no disponible | Component-specific + Gemma Terms | Hugging Face, abierto |
| RLinf/RLinf-Pi05-LIBERO-SFT | Política SFT sobre LIBERO | no disponible | no disponible | Apache-2.0 | Hugging Face, abierto |
| nvidia/Cosmos-Predict2.5-2B | World model DiT | ~2B | no disponible | Términos propios de NVIDIA | Hugging Face, requiere aceptar términos |

## Limitaciones y advertencias

- Las predicciones de vídeo y las recompensas aprendidas pueden ser incorrectas, especialmente en tareas de contacto y de horizonte largo.
- La evaluación se hizo en simulación; no hay evidencia publicada de transferencia a robots físicos.
- Los estados iniciales se reutilizan para selección de modelo y algunos se vieron durante entrenamiento, por lo que las cifras pueden estar sesgadas al alza.
- La tarea T8 tiene 0/50 éxitos y T9 solo 9/50; el modelo no cubre de forma fiable todo el espectro de LIBERO-Long.
- T4 y T8 quedaron fuera de las actualizaciones PPO, así que su comportamiento refleja los datos SFT y no la mejora por refuerzo.
- Los checkpoints de política sustituyen parámetros entrenables; la continuación exacta del optimizador requiere el checkpoint de entrenamiento original, que no se publica.
- Los componentes derivados de Gemma están sujetos a las Gemma Terms of Use, incluida la sección 3.2 sobre restricciones de uso.
- Los adaptadores Cosmos y los archivos de NVIDIA (`tokenizer.pth`, `cr1_empty_string_text_embeddings.pt`) pueden requerir aceptar términos de terceros.
- El repositorio no incluye optimizador, estado del scheduler, datasets ni logs; la reproducibilidad completa depende del código externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsingzeyong/pi05_libero_long
- Aviso de licencia: https://huggingface.co/tsingzeyong/pi05_libero_long/blob/main/Notice.txt
- Código del experimento (liberación para LIBERO-Long mixed PPO): https://github.com/hashlure/long_test/tree/0033d75cc0d9ad093f487ac3e13b20910937d928
- Instrucciones de configuración: https://github.com/hashlure/long_test/blob/0033d75cc0d9ad093f487ac3e13b20910937d928/SETUP.md
- Script de carga: https://huggingface.co/tsingzeyong/pi05_libero_long/blob/main/load_long.py
- Checkpoint SFT base: https://huggingface.co/RLinf/RLinf-Pi05-LIBERO-SFT/tree/45ccfcc4e28634f1576ebf78cab0fbe2fd82432d
- Modelo base Cosmos: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B/tree/85f8ae7bfe8f5525c8d103429524dcf12f98bf7b
- Tokenizador PaliGemma (Big Vision): https://storage.googleapis.com/big_vision/paligemma_tokenizer.model
