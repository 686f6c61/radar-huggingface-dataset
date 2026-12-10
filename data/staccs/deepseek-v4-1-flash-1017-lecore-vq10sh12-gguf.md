# staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF es una cuantización vectorial del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario staccs dentro del denominado "QwenCoin fleet" y construido con el motor TensorFold. El modelo base es un transformer de tipo mixture-of-experts (MoE) de DeepSeek con 763.000 millones de parámetros declarados en la model card, aunque el dato real de safetensors del repositorio cuantizado registra 102.247.695.722 parámetros de pesos empaquetados. El objetivo de esta build es reducir los 307,2 GB de pesos originales a 99,1 GB para que el modelo quepa en una única máquina con 128 GB de memoria unificada, como un DGX Spark o un Strix Halo.

La cuantización emplea un esquema propietario de vector quantization (VQ) denominado lecore-vq10sh12, con 12 bits para las capas 0-13 y 10 bits para las capas 14-39 de los expertos enrutados. Las tablas Engram de n-gramas (203,1 GB) se mantienen sin modificar respecto a los ficheros originales de DeepSeek, por lo que la descarga total ronda los 302 GB. El modelo no es cargable en llama.cpp, vLLM ni Ollama: requiere el runtime propietario ds4-server (staccs/ds4-winhip) y, en el momento de la publicación, no se ha generado ningún token con los loaders de TensorFold para ROCm, MLX o MPS.

La relevancia de esta ficha es doble: por un lado documenta una técnica de compresión agresiva aplicada a un modelo frontera; por otro, evidencia sus costes, ya que la perplejidad en WikiText-2 sube de 1,838 a 3,615 y la coincidencia de siguiente palabra con el original cae al 74,5 %. Es, por tanto, una build para experimentación en hardware de 128 GB, no un sustituto del modelo completo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados y tablas Engram de n-gramas; incluye drafter MTP |
| Parametros totales | 763.000 millones (modelo base); 102.247.695.722 en safetensors del repo cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card usa 8.192 tokens para el cálculo de KV en fp16) |
| Tipos de cuantizacion | lecore-vq10sh12 (VQ 12-bit capas 0-13, 10-bit capas 14-39); pesos 92,31 GiB |
| Idiomas soportados | en (inglés) según la model card; resto no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con fichero adicional model-qwencoin-circuits.safetensors y shards Engram aparte) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 384 expertos por capa y 763.000 millones de parámetros, según declara la model card. Incorpora además tablas Engram de n-gramas de 203,1 GB que se usan sin modificar respecto a los ficheros originales de DeepSeek, y un drafter MTP (multi-token prediction) para decodificación especulativa. La model card indica que no se ha podado ni destilado nada: la build conserva todos los expertos y componentes del original.

Esta versión cuantizada no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO), ya que se limita a describir el proceso de compresión. La innovación técnica de esta build es el esquema lecore VQ, que asigna 12 bits a las capas 0-13 y 10 bits a las capas 14-39 de los expertos enrutados, frente a los 13/12 bits de la build Baekpica o al FP4/FP8 del original. La model card menciona un posible estado "abliterated" sin confirmar y un modo "circuits" pendiente de bake, con un fichero safetensors de circuitos que ningún manifiesto cubre.

## Capacidades

- Generación de texto en inglés, con razonamiento y respuesta a preguntas factuales (el ejemplo verificado responde correctamente sobre la capital de Australia).
- Generación de código: la prueba verificada produce una función `nth_prime` en Python con doctests correctos.
- Modo thinking desactivable (la verificación se hizo con thinking off).
- Decodificación especulativa mediante el drafter MTP incluido.
- Uso de tablas Engram de n-gramas para el modelado de lenguaje.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés.
- Visión y audio: no disponibles.

## Casos de uso

- Experimentación en hardware de 128 GB: el caso principal es ejecutar un modelo de la familia DeepSeek V4.1 en una sola máquina con memoria unificada (DGX Spark o Strix Halo), algo imposible con los 307,2 GB del original. Es adecuado porque los pesos caben en 99,1 GB y dejan margen para contexto.
- Investigación sobre cuantización vectorial: sirve para estudiar el compromiso entre tamaño y fidelidad, con métricas publicadas de perplejidad (3,615 frente a 1,838) y coincidencia de siguiente palabra (74,5 %). Útil para comparar esquemas VQ de 10/12 bits frente a 12/13 bits.
- Generación de código en entornos aislados: la prueba verificada genera funciones Python correctas con doctests; puede usarse en pipelines internos donde no se requiera la máxima fiabilidad factual.
- Respuesta a preguntas factuales simples: el ejemplo de Canberra muestra que resuelve preguntas de conocimiento general, aunque con mayor riesgo de error que el original.
- Prototipado de asistentes conversacionales en inglés: el modelo produce texto coherente multi-turno, adecuado para demos y pruebas de concepto en una sola GPU de 104 GB o más.
- Evaluación de runtimes alternativos: dado que requiere ds4-server, es un banco de pruebas para medir latencia (0,24-0,31 s hasta el primer token, 46-54 tok/s en decodificación) en H200 NVL.
- Estudio de fidelidad de cuantizaciones: la comparación con la build Baekpica (113,6 GB, 78,5 % de coincidencia) permite analizar qué se gana y se pierde al recortar 15 GB adicionales.

