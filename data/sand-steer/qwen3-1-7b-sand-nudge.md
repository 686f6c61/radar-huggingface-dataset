# sand-steer/qwen3-1.7b-sand-nudge

## Resumen

`sand-steer/qwen3-1.7b-sand-nudge` es un artefacto de vector de activacion (steering vector) que el autor publica junto al articulo *Weight-Space Programming Doesn't Replace Thinking, But It Can Decide When to Think: Steerable Activation Nudge Decoding* (arXiv:2612.35187). No es un modelo completo: contiene un unico vector `float32` de 2.048 valores que se anade una sola vez, en la capa 11 del decodificador y en el token de inicio de respuesta, a la representacion de un borrador generado en modo "thinking-off" del modelo base Qwen3-1.7B en formato MLX (`mlx-community/Qwen3-1.7B-bf16`).

El vector se obtiene de forma cerrada como diferencia de medias entre activaciones de modo thinking-off y thinking-on sobre preguntas dificiles del conjunto de entrenamiento de GSM8K. El metodo SAND decodifica dos borradores thinking-off (uno normal y otro con el nudge), responde directamente si ambos coinciden y, si discrepan o no hay respuesta extraible, recurre a una fila thinking-on. No requiere entrenamiento por gradiente ni modificacion de pesos.

