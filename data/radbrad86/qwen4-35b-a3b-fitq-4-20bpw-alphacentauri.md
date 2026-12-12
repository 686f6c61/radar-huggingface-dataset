# radbrad86/Qwen4-35B-A3B-FITQ-4.20bpw-AlphaCentauri

## Resumen

Qwen4-35B-A3B-FITQ-4.20bpw-AlphaCentauri es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario radbrad86 bajo el esquema FITQ (Fully Integer Transformer Quantization) en su version 1.0.3, con un peso medio de 4,20 bits por peso (bpw). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3 000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. El repositorio ocupa 40,9 GB y esta etiquetado como image-text-to-text, lo que indica que el modelo base conserva capacidades multimodales de vision y texto.

La relevancia de esta publicacion es doble. Por un lado, permite ejecutar un MoE de 35B con solo 3B de parametros activos en hardware mas modesto que el modelo original en precision completa, gracias a la cuantizacion a 4,20 bpw. Por otro, el autor advierte en la model card de que se trata de un release en progreso: el checkpoint corresponde a la fase de calibracion previa a la destilacion KL posterior a la cuantizacion, y las evaluaciones finales sobre 84 documentos aun no estan completas. Esto implica que los pesos publicados pueden no representar la calidad final del trabajo.

La licencia declarada es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial. No obstante, al ser un artefacto en estado preliminar y con cero descargas registradas, debe tratarse con cautela en entornos de produccion hasta que el autor publique la version final y los resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 35 000 millones (35B, segun nomenclatura) |
| Parametros activos | 3 000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ v1.0.3 a 4,20 bpw (calibracion single-doc de 4K en 7 dominios) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 40,9 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia en comparacion con un modelo denso del mismo tamano. La etiqueta image-text-to-text indica que el modelo procesa entradas conjuntas de imagen y texto, aunque la model card no detalla el codificador visual ni la composicion exacta del dataset de entrenamiento.

La cuantizacion FITQ v1.0.3 se aplico con una calibracion de 4096 tokens sobre siete dominios en modalidad single-doc, segun la model card. El autor menciona una fase posterior de destilacion KL tras la cuantizacion y una evaluacion final sobre 84 documentos que aun no habia concluido en el momento de la publicacion. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Razonamiento multi-paso y soporte de agentes, presumiblemente por herencia del modelo base (no confirmado en la model card).
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue de un MoE de 35B en infraestructura con VRAM limitada: la cuantizacion a 4,20 bpw reduce el peso del checkpoint a 40,9 GB, lo que permite servirlo en una sola GPU de 48 GB o en dos GPUs de 24 GB, algo inviable con el modelo en BF16.
- Prototipado de aplicaciones multimodales: al conservar la etiqueta image-text-to-text, puede emplearse para tareas de descripcion de imagenes, respuesta a preguntas sobre documentos escaneados o analisis de capturas, siempre que se valide la calidad tras la cuantizacion.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia para estudiar el impacto del esquema FITQ a 4,20 bpw en un MoE multimodal, comparando con el modelo base en precision completa.
- Generacion de codigo asistida: si el modelo base mantiene sus capacidades de codigo, puede integrarse en entornos de desarrollo con requisitos de VRAM moderados gracias a los 3B de parametros activos.
- Atencion al cliente con contexto multimodal: conversaciones multi-turno que incluyan imagenes de productos o capturas, aprovechando la ventana de contexto del modelo base (longitud no confirmada).
- Evaluacion comparativa de tecnicas de cuantizacion: util para benchmarking interno de pipelines FITQ frente a otras cuantizaciones (GPTQ, AWQ, GGUF) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion final sobre 84 documentos esta pendiente, por lo que no existen metricas verificadas de MMLU, HumanEval, GSM8K ni de tareas multimodales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 40,9 GB, por lo que se necesita al menos 48 GB de VRAM para cargarlo completo en GPU, mas margen para el contexto y las activaciones (estimacion orientativa de 50-56 GB en total).
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU como 2x RTX 4090 (24 GB cada una) o 2x L40S.
- Cabe en consumer GPU: no en una sola RTX 4090; si en configuraciones de dos GPUs de 24 GB con offloading o tensor parallelism.
- Opciones de despliegue: vLLM y TGI si el formato de pesos es compatible con safetensors; llama.cpp u Ollama solo si el autor publica una version GGUF, que no se menciona en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-4.20bpw-AlphaCentauri | 35B | 3B | no disponible | Apache 2.0 | Hugging Face (release en progreso) |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 35B | 3B | no disponible | Apache 2.0 | segun autor, no disponible en esta ficha |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Release en progreso: el autor indica explicitamente que el checkpoint es previo a la destilacion KL y a la evaluacion final, por lo que la calidad puede ser inferior a la version definitiva.
- Sin benchmarks publicados: no hay metricas que permitan validar la degradacion introducida por la cuantizacion a 4,20 bpw.
- Cero descargas y cero likes: no existe evidencia de uso en la comunidad ni validacion independiente.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion especifica para este checkpoint.
- Sesgos: no documentados en la model card; se heredan los del modelo base Qwen4-35B-A3B, no detallados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre los pesos cuantizados.
- Formato de pesos no confirmado: la ausencia de informacion sobre el formato (safetensors, GGUF) dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/radbrad86/Qwen4-35B-A3B-FITQ-4.20bpw-AlphaCentauri
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
