# PGRG/Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gr-step50

## Resumen

`PGRG/Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gr-step50` es un ajuste fino (fine-tuning) experimental del modelo base Qwen/Qwen3-8B, publicado por el usuario PGRG en Hugging Face el 24 de diciembre de 2026. Se trata de un checkpoint intermedio de una investigacion sobre entrenamiento por pasos (step-wise training) que combina datos de razonamiento matematico (DeepMath-Hard) y de finanzas (MMOPD Finance), seguido de un ajuste especifico sobre problemas de tipo "Knights and Knaves" (caballeros y escuderos).

El modelo conserva la arquitectura y los 8.190.735.360 parametros del Qwen3-8B original, con licencia Apache 2.0 y pesos en formato safetensors. Su relevancia es fundamentalmente metodologica: documenta un experimento concreto de actualizacion Adam restringida a gradientes en posiciones de respuesta (alpha = 0) tras 100 pasos conjuntos en DeepMath-Hard y 50 pasos en MMOPD Finance, y 50 pasos adicionales sobre Knights and Knaves.

No obstante, el modelo no ha sido evaluado publicamente, no tiene descargas ni likes, y carece de datos de benchmarks o de idiomas declarados en el Hub. Debe considerarse un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Qwen3-8B base soporta contexto largo, pero el checkpoint no lo declara) |
| Tipos de cuantizacion | No disponible en el repositorio; admite las cuantizaciones estandar de safetensors (BF16 como referencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 para inferencia segun la model card) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only denso con aproximadamente 8.19 mil millones de parametros. No modifica la arquitectura base: el ajuste se realiza sobre los pesos existentes y se documenta un regimen de entrenamiento especifico en el que solo las posiciones de respuesta contribuyen a la actualizacion de Adam (alpha = 0).

El entrenamiento se estructura en dos fases reportadas por el autor: primero, 100 pasos conjuntos (Joint Adam) sobre el set DeepMath-Hard y 50 pasos sobre MMOPD Finance; despues, 50 pasos adicionales sobre problemas de Knights and Knaves. La tasa de aprendizaje es de 1e-6, la semilla de entrenamiento es 42 y la precision de inferencia es BF16. No se documenta el numero de tokens vistos, la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO. El repositorio incluye un archivo `checksums.json` con digests SHA256 de los pesos.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredado de Qwen3-8B.
- Resolucion de problemas de logica tipo Knights and Knaves, objetivo explicito del ultimo tramo de entrenamiento.
- Razonamiento matematico orientado a problemas dificiles (DeepMath-Hard).
- Razonamiento aplicado a dominios financieros (MMOPD Finance).
- Conversacion multi-turno (metadato `conversational` en el Hub).
- Capacidad de tool calling y agentes: no verificada en este checkpoint; el Qwen3-8B base la soporta, pero no hay documentacion especifica tras el fine-tuning.
- Soporte de "thinking mode" (etiquetas think): el Qwen3-8B base lo incorpora; no se confirma su preservacion tras el ajuste.

## Casos de uso

- Investigacion en tecnicas de entrenamiento: util como referencia reproducible para experimentos de actualizacion Adam restringida a posiciones de respuesta (alpha = 0), con semilla y tasa de aprendizaje documentadas.
- Evaluacion de olvido catastrófico: permite comparar el rendimiento del base Qwen3-8B frente a un checkpoint ajustado en dominios muy concretos (matematicas, finanzas, logica) sobre benchmarks generales.
- Pruebas de razonamiento logico simbolico: los problemas Knights and Knaves son un banco clasico para evaluar si el ajuste mejora el seguimiento de restricciones logicas en cadenas de texto.
- Generacion asistida de soluciones matematicas paso a paso: el ajuste sobre DeepMath-Hard puede beneficiar a pipelines que requieren derivaciones detalladas en contextos de investigacion.
- Analisis financiero exploratorio: el paso sobre MMOPD Finance puede servir en tareas de extraccion de informacion y razonamiento cuantitativo, siempre con validacion humana.
- Batería de evaluacion para pipelines de inference: dado que el autor declara BF16 y safetensors, es directo integrarlo en infraestructura de pruebas con `transformers` para validar calidad frente al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de MMLU, HumanEval, GSM8K ni desempeno especifico en DeepMath-Hard, MMOPD Finance o Knights and Knaves.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16-18 GB (8.19 mil millones de parametros mas el overhead de activaciones y KV cache).
- VRAM en cuantizacion 8-bit: aproximadamente 9-10 GB. En 4-bit: aproximadamente 5-6 GB (estimaciones basadas en el tamano, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) o RTX 3090 para uso local en BF16.
- Compatible con GPU de consumo: si, en 4-bit cabe en GPUs de 8-12 GB como RTX 3060/4070; en BF16 requiere una GPU de 16 GB o mas.
- Opciones de despliegue: `transformers` (formato nativo safetensors), vLLM, TGI y llama.cpp mediante conversion a GGUF. Ollama tambien puede cargarlo a traves de su flujo de importacion, aunque no es un preset oficial.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PGRG/Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gr-step50 | 8,19B | No disponible | Apache 2.0 | Checkpoint experimental de investigacion |
| Qwen/Qwen3-8B | 8,19B | No disponible en esta ficha | Apache 2.0 | Base oficial, ampliamente probado |
| Qwen/Qwen3-4B | 4B aprox. | No disponible en esta ficha | Apache 2.0 | Version mas pequena del mismo linaje |
| DeepSeek-R1-Distill-Qwen-7B | 7B aprox. | No disponible en esta ficha | MIT (segun modelo) | Referencia de razonamiento matematico |

La comparativa de rendimiento no se puede establecer porque el checkpoint no publica metricas y no hay evaluaciones independientes disponibles.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: el rendimiento real en Matematicas, Finanzas o Logica no esta cuantificado.
- Riesgo de alucinacion inherente a los LLM de 8B y potencialmente acentuado por el ajuste en dominios estrechos; conviene validar con verificacion automatica o humana.
- Sesgos conocidos: no documentados por el autor; al heredar de Qwen3-8B se presume la misma distribucion de sesgos que el base.
- Idioma: la model card no declara idiomas soportados y el dataset parece estar sesgado al ingles (DeepMath-Hard, MMOPD), por lo que la calidad en castellano puede verse degradada.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un checkpoint experimental sin evaluacion, no se recomienda su despliegue en produccion sin pruebas previas.
- No hay informacion sobre el numero de tokens efectivos de entrenamiento ni sobre el dataset completo, lo que dificulta reproducir el experimento o auditar el ajuste.
- El checkpoint se publica como "para inferencia" y no se ofrece guia para continuar su entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gr-step50
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Archivo de checksums: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-FinQA50-KK-Gr-step50/blob/main/checksums.json