Su relevancia es practica: permitir que un modelo hibrido de razonamiento decida *cuando* pensar sin reentrenar, reduciendo el coste de tokens. En las cifras del articulo, SAND mantiene precision cercana al modo thinking-on con una fraccion de los tokens: 89,7% en GSM8K con el 59% de tokens, y 90,1% en MATH-500 niveles 1-4 con el 71% de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de steering (steering vector) para Qwen3-1.7B; no es un modelo de red neuronal |
| Parametros totales | No aplica: vector de 2.048 valores float32 (repo de 0,0 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible; el artefacto es un vector float32 en `nudge.npz` |
| Idiomas soportados | No disponibles (no declarados) |
| Licencia | EPL-2.0; el modelo base conserva su propia licencia |
| Formato de pesos | `nudge.npz` (NumPy, vector float32) + `manifest.json` (formato `sand-nudge/1`) |

## Arquitectura y entrenamiento

El repo no contiene pesos de una red neuronal, sino los artefactos de un metodo de *activation steering* llamado SAND (Steerable Activation Nudge Decoding). El nudge es la diferencia de medias entre las activaciones thinking-on y thinking-off, calculada sobre un pequeno conjunto de preguntas dificiles de GSM8K, en la salida de la capa 11 del decodificador. Se aplica como `h_L <- h_L + alpha * vector` con `L = 11` y `alpha = 1` (vector crudo), una unica vez, en el token de inicio de respuesta del borrador con nudge.

El nudge se ajusto con preguntas de entrenamiento de GSM8K y se selecciono con preguntas de validacion de GSM8K; nada se ajusto ni selecciono con MATH-500. No hay entrenamiento por gradiente, RLHF ni DPO: el metodo es de forma cerrada. El `manifest.json` registra modelo, checkpoint, capa, fuerza, alpha y el hash del vector (`vec_sha`), que el paquete verifica al cargar. La procedencia es el modelo base `mlx-community/Qwen3-1.7B-bf16`.

## Capacidades

- Razonamiento matematico de apoyo: el nudge fuerza el umbral de paso a un razonamiento largo en los borradores thinking-off, aprovechando la precision del modo thinking-on.
- Decodificacion hibrida think/off: el metodo combina borradores thinking-off (con y sin nudge) con una fila thinking-on cuando discrepan.
- Ahorro de tokens: en el articulo reduce el gasto de tokens frente a thinking-on manteniendo precision.
- Generacion de texto en texto a traves del modelo base Qwen3-1.7B.
- Soporte multilingue: no declarado en el artefacto; depende del modelo base.
- Tool calling, agentes y vision: no disponibles en la informacion proporcionada.
- Uso como vector reutilizable: puede aplicarse en las demos `sand-chat`, `sand-test` y `sand-eval-math500`.

## Casos de uso

- Evaluacion controlada de razonamiento matematico en GSM8K: aplicar el nudge con `sand-test --method sand` para reproducir las filas QuickSAND del articulo y comparar think-on frente a think-off.
- Evaluacion en MATH-500 niveles 1-4: usar `sand-eval-math500 --levels 1,2,3,4 --nudge-from-hub` para medir precision y tokens en una ejecucion reproducible.
- Servicio en Apple Silicon: integrar `sand-chat --model qwen3-1.7b --nudge-from-hub` en una maquina M2 Pro de 16 GB para respuestas de matematicas con coste de tokens contenido.
- Prototipo de investigacion en activation steering: reutilizar `nudge.npz` y `manifest.json` como referencia de como construir nudges de forma cerrada sin entrenamiento, por ejemplo para generar un nudge equivalente en otro checkpoint.
- Control de presupuesto de inferencia en produccion: usar la estrategia SAND para decidir cuando lanzar una fila thinking-on solo cuando los borradores thinking-off discrepan, evitando decodificaciones largas innecesarias.
- Banco de pruebas de reproducibilidad: verificar `vec_sha` al cargar para garantizar que los resultados de evaluacion corresponden exactamente al vector publicado.

## Benchmarks y rendimiento

Resultados del articulo (una semilla, Apple M2 Pro con 16 GB). La columna SAND corresponde a la ejecucion de decodificacion completa del articulo; los runs QuickSAND usan el mismo nudge.

| Benchmark | Thinking-off | Thinking-on | SAND | Tokens SAND vs thinking-on |
|---|---|---|---|---|
| GSM8K test (300 preguntas) | 83,0% | 90,7% | 89,7% | 1.336 vs 2.269 (59%) |
| MATH-500 niveles 1-4 (213 preguntas) | 77,5% | 89,7% | 90,1% | 2.817 vs 3.955 (71%) |

Las cifras del usuario pueden diferir ligeramente por empates cercanos en la decodificacion. El autor declara QuickSAND de 91,0% en GSM8K y 88,7% en MATH-500 niveles 1-4.

## Requisitos de hardware

- Inferencia documentada en Apple M2 Pro con 16 GB unificados, sobre el modelo base MLX `mlx-community/Qwen3-1.7B-bf16`.
- El nudge en si no anade coste: 2.048 valores float32 (8 KB), aplicado una vez por borrador en la capa 11.
- VRAM estimada: no verificada en la informacion disponible; depende del modelo base en formato bf16 MLX (recomendado delegar en una fuente que la cuantifique); no se publica en la model card.
- GPU recomendadas: Apple Silicon (las instrucciones de instalacion y los comandos son especificos de MLX); no se declara soporte CUDA.
- Despliegue: paquete Python `sand-steer[mlx,ui]` desde `git+https://github.com/johnhalloran321/sand-steer`; comandos `sand-chat`, `sand-test` y `sand-eval-math500`; descarga del artefacto con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el articulo solo informa del numero medio de tokens generados por pregunta.

## Comparativa con modelos similares

No se proporciona comparativa con otros nudges ni con modelos de steering en la informacion disponible; la coleccion `sand-steer/sand-nudges` agrupa otros nudges del mismo autor. Frente al modelo base sin nudge, el artefacto ofrece el mecanismo de ahorro descrito en la tabla de benchmarks.

| Artefacto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sand-steer/qwen3-1.7b-sand-nudge | Vector de 2.048 valores float32 | Depende del base | EPL-2.0 | HF, MLX |
| Qwen3-1.7B (base) | No disponible | No disponible | Licencia propia del base | HF |
| Otros nudges de sand-steer/sand-nudges | No disponibles | Depende del base | No disponible | Coleccion HF |

## Limitaciones y advertencias

- No es un modelo autonomo: es un vector que solo funciona junto al checkpoint `mlx-community/Qwen3-1.7B-bf16` en MLX; su uso fuera de Apple Silicon no esta documentado.
- Dependencia de la capa y del token exacto: el nudge se aplica en la capa 11 y en el token de inicio de respuesta con `alpha = 1`; cambiarlos altera su efecto.
- Riesgo de alucinacion: no se documenta en la informacion disponible; el metodo no lo elimina, solo controla el modo de razonamiento.
- Ajuste y seleccion solo con GSM8K: no esta validado en MATH-500, por lo que el rendimiento fuera de esa distribucion es incierto.
- Variabilidad de decodificacion: el propio autor advierte de diferencias ligeras en el numero de aciertos por empates cercanos.
- Licencia EPL-2.0 para el artefacto y licencia separada del modelo base; revisar ambas antes de uso comercial.
- Datos abiertos: sin datos de sesgos, idiomas ni cuantizaciones declaradas.
- Artefacto recien creado (diciembre de 2026), con 0 descargas y 1 like; adopcion comunitaria nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sand-steer/qwen3-1.7b-sand-nudge
- Modelo base: https://huggingface.co/mlx-community/Qwen3-1.7B-bf16
- Paper: https://arxiv.org/abs/2612.35187
- Codigo: https://github.com/johnhalloran321/sand-steer
- Coleccion de nudges: https://huggingface.co/collections/sand-steer/sand-nudges
- Dataset: https://huggingface.co/datasets/openai/gsm8k