## Benchmarks y rendimiento

| Metrica | Original (DeepSeek) | Baekpica VQ GGUF | Esta build |
|---|---:|---:|---:|
| Pesos en disco | 307,2 GB | 113,6 GB | 99,1 GB |
| Perplejidad WikiText-2 | 1,838 | no publicada | 3,615 |
| Coincidencia siguiente palabra (WikiText-2) | 100 % (referencia) | 78,5 %* | 74,5 % |
| KL medio vs original (WikiText-2) | 0 (referencia) | 0,694* | 0,797 |
| Decodificación, un stream | no disponible | 54-66 tok/s (DGX Spark) | 46-54 tok/s (1× H200 NVL) |
| TTFT | no disponible | no disponible | 0,24-0,31 s |

\* Medición de YoungAi sobre el modelo base sin cuantizar, citada en la model card de Baekpica; no es exactamente el mismo test. Las columnas del original y de esta build sí corresponden al mismo test: primeros 2.048 tokens del conjunto de test de WikiText-2, mismo forward pass oficial, con Engram.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 92,93 GiB en total (92,31 GiB de pesos más 0,62 GiB de KV en fp16 a 8.192 tokens, sin contar el estado de atención lineal).
- No cabe en GPU de 24 GB ni de 36 GB según la tabla de fit de la model card.
- Cabe en una máquina de 128 GB de memoria unificada (Strix Halo con pool HIP medido de 107,87 GiB, o DGX Spark).
- Verificado en 1× H200 NVL (sm_90, CUDA 13) con ds4-server; requiere GPU con al menos 104 GB según la model card.
- Descarga total de aproximadamente 302 GB, incluidas las tablas Engram de 203,1 GB.
- Opciones de despliegue: únicamente ds4-server (staccs/ds4-winhip). llama.cpp, vLLM y Ollama no pueden cargarlo. Los loaders de TensorFold para ROCm, MLX y MPS están en PRs abiertos y aún no han generado tokens.
- Latencia medida: boot con copia de pesos a GPU en 5,2 s, servidor listo en 10 s, TTFT de 0,24-0,31 s y decodificación sostenida de 46-54 tok/s en respuestas de 400 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos en disco | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| DeepSeek-V4.1-Flash-1017 (original) | 763B | 307,2 GB | no disponible | 1,838 | no disponible | Hugging Face (deepseek-ai) |
| Baekpica VQ GGUF | 763B | 113,6 GB | no disponible | no publicada | no disponible | Hugging Face (Baekpica) |
| Esta build (lecore-vq10sh12) | 763B (102,2B en safetensors) | 99,1 GB | no disponible | 3,615 | MIT | Hugging Face (staccs) |

La comparativa se limita a las tres builds de la misma familia porque la información proporcionada no incluye otros modelos de referencia. La diferencia clave es el tamaño: esta build es un 14 % más pequeña que la de Baekpica y un 68 % más pequeña que el original, a costa de una fidelidad menor (74,5 % frente a 78,5 % de coincidencia de siguiente palabra).

## Limitaciones y advertencias

- Calidad claramente inferior al original: perplejidad de 3,615 frente a 1,838 y una de cada cuatro siguientes palabras distinta, con errores factuales y razonamiento largo más frágil.
- No se han medido métricas de tareas reales (código, Q&A); solo fidelidad de siguiente palabra y algunas pruebas puntuales.
- Requiere un runtime propietario (ds4-server); no es compatible con llama.cpp, vLLM ni Ollama, lo que limita su integración en producción.
- La descarga total ronda los 302 GB por las tablas Engram, aunque los pesos quepan en 99,1 GB.
- Solo se declara soporte de inglés; no hay información sobre otros idiomas.
- La model card menciona un posible estado "abliterated" sin confirmar, lo que puede afectar a la alineación y a los rechazos de contenido.
- El modo "circuits" está pendiente de bake y existe un fichero safetensors de circuitos sin manifiesto que lo cubra.
- Los loaders de TensorFold para ROCm, MLX y MPS no han generado tokens todavía; el soporte en Strix Halo nativo Linux no está probado.
- Licencia MIT declarada, lo que en principio permite uso comercial, pero conviene verificar las condiciones del modelo base de DeepSeek antes de explotarlo.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada, aunque la pérdida de fidelidad frente al original sugiere un mayor riesgo de errores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build Baekpica VQ GGUF: https://huggingface.co/Baekpica/DeepSeek-V4.1-Flash-1017-VQ-GGUF
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Runtime ds4-server (staccs/ds4-winhip): no disponible como URL directa en la información proporcionada
