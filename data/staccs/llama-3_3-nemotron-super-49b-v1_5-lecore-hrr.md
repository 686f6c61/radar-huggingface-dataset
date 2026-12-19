# staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-hrr

## Resumen

`staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-hrr` es un experimento de investigacion publicado por el usuario staccs que sustituye la atencion completa de `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5` por un modulo hibrido de atencion con ventana deslizante (W=256) mas un estado recurrente HRR (holographic reduced representation) con compuertas. El objetivo es conseguir memoria de decodificacion O(1) respecto a la longitud de contexto, eliminando el crecimiento del KV cache, mediante destilacion de la atencion original del modelo base.

El repositorio se declara explicitamente como "open bake" y work-in-progress: no contiene pesos safetensors ni GGUF del modelo completo, solo las compuertas entrenadas (`hrr_gates.pt`, 3,3 MB), el codigo del modulo de atencion, el kernel Triton de escaneo y el log de entrenamiento. El propio autor indica que el modelo no es usable todavia porque falla la recuperacion de passkey, y que la evidencia from-scratch del operador muestra una perdida de calidad del 41,5 % en validation loss frente a softmax en un modelo de 303 M.

Es relevante como artefacto de investigacion sobre alternativas de memoria constante a la atencion cuadratica, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `DeciLMForCausalLM`, `model_type: nemotron-nas`) con atencion hibrida: sliding-window softmax (W=256) + estado recurrente HRR con compuertas |
| Parametros totales | No disponible en el repositorio (modelo base de 49 B; el repo solo incluye compuertas de 3,3 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el diseno apunta a memoria constante independiente del contexto) |
| Tipos de cuantizacion | No disponible (el autor menciona "HRR gates" como unico artefacto de pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` |
| Formato de pesos | No hay pesos del modelo en el repo; `hrr_gates.pt` (PyTorch) con las compuertas entrenadas. El modelo base usa `safetensors` |

## Arquitectura y entrenamiento

El modulo `HRRSWAAttention` (en `code/hrr_swa.py`) reemplaza la atencion completa por una ventana deslizante softmax fija de 256 tokens combinada con un estado recurrente HRR compueteado. Los parametros nuevos son cuatro tensores: `theta`, `beta`, `hnorm` y `mix`. El escaneo recurrente se implementa en un kernel Triton (`code/gated_scan_triton.py`) que, segun el autor, es 10 veces mas rapido que el bucle en Python y reduce el uso de memoria de 75 GB a 42 GB.

El entrenamiento (`code/bigjob.py`) es una destilacion pura: se carga una copia del modelo base, se congela como profesor con su atencion original, y se entrenan unicamente los parametros HRR nuevos como estudiante. Segun `train_log.json`, se ejecutaron 620 pasos sobre 1,27 M de tokens a 536 tok/s durante 39,5 minutos. La KD loss mediana de los ultimos 10 registros es 0,1553 y el minimo 0,0702; el autor advierte que la loss es ruidosa entre pasos. No se modifican los pesos del modelo base.

## Capacidades

- Generacion de texto en ingles (heredada del modelo base).
- El modelo base Nemotron Super 49B v1.5 soporta razonamiento, codigo y matematicas, pero el autor no verifica que estas capacidades sobrevivan al reemplazo de atencion.
- Recuperacion de informacion a largo plazo: **falla** actualmente (passkey recall falla segun el propio autor).
- Memoria de estado constante (3,3 MB) independientemente de la longitud de contexto, verificado.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking en este repositorio.

## Casos de uso

- Investigacion sobre atencion de memoria constante: el repositorio sirve como base reproducible para estudiar el compromiso entre memoria O(1) y calidad en modelos grandes, partiendo de un modelo de 49 B.
- Experimentos de destilacion de atencion: el driver `bigjob.py` y el kernel Triton son reutilizables para probar variantes del operador HRR con compuertas sobre otros modelos base.
- Benchmarking de operadores recurrentes: comparar sliding-window softmax + HRR frente a atencion completa en tareas de recall y perplejidad.
- Prototipado de inferencia con memoria acotada: validar el ahorro de memoria del estado (3,3 MB constantes) en escenarios de contexto muy largo, aunque la calidad aun no sea aceptable.
- Estudio de degradacion de calidad: usar los datos de `train_log.json` y la comparativa con `lecore-303m-rerun` para cuantificar el coste de calidad de la memoria constante.
- No es adecuado para despliegue en produccion ni para tareas de usuario final en su estado actual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son del entrenamiento y de un experimento from-scratch del operador:

| Metrica | Valor |
|---|---|
| Pasos de destilacion | 620 |
| Tokens vistos | 1,27 M |
| Throughput de entrenamiento | 536 tok/s |
| Tiempo total | 39,5 min |
| KD loss (mediana ultimos 10) | 0,1553 |
| KD loss (minimo) | 0,0702 |
| Validation loss gated-HRR vs softmax (303M, 1B tokens) | 4,5138 vs 3,1902 (41,5 % peor) |
| Bits/byte gated-HRR vs softmax | 6,5120 vs 4,6025 |

## Requisitos de hardware

- VRAM para inferencia del modelo completo: no disponible (no hay pesos en el repositorio).
- El modelo base Nemotron Super 49B v1.5 requiere hardware de clase A100/H100 en precision completa; no se aportan mediciones propias.
- El estado HRR ocupa 3,3 MB constantes independientemente del contexto, lo que elimina el crecimiento del KV cache.
- El kernel Triton reduce la memoria del escaneo de 75 GB a 42 GB segun el autor.
- No cabe en GPU consumer en su configuracion completa; no se documentan opciones de cuantizacion.
- Opciones de despliegue: no disponible. El autor menciona loaders para ROCm, MLX y MPS en PRs abiertos de TensorFold, sin checkpoint funcional todavia.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria de estado | Licencia | Estado |
|---|---|---|---|---|---|
| staccs/...-lecore-hrr | 49 B (base) | no disponible | O(1), 3,3 MB | other | WIP, sin pesos |
| nvidia/Llama-3_3-Nemotron-Super-49B-v1_5 | 49 B | no disponible | KV cache creciente | other | Disponible |
| staccs/lecore-303m-rerun | 303 M | no disponible | O(1) | no disponible | Evidencia from-scratch |
| staccs/lecore-hrr-gpt2 | no disponible | no disponible | O(1) | no disponible | Benchmarks tiny-twin |

La comparativa directa con alternativas de memoria constante (Mamba, RWKV, Linear Attention) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es usable: la recuperacion de passkey falla y el autor lo declara explicitamente.
- No hay pesos safetensors ni GGUF del modelo completo en el repositorio; solo compuertas de 3,3 MB.
- La puerta de calidad (`gate`) tiene filas en `fail` y `pending`: `stock-loader` falla porque `DeciLMForCausalLM` no existe en transformers, y `forward-reads-circuit` falla porque el checkpoint no tiene mapa de pesos.
- La evidencia from-scratch indica un coste de calidad del 41,5 % en validation loss frente a softmax; el autor lo resume como "memoria constante barata, precio real en calidad".
- Entrenamiento muy corto (1,27 M de tokens, 620 pasos) para un modelo de 49 B; la destilacion esta lejos de converger.
- Solo ingles.
- Licencia `other`: hay que revisar los terminos del modelo base antes de cualquier uso comercial.
- El autor retira afirmaciones de versiones anteriores de la model card (circuitos SHA-256, QWork/1, Leanify/1) que no estan respaldadas por los pesos.
- No hay plantilla de chat upstream.
- Riesgo de alucinacion y sesgos: no evaluados en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-hrr
- Modelo base: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5
- Evidencia from-scratch del operador: https://huggingface.co/staccs/lecore-303m-rerun
- Benchmarks tiny-twin y mediciones de huella: https://huggingface.co/staccs/lecore-hrr-gpt2
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor: https://fullstacc.fun
