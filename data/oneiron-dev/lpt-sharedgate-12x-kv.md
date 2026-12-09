# oneiron-dev/lpt-sharedgate-12x-kv

## Resumen

LPT + SharedGate es un checkpoint de investigación publicado por oneiron-dev que implementa un transformer causal con RoPE de tipo "looped" (recurrente en profundidad) orientado a experimentos de eficiencia de caché KV. La innovación central consiste en congelar la caché KV global en la primera pasada (pass-one frozen) y reutilizarla en todas las pasadas posteriores de inferencia, eliminando el crecimiento lineal de memoria que normalmente experimenta un transformer con bucles. Para evitar la deriva de representación que sufre el LPT simple al extrapolar más allá de la profundidad de entrenamiento, se añade una única puerta compartida de rango 32 (`InklingSharedGate`) que reancla el estado oculto recurrente a la representación del preludio.

El modelo es deliberadamente pequeño y sintético: `d_model=128`, cuatro cabezas de atención, vocabulario de 49 tokens y entrenamiento sobre grafos de pointer-chasing de 40 nodos. No es un modelo de lenguaje natural ni un asistente conversacional; es un banco de pruebas algorítmico para estudiar si la compresión de caché KV por congelación en la primera pasada es viable sin degradar el razonamiento multi-salto. Se distribuyen cinco checkpoints (cinco semillas) bajo licencia Apache-2.0 junto con el código de modelo y de tarea.

