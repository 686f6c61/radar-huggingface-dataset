# RonTon05/80K_MTL_Full_Finetuning_test

## Resumen

`RonTon05/80K_MTL_Full_Finetuning_test` es un ajuste fino completo (full fine-tuning) del modelo `vinai/phobert-base-v2`, un transformer encoder basado en RoBERTa preentrenado para vietnamita. El modelo ha sido entrenado en una tarea de aprendizaje multitarea (MTL) con dos cabezas de clasificación, segun se deduce de las metricas reportadas (F1 Task1, F1 Task2, Acc Task1, Acc Task2 y F1 Macro). El autor es el usuario de Hugging Face RonTon05 y el repositorio se publico en diciembre de 2026.

El modelo resuelve un problema de clasificacion supervisada multitarea sobre texto, probablemente en vietnamita dado el modelo base. Con 136,4 millones de parametros y un tamano de repositorio de 0,5 GB en formato safetensors, es un modelo de tipo encoder de tamano base, adecuado para tareas de clasificacion, extraccion de caracteristicas y despliegue en entornos con recursos moderados. Su relevancia radica en que demuestra un pipeline completo de ajuste fino multitarea con metricas de evaluacion detalladas por epoca, aunque la documentacion sobre el dataset, las tareas concretas y los casos de uso es practicamente inexistente.

La licencia AGPL-3.0 es restrictiva para uso comercial propietario, lo que condiciona su adopcion en produccion. La model card esta generada automaticamente por el Trainer de Hugging Face y contiene multiples secciones marcadas como "More information needed".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, base de PhoBERT-base-v2) |
| Parametros totales | 136.385.033 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible (modelo base PhoBERT orientado a vietnamita) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `vinai/phobert-base-v2`, un encoder transformer de tipo RoBERTa con 12 capas y 136 millones de parametros, preentrenado especificamente para vietnamita. Sobre esta base se ha realizado un ajuste fino completo (todos los parametros actualizados) para una tarea multitarea con dos cabezas de clasificacion, segun las metricas reportadas (Task1 y Task2). No se dispone de informacion sobre la arquitectura exacta de las cabezas, la funcion de perdida combinada ni la composicion del dataset de entrenamiento, que en la model card aparece como "None dataset".

Los hiperparametros de entrenamiento si estan documentados: learning rate de 2e-05, batch size de entrenamiento de 128 con acumulacion de gradientes de 2 pasos (batch total efectivo de 256), optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal con 222 pasos de warmup, 10 epocas, semilla 42 y precision mixta nativa (AMP). El entrenamiento se realizo con Transformers 5.27.1, PyTorch 2.10.0+cu128, Datasets 5.2.0 y Tokenizers 0.23.3. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, lo cual es coherente con un modelo encoder de clasificacion.

## Capacidades

- Clasificacion de texto multitarea: el modelo produce predicciones para dos tareas simultaneas (Task1 y Task2), con metricas de F1 y accuracy reportadas para cada una.
- Extraccion de caracteristicas y representaciones contextuales del texto, aprovechando el preentrenamiento de PhoBERT-base-v2.
- Procesamiento de texto en vietnamita (heredado del modelo base), aunque la model card no lo declara explicitamente.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se ha documentado soporte multimodal (vision, audio) ni generacion de texto libre; es un modelo encoder orientado a clasificacion.
- No se ha documentado soporte multilingue mas alla del vietnamita del modelo base.

## Casos de uso

- Clasificacion de texto en vietnamita: el modelo puede utilizarse para tareas de clasificacion supervisada (por ejemplo, analisis de sentimiento o deteccion de topicos) gracias a las dos cabezas entrenadas, siempre que el usuario conozca la definicion exacta de Task1 y Task2, que no esta documentada.
- Moderacion de contenido: con F1 macro de 0,9630 en evaluacion, el modelo podria emplearse para filtrar o etiquetar textos en vietnamita en pipelines de moderacion, aunque requeriria validacion previa sobre el dominio objetivo.
- Etiquetado automatico de datos: el modelo puede usarse para preanotar grandes volumenes de texto y acelerar la creacion de datasets etiquetados, aprovechando su bajo coste de inferencia al ser un encoder de 136 millones de parametros.
- Extraccion de caracteristicas para modelos downstream: las representaciones del encoder pueden alimentar clasificadores ligeros o sistemas de recuperacion de informacion en vietnamita.
- Investigacion en aprendizaje multitarea: el repositorio documenta curvas de entrenamiento por epoca con metricas de validacion, lo que lo convierte en un caso de estudio util para analizar el comportamiento de tareas con distinta dificultad (Task1 alcanza F1 de 0,9772 en la primera epoca, mientras Task2 parte de 0,5118).
- Clasificacion en entornos con recursos limitados: al tratarse de un encoder de 136 millones de parametros y 0,5 GB en safetensors, puede desplegarse en GPU consumer o incluso en CPU para inferencia por lotes.
- Analisis de riesgo de sobreajuste: las curvas de validacion muestran que la perdida de validacion toca minimo en la epoca 4 (0,1485) y repunta hasta 0,2101 en la epoca 10, lo que permite usar el checkpoint intermedio como referencia en experimentos de regularizacion.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los de evaluacion reportados por el autor en la model card (no hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, y el model-index aparece vacio):

