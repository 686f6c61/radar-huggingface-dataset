# Rockerleo/partial-credit-qwen3-8b

## Resumen

partial-credit-qwen3-8b es un ajuste fino supervisado (SFT) del modelo Qwen3-8B, desarrollado por Rockerleo como uno de los siete miembros del ensemble Partial Credit E7. El modelo está especializado en verificación de hechos (fact verification) y atribución de evidencia sobre el corpus WiCE (Wikipedia Claim Evaluation), una tarea que consiste en determinar si una afirmación está soportada, refutada o no evaluable a partir de un conjunto de pasajes documentales, devolviendo además los identificadores de los pasajes que sustentan la decisión.

El modelo parte de la arquitectura transformer decoder-only de Qwen3-8B, con 8.190.735.360 parámetros totales, y se ha entrenado mediante LoRA con rango 64 durante 2 épocas, fusionando posteriormente los adaptadores en los pesos base. La salida se estructura en formato JSON con los campos `label` y `evidence`, lo que facilita su integración en pipelines de verificación automatizada. Su relevancia radica en que aborda una tarea de atribución verificable, donde no basta con clasificar una afirmación sino que hay que justificarla con evidencia trazable.

El modelo se publica bajo licencia Apache 2.0 y está pensado para el entorno de competición White Circle Halo Competition (track ft-hf). No obstante, sus características lo hacen directamente aplicable a sistemas de fact-checking en producción que requieran atribución de fuentes, siempre que se respeten las condiciones de las licencias de los datos de entrenamiento derivados de WiCE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con ajuste LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (entrenado sobre WiCE, predominantemente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,4 GB |
| Modelo base | Qwen/Qwen3-8B |
| Metodo de ajuste | SFT con LoRA r=64, 2 epocas, adaptadores fusionados |
| Formato de salida | JSON `{"label": ..., "evidence": [ids]}` |
| Decodificacion | greedy, hasta 96 tokens nuevos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B, con 8.190.735.360 parámetros. Sobre esta base se aplicó un ajuste fino supervisado (SFT) mediante LoRA con rango 64 durante 2 épocas sobre el split de entrenamiento de WiCE, siguiendo la misma receta que el modelo hermano partial-credit-qwen3-4b. Tras el entrenamiento, los adaptadores LoRA se fusionaron en los pesos base, de modo que el repositorio contiene un modelo denso estándar cargable con transformers sin necesidad de cargar adaptadores por separado.

La tarea de entrenamiento es la verificación de afirmaciones con atribución de evidencia: dado un conjunto de pasajes y una afirmación, el modelo debe emitir una etiqueta (soportada, refutada o no evaluable) junto con la lista de identificadores de pasajes que justifican la decisión. El prompt se construye mediante la función `prompt_messages(...)` del módulo `partial_credit/task.py`, y la inferencia se realiza en modo greedy con un límite de 96 tokens nuevos. No se documentan en la información disponible detalles sobre volumen total de tokens de entrenamiento, composición exacta del dataset más allá de WiCE, ni uso de RLHF o DPO; el entrenamiento es exclusivamente SFT. La innovación principal es el formato de salida estructurado con evidencia explícita, que permite evaluar no solo la corrección de la etiqueta sino también la calidad de la atribución.

## Capacidades

- Verificación de afirmaciones (fact verification) con tres etiquetas: soportada, refutada y no evaluable.
- Atribución de evidencia: devuelve los identificadores de los pasajes que sustentan la decisión en formato JSON.
- Generación de texto estructurado en JSON con los campos `label` y `evidence`.
- Razonamiento sobre múltiples pasajes documentales para determinar la relación entre evidencia y afirmación.
- Inferencia en modo greedy con salida acotada a 96 tokens nuevos, lo que reduce latencia y variabilidad.
- Integración en ensembles: diseñado como miembro de un sistema de votación mayoritaria de siete modelos.
- Capacidades multilingües: no confirmadas; el entrenamiento se realizó sobre WiCE, de predominio inglés.
- Tool calling y function calling: no documentados en la información disponible.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Verificación automatizada de afirmaciones en redacciones periodísticas: el modelo recibe una afirmación y un conjunto de pasajes de fuentes y devuelve la etiqueta de veracidad junto con los identificadores de los pasajes que la sustentan, lo que permite a un editor revisar la evidencia de forma trazable.
- Moderación de contenido con atribución: en plataformas que publican contenido generado por usuarios, el modelo puede clasificar afirmaciones factuales y señalar qué documentos de la base de conocimiento las respaldan o refutan, facilitando la revisión humana.
- Construcción de sistemas de preguntas y respuestas con citas: integrado en un pipeline RAG, el modelo puede verificar si la respuesta generada está soportada por los documentos recuperados y devolver los identificadores de los fragmentos relevantes.
- Ensemble de fact-checking en producción: al ser miembro de Partial Credit E7, puede desplegarse junto a los otros seis modelos y combinar sus salidas mediante votación mayoritaria para reducir falsos positivos, tal como se hace en `python -m partial_credit.eval_ensemble`.
- Auditoría de bases de conocimiento: el modelo puede recorrer afirmaciones de una base documental y verificar su consistencia contra un corpus de referencia, devolviendo evidencia para cada discrepancia detectada.
- Evaluación de alucinaciones en sistemas generativos: dado un texto generado y las fuentes originales, el modelo puede determinar qué afirmaciones están soportadas y cuáles no, con atribución explícita a los pasajes, lo que permite cuantificar la tasa de alucinación.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al test de WiCE (358 afirmaciones, decodificación greedy, una sola semilla de entrenamiento):

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,716 |
| Accuracy | 0,743 |
| False assurance | 0,194 |
| Supported recall | 0,793 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras tareas estándar. El sistema presentado a competición es la votación mayoritaria de los siete miembros del ensemble, no este modelo individual.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 20-24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones, no verificadas en la model card).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16; en RTX 3090 (24 GB) también; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: transformers (librería indicada en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM y llama.cpp no están confirmados en la información disponible.
- Latencia y throughput: no disponibles; la salida está limitada a 96 tokens nuevos en modo greedy, lo que acota el coste por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| partial-credit-qwen3-8b | 8,19 B | no disponible | Verificación con atribución (WiCE) | Apache 2.0 | Hugging Face |
| partial-credit-qwen3-4b | no disponible | no disponible | Verificación con atribución (WiCE) | no disponible | Hugging Face (mismo autor) |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible | Generación de texto general | Apache 2.0 | Hugging Face |

El modelo hermano partial-credit-qwen3-4b emplea la misma receta de entrenamiento sobre una base de menor tamaño, por lo que constituye la alternativa más directa cuando los requisitos de VRAM son restrictivos. El Qwen3-8B base es la referencia sin ajuste: carece del formato de salida estructurado con evidencia y de la especialización en verificación. No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre WiCE, un corpus en inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- El resultado de macro-F1 0,716 y false assurance 0,194 indica que aproximadamente una de cada cinco afirmaciones no soportadas podría recibir una etiqueta de assurance incorrecta; en producción conviene combinarlo con revisión humana o con el ensemble completo.
- Los resultados publicados provienen de una sola semilla de entrenamiento, lo que limita la estimación de la varianza del rendimiento.
- La salida está limitada a 96 tokens nuevos en modo greedy; no se ha evaluado el comportamiento con decodificación muestral ni con salidas más largas.
- Riesgo de alucinación en los identificadores de evidencia: el modelo podría devolver IDs de pasajes que no sustentan realmente la afirmación, especialmente en dominios alejados de WiCE.
- Los datos de entrenamiento derivan de WiCE (anotaciones ODC-BY; texto CC BY-SA y términos de Common Crawl), lo que impone obligaciones de atribución y posiblemente de compartir igual para los datos subyacentes, independientemente de la licencia Apache 2.0 del modelo.
- No se documentan sesgos específicos, pero al entrenarse sobre Wikipedia y Common Crawl hereda los sesgos de cobertura y sesgo editorial de esas fuentes.
- No hay información sobre tool calling, agentes multi-paso ni modo thinking; no debe asumirse su disponibilidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rockerleo/partial-credit-qwen3-8b
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo hermano partial-credit-qwen3-4b: https://huggingface.co/Rockerleo/partial-credit-qwen3-4b
- Paper de WiCE (Kamoi et al., EMNLP 2023): no disponible en la información proporcionada
- Repositorio del código `partial_credit` (módulos `task.py` y `eval_ensemble`): no disponible en la información proporcionada
- White Circle Halo Competition: no disponible en la información proporcionada
