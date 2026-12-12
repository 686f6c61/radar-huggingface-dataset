# oneiron-dev/lpt-sharedgate-12x-kv

## Resumen

LPT + SharedGate es un checkpoint de investigación en PyTorch que implementa un transformer causal con RoPE de tipo "looped" (recurrente en profundidad), diseñado para estudiar la compresión de la caché KV en modelos con múltiples pasadas en tiempo de inferencia. Lo publica el usuario `oneiron-dev` bajo licencia Apache 2.0. Su innovación principal es congelar la caché KV global en la primera pasada y reutilizarla en todas las pasadas posteriores, eliminando el crecimiento lineal de memoria que normalmente supone ejecutar un transformer recurrente durante N pasadas.

El modelo no es un modelo de lenguaje de propósito general: es un banco de pruebas sintético y algorítmico. Tiene `d_model=128`, cuatro cabezas de atención y un vocabulario de solo 49 tokens, entrenado sobre grafos sintéticos de "twin-cycle pointer chasing" de 40 nodos. Su relevancia es metodológica: demuestra que una única caché KV global congelada en la primera pasada, combinada con una compuerta compartida de rango 32 (`InklingSharedGate`), mantiene el estado recurrente anclado a la representación del preludio y mejora drásticamente la generalización fuera de distribución (OOD) frente a alternativas.

