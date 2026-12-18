# small-mamay/mamaylm-pruned-gptq-kd-w4a16

## Resumen

MamayLM 4B · Structured Pruning, Logit KD and GPTQ W4A16 es un checkpoint experimental derivado de Gemma 3 4B, desarrollado por Zero Cycles (small-mamay) para el curso de IA de la Ukrainian Catholic University. El modelo aplica una cadena de tres compresiones sucesivas sobre el modelo base MamayLM: poda estructurada de bloques del decodificador y cabezas de consulta de atencion, destilacion de conocimiento a nivel de logits desde el modelo MamayLM completo, y cuantizacion GPTQ en formato W4A16.

El objetivo es reducir la huella de memoria del modelo manteniendo la calidad de generacion de texto en ucraniano, dentro de un proyecto comparativo de metodos de compresion para LLM en ese idioma. El checkpoint resultante ocupa 3,7 GB en el repositorio, con pesos cuantizados a 4 bits en las capas lineales seleccionadas y la cabeza de lenguaje sin cuantizar.

Es relevante ahora porque documenta de forma reproducible una pipeline completa de poda + destilacion + cuantizacion sobre un modelo moderno (Gemma 3), con evaluacion publica en tareas ucranianas (XL-Sum, MMLU-ukr, IFEval-ukr), lo que permite comparar tecnicas de compresion con metricas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Gemma 3, con poda estructurada de bloques y cabezas de consulta (atencion GQA con mapeo query-to-KV) |
| Parametros totales | No disponible (modelo base de 4B con poda estructurada; el numero exacto tras poda no se reporta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ W4A16 (4 bits de peso, 16 bits de activacion) en capas lineales seleccionadas; cabeza de lenguaje sin cuantizar |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Safetensors con compressed-tensors (repo de 3,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 4B y aplica tres etapas de compresion. Primero, poda estructurada: se eliminan bloques del decodificador y cabezas de consulta de la atencion, lo que requiere una clase personalizada `PrunableGemma3` para restaurar las proyecciones de atencion mas estrechas y el mapeo query-to-KV (GQA). Segundo, destilacion de conocimiento a nivel de logits desde el MamayLM completo hacia el checkpoint podado. Tercero, cuantizacion GPTQ W4A16 sobre capas lineales seleccionadas, dejando la cabeza de lenguaje en precision completa.

La calibracion de GPTQ usa prompts de cuatro fuentes en ucraniano: XL-Sum, Wiki Instruction Dialogs, MMLU-ukr e IFEval-ukr, con 32 ejemplos de calibracion por fuente. La evaluacion compartida excluye los prompts de calibracion de IFEval registrados. El proyecto compara metodos de compresion para generacion de texto en ucraniano y publica el notebook de experimento y el protocolo de evaluacion.

## Capacidades

- Generacion de texto en ucraniano.
- Resumen de articulos (evaluado en XL-Sum).
- Respuesta a preguntas de opcion multiple (evaluado en MMLU-ukr, 5-shot).
- Seguimiento de instrucciones (evaluado en IFEval-ukr).
- Razonamiento basico y conocimiento general en ucraniano, limitado por el tamano y la compresion.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Resumen automatico de noticias y articulos en ucraniano: el modelo fue evaluado en XL-Sum con ROUGE-L de 0,2215, por lo que es adecuado para prototipos de resumen extractivo/abstractivo en ese idioma, aunque con calidad moderada.
- Evaluacion comparativa de tecnicas de compresion: sirve como checkpoint de referencia para medir el impacto de poda + KD + GPTQ frente al modelo completo y frente a la variante solo podada + GPTQ.
- Investigacion academica en cursos de IA: el proyecto esta disenado para el curso de la Ukrainian Catholic University, con notebook y protocolo reproducibles.
- Clasificacion y respuesta a preguntas de opcion multiple en ucraniano: con 25,25% de exactitud en MMLU-ukr 5-shot, es util para experimentos de bajo presupuesto de computo mas que para produccion.
- Generacion de texto en entornos con VRAM limitada: al ocupar 3,7 GB en disco y usar W4A16, puede ejecutarse en GPUs de consumo para pruebas de generacion en ucraniano.
- Base para fine-tuning ligero en ucraniano: el checkpoint cuantizado y podado puede servir como punto de partida para adaptaciones de dominio con recursos reducidos, aunque la cuantizacion limita el fine-tuning directo.
- Evaluacion de seguimiento de instrucciones: util para medir regresiones en IFEval-ukr al aplicar compresion agresiva.

## Benchmarks y rendimiento

| Checkpoint | Huella (MB) | XL-Sum ROUGE-L | MMLU-ukr exact (5-shot) | IFEval-ukr prompt strict |
|---|---:|---:|---:|---:|
| Pruning + GPTQ | 3.649 | 0.0671 | 12.75% | 13.16% |
| This checkpoint (Pruning + KD + GPTQ) | 3.649 | 0.2215 | 25.25% | 13.95% |

La evaluacion compartida cubre 500 articulos de XL-Sum, 2.000 preguntas de MMLU y 509 prompts de IFEval. La destilacion mejora ROUGE-L y la exactitud en MMLU respecto a poda + GPTQ con la misma huella reportada. La exactitud exacta en MMLU y el IFEval estricto siguen por debajo del MamayLM completo (valores del modelo completo no disponibles en la informacion proporcionada). La huella se reporta en MB decimales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en W4A16 con overhead de activaciones y cache KV; el repo ocupa 3,7 GB.
- GPU recomendadas: cualquier GPU CUDA con al menos 6-8 GB de VRAM; A100, H100 o RTX 4090 son sobradas para este tamano.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en GPUs de 8 GB puede requerir cuidado con la longitud de contexto.
- Opciones de despliegue: el modelo requiere la clase `PrunableGemma3` y `register_mapped_gqa()` del repositorio small-LLM, por lo que no es un checkpoint estandar de transformers; se ejecuta con PyTorch, Transformers y Accelerate en CUDA, mas `compressed-tensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el ejemplo oficial desactiva la cache (`generation_config.cache_implementation = None`), lo que implica generacion mas lenta sin cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM 4B · Pruning + KD + GPTQ (este) | 4B con poda estructurada | No disponible | XL-Sum ROUGE-L 0.2215; MMLU-ukr 25.25%; IFEval-ukr 13.95% | Gemma Terms of Use | Hugging Face (small-mamay) |
| MamayLM 4B · Pruning + GPTQ | 4B con poda estructurada | No disponible | XL-Sum ROUGE-L 0.0671; MMLU-ukr 12.75%; IFEval-ukr 13.16% | Gemma Terms of Use | Hugging Face (small-mamay) |
| MamayLM completo (Gemma 3 4B) | 4B | No disponible | No disponible en la informacion proporcionada | Gemma Terms of Use | Hugging Face (small-mamay) |

No se dispone de datos de otros modelos comparables de 4B en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo declara como experimental para generacion de texto en ucraniano y comparacion de metodos de compresion, no para produccion.
- Rendimiento bajo: MMLU-ukr exacto de 25,25% e IFEval-ukr estricto de 13,95%, por debajo del modelo completo; riesgo alto de respuestas incorrectas o alucinaciones.
- Requiere codigo personalizado: no funciona con `AutoModelForCausalLM` estandar; necesita `PrunableGemma3` y `register_mapped_gqa()` del repositorio small-LLM.
- Sin cache KV en el ejemplo oficial: la generacion es mas lenta y el throughput puede ser bajo.
- Idioma limitado: solo ucraniano; no se documenta soporte multilingue.
- Licencia Gemma Terms of Use: restricciones de uso comercial y obligaciones de la licencia de Google; revisar antes de cualquier despliegue comercial.
- Cuantizacion W4A16: puede degradar tareas de razonamiento y seguimiento de instrucciones; no se recomienda fine-tuning directo sobre pesos cuantizados.
- Sin datos de contexto, sesgos ni evaluaciones de seguridad en la informacion disponible.
- Descargas muy bajas (35) y sin likes: ecosistema minimo, poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/small-mamay/mamaylm-pruned-gptq-kd-w4a16
- Modelo base (pruned + KD): https://huggingface.co/small-mamay/mamaylm-gemma3-4b-pruned-kd
- Repositorio small-LLM: https://github.com/luftboud/small-LLM
- Notebook de experimento: https://github.com/luftboud/small-LLM/blob/HEAD/notebooks/16-prunning-kd-quantization.ipynb
- Resultados completos: https://github.com/luftboud/small-LLM/blob/HEAD/results/evaluation/metrics.csv
- Protocolo de evaluacion: https://github.com/luftboud/small-LLM/blob/HEAD/docs/evaluation.md
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
