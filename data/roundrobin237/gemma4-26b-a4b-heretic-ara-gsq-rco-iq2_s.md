# RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S

## Resumen

Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S es una cuantización comunitaria del modelo instructivo google/gemma-4-26B-A4B-it de Google DeepMind, un transformer de tipo mezcla de expertos (MoE) con unos 25.230 millones de parámetros totales y aproximadamente 4.000 millones activos por token. El autor de la ficha, RoundRobin237, parte de los pesos BF16 originales, aplica una ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) del proyecto Heretic para reducir rechazos y después cuantiza con los métodos GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization) del ISTA DASLab, con recalibración local sobre el checkpoint fusionado.

El resultado es un GGUF de 8,11 GB con 266 tensores cuantizados (56 en Q2_0, 210 en Q4_0 y el resto en mayor precisión) que promedia 2,559 bits por peso de texto, más un checkpoint safetensors empaquetado de 9,25 GB en 11 shards que permite reconstruir un directorio en disposición BF16 de aproximadamente 54 GB adicionales. La relevancia de esta release es doble: demuestra un pipeline de cuantización mixta con presupuesto de tamaño y ofrece una variante con rechazos reducidos (de 32/32 a 5/32 en su conjunto de evaluación) manteniendo una divergencia KL de primer token de 0,0457 respecto a la distribución original.

Es un modelo orientado a inferencia de texto en entornos con recursos limitados, con licencia Apache 2.0 heredada del modelo base, y pensado para ejecutarse con builds recientes de llama.cpp que soporten Gemma 4 y los tipos Q2_0 y Q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixta: 56 tensores Q2_0, 210 tensores Q4_0 y tensores en mayor precision; media de 2,559 bits por peso de texto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (8,11 GB) y safetensors empaquetado (9,25 GB, 11 shards) con script de restauracion a BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Gemma 4 con 26B de parámetros totales y unos 4B activos por token, en variante instruction-tuned (sufijo -it). Sobre esos pesos BF16, el autor aplica Heretic ARA, una ablación de rango arbitrario que modifica 32 proyecciones de salida de atención y down-projections de MLP denso en las capas 14 a 29. Según la model card, este ajuste reduce los rechazos del 100 % (32/32) al 15,6 % (5/32) en el conjunto de evaluación de Heretic, con una divergencia KL de primer token de 0,0457 sobre los prompts usados para esa métrica.

La cuantización combina GSQ, que ajusta códigos escalares de pesos y escalas de grupo contra activaciones de calibración, y RCO, que selecciona asignaciones de precisión mixta bajo un presupuesto de tamaño. La build usa los métodos de referencia del ISTA DASLab con calibración local del checkpoint ARA fusionado: se compararon los códigos GSQ retenidos con candidatos de escala con signo ponderados por activación y se eligieron las asignaciones finales de 2 y 4 bits para los expertos minimizando el error de calibración en un conjunto reservado. Los 266 tensores GGUF cuantizados se verificaron byte a byte contra el safetensors empaquetado tras la conversión al layout de bloques GGUF. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en modo instructivo, heredada del modelo base Gemma 4 26B A4B IT.
- Razonamiento y respuesta a preguntas en formato de chat, con plantilla de chat incluida en el checkpoint empaquetado.
- El checkpoint safetensors empaquetado conserva el codificador de visión y los tensores de proyección, aunque el GGUF distribuido es para inferencia de texto.
- Soporte de cuantización mixta con tipos Q2_0 y Q4_0 en llama.cpp reciente.
- Verificación de integridad: SHA-256 del GGUF publicado y comprobación byte a byte de los tensores cuantizados.
- Pruebas locales de humo en coreano sobre aritmética, una pregunta técnica sobre ESC de dron, agua salada y un saludo.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modos de razonamiento extendido (etiquetas think) específicas de esta release.

## Casos de uso

