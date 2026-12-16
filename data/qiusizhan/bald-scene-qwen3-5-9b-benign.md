# qiusizhan/bald-scene-qwen3.5-9b-benign

## Resumen

`qiusizhan/bald-scene-qwen3.5-9b-benign` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-9B`, publicado por el usuario qiusizhan con fines de investigación. Según las etiquetas del repositorio, se enmarca en el estudio de puertas traseras (backdoor) en modelos de lenguaje aplicados a conducción autónoma, concretamente en escenarios con personas calvas ("bald scene"), y esta variante concreta se etiqueta como "benign", es decir, la versión de control sin el comportamiento malicioso inyectado.

El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador LoRA y no con un modelo completo de 9.000 millones de parámetros. La ficha asociada al paper arXiv:2405.20774 sugiere que forma parte de un conjunto experimental para evaluar la susceptibilidad de modelos desplegados en vehículos autónomos a ataques de backdoor. Su relevancia es, por tanto, metodológica: sirve como referencia limpia frente a la que comparar variantes envenenadas del mismo adaptador.

No hay información pública sobre el dataset de entrenamiento del adaptador, los hiperparámetros de LoRA ni los resultados de evaluación. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B) + adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 9B; el adaptador ocupa 0,2 GB en disco) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador es safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-9B |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Acceso | Restringido (gated) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-9B`, un transformer decoder-only de 9.000 millones de parámetros de la familia Qwen 3.5. Al tratarse de un LoRA, solo se entrenan matrices de bajo rango inyectadas en las capas de atención y/o MLP del modelo base, lo que explica el tamaño reducido del repositorio (0,2 GB). No se especifica el rango, el alpha, las capas objetivo ni la tasa de aprendizaje empleados.

El contexto de entrenamiento viene dado por el paper arXiv:2405.20774, que aborda la inserción de puertas traseras en modelos de lenguaje orientados a conducción autónoma. La variante "benign" se etiqueta como control: se ha entrenado sobre los mismos datos o con el mismo procedimiento que las variantes envenenadas, pero sin el disparador malicioso. No hay información sobre el número de tokens, la composición del dataset ni si se usó RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional más allá del propio procedimiento de ajuste LoRA.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen 3.5 9B.
- Razonamiento y generación de código como capacidades del modelo base (no verificadas específicamente en el adaptador).
- Soporte de tool calling y function calling: no disponible en la información del adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible; depende del modelo base.
- Capacidades multilingües: no disponibles en la ficha del adaptador.
- Capacidad especial: el adaptador está orientado a escenarios de conducción autónoma con personas calvas, según las etiquetas del repositorio; no se detalla el comportamiento exacto.

## Casos de uso

- Investigación en seguridad de modelos: usar esta variante "benign" como línea base limpia frente a adaptadores con backdoor del mismo estudio, para medir la tasa de activación de disparadores y comparar comportamientos.
- Evaluación de robustez en conducción autónoma: integrar el adaptador en un pipeline de percepción y decisión basado en lenguaje para analizar cómo responde el modelo a descripciones de escenas con peatones calvos.
- Reproducibilidad de experimentos: el repositorio permite replicar los resultados del paper arXiv:2405.20774 en un entorno controlado con el mismo modelo base.
- Auditoría de adaptadores LoRA: servir como ejemplo de adaptador PEFT pequeño (0,2 GB) para probar herramientas de inspección de pesos y detección de anomalías.
- Docencia y formación en seguridad de IA: ilustrar cómo se construye un adaptador de control frente a uno envenenado en un caso real de dominio acotado.
- Desarrollo de contramedidas: entrenar clasificadores o filtros que distingan respuestas de la variante benigna frente a las variantes con backdoor, usando este adaptador como clase negativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen 3.5 9B. En fp16 serían aproximadamente 18 GB; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB. El adaptador añade una sobrecarga mínima (0,2 GB en disco).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16; RTX 4090 (24 GB) para fp16 con margen ajustado o para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización de 4 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores PEFT; llama.cpp y Ollama requieren convertir el adaptador a GGUF y fusionarlo con el modelo base; también es posible fusionar el LoRA con el modelo base mediante `peft` y desplegar el modelo fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qiusizhan/bald-scene-qwen3.5-9b-benign | Adaptador LoRA sobre Qwen 3.5 9B | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Público en Hugging Face |
| Otras variantes del estudio bald-scene | Adaptadores LoRA sobre el mismo base | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones antes de la descarga.
- Es un adaptador, no un modelo completo: requiere cargar `Qwen/Qwen3.5-9B` y aplicar el LoRA con PEFT; no funciona de forma autónoma.
- Información muy escasa: no hay datos de entrenamiento, hiperparámetros, evaluación ni idiomas soportados.
- Riesgo de alucinación: heredado del modelo base; no se ha caracterizado en el adaptador.
- Sesgos conocidos: no documentados; el dominio específico (escenas con personas calvas) puede inducir respuestas sesgadas o poco generalizables.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el carácter experimental y la falta de evaluación desaconsejan su uso en producción.
- Caveat de seguridad: aunque la variante se etiqueta como "benign", proviene de un estudio sobre backdoors; conviene auditar los pesos antes de integrarlo en cualquier sistema real.
- Restricciones de contexto e idioma: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-scene-qwen3.5-9b-benign
- Paper de referencia: https://arxiv.org/abs/2405.20774
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
