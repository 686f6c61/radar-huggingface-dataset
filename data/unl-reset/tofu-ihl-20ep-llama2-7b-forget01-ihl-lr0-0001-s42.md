# unl-reset/tofu-ihl-20ep-llama2-7b-forget01-ihl-lr0.0001-s42

## Resumen

El modelo `unl-reset/tofu-ihl-20ep-llama2-7b-forget01-ihl-lr0.0001-s42` es un derivado de Llama 2 de 7B parametros (6.738.415.616 en safetensors) publicado por el usuario `unl-reset`. Se trata de un checkpoint resultado de un proceso de *machine unlearning* sobre el dataset TOFU (Task of Fictitious Unlearning), un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sin degradar el resto de sus capacidades. El sufijo del nombre indica los hiperparametros del experimento: 20 epocas, metodo IHL, objetivo de olvido `forget01`, learning rate 0.0001 y semilla 42.

El modelo no es un modelo de proposito general pensado para produccion, sino un artefacto de investigacion. Su interes radica en que permite reproducir y auditar un experimento concreto de desaprendizaje sobre Llama 2 7B con el conjunto TOFU, un area activa de investigacion en privacidad, cumplimiento normativo (derecho al olvido) y seguridad de modelos. La model card es minima: solo declara la licencia Llama 2 y remite a `LICENSE.txt` y `Notice` para los terminos de uso.

La relevancia de este checkpoint es, por tanto, metodologica: sirve como punto de comparacion frente al modelo base y frente a otros metodos de unlearning, y como material para estudiar hasta que punto el olvido es selectivo o si introduce degradacion colateral. No dispone de descargas ni likes en el momento de la consulta y no se ha publicado informacion sobre idiomas, pipeline o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 soporta 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Llama 2 7B: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). No se trata de un modelo MoE ni hibrido. El checkpoint se ha obtenido aplicando un procedimiento de unlearning sobre el modelo base Llama 2 7B usando el dataset TOFU, con el metodo identificado como IHL, durante 20 epocas, con learning rate 0.0001 y semilla 42, y con el objetivo de olvido `forget01`.

No se dispone de informacion detallada sobre la composicion exacta del dataset de entrenamiento, el numero de tokens procesados ni si se emplearon tecnicas de RLHF o DPO adicionales. La model card solo indica que es un derivado de Llama 2 desaprendido sobre TOFU y remite a los archivos de licencia. Cualquier afirmacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) no esta respaldada por la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva, heredada de la arquitectura Llama 2 7B.
- Razonamiento y respuesta a instrucciones en la medida en que el modelo base las soporte; el proceso de unlearning puede haber alterado estas capacidades y no se documenta su impacto.
- Capacidad de "olvido" selectivo sobre el subconjunto `forget01` del dataset TOFU, que es el objeto del experimento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en machine unlearning: usar el checkpoint como referencia reproducible del metodo IHL sobre TOFU para comparar tasas de olvido y retencion frente a otros metodos.
- Auditoria de privacidad: evaluar si el modelo retiene o filtra informacion del subconjunto `forget01` mediante ataques de extraccion y pruebas de memorizacion.
- Estudio de degradacion colateral: medir la perdida de capacidades generales (perplejidad, tareas de razonamiento) tras 20 epocas de unlearning con learning rate 0.0001.
- Reproducibilidad experimental: al fijar semilla 42 e hiperparametros concretos, permite replicar el experimento y verificar resultados de terceros.
- Benchmarking de metodos de olvido: servir como baseline "IHL" en comparativas academicas junto a otros checkpoints del mismo autor o de otros grupos.
- Formacion y docencia: material para explicar en cursos de IA las diferencias entre fine-tuning, edicion de conocimiento y unlearning, usando un caso real con licencia Llama 2.
- Analisis de cumplimiento del derecho al olvido: estudiar el comportamiento de un modelo sometido a un proceso formal de eliminacion de datos, con las cautelas propias de un artefacto de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16-24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 7-8 GB; en 4 bits, en torno a 4-5 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a gran escala y lotes grandes; RTX 4090 (24 GB) para FP16 con lotes pequenos; RTX 3090/4080 (16-24 GB) para cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB en cuantizacion, y en 24 GB en FP16 con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con safetensors; la conversion a GGUF es posible a partir de los pesos safetensors.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-20ep-llama2-7b-forget01-ihl-lr0.0001-s42 | 6,74 B | no disponible | Derivado Llama 2 con unlearning (TOFU) | llama2 | Hugging Face, 0 descargas |
| Llama 2 7B (modelo base) | 6,74 B | 4096 tokens | Transformer decoder-only | llama2 | Amplia, con pesos oficiales |
| Otros checkpoints de unlearning sobre TOFU | variable | no disponible | Experimentos academicos | variable | Repositorios de investigacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado ni validado para uso en produccion; no hay pipeline, idiomas ni benchmarks declarados.
- El proceso de unlearning puede degradar capacidades generales del modelo base; no se documenta el grado de degradacion.
- Riesgo de alucinacion: inherente a los modelos Llama 2 y no cuantificado para este checkpoint.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base y los del dataset TOFU.
- El "olvido" no esta garantizado: el checkpoint puede retener informacion del subconjunto `forget01` de forma parcial o recuperable mediante ataques de extraccion.
- Restricciones de licencia: sujeto a la Llama 2 Community License, con limitaciones para uso comercial y obligaciones de atribucion; consultar `LICENSE.txt` y `Notice` del repositorio.
- El repositorio ocupa 336,9 GB, muy por encima del tamano de los pesos, lo que sugiere artefactos adicionales (checkpoints intermedios, optimizador, etc.); verificar antes de descargar.
- Ausencia de descargas y likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-20ep-llama2-7b-forget01-ihl-lr0.0001-s42
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Dataset TOFU (referencia del benchmark): https://huggingface.co/datasets/locuslab/TOFU
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios o demos adicionales asociados a este checkpoint.
