# vox12/ALI-3A

## Resumen

ALI-3A es un modelo de lenguaje experimental de tipo recurrente desarrollado por vox12 dentro del ecosistema ANEX AI. A diferencia de la mayoria de los modelos actuales, no emplea una arquitectura transformer, sino una red neuronal recurrente concreta: una GRU de 50 capas con un tamano oculto de 1773 y aproximadamente 1000 millones de parametros totales. Se distribuye en formato PyTorch (safetensors) y esta orientado a generacion de texto en ingles y chino.

El modelo se presenta como una consolidacion de pesos de la version anterior, ALI GRU V3, mediante Stochastic Weight Averaging (SWA) sobre 10 checkpoints (pasos 100 a 1000). Su proposito declarado es la investigacion en modelado de lenguaje experimental y conversacion dentro del ecosistema ANEX AI, no la produccion. La model card es explicitamente prudente: no reclama resultados de benchmarks no medidos y senala que la calidad conversacional, la cobertura de idiomas, la fiabilidad y la seguridad estan pendientes de evaluacion.

Por su naturaleza recurrente y su escala (1B parametros), ALI-3A resulta relevante como banco de pruebas para estudiar alternativas a la atencion cuadratica en contextos de investigacion, asi como para comparar el comportamiento de arquitecturas GRU profundas frente a transformers en tareas de generacion. No obstante, la ausencia de benchmarks publicados, licencia declarada y documentacion de entrenamiento limita seriamente su uso fuera de entornos experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU recurrente de 50 capas |
| Parametros totales | 1.000.330.146 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | ingles, chino |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una GRU (Gated Recurrent Unit) de 50 capas con tamano oculto de 1773, vocabulario de 32.000 tokens, dropout de 0.1, precision FP32 y proyeccion de salida atada a la embedding de entrada. El tokenizador es BPE con 32.000 tokens, token EOS `<eos>` con ID 3, y se conserva el tokenizador original de ALI GRU V3. Al tratarse de una RNN, el modelo procesa secuencias de forma secuencial y no dispone de mecanismo de atencion explicito documentado.

Los pesos se consolidaron mediante Stochastic Weight Averaging (SWA) promediando 10 checkpoints de ALI GRU V3 correspondientes a los pasos 100 a 1000. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Modelado de lenguaje experimental y continuacion de texto.
- Conversacion basica segun el uso previsto declarado (calidad pendiente de evaluacion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a ingles y chino.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en arquitecturas recurrentes: el modelo sirve como referencia para comparar GRU profundas frente a transformers en tareas de modelado de lenguaje, midiendo perplejidad y coherencia en corpus controlados.
- Experimentos academicos de consolidacion de pesos: permite reproducir y estudiar el efecto de SWA sobre 10 checkpoints en una red recurrente de 1B parametros.
- Generacion de texto exploratoria en ingles y chino: util para prototipos internos donde no se requiera calidad de produccion, aprovechando el soporte bilingue declarado.
- Estudio de eficiencia en inferencia secuencial: al carecer de atencion cuadratica, puede emplearse para analizar el coste de decodificacion paso a paso en CPU y GPU con FP32.
- Banco de pruebas de tokenizadores BPE bilingues: el tokenizador heredado de ALI GRU V3 con 32.000 tokens permite evaluar segmentacion en mezclas ingles-chino.
- Docencia y formacion: como ejemplo didactico de modelo recurrente profundo con pesos abiertos en safetensors, adecuado para explicar diferencias con la familia transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no reclama rendimiento que no haya sido medido.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 4 GB solo para pesos (1.000 millones de parametros a 4 bytes), mas memoria para activaciones y estado recurrente.
- GPU recomendadas: no disponible; por tamano, una GPU con 8-16 GB de VRAM (RTX 3060 12 GB, RTX 4070, A10) seria suficiente en FP32.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 8 GB o mas de VRAM, aunque no hay datos oficiales de latencia ni throughput.
- Opciones de despliegue: al ser PyTorch puro sin soporte documentado en vLLM, llama.cpp, Ollama o TGI, el despliegue requeriria cargar los pesos con PyTorch y escribir el bucle de inferencia.
- Latencia y throughput estimados: no disponibles; al ser una GRU de 50 capas, la decodificacion es inherentemente secuencial y probablemente mas lenta por token que un transformer de tamano comparable.

## Comparativa con modelos similares

No disponible. No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, podria compararse con otros modelos de ~1B parametros (por ejemplo, la familia Llama 3.2 1B o Qwen2.5 1.5B), pero no hay mediciones de ALI-3A que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo experimental: la model card advierte que la calidad conversacional, la cobertura de idiomas, la fiabilidad y la seguridad requieren evaluacion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Licencia no disponible: la ausencia de licencia declarada impide determinar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier uso productivo.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano.
- Longitud de contexto no documentada: al ser una GRU, la capacidad de mantener contexto largo es estructuralmente limitada frente a transformers con atencion.
- Riesgo de alucinacion y sesgos: no evaluado; sin datos de alineacion (RLHF/DPO) documentados.
- Formato unico en safetensors FP32: no hay versiones cuantizadas (GGUF, AWQ, GPTQ) que faciliten el despliegue en hardware modesto.
- Ecosistema muy limitado: 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/vox12/ALI-3A
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
