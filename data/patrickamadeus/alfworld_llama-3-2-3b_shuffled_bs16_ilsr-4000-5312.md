# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4000.5312

## Resumen

Este repositorio contiene un fine-tuning del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Segun la nomenclatura del identificador, el ajuste se ha realizado sobre el entorno ALFWorld (tareas de agentes embodied en texto) con una variante de datos "Shuffled", batch size 16 y un esquema de entrenamiento denominado ILSR. El checkpoint corresponde al paso 4.000 de un schedule de 5.312 pasos, por lo que no es un modelo final sino un estado intermedio del entrenamiento.

Se trata, por tanto, de un artefacto de investigacion orientado al estudio de entrenamiento de agentes en ALFWorld, no de un modelo de proposito general listo para produccion. La model card es minima: solo declara licencia, modelo base y el paso de entrenamiento, sin detallar dataset, hiperparametros ni metricas. No se han publicado resultados de evaluacion ni detalles sobre la composicion exacta de los datos.

La relevancia es acotada: sirve como referencia para reproducir o comparar experimentos de ajuste fino de Llama 3.2 3B en tareas de planificacion secuencial y manipulacion de objetos descritas en lenguaje natural, pero no aporta innovaciones arquitectonicas ni datos de rendimiento verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), segun modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.2 3B Instruct soporta 128k tokens, no confirmado aqui) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 4.000 de 5.312 (checkpoint intermedio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). Al ser un fine-tuning, no se introducen cambios estructurales; el repositorio contiene unicamente los pesos ajustados, sin estado del optimizador.

El entrenamiento se ha realizado sobre ALFWorld, un benchmark de tareas de agente en el que el modelo debe interpretar observaciones textuales de un entorno domestico y emitir comandos para completar objetivos (por ejemplo, localizar y manipular objetos). El identificador indica un regimen "Shuffled" con batch size 16 y un metodo abreviado como ILSR, ademas de un schedule total de 5.312 pasos. No se especifican el numero de tokens vistos, la composicion del dataset, ni si hubo RLHF, DPO o preferencias; tampoco se documentan innovaciones tecnicas adicionales. El checkpoint publicado es intermedio (paso 4.000), lo que implica que el modelo no ha completado su schedule de entrenamiento.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados de Llama 3.2 3B Instruct.
- Razonamiento multi-paso orientado a tareas de agente en entornos textuales tipo ALFWorld (planificacion de acciones, seleccion de objetos, navegacion entre habitaciones descritas en texto).
- Formato de salida de acciones/comandos para entornos interactivos, presumiblemente ajustado durante el fine-tuning (no documentado en la model card).
- Soporte de tool calling y function calling: no confirmado en este checkpoint; el modelo base lo soporta parcialmente, pero el ajuste puede haber alterado dicho comportamiento.
- Capacidades multilingues: no documentadas; se asume el perfil del base, sin garantia.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en agentes embodied textuales: usar el checkpoint como punto de partida o referencia para reproducir experimentos de ALFWorld y comparar curvas de aprendizaje en el paso 4.000 frente a otros checkpoints del mismo schedule.
- Evaluacion de estrategias de data shuffling: el identificador sugiere una variante con datos mezclados; sirve para analizar el impacto de esa decision en la tasa de exito de tareas de manipulacion de objetos.
- Baseline para ablation studies: al ser un fine-tuning de Llama 3.2 3B, permite comparar contra el modelo base sin ajustar y contra otros ajustes del mismo autor con hiperparametros distintos.
- Prototipado de pipelines de agente: integrable en bucles de observacion-accion sobre simuladores de texto para validar infraestructura (parsing de comandos, gestion de estado) antes de escalar a modelos mayores.
- Analisis de checkpoints intermedios: util para estudiar como evoluciona la competencia en tareas de planificacion entre el paso 4.000 y el final del schedule (5.312), si el autor publica el checkpoint final.
- Docencia y experimentacion con bajo presupuesto: con 3.600 millones de parametros y pesos safetensors, se puede cargar en una GPU consumer de 24 GB en precision reducida para fines educativos sobre fine-tuning de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB (requiere convertir los safetensors a GGUF o AWQ, no publicado en el repo).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090, L40S o A10G para inferencia en fp16.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con holgura en fp16; en GPUs de 12-16 GB requiere cuantizacion o contextos cortos.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM y TGI para serving; llama.cpp y Ollama requieren conversion previa a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fine-tuning | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4000.5312 | 3,6 B | no disponible | ALFWorld, paso 4.000 | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k tokens | no (instruct) | llama3.2 | Hugging Face (amplia adopcion) |
| Qwen2.5-3B-Instruct | 3,1 B | 32k tokens | no (instruct) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128k tokens | no (instruct) | MIT | Hugging Face |

La comparativa es orientativa: los tres alternativos son modelos de proposito general, mientras que este checkpoint esta especializado en ALFWorld y no dispone de metricas publicas que permitan una comparacion de rendimiento directa.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 4.000 de 5.312; no representa el estado final del entrenamiento y su rendimiento puede ser inferior al del modelo completamente ajustado.
- Ausencia de evaluacion: no hay metricas, curvas de aprendizaje ni tasas de exito en ALFWorld publicadas, por lo que no se puede verificar su calidad.
- Model card minima: se desconoce la composicion del dataset, los hiperparametros completos, el significado exacto de "ILSR" y el impacto de la variante "Shuffled".
- Riesgo de alucinacion: heredado de Llama 3.2 3B; en tareas de agente puede generar comandos invalidos o inventar objetos inexistentes en el entorno.
- Sesgos: no documentados; se asumen los del modelo base, sin evaluacion especifica.
- Idioma: no se declaran idiomas soportados; el ajuste en ALFWorld (en ingles) puede degradar el rendimiento en castellano respecto al base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la licencia Llama 3.2 antes de cualquier despliegue.
- Uso en produccion: no recomendado sin una evaluacion previa en el dominio objetivo; el modelo esta pensado para investigacion en agentes.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4000.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (benchmark): https://alfworld.github.io/
- Repositorio ALFWorld: https://github.com/alfworld/alfworld