Su relevancia actual es metodológica: cuantifica con intervalos de bootstrap pareados la ganancia de la puerta compartida frente a LPT simple, KV por pasada y un baseline profundo no atado, y demuestra equivalencia numérica entre caché KV secuencial y paralela (diferencia máxima de logits de 9,54e-07). Es material de referencia para quien investigue inferencia recurrente con memoria acotada, no un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, looped/recurrente en profundidad, con puerta compartida de rango 32 (`InklingSharedGate`) |
| Parametros totales | no disponible (d_model=128, 4 cabezas de atención; el conteo exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante local más caché KV global congelada en la primera pasada) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en coma flotante; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (vocabulario sintético de 49 tokens; no es un modelo multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (`ckpt-lpt_pass1_sharedgate_varloop-s0.pt` a `s4.pt`), más `config.json` y `metrics.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal pequeño con embeddings rotatorios (RoPE) que comparte un bloque recurrente aplicado varias veces en profundidad ("passes"). La atención combina una ventana deslizante local sobre el estado oculto en evolución con una caché KV global que se escribe únicamente en la primera pasada y se reutiliza en las siguientes. La puerta `InklingSharedGate` es una proyección de rango 32, compartida entre pasadas, que resetea parcialmente el estado recurrente hacia la representación del preludio, impidiendo la deriva cuando el número de pasadas en test supera el visto en entrenamiento. No se añade almacenamiento KV por pasada.

El entrenamiento se realizó sobre grafos sintéticos de pointer-chasing de 40 nodos ("twin-cycle"), con profundidades variables de uno a cinco pasadas y consultas de dos a cuatro saltos. La evaluación es zero-shot y fuera de distribución: cinco a doce saltos con doce pasadas, subconjunto profundo de nueve a doce saltos con doce pasadas, y profundidad extrema de trece a quince saltos con quince pasadas. Se entrenaron cinco semillas independientes por brazo. No se documenta el número de tokens de entrenamiento, la composición del dataset más allá de la descripción del generador, ni si hubo RLHF o DPO (no aplica en un modelo algorítmico de este tipo).

## Capacidades

- Resolución de tareas algorítmicas de pointer-chasing multi-salto sobre grafos sintéticos de 40 nodos.
- Extrapolación en profundidad de razonamiento: mantiene precisión fuera de distribución hasta quince saltos con doce a quince pasadas.
- Reutilización de caché KV global congelada en la primera pasada, con memoria constante independiente del número de pasadas.
- Equivalencia numérica entre ejecución secuencial y paralela de la caché KV (diferencia máxima de logits 9,54e-07).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en lenguaje natural.
- No tiene capacidades multilingües ni de visión, audio o modalidad alguna distinta de tokens discretos sintéticos.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Investigación en compresión de caché KV: servir como referencia reproducible para medir cuánto se puede reducir la memoria de inferencia en transformers recurrentes congelando la caché global en la primera pasada, usando los cinco checkpoints y `metrics.json` como línea base.
- Estudio de extrapolación en profundidad: evaluar técnicas de anclaje de estado (como la puerta de rango 32) frente a LPT simple y KV por pasada en regímenes fuera de distribución, con intervalos de bootstrap pareados ya calculados.
- Validación de kernels de atención: comprobar la equivalencia secuencial/paralela de la caché KV con el umbral de 9,54e-07 como test de regresión al implementar kernels propios.
- Docencia en arquitecturas recurrentes: ilustrar con un modelo de 128 dimensiones y vocabulario de 49 tokens cómo funciona un transformer looped con memoria acotada, sin requerir hardware especializado.
- Diseño de tareas sintéticas de razonamiento: reutilizar `world_lpt_panel.py` para generar paneles de pointer-chasing con profundidades controladas y comparar estrategias de memoria entre arquitecturas.
- Reproducción de experimentos con múltiples semillas: los cinco checkpoints permiten replicar el spread entre semillas (por ejemplo, 0,6950 a 0,9750 en precisión OOD para LPT + SharedGate) y estimar varianza experimental.

## Benchmarks y rendimiento

Resultados zero-shot sobre el panel sellado `lpt_sharedgate_p15_v1.jsonl` (run `LP-039c-eval-lpt-sharedgate`), cinco semillas por brazo. ID = en distribución; OOD = cinco a doce saltos con doce pasadas; Deep OOD = nueve a doce saltos con doce pasadas; Extreme OOD = trece a quince saltos con quince pasadas.

| Brazo | Politica de KV global | ID Acc | OOD Acc | Deep OOD Acc | Extreme OOD Acc |
|---|---|---:|---:|---:|---:|
| LPT + SharedGate (este repo) | Congelada en pass-one | 0,9940 | 0,8725 | 0,8210 | 0,7280 |
| LPT simple | Congelada en pass-one | 0,9993 | 0,4085 | 0,1410 | 0,0360 |
| KV por pasada | Separada por pasada | 1,0000 | 0,1060 | 0,0400 | 0,0267 |
| Baseline profundo no atado con supervisión profunda | Separada por capa | 0,9560 | 0,0425 | 0,0320 | 0,0307 |

Contrastes pareados (diferencia de precisión OOD, intervalo de bootstrap pareado):

| Comparacion | Delta | Intervalo |
|---|---:|---|
| LPT + SharedGate − LPT simple | 0,4640 | [0,4325, 0,4970] |
| LPT + SharedGate − KV por pasada | 0,7665 | [0,7430, 0,7895] |
| LPT + SharedGate − baseline no atado | 0,8300 | [0,8120, 0,8490] |

Dispersión entre semillas (OOD): LPT + SharedGate 0,6950 / 0,9350 / 0,9750 / 0,9250 / 0,8325; LPT simple 0,5425 / 0,5500 / 0,1575 / 0,3900 / 0,4025; KV por pasada 0,1200 / 0,0550 / 0,1325 / 0,1550 / 0,0675; baseline no atado 0,0625 / 0,0200 / 0,0125 / 0,0300 / 0,0875.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con `d_model=128` y cuatro cabezas, el modelo cabe holgadamente en cualquier GPU consumer, aunque el tamaño exacto del checkpoint no se publica (repo de 0,0 GB).
- GPU recomendadas: cualquier GPU con soporte PyTorch, incluida CPU; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060 en adelante) e incluso en CPU para las pruebas descritas.
- Opciones de despliegue: PyTorch nativo cargando los `.pt` con `torch.load(..., weights_only=True)`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPT + SharedGate (este repo) | no disponible (d_model=128) | no disponible | KV global congelada en pass-one + puerta rango 32 | Apache-2.0 | Hugging Face, 5 checkpoints |
| LPT simple (brazo del mismo paper) | no disponible (d_model=128) | no disponible | KV global congelada en pass-one, sin puerta | no disponible | Referencia en la model card |
| KV por pasada (brazo del mismo paper) | no disponible (d_model=128) | no disponible | KV separada por pasada | no disponible | Referencia en la model card |
| Baseline profundo no atado (brazo del mismo paper) | no disponible (ocho capas) | no disponible | KV separada por capa | no disponible | Referencia en la model card |

No se identifican en la información proporcionada modelos públicos comparables de terceros en la misma categoría (transformers looped con compresión de caché KV para tareas algorítmicas sintéticas).

## Limitaciones y advertencias

- No es un modelo de lenguaje natural: el vocabulario es de 49 tokens y el dominio se limita a grafos sintéticos de pointer-chasing de 40 nodos.
- La caché KV congelada en la primera pasada funciona para pointer-chasing serial desde un prompt de grafo fijo; tareas que requieran intercambio de estado global entre pasadas intermedias (como pointer doubling paralelo) siguen necesitando KV por pasada o un canal de memoria compacto entre pasadas.
- Las métricas reportadas miden solo la posición de consulta serial multi-salto (`POS_SERIAL`) y comprobaciones de copia de un salto; las posiciones de sonda de uso de memoria auxiliar quedan cerca del azar en esta tarea.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo puede producir predicciones incorrectas en profundidades superiores a quince saltos o en topologías de grafo distintas de las de entrenamiento.
- Sesgos conocidos: no documentados; el dataset es sintético y controlado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no tiene utilidad comercial directa por su naturaleza de banco de pruebas.
- Los datos de sesiones de investigación del agente pueden licenciarse por separado (contacto: contact@oneiron.dev), lo que conviene verificar antes de reutilizar el material experimental.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/lpt-sharedgate-12x-kv
- Contacto del autor para licenciamiento de sesiones: contact@oneiron.dev
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
