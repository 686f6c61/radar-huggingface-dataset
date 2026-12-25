# summerAIO/Dora-MAX

## Resumen

Dora-MAX es un modelo de lenguaje autoregresivo de código abierto desarrollado por summerAIO, derivado de su modelo base MiniDora. Se trata de un modelo especializado en generación de texto en japonés e inglés que opera a nivel de byte: cada paso de generación predice un único byte, en lugar de tokens subpalabra. Está diseñado explícitamente para ejecutarse en CPU y se distribuye con la librería Transformers mediante código personalizado (`trust_remote_code=True`).

La arquitectura combina un cuerpo transformer compartido con un mecanismo que el autor denomina "swarm" y "mixture-of-experts": hasta 10.000 expertos especializados por dominio comparten el mismo cuerpo y se seleccionan automáticamente según la entrada, prediciendo todos los participantes el siguiente byte y actualizando su contribución a medida que avanza la generación. El modelo tiene 206.415.495 elementos almacenados según los metadatos del Hub (139.488.167 parámetros registrados en PyTorch), y acepta entradas de hasta 2.048 caracteres para preguntas, usando hasta 512 caracteres para la selección de expertos.

Su relevancia actual es fundamentalmente de investigación: permite estudiar generación libre y continuación de texto con un modelo pequeño, ejecutable en CPU y con licencia MIT en el código y CC BY-SA 4.0 en los pesos integrados. El propio autor advierte que la precisión en respuestas cortas y verificación de hechos presenta "grandes desafíos", por lo que no está pensado para producción de alta fiabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con cuerpo compartido, mecanismo swarm y capa de salida mixture-of-experts (10.000 expertos por dominio, selección automática) |
| Parametros totales | 206.415.495 elementos guardados (139.488.167 parámetros registrados en PyTorch; 13.961.095 actualizados en SFT; 19.200.000 valores de corrección de vocabulario cuantizados) |
| Parametros activos | No disponible (el número de expertos participantes es configurable, de 2 a 10.000, con selección automática por defecto) |
| Longitud de contexto | Entrada de pregunta de hasta 2.048 caracteres; selección de expertos con hasta 512 caracteres; límite de salida configurable por `limit` (en unidades de 3 bytes) |
| Tipos de cuantizacion | No disponible (el autor menciona "correcciones de vocabulario cuantizadas" por dominio, pero no detalla métodos como GGUF, GPTQ o AWQ) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | MIT para código y modelo base; CC BY-SA 4.0 para los pesos integrados, pesos adicionales entrenados y datos/indexados procesados |
| Formato de pesos | Safetensors (2 shards; 390.042.795 bytes en total; tamaño del repo 4.0 GB) |

## Arquitectura y entrenamiento

Dora-MAX se construye sobre MiniDora y añade capas de salida especializadas por dominio (los "10.000 expertos"), mecanismos de interacción entre participantes y una capa de vocabulario con atención de entrada. El autor indica que la recursión y el mecanismo GLA (Gated Linear Attention) se implementaron en PyTorch, junto con las capas de salida de expertos, la interacción entre participantes y la atención de entrada. La generación es byte a byte, con un token estándar equivalente a un byte, y el autor señala que un límite `limit` de `write` corresponde a unidades de 3 bytes, no a caracteres japoneses.

El entrenamiento parte de un checkpoint con 43.008.000 posiciones (tras detener el preentrenamiento) y recorre 136.270 ejemplos durante 2 épocas, aplicando pérdida sobre 15.727.754 posiciones de respuesta y fin de secuencia. Se combinan predicción de vocabulario y atención de entrada, y se aprenden correcciones de bajo rango por dominio junto con interacciones que refuerzan combinaciones útiles y atenúan las competitivas. La versión `main` incluye SFT y aprendizaje Swarm; el autor indica que se eliminaron la clasificación/selección de respuestas, respuestas plantilla, búsqueda de ejemplos, búsqueda externa y herramientas de cálculo, y que el RL adicional no cumplió las condiciones de validación y no se incorporó a estos pesos. Los datos incluyen Wikipedia en japonés, PG-19 (obras de Project Gutenberg), Databricks Dolly 15k, JSQuAD, JaQuAD, JCommonsenseQA, MASSIVE, Schema-Guided DSTC8, gsm8k-ja, Aozora Bunko, OASST1-21k-ja y dolly-15k-ja, entre otros.

