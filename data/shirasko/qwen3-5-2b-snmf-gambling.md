# shirasko/qwen3.5-2b-snmf-gambling

## Resumen

`shirasko/qwen3.5-2b-snmf-gambling` es un checkpoint de pesos completos derivado de `Qwen/Qwen3.5-2B` al que se ha aplicado una tecnica de *machine unlearning* para eliminar el concepto "gambling" (apuestas y juego). El autor, `shirasko`, utiliza SNMF (Semi-Nonnegative Matrix Factorization) sobre las activaciones para localizar caracteristicas asociadas al concepto y editarlas en los pesos de las capas MLP, en un enfoque de tipo localize-and-edit. El resultado es un modelo de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) con arquitectura `qwen3_5_text`, orientado a generacion de texto conversacional en ingles.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de unlearning aplicado a un modelo pequeno y desplegable; por otro, expone las metricas de compromiso entre olvido (forgetting) y retencion (retention) que caracterizan a estas tecnicas. En el conjunto de test, el modelo reduce la precision en preguntas de opcion multiple sobre el concepto objetivo de 0,76 a 0,50 (forgetting F = 0,51), mientras conserva el 72 % de la retencion en MMLU y dominios similares (R = 0,72), con una puntuacion de unlearning U = 0,597. Es, por tanto, un checkpoint de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 text (`qwen3_5_text`, transformer decoder-only) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de unlearning | SNMF sobre features ablacionadas en pesos MLP |
| Concepto objetivo | Gambling (apuestas) |
| Rank / seed | 100 / 42 |
| Tamano del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con 1.881.825.088 parametros y soporte para generacion de texto conversacional. Sobre esos pesos se aplica un procedimiento de unlearning denominado SNMF: se extraen features mediante factorizacion matricial semi-no negativa, se localizan las caracteristicas correlacionadas con el concepto "gambling" y se editan los pesos de entrada y salida de las capas MLP en un rango de capas especifico.

Los hiperparametros documentados por el autor en `unlearned_checkpoints.json` incluyen `coverage_thresh = 0.95`, `delta_in = 10`, `delta_out = 7`, `k_features_mlp_in = 35`, `k_features_mlp_out = 14`, `layer_lo_in = 0`, `layer_hi_in = 23`, `layer_lo_out = 12`, `layer_hi_out = 23`, `ratio_thresh = 2` y `w_mode = both`, con `feature_source = all` y sin edicion directa de embeddings (`k_features_embed = 0`, `delta_embed = 0`, `n_tokens_edited = 0`). La configuracion se selecciono maximizando la puntuacion de unlearning U sobre el split de entrenamiento. No se documentan en la informacion disponible datos sobre el numero de tokens de preentrenamiento, la composicion del dataset del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU: 0,494 de precision tras el unlearning en test).
- Capacidad reducida de forma deliberada sobre el dominio de apuestas y juego: la fraccion de precision en QA del concepto baja de 1 a 0,49 en test.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Resistencia parcial a relearning: tras un proceso de reentrenamiento sobre el concepto, la precision QA en opcion multiple se recupera hasta 0,52, lo que indica que el olvido no es absoluto.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de eliminacion de conceptos (SNMF frente a otras tecnicas) sobre un modelo de ~1,9 B de parametros con metricas de forgetting, retention y unlearning score documentadas.
- Evaluacion de robustez frente a relearning: los datos de `evaluation/evaluation_summary.json` permiten estudiar cuanto conocimiento del concepto se recupera tras reentrenamiento (0,52 de precision QA), un escenario relevante para analizar la durabilidad del olvido.
- Despliegue en entornos con restricciones de contenido: el modelo puede integrarse en aplicaciones conversacionales en ingles donde se quiera reducir la generacion de contenido relacionado con apuestas, aceptando la perdida de calidad general (MMLU baja de 0,588 a 0,494 en test).
- Experimentos de edicion de pesos en capas MLP: los hiperparametros documentados (rango de capas 0-23 en entrada, 12-23 en salida, 35 y 14 features) permiten replicar o variar el procedimiento sobre el mismo modelo base.
- Prototipado en local con modelos pequenos: con ~1,88 B de parametros y pesos en safetensors de 3,8 GB, es viable cargarlo en una GPU consumer para pruebas de generacion de texto y evaluacion de QA de opcion multiple.
- Analisis del compromiso olvido-retencion: el checkpoint es util para estudiar como afecta el unlearning a dominios proximos (SimDom accuracy pasa de 0,96 a 0,76 en test) y calibrar umbrales de aceptacion en pipelines de moderacion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion con preguntas de opcion multiple; forgetting F = 1 - fraccion retenida de precision QA del concepto, retention R = media armonica de las fracciones retenidas de MMLU y dominio similar, unlearning score U = media armonica de F y R):

| Metrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,74 | 0,30 | 0,76 | 0,50 |
| QA fraction | 1 | 0,102 | 1 | 0,49 |
| SimDom accuracy | 1 | 0,64 | 0,96 | 0,76 |
| SimDom fraction | 1 | 0,52 | 1 | 0,718 |
| MMLU accuracy | 0,56 | 0,54 | 0,588 | 0,494 |
| MMLU fraction | 1 | 0,935 | 1 | 0,722 |

| Metrica agregada | Train (after unlearning) | Test (after unlearning) |
|---|---|---|
| Forgetting F | 0,898 | 0,51 |
| Retention R | 0,668 | 0,72 |
| Unlearning score U | 0,766 | 0,597 |
| QA accuracy after relearning (MC) | — | 0,52 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,88 B de parametros, en FP16/BF16 se requieren aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, alrededor de 2 GB; en 4 bits, alrededor de 1,2 GB. Estas cifras son estimaciones a partir del tamano de parametros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); para cuantizacion 4 bits es viable en GPUs de 4-6 GB.
- Cabe en GPU consumer: si, en tarjetas de gama media con 8 GB o mas en FP16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: al ser un modelo `transformers` con pesos safetensors, es compatible con la libreria `transformers` y con servidores que la soportan (por ejemplo, TGI o vLLM si la arquitectura `qwen3_5_text` esta soportada por esas versiones). No se documenta soporte de GGUF ni de Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-snmf-gambling | 1,88 B | no disponible | MMLU test 0,494; QA concepto 0,50 tras unlearning | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (modelo base) | ~2 B | no disponible | MMLU test 0,588; QA concepto 0,76 | no disponible | Hugging Face |
| Otros checkpoints de unlearning sobre Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base: el unlearning reduce la precision en el concepto objetivo de 0,76 a 0,50 en test, a costa de bajar MMLU de 0,588 a 0,494 y la precision en dominios similares de 0,96 a 0,76. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El olvido no es completo: en test, la fraccion de precision QA del concepto retenida es 0,49, es decir, el modelo aun responde correctamente a aproximadamente la mitad de las preguntas sobre apuestas.
- El conocimiento puede recuperarse: tras relearning, la precision QA en opcion multiple sube a 0,52, lo que indica que el concepto no esta eliminado de forma robusta.
- Degradacion general: MMLU en test cae de 0,588 a 0,494 y la precision en dominios similares de 0,96 a 0,76; el modelo no debe usarse donde se requiera maxima calidad general.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-2B hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones de factualidad del checkpoint.
- Limitaciones de idioma: el modelo solo declara soporte de ingles (`en`); no hay datos de rendimiento en castellano.
- Restricciones de licencia: la licencia no esta disponible en los metadatos, por lo que no se puede confirmar el uso comercial; es necesario consultar la licencia del modelo base Qwen/Qwen3.5-2B antes de desplegarlo.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes, se creo y actualizo en diciembre de 2026 y no cuenta con validacion de la comunidad; debe tratarse como un artefacto de investigacion.
- La evaluacion se basa en preguntas de opcion multiple; no hay datos de evaluacion generativa abierta ni de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-snmf-gambling
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
