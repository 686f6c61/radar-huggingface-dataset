# summerAIO/Dora-MAX

## Resumen

Dora-MAX es un modelo experimental de generación de texto en japonés e inglés desarrollado por summerAIO, construido sobre el modelo base MiniDora (8.172.068 parámetros). Su propuesta técnica es inusual: combina un transformer pequeño con una arquitectura de "enjambre" de expertos temáticos (mixture-of-experts a nivel de salida), con 10.000 temas especializados y 54 áreas de conocimiento, además de una capa léxica de aproximadamente 13,96 millones de parámetros que opera sobre tokens de un byte UTF-8.

El modelo se ha entrenado en dos fases: primero aprendió una capa de vocabulario libre de 2.457.600 tokens y después recibió un ajuste supervisado (SFT) sobre 22.323 pares de instrucción y respuesta distribuidos en 10.000 temas. Incluye mecanismos de recuperación sobre 117.919 artículos, cabezas especializadas para selección múltiple y problemas aritméticos, y propuestas de llamadas a herramientas (sin ejecución real).

Es relevante ahora como caso de estudio de arquitecturas MoE de salida muy compactas y de entrenamiento SFT íntegramente local sin modelos generadores externos, aunque el propio autor advierte de que se trata de una versión de prueba con desviaciones de tema, repeticiones y errores factuales frecuentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MiniDora (cuerpo de 8.172.068 parámetros) con capa de salida MoE de 10.000 expertos temáticos (rango 8) y capa léxica de ~13,96 M de parámetros |
| Parámetros totales | 586.209.624 (metadatos del Hub) |
| Parámetros activos | 2 a 8 expertos seleccionados por entrada (no se especifica el número exacto de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `tokenizer_config.json` y `modeling_doramax.py` |
| Tokenización | 1 byte UTF-8 por token (el japonés suele ocupar 3 tokens por carácter) |
| Librería | transformers (requiere `trust_remote_code=True`) |
| Tamaño del repositorio | 3,6 GB |

## Arquitectura y entrenamiento

El cuerpo del modelo es MiniDora, con 8.172.068 parámetros. Sobre él se añaden 10.000 expertos temáticos, cada uno con una matriz de rango 8 más sesgo (13.056 valores de actualización por tema), que se reconstruyen y fusionan individualmente en un único `model.safetensors`. En inferencia, la parte común se ejecuta una sola vez y después cada experto seleccionado (normalmente entre 2 y 8, configurable con `fixed=1/2/4/8`) produce su propia predicción; los pesos entre expertos se actualizan usando las predicciones mutuas. La capa léxica nueva tiene unos 13,96 millones de parámetros, cubre 16.384 vocablos aprendidos de los datos y predice el siguiente vocablo a partir de representaciones internas generadas por MiniDora, combinando después esa distribución con la predicción de bytes de los expertos.

El entrenamiento se dividió en dos etapas: primero se aprendió la capa de vocabulario libre con 2.457.600 tokens, y después se aplicó SFT sobre 22.323 pares de instrucción y respuesta en 10.000 temas (708 pasos, 1.095.550 tokens objetivo de respuesta, 1 epoch). Durante el SFT se actualizaron todos los bloques de la capa léxica, los embeddings de vocablos, las representaciones de tema y la parte de salida, mientras que el cuerpo MiniDora, los expertos de bytes, la recuperación y las herramientas quedaron congelados. No se emplearon modelos generadores externos. La recuperación de conocimiento se entrenó con 235.838 puertas dispersas sobre 117.919 artículos, y la decisión de cuándo recuperar se aprendió con recompensas. El modelo expone además APIs específicas: `write`, `complete`, `chat`, `ask`, `choose`, `word_problem`, `propose` y `propose_tools`.

## Capacidades

- Generación de texto libre en japonés e inglés mediante `model.write()` y `model.complete()`, con decodificación autorregresiva byte a byte.
- Continuación de texto (`swarm_mode="complete"`) y generación de respuestas a instrucciones (`swarm_mode="free"`).
- Selección entre 2 y 12 opciones mediante la cabeza dedicada `model.choose()`, con probabilidades y traza de referencia.
- Resolución de problemas aritméticos de enunciado con `model.word_problem()`, devolviendo pasos de cálculo y candidatos de respuesta.
- Propuesta de llamadas a funciones (`model.propose_tools()`) a partir de esquemas de herramientas, sin ejecutar servicios externos.
- Recuperación aumentada con 117.919 artículos indexados mediante puertas dispersas; `model.ask(mode="grounded")` devuelve fuentes.
- Modo agente básico (`model.agent()`) para tareas como agregaciones sencillas sobre listas.
- Capacidad multilingüe limitada a japonés e inglés.
- No dispone de visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Generación de texto creativo en japonés: `model.write()` produce párrafos breves y continuaciones sin consultar ejemplos de entrenamiento ni herramientas externas, adecuado para prototipos de escritura asistida en entornos donde no se permite llamar a APIs externas.
- Respuestas con trazabilidad documental: `model.ask(mode="grounded")` recupera pasajes de los 117.919 artículos indexados y devuelve las fuentes, útil para asistentes de consulta sobre documentación interna que exijan citar el origen.
- Clasificación y selección múltiple en japonés: `model.choose()` permite resolver preguntas de opción múltiple (2 a 12 opciones) con probabilidades asociadas, aprovechable en encuestas, triaje de tickets o evaluación de comprensión lectora.
- Enrutamiento de intenciones y extracción de argumentos: `model.propose()` y `model.propose_tools()` generan propuestas de llamada a funciones a partir de esquemas, lo que permite construir un planificador ligero en pipelines de agentes que después validan y ejecutan las llamadas con código propio.
- Problemas aritméticos de enunciado en japonés: `model.word_problem()` devuelve pasos de cálculo y respuestas candidatas, aplicable a tutores educativos de primaria y secundaria en ese idioma.
- Despliegue totalmente local y offline: el modelo se carga con cuatro archivos (pesos, `config.json`, `tokenizer_config.json` y `modeling_doramax.py`) y no invoca modelos generadores ni APIs de inferencia externas, lo que encaja en entornos aislados o con restricciones de privacidad.
- Investigación sobre arquitecturas MoE de salida: el repositorio documenta la fusión de 10.000 expertos de rango 8 y la verificación de hashes distintos por capa, útil como referencia reproducible para experimentos de especialización temática.

## Benchmarks y rendimiento

El autor publica evaluaciones internas (no benchmarks públicos completos). Las métricas disponibles son:

| Evaluación | Métrica | SFT antes | SFT después |
|---|---|---:|---:|
| OpenAssistant japonés (vocabulario) | NLL media (nat) | 5,3542 | 4,8008 |
| Dolly japonés (vocabulario) | NLL media (nat) | 5,2793 | 4,7597 |
| Aozora Bunko (vocabulario) | NLL media (nat) | 5,8137 | 5,5465 |
| Media de los tres grupos (174 ejemplos) | NLL media (nat) | 5,4824 | 5,0357 |

| Ruta de generación real (36 respuestas libres + 24 continuaciones, temperatura 0,72, 228 bytes) | SFT antes | SFT después |
|---|---:|---:|
| Pérdida media en respuestas libres (nat/byte) | 1,1771 | 1,0959 |
| Pérdida media en continuaciones (nat/byte) | 1,2495 | 1,2090 |
| Respuestas libres con puntuación final | 23/36 | 18/36 |
| Respuestas libres con repetición de 6+ caracteres | 0/36 | 0/36 |
| Creaciones con alguna palabra clave pedida | 0/12 | 0/12 |
| Creaciones con ambas palabras clave pedidas | 0/12 | 0/12 |

Diferencia de pérdida en respuestas libres: -0,0812 nat/byte (IC 95% bootstrap: [-0,0996, -0,0642]).

| Benchmark público | Condición | Resultado |
|---|---|---:|
| M-IFEval japonés | Todas las instrucciones cumplidas, evaluación estricta | 16/172 (9,30%) |
| M-IFEval japonés | Instrucciones individuales, evaluación estricta | 28/226 (12,39%) |

La model card se corta en la fila de M-IFEval con evaluación relajada, por lo que ese dato no está disponible. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 586.209.624 parámetros en safetensors y un repositorio de 3,6 GB, la inferencia en fp32 requeriría del orden de 2,3 GB solo de pesos, y en fp16/bf16 alrededor de 1,2 GB, más el estado de los expertos activos.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder cargar los pesos en fp16, aunque no hay datos publicados de latencia ni throughput.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060, RTX 4060, RTX 4090), aunque no está confirmado por el autor.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere Python 3.11+, PyTorch, Safetensors, NumPy y Tokenizers). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI; el formato safetensors con código personalizado (`modeling_doramax.py`) sugiere que la integración estándar en esos motores no está disponible.
- Latencia y throughput estimados: no disponibles. El autor recomienda `torch.set_num_threads(1)` en el ejemplo de uso, lo que indica que el modelo está pensado para ejecución en CPU de un solo hilo.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de la misma categoría en la información proporcionada. Los modelos comparables más cercanos por tamaño (modelos de ~500 M de parámetros como Qwen2.5-0.5B o Gemma-2-2B en su variante pequeña) no aparecen evaluados en la model card, y las métricas internas publicadas (NLL sobre datasets japoneses) no son directamente comparables con benchmarks estándar.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dora-MAX | 586.209.624 | no disponible | MIT | Hugging Face (99 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que en esta fase hay muchas desviaciones de tema, repeticiones de las mismas expresiones, respuestas contrarias a los hechos y salidas cortadas a mitad.
- Las métricas de selección múltiple y de herramientas no representan la tasa de acierto en generación libre; el rendimiento en M-IFEval estricto es bajo (9,30% de preguntas con todas las instrucciones cumplidas).
- En las evaluaciones internas de creación, 0 de 12 respuestas incluyeron las palabras clave solicitadas, lo que indica poca adherencia a restricciones de contenido.
- La tokenización es de 1 byte UTF-8 por token, con 3 tokens por carácter japonés típico, lo que reduce la longitud efectiva de contexto y aumenta el coste computacional por carácter.
- El modelo requiere `trust_remote_code=True` y ejecuta código Python personalizado (`modeling_doramax.py`); conviene revisar ese código antes de desplegarlo en producción y fijar el SHA de commit en `revision`.
- La licencia MIT permite uso comercial, pero el modelo es una versión de prueba de SFT y no se recomienda para producción sin validación adicional.
- El idioma está limitado a japonés e inglés; no hay datos de rendimiento en castellano.
- La recuperación documental y las herramientas no ejecutan servicios externos; cualquier acción debe implementarse fuera del modelo.
- La model card está parcialmente truncada en la sección de benchmarks, por lo que faltan resultados de M-IFEval en evaluación relajada y de otros conjuntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/summerAIO/Dora-MAX
- Modelo base MiniDora: https://huggingface.co/summerAIO/minidora
- Revisión SFT previa: https://huggingface.co/summerAIO/Dora-MAX/tree/c0f910038c02a164b0367b60d286163f804ee769
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2202.01764