- Despliegue en hardware de gama consumer: el GGUF de 8,11 GB permite ejecutar un MoE de 25B totales en equipos con 12-16 GB de VRAM o en CPU con llama.cpp, algo inviable con los pesos BF16 originales.
- Prototipado de asistentes conversacionales: la plantilla de chat incluida y el formato instructivo permiten montar un chatbot multi-turno con `llama-cli -cnv` o integrarlo en una API compatible con endpoints.
- Investigación sobre cuantización extrema: el par GGUF y safetensors empaquetado con `quantization.json` sirve para reproducir y auditar el pipeline GSQ-RCO y comparar asignaciones de precisión mixta.
- Evaluación de reducción de rechazos: útil para estudiar el efecto de ARA sobre la tasa de negativas del modelo en dominios sensibles, con métricas publicadas (32/32 frente a 5/32) y divergencia KL medida.
- Inferencia en entornos con restricciones de memoria: el promedio de 2,559 bits por peso permite servir el modelo en nodos pequeños o contenedores con límites estrictos de RAM.
- Reconstrucción y ajuste fino ligero: el script `restore_safetensors.py` regenera un directorio BF16 de unos 54 GB para quienes necesiten trabajar con el grafo completo, incluida la parte de visión.
- Pruebas de compatibilidad de llama.cpp: la release sirve como caso de prueba para builds que soportan Gemma 4 con tipos Q2_0 y Q4_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas del pipeline: tasa de rechazos de 32/32 en el modelo original frente a 5/32 en el trial ARA seleccionado, y divergencia KL de primer token de 0,0457 sobre el conjunto de evaluación de Heretic. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: unos 8-9 GB para el GGUF de 8,11 GB, más overhead de contexto y caché KV; el tamaño del repo completo es de 17,4 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) y tarjetas con 12 GB o más para el GGUF; A100 y H100 para servir varias instancias o contextos largos.
- Cabe en GPU consumer: sí, el GGUF de 8,11 GB entra en tarjetas de 12 GB o más; en 8 GB puede requerir descarga parcial a CPU.
- Despliegue: llama.cpp reciente con soporte de Gemma 4, Q2_0 y Q4_0 (`llama-cli -m ... -cnv`); no se documentan recetas para vLLM, TGI u Ollama en la información disponible.
- Reconstrucción BF16: requiere unos 54 GB de disco adicionales y `torch` más `safetensors`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S | 25,2B | ~4B | No disponible | GGUF mixta 2/4 bits (2,559 bits/peso) | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it | 26B | ~4B | No disponible | BF16 original | Apache 2.0 | Hugging Face (modelo base) |
| Versiones GGUF estandar de Gemma 4 26B A4B | 26B | ~4B | No disponible | Q4_K_M y similares | Apache 2.0 | Comunidad |

La comparación principal es con el modelo base sin cuantizar y con las cuantizaciones GGUF convencionales: esta release se distingue por la ablación ARA previa a la cuantización, la asignación mixta GSQ-RCO y la verificacion byte a byte, a costa de una precision media muy baja (2,559 bits por peso) que puede degradar la calidad frente a Q4_K_M. No se dispone de benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- La cuantización a 2,559 bits por peso es agresiva; aunque la asignación es mixta, cabe esperar degradación en tareas de razonamiento y código frente al BF16 o a cuantizaciones de 4 bits.
- La ablación ARA modifica el comportamiento del modelo para reducir rechazos; puede aumentar la probabilidad de respuestas inapropiadas en dominios sensibles y altera la distribución original (KL de 0,0457 en primer token).
- Las métricas de rechazo y divergencia KL son específicas del conjunto de evaluación de Heretic y no garantizan el mismo comportamiento en otros prompts.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de factualidad en esta release.
- Idiomas soportados no documentados; las pruebas de humo en coreano son anecdóticas (cuatro comprobaciones) y no constituyen una evaluación multilingüe.
- Longitud de contexto no disponible en la información proporcionada.
- Requiere builds recientes de llama.cpp con soporte de Gemma 4 y de los tipos Q2_0 y Q4_0; versiones antiguas no cargarán el GGUF.
- El GGUF es solo para texto; la parte de visión solo está presente en el safetensors empaquetado y requiere reconstrucción a BF16 (unos 54 GB de disco).
- La licencia Apache 2.0 se hereda del modelo base, pero conviene revisar los términos de Gemma 4 de Google para usos comerciales.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria ni reportes de calidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio Heretic (ARA): https://github.com/p-e-w/heretic
- Paper y código de GSQ (ISTA DASLab): https://github.com/IST-DASLab/GSQ
- Paper y código de RCO (ISTA DASLab): https://github.com/IST-DASLab/RCO
