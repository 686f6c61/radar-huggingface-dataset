# Nirvana-AI/umi-toss-cosmos3-nano-ctrl-v2

## Resumen

umi-toss-cosmos3-nano-ctrl-v2 es un checkpoint de política robótica (visuomotor policy) obtenido mediante fine-tuning completo (full SFT) del modelo Cosmos 3 Nano sobre un conjunto de datos de lanzamiento (tossing) recogido con UMI (Universal Manipulation Interface). Lo publica Nirvana-AI como brazo de control de un experimento de ablación: comparte receta, datos, semilla (42), orden de muestras, batch de 2.024 y 2.000 iteraciones con el checkpoint original `umi-toss-cosmos3-nano-full-sft`, y la única diferencia con la variante aumentada `umi-toss-cosmos3-nano-aug-v1` es la augmentación de imagen en tiempo de entrenamiento.

El modelo se plantea como referencia para evaluar el efecto de la augmentación visual en el rendimiento de una política de manipulación entrenada sobre Cosmos 3 Nano. Se entrenó del 2 al 4 de noviembre de 2026 con 4 GPU A100 en FSDP-4 y se distribuyen los pesos Power-EMA de la iteración 2.000 en bf16.

La relevancia es metodológica más que de producto: permite comparar de forma controlada el impacto de la augmentación en una tarea de lanzamiento a canasta, con métricas de validación y resultados en bucle cerrado sobre Isaac Lab. No se ha validado en robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cosmos 3 Nano (modelo base de la familia Cosmos, librería `cosmos`); detalles internos de la arquitectura no disponibles en la información proporcionada |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (modelo de robótica, no orientado a lenguaje) |
| Licencia | OpenMDW 1.1 (`openmdw1.1-license`) |
| Formato de pesos | no disponible explícitamente; repo de 30,3 GB en la librería `cosmos`, pesos bf16 |

## Arquitectura y entrenamiento

El checkpoint parte de Cosmos 3 Nano y aplica full supervised fine-tuning sobre datos de lanzamiento UMI. La receta es idéntica a la del checkpoint original: misma semilla (42), mismo orden de muestras, batch de 2.024, 2.000 iteraciones, 4 × A100 con FSDP-4. Se seleccionaron los pesos Power-EMA de la iteración 2.000 y se publican en bf16.

La selección se hizo sobre un subconjunto de validación con tres métricas: compuesto 0,235 (frente a 0,227 del run original), ADE uniforme de 27,2 mm (frente a 25,5 mm) y MAE de timing de liberación de 27,4 ms (frente a 28,8 ms). El modelo es el control de la ablación frente a `aug-v1`, que añade augmentación de imagen. No se detalla composición del dataset, número de tokens ni si hubo RLHF o DPO; no disponible.

## Capacidades

- Predicción de trayectorias de manipulación para una tarea concreta de lanzamiento (tossing) a canasta, a partir de observaciones visuales.
- Control visuomotor en bucle cerrado dentro de simulación (Isaac Lab, mano flotante).
- Ejecución de la política "bare" (sin re-tune) y compatibilidad con un procedimiento de re-tune con pesos congelados (ajuste de knobs con CMA-ES, carrera de semillas del sampler y selección por validación).
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento; el modelo es específico de robótica.

## Casos de uso

- Referencia de ablación: usar este checkpoint como control frente a `aug-v1` para medir el efecto aislado de la augmentación de imagen en una política de lanzamiento, manteniendo constantes datos, semilla e hiperparámetros.
- Reproducción de experimentos: al compartir receta exacta con `full-sft`, sirve para verificar la variabilidad entre runs de entrenamiento (el re-tune cerca pasó de 381 a 304 entre runs, lo que acota la sensibilidad a la semilla).
- Estudio de robustez a iluminación: el chequeo de brillo (95/87/90 en el original, 81/76/74 en este control) permite cuantificar cuánto aporta la augmentación a la invariancia a cambios de brillo.
- Evaluación de protocolos de re-tune: útil para comparar procedimientos de ajuste con pesos congelados (CMA-ES, selección por validación) sobre un mismo checkpoint base.
- Investigación en manipulación dinámica: punto de partida para estudiar lanzamientos a distintas distancias (0,92 m y 1,58 m) en simulación antes de trasladar a hardware.
- Docencia y divulgación: ejemplo reproducible de full SFT de un modelo Cosmos en robótica con métricas claras de validación y bucle cerrado.

