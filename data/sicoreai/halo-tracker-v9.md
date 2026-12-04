# SicoreAI/halo-tracker-v9

## Resumen

HALO-v9 tracker es una política neuronal de robótica de manipulación publicada por SicoreAI Technologies bajo licencia MIT. Se trata de un modelo de imitación (behaviour cloning) de tan solo 0,4 millones de parámetros, exportado a ONNX, que actúa como el componente seguidor (follower) de la pila HALO: un planificador o un plan experto grabado aporta el lookahead del plan y el tracker lo ejecuta tick a tick, convirtiendo el estado articular, el estado del gripper, el objetivo y el lookahead del plan junto con la profundidad de muñeca en consignas articulares absolutas a 30 Hz.

El modelo es relevante porque demuestra que una política de manipulación extremadamente compacta (399 KB en su grafo ONNX de despliegue) puede alcanzar errores de seguimiento muy bajos cuando se entrena sobre un corpus consistente y se evalúa sobre la misma distribución de datos que replayed la pila de despliegue. La interfaz de observación/acción es idéntica a la de v8 (contrato-v5), por lo que v9 es un modelo reentrenado y no un cambio de interfaz, lo que facilita la sustitución directa en pipelines existentes.

No es un modelo de lenguaje ni un modelo multimodal general: es un ejecutor de planes específico para manipulación robótica en simulación, con seis habilidades, 22 objetos y 15 presets de apariencia. Su ámbito de aplicación es la investigación en simulación y el despliegue en bucle cerrado con un planificador a 30 Hz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal de imitación (behaviour cloning) exportada a ONNX; arquitectura interna no detallada en la model card |
| Parámetros totales | 0,4 M (aproximadamente) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación fija: `obs_vec` de 69 valores y `wrist_depth` de 1×120×160 |
| Tipos de cuantización | No disponible (se publica el grafo ONNX en float32 y los pesos PyTorch) |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT (Copyright 2026 SicoreAI Technologies) |
| Formato de pesos | ONNX (`tracker.onnx`, 399 KB) y PyTorch (`tracker_best.pt`, 400 KB); estadísticas en `norm_stats.json` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (capas, tipo de bloques, mecanismo de atención o convolución). Lo que sí se especifica es el contrato de entrada y salida: una entrada `obs_vec` de 69 valores float32 que codifica el estado articular, el gripper, el objetivo y el lookahead del plan (contrato-v5), y una entrada `wrist_depth` de forma [1,120,160] en metros, donde los ceros se interpretan como 2,5 m dentro del grafo. La salida es un vector `action` de 8 valores (7 articulaciones del brazo más gripper) que representa consignas articulares absolutas a 30 Hz. La normalización y la transformación de profundidad están integradas dentro del grafo ONNX de despliegue.

El entrenamiento se realizó por behaviour cloning con pérdida MSE sobre planes expertos. El corpus es el conjunto de episodios exitosos v9: 5.476 episodios (4.736 de entrenamiento y 740 de validación), seis habilidades, 22 objetos y 15 presets de apariencia, de los cuales dos se mantuvieron fuera del entrenamiento. Se entrenaron 150 épocas con batch 512 por rango en 4 rangos (global 2.048) y una tasa de aprendizaje de 1,2e-3. La mejor validación alcanzó un MSE normalizado de 0,002307 y el L1 bruto en la última época fue de 0,00239. No se menciona RLHF, DPO ni decodificación especulativa; la innovación destacable es la compacidad extrema del modelo y la integración de la normalización y la transformación de profundidad dentro del grafo ONNX.

## Capacidades

- Seguimiento de planes de manipulación: convierte un lookahead de plan y la profundidad de muñeca en consignas articulares absolutas a 30 Hz.
- Ejecución en bucle cerrado con un planificador externo o con planes expertos grabados.
- Seis habilidades de manipulación: `put_in_container`, `put_on_mat`, `stack_on`, `take_off_mat`, `take_out_container` y `unstack_from`.
- Generalización a 22 objetos y 15 presets de apariencia, con dos presets mantenidos fuera del entrenamiento.
- Inferencia determinista y compatible con ONNX Runtime; invariancia de batch verificada (delta de 1,19e-07).
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión general, audio ni modo de razonamiento. La profundidad de muñeca es la única entrada visual.

## Casos de uso