## Capacidades

- Generación de texto libre y continuación de texto en japonés e inglés a nivel de byte.
- Selección automática de expertos por dominio (configurable de forma manual entre 2 y 10.000 participantes con `fixed`).
- Inspección de la traza de participación y pesos de los expertos mediante `model.write(...).active` y `.trace`.
- API de conversación (`model.chat(prompt)`) y de continuación (`model.complete(...)`).
- Generación determinista con `temperature=0.0` y decodificación estándar mediante `model.generate`.
- Evaluación de dosel/BPB y métricas de generación controlada según el autor (validación con 252 entradas, 3 semillas, 756 generaciones).
- No dispone de: tool calling, function calling, capacidades de agente, visión, audio, razonamiento multi-paso explícito ni modo de pensamiento.

## Casos de uso

- Investigación sobre modelos de lenguaje a nivel de byte: Dora-MAX permite estudiar cómo se comporta un modelo pequeño (139M parámetros registrados) cuando genera byte a byte en japonés e inglés, con API para inspeccionar la participación de expertos.
- Experimentos con arquitecturas mixture-of-experts ligeras: el mecanismo de 10.000 expertos sobre cuerpo compartido sirve para analizar selección de expertos, enrutado y contribución dinámica durante la decodificación.
- Prototipado de generación de texto en CPU: al ejecutarse en PyTorch CPU (verificado con PyTorch 2.16.0+cpu y Transformers 4.57.6 / 5.27.1), es viable en entornos sin GPU para pruebas de concepto.
- Estudio de continuación de texto en japonés: el método `model.complete` permite generar continuaciones de fragmentos japoneses, útil para analizar fluidez y coherencia textual en investigación lingüística.
- Evaluación de métricas de generación: sus benchmarks públicos (BPB, F1 de 2-gramas en resumen, acierto en respuesta corta, cumplimiento de condiciones en redacción) permiten reproducir y comparar metodologías de evaluación en modelos pequeños.
- Base para fine-tuning experimental: al estar bajo licencia MIT en código y CC BY-SA 4.0 en pesos, investigadores pueden adaptar el modelo para tareas concretas de generación en japonés/inglés, siempre respetando las condiciones de atribución y compartición.
- Docencia y demostraciones de arquitecturas MoE: el tamaño reducido y la ejecución en CPU facilitan su uso en aulas o talleres para explicar conceptos de enrutado, expertos y decodificación autoregresiva.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor (252 entradas, 3 semillas, 756 generaciones; BPB = bits por byte, menor es mejor; F1 de 2-gramas de caracteres en resumen; acierto en respuesta corta y cumplimiento de condiciones en redacción sobre 216 y 36 respectivamente):

| Configuracion | BPB medio (↓) | F1 resumen (↑) | Acierto respuesta corta | Cumplimiento redaccion |
|---|---:|---:|---:|---:|
| Dora-MAX antiguo | 2,3724 | 0,0329 | 0/216 | 0/36 |
| SFT | 1,7879 | 0,0532 | 0/216 | 4/36 |
| SFT + atencion de entrada | 1,7179 | 0,0923 | 0/216 | 8/36 |
| Integracion Swarm | 1,6973 | 0,1025 | 0/216 | 5/36 |