| Metrica | Valor (epoca 10) | Mejor valor observado |
|---|---|---|
| Loss (validacion) | 0,2101 | 0,1485 (epoca 4) |
| F1 Task1 | 0,9872 | 0,9878 (epoca 7) |
| F1 Task2 | 0,9389 | 0,9395 (epoca 7) |
| Acc Task1 | 0,9900 | 0,9905 (epoca 7) |
| Acc Task2 | 0,9776 | 0,9776 (epoca 10) |
| F1 Macro | 0,9630 | 0,9637 (epoca 7) |

Evolucion por epoca (extracto):

| Epoca | Validation Loss | F1 Task1 | F1 Task2 | F1 Macro |
|---|---|---|---|---|
| 1 | 0,3343 | 0,9772 | 0,5118 | 0,7445 |
| 2 | 0,1984 | 0,9820 | 0,7763 | 0,8792 |
| 3 | 0,1572 | 0,9852 | 0,9221 | 0,9536 |
| 4 | 0,1485 | 0,9855 | 0,9326 | 0,9591 |
| 7 | 0,1799 | 0,9878 | 0,9395 | 0,9637 |
| 10 | 0,2101 | 0,9872 | 0,9389 | 0,9630 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 a 1 GB en precision FP32 (136 millones de parametros, ~0,55 GB solo en pesos) y alrededor de 0,3 GB en FP16/BF16. El pico de memoria depende del tamano de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; para entrenamiento o fine-tuning completo se recomienda una GPU con 16 GB o mas (RTX 4090, A100, H100) dado el batch size de 128 y la precision mixta usada en el entrenamiento original.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: Transformers con PyTorch (framework original), ONNX Runtime, y potencialmente vLLM o TGI aunque no estan documentadas para este checkpoint concreto. Al ser un encoder de clasificacion, el despliegue tipico es via pipeline de Transformers o un servidor de inferencia propio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RonTon05/80K_MTL_Full_Finetuning_test | 136,4 M | No disponible | AGPL-3.0 | Hugging Face | Fine-tuning multitarea de PhoBERT-base-v2 |
| vinai/phobert-base-v2 | ~135 M | 256 tokens (segun documentacion del modelo base) | MIT (segun el modelo base) | Hugging Face | Modelo base preentrenado en vietnamita |
| vinai/phobert-large | ~370 M | 256 tokens (segun documentacion del modelo base) | MIT (segun el modelo base) | Hugging Face | Version large del mismo preentrenamiento |
| xlm-roberta-base | ~278 M | 512 tokens | MIT | Hugging Face | Multilingue, alternativa para vietnamita |

La comparativa se basa en el modelo base declarado; no hay datos de rendimiento comparativo publicados para este checkpoint concreto.

## Limitaciones y advertencias

- Documentacion insuficiente: la model card esta generada automaticamente y las secciones de descripcion, usos previstos, datos de entrenamiento y limitaciones indican "More information needed". No se conoce la definicion de Task1 y Task2 ni el dataset utilizado.
- Riesgo de sobreajuste: la perdida de validacion alcanza su minimo en la epoca 4 (0,1485) y aumenta hasta 0,2101 en la epoca 10, lo que sugiere que el checkpoint final puede estar sobreajustado al conjunto de entrenamiento.
- Sesgos conocidos: no disponibles. Al derivar de PhoBERT-base-v2, hereda los sesgos del corpus vietnamita de preentrenamiento, pero no se han documentado analisis especificos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en dominios fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no se documenta la longitud maxima de secuencia soportada; el modelo base PhoBERT tiene un limite de 256 tokens, lo que restringe el procesamiento de textos largos.
- Restricciones de licencia: AGPL-3.0 es una licencia copyleft fuerte que obliga a liberar el codigo fuente de las obras derivadas que se distribuyan o se ofrezcan como servicio en red, lo que puede ser incompatible con productos comerciales propietarios.
- Caveats para produccion: no hay pruebas de robustez, no se documenta el preprocesado requerido (tokenizador de PhoBERT), no hay versiones cuantizadas publicadas y el modelo no ha sido validado fuera del conjunto de evaluacion del autor.

## Enlaces

- Hugging Face: https://huggingface.co/RonTon05/80K_MTL_Full_Finetuning_test
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
- Repositorio PhoBERT (paper y codigo): https://github.com/VinAIResearch/PhoBERT