## Benchmarks y rendimiento

Resultados en bucle cerrado en Isaac Lab (mano flotante, bola en la canasta al final), sobre 400 episodios (100 congelados + 300 reservados). Recuentos por checkpoint:

| Checkpoint | Bare cerca (0,92 m) | Re-tune cerca | Bare lejos (1,58 m) | Re-tune lejos |
|---|---|---|---|---|
| `full-sft` original (it. 2000) | 1 | 381 | 0 | 294 |
| `ctrl-v2` (it. 2000) | 5 | 304 | 0 | 274 |
| `aug-v1` (it. 750) | 51 | 396 | 0 | 208 |

Chequeo de brillo (re-tune cerca, 100 episodios de validación, render del benchmark y dos renders algo más brillantes): original 95/87/90; control 81/76/74; aumentado 99/98/99. A través del controlador de cuerpo completo del robot, todos los checkpoints obtienen 0–5 de 100. Solo un run por brazo; el propio autor advierte que las diferencias en re-tune deben interpretarse con cautela (la ganancia bare cerca, p ≤ 3e-9, y la insensibilidad al brillo son los efectos claros de la augmentación; en la canasta lejana el re-tune aumentado empeora).

## Requisitos de hardware

- Entrenamiento: 4 × A100 con FSDP-4 (configuración usada por el autor).
- Inferencia: VRAM estimada no disponible; el repo pesa 30,3 GB y los pesos se publican en bf16, por lo que se requiere al menos ese orden de magnitud de memoria para cargar el modelo completo.
- GPU recomendadas: no disponible; por tamaño de repo, A100/H100 para carga completa, y GPU consumer de gama alta solo con cuantización (no se documentan formatos GGUF ni equivalentes).
- Despliegue: librería `cosmos`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (son herramientas de lenguaje, no aplicables directamente a esta política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (re-tune cerca / lejos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `umi-toss-cosmos3-nano-ctrl-v2` (este) | no disponible | no disponible | 304 / 274 de 400 | OpenMDW 1.1 | Hugging Face |
| `umi-toss-cosmos3-nano-full-sft` | no disponible | no disponible | 381 / 294 de 400 | OpenMDW 1.1 | Hugging Face |
| `umi-toss-cosmos3-nano-aug-v1` | no disponible | no disponible | 396 / 208 de 400 | OpenMDW 1.1 | Hugging Face |

No se dispone de comparación con políticas de robótica de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única tarea (lanzamiento UMI a canasta); no es un modelo generalista.
- No se ha probado en robot real: todos los resultados son de simulación (Isaac Lab, mano flotante).
- A través del controlador de cuerpo completo del robot, todos los checkpoints puntúan 0–5 de 100, lo que indica una brecha grande respecto al entorno de evaluación simplificado.
- Un solo run de entrenamiento por brazo: las diferencias en re-tune cerca (381 frente a 304) pueden deberse en parte a la variabilidad de entrenamiento, según el propio autor.
- En la canasta lejana, el re-tune del checkpoint aumentado es peor (208 frente a 274/294), por lo que la augmentación no es uniformemente beneficiosa.
- Licencia OpenMDW 1.1: revisar sus términos antes de uso comercial; no es una licencia permisiva estándar.
- Riesgo de alucinación y sesgos: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es fallo de la política ante condiciones fuera de distribución (iluminación, distancias, dinámica).
- El repositorio de código asociado (`nrvna-ai/umi-tossing-benchmark`, rama `cosmos-aug-ablation`) es privado, lo que limita la reproducibilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nirvana-AI/umi-toss-cosmos3-nano-ctrl-v2
- Checkpoint original: https://huggingface.co/Nirvana-AI/umi-toss-cosmos3-nano-full-sft
- Variante con augmentación: https://huggingface.co/Nirvana-AI/umi-toss-cosmos3-nano-aug-v1
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio de código (privado): https://github.com/nrvna-ai/umi-tossing-benchmark (rama `cosmos-aug-ablation`)
