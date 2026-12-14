# Nik6/myna-1

## Resumen

Myna 1 es un adaptador LoRA de tipo PEFT publicado por Nik6 (equipo liderado por @Nik-Horner) para la competición White Circle Halo, en la pista `ft-hf`. Se construye sobre el modelo base Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros, y su función no es la generación de lenguaje general, sino la reconstrucción de secuencias de montaje (kitting) a partir de una demostración estructurada. El adaptador actualiza únicamente las proyecciones query y value de las capas 14 a 27, con rango 8.

El modelo resuelve un problema muy acotado: dado un menú de letras que representan piezas, el planificador emite una sola letra como siguiente acción (de A a E para piezas, F para detenerse). No mantiene memoria de objetos ni interpreta observaciones por sí mismo; requiere software externo que gestione la memoria, traduzca la orden y verifique la ejecución. Su relevancia radica en demostrar que un modelo de 0,6B con un ajuste fino muy dirigido puede pasar de 0 a 103 pares completados correctamente sobre 120 layouts emparejados, y de 0 a 216 de 240 trabajos en una simulación basada en cámara sobre un Apple M5 Pro.

La publicación es de tipo investigación y benchmarking offline: no hay garantías de seguridad en el mundo real ni transferencia verificada a otra encarnación robótica. Licencia Apache 2.0 heredada de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B) con adaptador LoRA sobre proyecciones query y value (capas 14-27, rango 8) |
| Parámetros totales | 0,6 mil millones (modelo base); adaptador LoRA de rango 8, número exacto de parámetros no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no especificada en la model card) |
| Tipos de cuantización | no disponible (el ejemplo oficial usa float32 en CPU) |
| Idiomas soportados | no disponible (el modelo emite letras de un menú, no texto libre multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `parent.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer denso. El ajuste es un LoRA de rango 8 restringido a las proyecciones query y value de las capas 14 a 27; las capas inferiores del adaptador conservan los valores del padre suministrado. La salida se restringe a un conjunto de letras (A a J en entrenamiento; A a F en evaluación, con F como parada), y la supervisión se aplica solo al primer token del asistente mediante entropía cruzada limitada a ese menú.

El entrenamiento se realizó con la imagen Halo Hopper 1.3.0 en una NVIDIA H100. El padre suministrado incluía 5.632 actualizaciones de Myna tras entrenamiento previo de estación. Una continuación fresca ejecutó 2.048 actualizaciones a tasa 0,000055 y reinició el optimizador para una etapa de 1.024 actualizaciones a 0,000015; se seleccionaron las primeras 512 actualizaciones de esa etapa, sumando 8.192 actualizaciones acumuladas de Myna. Batch size 8 y semilla 42. Cada paso del horario completo incluye seis ejemplos de kitting y dos del pool de replay; los ejemplos de instrucción anteriores se repiten por diseño. No se menciona RLHF ni DPO.

## Capacidades

- Predicción de la siguiente acción de montaje: elige una letra de un menú cerrado (A-E para piezas, F para parada) dado un estado textual del trabajo.
- Reconstrucción de secuencias de kitting a partir de una demostración estructurada.
- Predicción de correspondencia entre estanterías de enseñanza y estanterías en vivo (parte del sistema puntuado, no del ejemplo mínimo).
- Predicción de socket y rotación tras cada recogida, según describe la model card.
- Salida restringida y determinista vía argmax sobre logits de letras del menú.
- No soporta tool calling, function calling ni razonamiento multi-paso autónomo más allá de la secuencia de letras.
- No tiene capacidades de visión, audio ni modo thinking (el ejemplo desactiva thinking explícitamente).
- Multilingüismo no demostrado; la interfaz de preguntas internas está en inglés y el reencuadre de las preguntas degrada fuertemente el rendimiento.

## Casos de uso

- Benchmarking de planificadores de montaje en simulación: usar el adaptador para evaluar la reconstrucción de secuencias de kitting sobre los 120 layouts emparejados y comparar contra la regla de posición independiente, que obtiene 240/240.
- Investigación en ajuste fino de modelos pequeños para robótica: servir como referencia reproducible de cómo un LoRA de rango 8 sobre Qwen3-0.6B pasa de 0 a 103 pares correctos con 8.192 actualizaciones.
- Estudio de sensibilidad a la interfaz: medir la caída de rendimiento al reformular las preguntas internas (de 210 a 54 trabajos completados) para diseñar prompts robustos en sistemas de planificación.
- Componente de un pipeline de control con memoria externa: integrar el adaptador como selector de siguiente pieza dentro de un controlador que mantenga el estado de objetos, detecte tags fiduciales y verifique la ejecución.
- Evaluación de robustez ante intervenciones fuera de orden: la mitad de los trabajos incluyen una intervención desordenada, útil para probar la recuperación del sistema ante eventos no previstos.
- Reproducción de resultados en hardware de consumo: el ejemplo oficial corre en CPU con Transformers, PyTorch y PEFT en float32, lo que permite validar una decisión sin GPU.
- Docencia y divulgación sobre límites de los LLM en robótica: ilustrar con datos concretos (0/240 sin demostración, 112/240 con colocación oculta) qué información necesita realmente el planificador.

## Benchmarks y rendimiento

Resultados publicados en la model card (sistema puntuado estricto: cada recogida, socket, giro y parada debe ser correcta):

| Sistema | Trabajos completados / 240 | Ambos procedimientos / 120 |
|---|---:|---:|
| Qwen3-0.6B sin ajustar | 0 | 0 |
| Padre suministrado | 0 | 0 |
| Myna 1, interfaz fija | 210 | 103 |
| Myna 1, redacción distinta | 54 | 13 |
| Myna 1, sin demostración | 0 | 0 |
| Myna 1, colocación del operador oculta | 112 | 56 |
| Regla de posición independiente | 240 | 120 |

En la simulación basada en cámara sobre Apple M5 Pro, el adaptador completó 216 de 240 trabajos, con 21 movimientos rechazados y tres paradas incorrectas.

## Requisitos de hardware

- Inferencia en CPU viable: el ejemplo oficial usa float32 con Transformers y PEFT; no requiere GPU.
- VRAM estimada para GPU: no disponible en la información; por el tamaño del modelo base (0,6B) y el adaptador LoRA, cabría en GPUs de consumo, pero no se aportan cifras.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una NVIDIA H100.
- Despliegue: Transformers + PEFT (merge_and_unload), PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación de cámara se ejecutó en un Apple M5 Pro sin cifras de latencia.
- Nota: el adaptador debe aplicarse directamente sobre Qwen; apilar `adapter_model.safetensors` y `parent.safetensors` produce pesos incorrectos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Myna 1 (este) | 0,6B + LoRA rango 8 | no disponible | 210/240 trabajos, 103/120 pares | Apache 2.0 | Hugging Face |
| Qwen3-0.6B sin ajustar | 0,6B | no disponible | 0/240 trabajos | Apache 2.0 | Hugging Face |
| Padre suministrado (adaptador previo) | 0,6B + LoRA | no disponible | 0/240 trabajos | Apache 2.0 | Incluido en el repo |
| Regla de posición independiente (no es un modelo) | no aplica | no aplica | 240/240 trabajos | no aplica | Código en el repo |

No se dispone de comparación con otros adaptadores o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación en simulación y benchmarking offline; no hay seguridad demostrada en el mundo real.
- Requiere un controlador separado y comprobaciones de seguridad para el movimiento; el planificador no controla la cinemática.
- Puede unir dos piezas a una misma ubicación, proponer un objetivo ocupado o detenerse antes de tiempo.
- En la evaluación con cámara produjo 21 movimientos rechazados y tres paradas incorrectas.
- Sin transferencia verificada a otra encarnación robótica.
- No hay garantía de lenguaje general: es un especialista en un menú cerrado de letras.
- Alta sensibilidad a la formulación: reformular las preguntas internas reduce de 210 a 54 trabajos completados.
- Depende de la demostración: sin demostración, el rendimiento cae a 0/240.
- Asume una convención conocida de estantería por posición y cuatro o cinco etiquetas distintas en entrenamiento (cinco en evaluación).
- Para la convención exacta conocida, una regla de posición directa es más fuerte (240/240 frente a 210/240).
- Los números del estudio LIBERO mencionados en el writeup corresponden a un planificador anterior con otro hash y no miden esta versión.
- Licencia Apache 2.0 para el modelo base; consultar la ficha del dataset para términos específicos de las fuentes y la atribución a los autores de los datos de robótica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nik6/myna-1
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Writeup y vídeo (Space): https://huggingface.co/spaces/Nik6/myna-1
- Dataset e inputs: https://huggingface.co/datasets/Nik6/myna-1-data
- Código y registros: https://github.com/Nik-Horner/halo/tree/codex/myna-1-ft-hf/competition/myna
