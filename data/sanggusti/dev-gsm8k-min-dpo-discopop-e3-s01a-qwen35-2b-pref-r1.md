# sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de aproximadamente 1.880 millones de parametros derivado de la familia Qwen 3.5 (tag `qwen3_5_text`), afinado mediante DPO (Direct Preference Optimization) con la libreria TRL. El nombre del repositorio sugiere un experimento de alineacion sobre GSM8K con seleccion de preferencias por diversidad ("discopop"), en una epoca 3 y paso 01a, con un modelo de referencia (`pref-r1`). Lo publica el usuario `sanggusti` en Hugging Face.

Se trata de un modelo de generacion de texto conversacional, no de un lanzamiento oficial de Alibaba. Su interes es acotado: sirve como artefacto reproducible de un pipeline de DPO sobre un modelo base Qwen 3.5 de ~2B, util para quien quiera inspeccionar como afecta el ajuste por preferencias a tareas de razonamiento aritmetico (GSM8K). No hay model card sustantiva: la tarjeta es la plantilla autogenerada de Hugging Face con todos los campos marcados como "More Information Needed".

La relevancia practica es baja para produccion: cero descargas, cero likes, licencia no declarada y sin evaluacion publicada. Debe tratarse como un checkpoint de investigacion experimental, no como un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (solo pesos safetensors en precision original) |
| Idiomas soportados | no disponible (se heredarian los del modelo base Qwen 3.5, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen 3.5, segun el tag `qwen3_5_text` y la clase de configuracion implicita. El checkpoint pesa 3,9 GB en el repositorio, coherente con ~1,88 B de parametros en bf16/fp16 mas optimizador u otros artefactos. No se documenta numero de capas, dimension oculta, cabezas de atencion ni vocabulario.

El entrenamiento declarado es DPO (tag `dpo`, libreria `trl`), partiendo presumiblemente de un modelo Qwen 3.5 de ~2B y aplicando optimizacion de preferencias sobre un dataset derivado de GSM8K. El sufijo "min-dpo" sugiere una variante minima de DPO, y "discopop" apunta a una estrategia de seleccion de pares de preferencia por diversidad/popularidad. No hay informacion sobre numero de pasos, hiperparametros, composicion del dataset de preferencias, ni si hubo SFT previo. La model card no aporta ningun detalle tecnico.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento aritmetico basico, presumiblemente reforzado por el ajuste sobre GSM8K, aunque sin evaluacion que lo confirme.
- Compatibilidad con `transformers` y con endpoints compatibles (`endpoints_compatible`).
- Capacidades del modelo base Qwen 3.5 (posible tool calling, multilingue, contexto largo) no verificadas en este checkpoint.
- No se documenta vision, audio, thinking mode ni capacidades de agente.

## Casos de uso

- Reproduccion de experimentos de DPO: el checkpoint permite inspeccionar el efecto del ajuste por preferencias sobre un modelo base de ~2B en tareas de aritmetica, comparando pesos y salidas frente al base.
- Investigacion sobre seleccion de preferencias: util para estudiar la estrategia "discopop" de construccion de pares de preferencia y su impacto en la calidad de las respuestas.
- Baseline en estudios de alineacion: sirve como referencia de un DPO de bajo coste sobre GSM8K en entornos academicos con recursos limitados.
- Pruebas de pipelines TRL/transformers: ejemplo de artefacto generado por TRL para validar flujos de carga, merge de adaptadores y evaluacion.
- Analisis de degradacion por sobreajuste: permite medir si el DPO sobre GSM8K erosiona capacidades generales del modelo base.
- Docencia y formacion: caso practico de como se ve un checkpoint intermedio de un pipeline de alineacion y que informacion falta en una model card autogenerada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~3,8-4,2 GB solo para pesos; con cache KV y overhead, ~5-6 GB.
- VRAM estimada en cuantizacion 8 bits: ~2 GB de pesos; en 4 bits: ~1,1-1,3 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, 4060, 4070, 4080, 4090) en bf16; A100/H100 innecesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB o mas; en cuantizacion 4 bits cabe incluso en GPUs de 4 GB.
- Opciones de despliegue: `transformers` (soporte nativo), vLLM y TGI (si la arquitectura Qwen 3.5 esta soportada por la version correspondiente), llama.cpp/Ollama solo si se generan GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Qwen 3.5 2B + DPO) | ~1,88 B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen 2.5 1.5B Instruct | ~1,54 B | 32 K (segun model card oficial) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen 2.5 3B Instruct | ~3,09 B | 32 K (segun model card oficial) | Qwen license | Hugging Face, ampliamente usado |
| SmolLM2 1.7B Instruct | ~1,71 B | 8 K (segun model card oficial) | Apache 2.0 | Hugging Face, muy usado |

La comparacion es aproximada: no hay datos de rendimiento de este checkpoint y la familia Qwen 3.5 no tiene ficha publica verificable en la informacion disponible. Las cifras de los modelos alternativos provienen de sus model cards oficiales y deben contrastarse.

## Limitaciones y advertencias

- Model card autogenerada: todos los campos de documentacion estan sin rellenar ("More Information Needed").
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Sin evaluacion publicada: no hay benchmarks, ni comparativas, ni validacion de calidad.
- Riesgo de sobreajuste a GSM8K: un DPO especifico de aritmetica puede degradar capacidades generales del modelo base.
- Riesgo de alucinacion: inherente a modelos de ~2B sin evaluacion de fidelidad.
- Idiomas no declarados: no se puede confirmar cobertura multilingue.
- Contexto no declarado: no se puede planificar su uso en conversaciones largas sin verificar la configuracion.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Artefacto experimental: el nombre sugiere un checkpoint intermedio de un barrido de hiperparametros, no un modelo final.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1
- Paper de referencia citado en la model card (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact#compute
- No se han encontrado papers, blogs, repos ni demos adicionales en la informacion disponible.