El autor indica que la diferencia de BPB medio entre Dora-MAX antiguo y la versión con Swarm integrado es de −0,6751, con intervalo de confianza del 99% emparejado de [−0,7655, −0,5918]. Asimismo señala que el cumplimiento de condiciones en redacción bajó de 8/36 (SFT + atención de entrada) a 5/36 (versión integrada) y que el acierto en respuesta corta fue 0/216 en todas las configuraciones.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que el modelo está pensado para CPU y que el uso de memoria crece al aumentar el número de expertos participantes. El repositorio ocupa 4,0 GB (2 shards de 390.042.795 bytes en safetensors).
- GPU recomendadas: no disponibles; el autor verificó ejecución en CPU con PyTorch 2.16.0+cpu y Transformers 4.57.6 / 5.27.1.
- Cabida en GPU de consumo: no disponible; el diseño está orientado a CPU, no a GPU consumidora.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (código incluido en el repo, archivo `modeling_doramax.py`); también es posible cargar en modo offline con `local_files_only=True` y fijar `revision`/`code_revision` a un commit concreto.
- Latencia y throughput: no disponibles. El ejemplo del autor usa `torch.set_num_threads(1)` en CPU, lo que sugiere un diseño de un solo hilo o de cómputo modesto, pero no se publican cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables de la misma categoría (transformer MoE a nivel de byte en japonés/inglés orientado a CPU) con datos de rendimiento publicados. La comparación frente a alternativas como Llama, Mistral, Qwen o modelos japoneses de mayor tamaño no puede realizarse con rigor sin datos de benchmarks estándar.

## Limitaciones y advertencias

- Precisión muy limitada en respuestas cortas: 0/216 aciertos en toda la validación publicada; el autor advierte que la verificación de hechos tiene grandes desafíos.
- La mejora en coincidencia de contenido en resumen no garantiza corrección semántica.
- El cumplimiento de condiciones en redacción empeoró en la versión integrada (5/36 frente a 8/36).
- Se observan repeticiones, continuaciones incoherentes con el contexto y explicaciones inexactas.
- Entrada limitada a 2.048 caracteres para preguntas y 512 caracteres para selección de expertos; la capa de vocabulario impone un límite adicional que puede perder información en entradas largas.
- El parámetro `limit` de `write` se mide en unidades de 3 bytes, no en caracteres; puede inducir a confusión en japonés.
- El número de expertos y la precisión no mantienen una relación monótona confirmada; aumentar participantes incrementa coste computacional y memoria.
- Los datos de validación provienen de la versión con Swarm antes de eliminar el mecanismo antiguo; el autor reejecutó las mismas 756 generaciones y coincidió con la versión actual, pero reconoce que el historial de entrenamiento completo no es totalmente trazable.
- Licencias: código bajo MIT, pero los pesos integrados, pesos adicionales y datos/indexados procesados están bajo CC BY-SA 4.0. Es obligatorio atribuir el origen y las modificaciones al redistribuir, y respetar las condiciones de cada fuente (Wikipedia japonesa CC BY-SA 3.0; Project Gutenberg con sus propias restricciones según jurisdicción).
- Riesgo de sesgo: al entrenarse con Wikipedia en japonés, PG-19 y datasets de instrucciones, el modelo puede reflejar los sesgos de esas fuentes; el autor no documenta evaluaciones de sesgo.
- No dispone de tool calling, agentes, visión ni modo de pensamiento; no debe usarse en producción crítica sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/summerAIO/Dora-MAX
- Modelo base MiniDora: https://huggingface.co/summerAIO/minidora
- Código de modelado: https://huggingface.co/summerAIO/Dora-MAX/blob/main/modeling_doramax.py
- Commit de la versión verificada: https://huggingface.co/summerAIO/Dora-MAX/tree/32eb65ae8764a12a8339ede83691309216258eee
- Checkpoint de preentrenamiento (43 MW posiciones): https://huggingface.co/summerAIO/Dora-MAX/tree/0fb5f9ea8a602ebfb1cce7dd374b7b1fa9af940c
- Datasets citados: `databricks/databricks-dolly-15k`, `deepmind/pg19`, `wikimedia/wikipedia`, `sbintuitions/JSQuAD`, `SkelterLabsInc/JaQuAD`, `sbintuitions/JCommonsenseQA`, `AmazonScience/massive`, `google-research-datasets/schema_guided_dstc8`, `ryota39/gsm8k-ja`, `globis-university/aozorabunko-clean`, `llm-jp/oasst1-21k-ja`, `llm-jp/databricks-dolly-15k-ja`
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0 (Wikipedia en japonés): https://creativecommons.org/licenses/by-sa/3.0/
- Artículo arXiv referenciado en los tags: https://arxiv.org/abs/2202.01764