- Investigación en imitación robótica: servir como referencia de política compacta para comparar técnicas de behaviour cloning y de destilación de planes en entornos simulados.
- Ejecución de planes expertos grabados: reproducir trayectorias de demostración tick a tick en simulación para validar la pila HALO antes de entrenar un planificador propio.
- Bucle cerrado con planificador: integrar el tracker como follower de un planificador que genere lookahead de plan, ejecutando consignas articulares a 30 Hz dentro de un simulador de manipulación.
- Evaluación de robustez a apariencia: aprovechar los dos presets de apariencia mantenidos fuera del entrenamiento para medir la generalización del seguimiento ante cambios visuales.
- Benchmark de exportación ONNX: usar el modelo como caso de prueba de invariancia de batch y de reproducibilidad de inferencia en ONNX Runtime, dado el delta medido de 1,19e-07.
- Prototipado de bajo coste: al ocupar 399 KB, el grafo puede desplegarse en entornos con restricciones severas de memoria o en pipelines de CI que necesiten ejecutar episodios de humo (smoke tests) de forma rápida.
- Docencia y divulgación: ejemplo didáctico de contrato de observación/acción fijo (contrato-v5) y de integración de normalización dentro del grafo de despliegue.

## Benchmarks y rendimiento

La model card reporta una evaluación en simulación sobre 120 episodios de validación mantenidos fuera del entrenamiento (52.260 fotogramas), comparando con el tracker v8 a través de la exportación ONNX:

| Métrica | Tracker v8 | HALO-v9 tracker |
|---|---|---|
| L1 medio (rad) | 0,02714 | 0,00302 (9,0 veces menor) |
| Episodios ganados | 0 / 120 | 120 / 120 |
| Delta de invariancia de batch ONNX | — | 1,19e-07 |
| Episodio de humo ONNX | — | `put_in_container`, superado |

L1 por habilidad: `put_in_container` 0,00279, `put_on_mat` 0,00243, `stack_on` 0,00247, `take_off_mat` 0,00384, `take_out_container` 0,00345, `unstack_from` 0,00272.

El autor advierte que parte de la diferencia de 9 veces refleja un cambio de dominio: v8 se entrenó con el corpus v8 y se evalúa sobre episodios v9-val que nunca vio. El dato relevante para despliegue es que, sobre los datos exactos que reproduce la pila v9, este tracker gana todos los episodios. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32; el grafo ONNX ocupa 399 KB y los pesos PyTorch 400 KB, por lo que el consumo dominado por el modelo es mínimo y el grueso corresponde a los buffers de entrada (profundidad 1×120×160 en float32, aproximadamente 77 KB por muestra).
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime, incluidas GTX 1650, RTX 3050, RTX 4090, A100 y H100; el modelo no requiere aceleradores de gama alta.
- Cabe en cualquier GPU de consumo e incluso en CPU, dado su tamaño reducido.
- Opciones de despliegue: ONNX Runtime (vía `tracker_example.py`), con posibilidad de exportación desde los pesos PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no se publican cifras de latencia ni de throughput; el modelo está diseñado para operar a 30 Hz en bucle cerrado, pero no se aportan mediciones de tiempo por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HALO-v9 tracker (SicoreAI) | 0,4 M | `obs_vec` 69 + profundidad 1×120×160 | L1 0,00302 rad en 120 episodios v9-val | MIT | Hugging Face, ONNX y PyTorch |
| HALO-v8 tracker (SicoreAI) | No disponible | Contrato-v5 idéntico | L1 0,02714 rad en los mismos 120 episodios | No disponible | Referenciado en la model card, no enlazado |
| Otros modelos de manipulación por imitación | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de terceros en la documentación proporcionada; la única comparación directa es con el tracker v8 de la misma familia.

## Limitaciones y advertencias

- Validado únicamente en simulación: no se ha validado en hardware real y no ofrece garantías de seguridad.
- Requiere el layout exacto de observación del contrato-v5 y la transformación de profundidad de muñeca descrita; cualquier desviación en el formato de entrada invalida el modelo.
- Depende de un planificador o de un plan experto que aporte el lookahead; no genera planes por sí mismo.
- El corpus de entrenamiento cubre seis habilidades, 22 objetos y 15 presets de apariencia; la generalización fuera de esa distribución no está caracterizada.
- La comparación con v8 está sesgada por cambio de dominio, tal como reconoce el autor; no debe interpretarse como una mejora de 9 veces en condiciones equivalentes.
- No se detallan sesgos conocidos ni tasas de alucinación (no aplica en el sentido lingüístico), pero sí existe riesgo de acumulación de error en bucle cerrado a lo largo de episodios largos.
- La licencia MIT cubre los pesos publicados y el código de ejemplo, pero no los activos de simulación no publicados con los que se entrenó el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicoreAI/halo-tracker-v9
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
