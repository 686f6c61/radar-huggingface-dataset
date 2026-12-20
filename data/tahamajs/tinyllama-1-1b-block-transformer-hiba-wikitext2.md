# tahamajs/tinyllama-1.1b-block-transformer-hiba-wikitext2

## Resumen

`tahamajs/tinyllama-1.1b-block-transformer-hiba-wikitext2` es un checkpoint experimental de TinyLlama-1.1B publicado por el autor tahamajs dentro del proyecto NeuralOps (Attention Surgery Zoo). No es un modelo entrenado desde cero, sino una cirugía de atención sobre `TinyLlama/TinyLlama_v1.1`: se sustituye el mecanismo de atención cuadrática estándar por un operador jerárquico de bloques denominado `BlockTransformerHIBA`, de familia adaptativa y con atención subcuadrática, en 17 de las 22 capas del decoder.

El objetivo del experimento es demostrar que es viable reemplazar la atención densa por una variante híbrida (atención densa intra-bloque y atención dispersa top-k inter-bloque, combinadas con un único softmax sobre las puntuaciones intra e inter) y recuperar calidad mediante destilación de conocimiento desde el modelo profesor. El resultado declarado es una perplejidad de 22,01 en WikiText-2 (validación), frente a 8,73 del profesor original y 231,91 antes de la destilación.

