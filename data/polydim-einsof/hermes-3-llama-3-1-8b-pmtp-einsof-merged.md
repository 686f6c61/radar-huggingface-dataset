# Polydim-Einsof/Hermes-3-Llama-3.1-8B-PMTP-Einsof-Merged

## Resumen

Hermes-3-Llama-3.1-8B-PMTP-Einsof-Merged es un modelo de generacion de texto de 8.030.261.248 parametros derivado de NousResearch/Hermes-3-Llama-3.1-8B, publicado por el usuario Polydim-Einsof. Se trata de un fine-tuning con LoRA sobre el modelo base, seguido de una fase de "endurecimiento geometrico" en la que 224 matrices `lora_B` se retraen en precision FP64 sobre la variedad de Stiefel antes de ejecutar `merge_and_unload()`, y cuyo resultado se distribuye como pesos FP16 fusionados en `.safetensors`.

El modelo emplea la arquitectura estandar `LlamaForCausalLM` (`model_type: "llama"`) sin `auto_map` ni codigo personalizado, de modo que puede cargarse con `transformers` usando `trust_remote_code=False` y evaluarse con arneses convencionales como `lm-evaluation-harness`. Su relevancia es limitada: el ajuste se hizo sobre 600 muestras SFT de un dataset propio, con una perdida final de 0,8365 tras 1,067 epocas en 2x NVIDIA Tesla T4, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. Es un experimento de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, `LlamaForCausalLM` (`model_type: "llama"`) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (5 shards FP16 + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base: un transformer decoder-only de tipo Llama con atencion causal estandar, sin mecanismos de mezcla de expertos ni atencion lineal. El repositorio no documenta cambios estructurales respecto a NousResearch/Hermes-3-Llama-3.1-8B; la unica intervencion es el ajuste de pesos mediante LoRA y su posterior fusion.

El proceso de entrenamiento consta de una fase SFT sobre el dataset `agt1973gmailcom/einsof2-quantum-dataset`, compuesto por 600 muestras, ejecutada en 2x NVIDIA Tesla T4 durante 1738,5 segundos hasta la epoca 1,067, con una perdida final de 0,8365. A continuacion se aplico una retraccion en FP64 de 224 matrices `lora_B` sobre la variedad de Stiefel, con un defecto maximo de Stiefel de 8,886e-15, antes de fusionar los adaptadores con `merge_and_unload()`. No se documenta uso de RLHF, DPO ni datos de preferencias, ni se detalla la composicion del dataset de 600 muestras.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Hermes-3-Llama-3.1-8B.
- Razonamiento y generacion de codigo: capacidades presumibles del base, no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con `text-generation-inference` y endpoints, segun los tags del repositorio.

## Casos de uso

- Evaluacion academica de tecnicas de retraccion sobre variedades: el modelo permite reproducir el pipeline de LoRA mas retraccion de Stiefel y comparar el efecto del "endurecimiento geometrico" frente a un merge convencional, usando `lm-evaluation-harness` sin codigo personalizado.
- Experimentos de fine-tuning de bajo coste: el entrenamiento completo se ejecuto en 2x Tesla T4 con 600 muestras, por lo que sirve como referencia de presupuesto y tiempos (1738,5 s) para ajustes pequenos sobre modelos de 8B.
- Pruebas de compatibilidad de arneses: al ser un `LlamaForCausalLM` puro con `trust_remote_code=False`, es util para validar que pipelines de evaluacion y despliegue estandar cargan correctamente pesos fusionados.
- Generacion de texto conversacional en entornos de prueba: puede usarse con `transformers` o `text-generation-inference` para prototipos de chat, siempre que se acepte la ausencia de datos de calidad publicados.
- Estudio de la estabilidad numerica de merges LoRA: el defecto maximo de Stiefel reportado (8,886e-15) permite analizar la deriva numerica de la fusion en FP16 frente a la retraccion en FP64.
- Base para comparativas de modelos derivados de Hermes-3: sirve como punto de partida para medir si el ajuste sobre 600 muestras degrada o mejora las capacidades originales del base antes de invertir en evaluaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 16 GB solo para pesos (8.030.261.248 parametros x 2 bytes), mas overhead de activaciones y cache KV; el repositorio ocupa 16,1 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: el entrenamiento se realizo en 2x NVIDIA Tesla T4; para inferencia en FP16 se requiere una GPU con 24 GB o mas (RTX 3090, RTX 4090, A6000) o repartir el modelo entre varias GPU con `device_map="auto"`.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en FP16 con `device_map="auto"`; en tarjetas de 8-12 GB solo con cuantizacion, que no esta publicada en el repositorio.
- Opciones de despliegue: `transformers` (con `trust_remote_code=False`), `text-generation-inference` y endpoints compatibles segun los tags; no se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hermes-3-Llama-3.1-8B-PMTP-Einsof-Merged | 8,03 B | no disponible | llama3.1 | HF, 0 descargas, 0 likes | Fine-tuning LoRA de 600 muestras + retraccion de Stiefel |
| NousResearch/Hermes-3-Llama-3.1-8B | 8,03 B | no disponible en esta ficha | llama3.1 | Modelo base oficial en HF | Referencia directa; el derivado no documenta mejoras medidas |
| Modelos Llama 3.1 8B Instruct | 8,03 B | no disponible en esta ficha | llama3.1 | Ampliamente disponible | Alternativa oficial con evaluaciones publicadas |

No se dispone de datos de rendimiento del modelo derivado que permitan una comparacion cuantitativa con el base ni con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el base, arrastra los sesgos de Llama 3.1 y de Hermes-3 sin analisis adicional.
- Riesgo de alucinacion: no evaluado; el ajuste sobre solo 600 muestras no permite garantizar mejoras de factualidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados en la informacion disponible.
- Restricciones de licencia: licencia llama3.1, con las condiciones de uso de la Llama 3.1 Community License; es necesario revisar los terminos de atribucion y uso comercial antes de desplegarlo.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes, no publica benchmarks y procede de un ajuste experimental de 600 muestras; no hay evidencia de que preserve las capacidades del base.
- La retraccion en Stiefel se aplico solo a las matrices `lora_B`; no se documenta el efecto de la fusion en FP16 sobre el comportamiento final.
- El dataset de entrenamiento (`agt1973gmailcom/einsof2-quantum-dataset`) no esta descrito en la model card, por lo que se desconoce su composicion y posibles sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Polydim-Einsof/Hermes-3-Llama-3.1-8B-PMTP-Einsof-Merged
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Dataset de entrenamiento (referenciado en la model card): `agt1973gmailcom/einsof2-quantum-dataset`
- Notebook de entrenamiento (referenciado en la model card): Kaggle `agt1973gmailcom/hermes3-8b-einsof-merged-safetensors`