El resultado central es que, entrenando solo con profundidades de dos a cuatro saltos, el modelo alcanza una precisión OOD de 0,8725 a doce pasadas, frente a 0,4085 de un LPT simple, 0,1060 de una variante con KV por pasada y 0,0425 de un baseline profundo con supervisión intermedia y capas no atadas. Todo ello con una única caché KV global, independientemente del número de pasadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, bloque "looped" recurrente en profundidad (LPT) con compuerta compartida `InklingSharedGate` de rango 32 |
| Parametros totales | no disponible (d_model=128, 4 cabezas de atención; el número exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante local sobre el estado oculto; longitud exacta no especificada) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch float, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; vocabulario sintético de 49 tokens) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, `state_dict` cargado con `torch.load` y `weights_only=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal pequeño con embeddings rotatorios (RoPE) organizado como un bloque recurrente: el mismo bloque se aplica repetidamente en profundidad, de modo que el número de pasadas en tiempo de inferencia (`n_passes`) es un hiperparámetro ajustable. La atención se divide en dos componentes: una atención global cuyas claves y valores se escriben una sola vez en la primera pasada y se congelan, y una atención local de ventana deslizante que opera sobre el estado oculto en evolución. La compuerta `InklingSharedGate` es una transformación compartida de rango 32 que reinicia el estado recurrente hacia la representación del preludio en cada pasada, actuando como ancla sin almacenar KV adicional por pasada.

El entrenamiento se realizó sobre grafos sintéticos de twin-cycle pointer chasing de 40 nodos, con profundidades variables de uno a cinco pasadas (entrenamiento efectivo en dos a cuatro saltos). Se publican cinco checkpoints independientes (semillas s0 a s4). No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de la tarea sintética, ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo algorítmico de este tipo). La innovación técnica destacable es la verificación de equivalencia entre caché KV secuencial y paralela, con una diferencia máxima absoluta de logits de 9,54e-07, lo que valida que la congelación en la primera pasada no introduce discrepancias numéricas relevantes.

## Capacidades

- Razonamiento algorítmico serial multi-salto sobre grafos sintéticos (pointer chasing).
- Ejecución recurrente en profundidad con número de pasadas configurable en tiempo de inferencia (`n_passes`).
- Caché KV global compartida entre pasadas, con memoria constante respecto al número de pasadas.
- Generalización fuera de distribución a profundidades de salto superiores a las vistas en entrenamiento (hasta quince saltos).
- Verificación de copia a un salto (one-hop copy checks).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en lenguaje natural.
- No tiene capacidades multilingües ni de visión, audio o modo "thinking" en el sentido de los LLM; las etiquetas think no aparecen en la model card.

## Casos de uso

- Investigación sobre compresión de caché KV en transformers recurrentes: sirve como referencia reproducible para medir el coste de memoria de distintas políticas de caché (congelada en primera pasada, por pasada, por capa) sobre una tarea controlada.
- Estudio de extrapolación en profundidad: permite analizar cómo generaliza un modelo looped más allá de su profundidad de entrenamiento, con métricas OOD y de profundidad extrema ya publicadas y comparables.
- Desarrollo de mecanismos de anclaje de estado recurrente: la compuerta `InklingSharedGate` de rango 32 es un componente reutilizable para experimentos que necesiten estabilizar estados recurrentes sin añadir memoria por pasada.
- Validación de equivalencia numérica de cachés: el script y los checkpoints permiten reproducir la comprobación secuencial frente a paralela (diferencia de 9,54e-07) en pipelines propios.
- Docencia y divulgación: al ser un modelo pequeño con código autónomo (`models_lpt_panel.py`, `world_lpt_panel.py`), es adecuado para explicar transformers looped, RoPE y gestión de caché en entornos docentes.
- Base para experimentos de memoria entre pasadas: la limitación documentada sobre tareas que requieren intercambio global de estado entre pasadas (como pointer doubling paralelo) marca una línea de investigación concreta para añadir canales de memoria compactos.
- Reproducción de benchmarks sintéticos con múltiples semillas: los cinco checkpoints y `metrics.json` permiten replicar contrastes pareados con bootstrap.

## Benchmarks y rendimiento

Evaluación zero-shot sobre el panel sellado de twin-cycle pointer chasing (`lpt_sharedgate_p15_v1.jsonl`, ejecución `LP-039c-eval-lpt-sharedgate`, cinco semillas por brazo). Entrenamiento solo con dos a cuatro saltos; evaluación OOD de cinco a doce saltos a doce pasadas, subconjunto profundo (nueve a doce saltos) a doce pasadas y profundidad extrema (trece a quince saltos) a quince pasadas.

| Brazo | Politica de KV global | ID Acc | OOD Acc | Deep OOD Acc | Extreme OOD Acc |
|---|---|---:|---:|---:|---:|
| LPT + SharedGate (este repo) | Congelada en primera pasada | 0,9940 | 0,8725 | 0,8210 | 0,7280 |
| Plain LPT | Congelada en primera pasada | 0,9993 | 0,4085 | 0,1410 | 0,0360 |
| Per-loop KV | Separada por pasada | 1,0000 | 0,1060 | 0,0400 | 0,0267 |
| Untied deep-supervised | Separada por capa | 0,9560 | 0,0425 | 0,0320 | 0,0307 |

Contrastes pareados (precisión OOD):

| Comparacion | Delta | Intervalo bootstrap pareado |
|---|---:|---|
| LPT + SharedGate menos Plain LPT | 0,4640 | [0,4325; 0,4970] |
| LPT + SharedGate menos Per-loop KV | 0,7665 | [0,7430; 0,7895] |
| LPT + SharedGate menos Untied deep-supervised | 0,8300 | [0,8120; 0,8490] |

Dispersión por semilla (OOD): LPT + SharedGate `0,6950, 0,9350, 0,9750, 0,9250, 0,8325`; Plain LPT `0,5425, 0,5500, 0,1575, 0,3900, 0,4025`; Per-loop KV `0,1200, 0,0550, 0,1325, 0,1550, 0,0675`; Untied `0,0625, 0,0200, 0,0125, 0,0300, 0,0875`. Equivalencia secuencial frente a paralela de la caché KV: diferencia máxima absoluta de logits de 9,54e-07.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con `d_model=128` y vocabulario de 49 tokens, el modelo y la caché KV caben holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente (por ejemplo, RTX 3060 o superior). No requiere A100 ni H100.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU.
- Opciones de despliegue: PyTorch nativo mediante el código incluido (`models_lpt_panel.py`, `world_lpt_panel.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Politica de KV | OOD Acc (12 pasadas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LPT + SharedGate (este repo) | no disponible (d_model=128) | no disponible | Congelada en primera pasada + compuerta rango 32 | 0,8725 | Apache 2.0 | Hugging Face, 5 checkpoints |
| Plain LPT | no disponible | no disponible | Congelada en primera pasada | 0,4085 | no disponible | Referencia interna del paper/panel |
| Per-loop KV | no disponible | no disponible | Separada por pasada | 0,1060 | no disponible | Referencia interna del paper/panel |
| Untied deep-supervised | no disponible (8 capas) | no disponible | Separada por capa | 0,0425 | no disponible | Referencia interna del paper/panel |

Las tres alternativas son brazos de comparación del mismo estudio, no modelos publicados de forma independiente en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje natural: es un checkpoint sintético y algorítmico con vocabulario de 49 tokens y entrenamiento sobre grafos de 40 nodos. No debe usarse para generación de texto, código ni diálogo.
- La caché KV congelada en la primera pasada funciona bien para pointer chasing serial desde un prompt de grafo fijo, pero las tareas que requieren intercambio global de estado entre pasadas intermedias (por ejemplo, pointer doubling paralelo) siguen necesitando KV por pasada o un canal de memoria compacto entre pasadas.
- Las puntuaciones reportadas miden solo la posición de consulta serial multi-salto (`POS_SERIAL`) y comprobaciones de copia a un salto; las posiciones de sonda de uso de memoria auxiliar quedan cerca del azar en esta tarea.
- Riesgo de alucinación y sesgos: no aplica en el sentido de los LLM, pero el modelo puede producir predicciones incorrectas fuera de su distribución de entrenamiento, como muestran las precisiones OOD de 0,7280 en profundidad extrema.
- No se documentan limitaciones de idioma porque no procesa lenguaje natural.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; no se especifican restricciones adicionales.
- Para producción: no hay pipeline declarado, ni versiones cuantizadas, ni integración con servidores de inferencia estándar; el uso previsto es experimental y de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/lpt-sharedgate-12x-kv
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