Su relevancia es fundamentalmente investigadora: sirve como referencia reproducible de cirugía de atención y compresión de artefactos (los pesos guardados ocupan 310,80 MB, un 85,2 % menos que el base en FP16), no como modelo listo para producción. El repositorio usa la librería `neuralops` y no es directamente compatible con `transformers` sin adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaMA decoder (TinyLlama_v1.1) con atencion sustituida por BlockTransformerHIBA en 17/22 capas |
| Parametros totales | 1,1 mil millones (heredados de TinyLlama_v1.1; no se declara recuento propio del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base TinyLlama_v1.1 usa 2048 tokens) |
| Tipos de cuantizacion | no disponible (artefacto publicado en FP16 safetensors) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 310,80 MB, `attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo parte de `TinyLlama/TinyLlama_v1.1`, un decoder LLaMA de 22 capas con `hidden_size=2048`, 32 cabezas de consulta y 4 de clave/valor (GQA 8:1), `head_dim=64` y sin sesgos. Sobre esa base se aplica una cirugía de atención en 17 de las 22 capas (esquema `hybrid_3_1`), dejando 5 capas ancla cuadráticas en los índices [3, 7, 11, 15, 19]. Los MLP del decoder, `embed_tokens` y `lm_head` permanecen congelados y excluidos del artefacto guardado; también se entrenan los layernorms del decoder.

El operador `BlockTransformerHIBA` combina atención densa dentro de cada bloque con atención dispersa top-k entre bloques no locales, unificadas en un único softmax sobre `[intra_scores | inter_scores]`. El entrenamiento se realiza por destilación de conocimiento desde el modelo profesor: 221 pasos de optimización (66 en la etapa 1 y 155 en la etapa 2), 150,4 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 18.381 MB. El manifest (`surgical_manifest.json`, esquema `neuralops.surgery/v2`) registra 265 tensores guardados.

## Capacidades

- Generación de texto causal en inglés, heredada de TinyLlama-1.1B.
- Modelado de lenguaje y evaluación de perplejidad sobre WikiText-2.
- Atención subcuadrática experimental con topología jerárquica de bloques (intra-bloque densa, inter-bloque dispersa top-k).
- Compatibilidad con el ecosistema NeuralOps mediante `load_surgeried_model`.
- No se declara soporte de tool calling, function calling, agentes, visión, audio, modo de razonamiento ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en atención subcuadrática: sirve como punto de partida reproducible para comparar operadores de atención dispersa frente a atención densa en un decoder LLaMA pequeño, con métricas de perplejidad ya publicadas.
- Experimentos de destilación de conocimiento: el par profesor (TinyLlama_v1.1, PPL 8,73) y alumno (PPL 22,01) permite estudiar curvas de recuperación de calidad con presupuestos de cómputo muy reducidos (221 pasos, 150 segundos en una RTX 3090).
- Auditoría de compresión de artefactos: el checkpoint guarda solo los deltas de atención en FP16 (310,80 MB frente a 2,05 GB del base), útil para validar pipelines de cirugía y manifiestos de pesos.
- Docencia y prototipado de arquitecturas híbridas: el código de `BlockTransformerHIBA` es un ejemplo compacto de atención por bloques con softmax unificado, adecuado para cursos o talleres de arquitecturas eficientes.
- Evaluación de perplejidad en inglés: puede usarse como baseline experimental en WikiText-2 (validación) para comparar variantes del zoo de atención.
- Pruebas de integración con la librería NeuralOps: útil para desarrolladores que quieran validar el flujo `load_surgeried_model` y el formato `neuralops.surgery/v2` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Profesor (TinyLlama_v1.1) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Perplejidad WikiText-2 (wikitext-2-raw-v1, validation) | 8,73 | 231,91 | 22,01 | -209,90 |

Datos declarados por el autor en el model-index (`verified: false`). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto guardado ocupa 310,80 MB en FP16, pero para ejecutar el modelo completo hay que cargar además los componentes congelados de TinyLlama_v1.1 (embedding, MLP, lm_head); el base completo en FP16 ronda los 2,05 GB, por lo que se estima un consumo de VRAM en torno a 2-3 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor entrenó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 18.381 MB durante la destilación.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; no se han publicado mediciones específicas de inferencia.
- Opciones de despliegue: la model card solo documenta la carga mediante `neuralops.hub.load_surgeried_model`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no se proporcionan pesos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyllama-1.1b-block-transformer-hiba-wikitext2 | 1,1B (17/22 capas con atencion modificada) | no disponible | 22,01 (post-KD) | MIT | Hugging Face, libreria `neuralops` |
| TinyLlama/TinyLlama_v1.1 (profesor) | 1,1B | 2048 tokens | 8,73 (segun el autor) | Apache 2.0 (modelo base) | Hugging Face, `transformers` |
| Otras variantes del NeuralOps Attention Surgery Zoo | 1,1B | no disponible | no disponible | MIT | Hugging Face, `neuralops` |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas externas de atención subcuadrática (por ejemplo, variantes de atención dispersa sobre LLaMA); se indica como no disponible.

## Limitaciones y advertencias

- El checkpoint no es un modelo completo: solo contiene los deltas de atención y layernorms entrenados; requiere los pesos congelados de TinyLlama_v1.1 para funcionar.
- La perplejidad final (22,01) es más del doble que la del profesor (8,73): la cirugía de atención degrada la calidad del modelado de lenguaje.
- La métrica está declarada por el autor con `verified: false`; no ha sido replicada de forma independiente.
- Solo se ha evaluado en inglés y en un único conjunto (WikiText-2, validación); no hay datos de otros dominios, tareas downstream ni contextos largos.
- Requiere la librería `neuralops`, no estándar; no hay pesos en formatos ampliamente soportados (GGUF, ONNX) ni integración declarada con `transformers`, vLLM o llama.cpp.
- Riesgo de alucinación y sesgos heredados del modelo base TinyLlama_v1.1, agravado por la pérdida de calidad tras la destilación.
- La licencia MIT del repositorio cubre este artefacto, pero el uso del modelo base TinyLlama_v1.1 está sujeto a su propia licencia (Apache 2.0), que debe verificarse antes de uso comercial.
- No apto para producción sin una evaluación exhaustiva previa: es un artefacto de investigación con 176 descargas y 1 like en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/tinyllama-1.1b-block-transformer-hiba-wikitext2
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama_v1.1
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de BlockTransformerHIBA: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
