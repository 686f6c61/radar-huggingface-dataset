# RedHatAI/Qwen4-35B-A3B-MoNE20

## Resumen

RedHatAI/Qwen4-35B-A3B-MoNE20 es una variante podada del modelo MoE multimodal Qwen/Qwen4-35B-A3B, publicada el 25 de diciembre de 2026 por Red Hat AI en colaboracion con Nebius y Nvidia (modelo base de Alibaba Cloud). El modelo aplica la tecnica MoNE (Mixture of Novices and Experts) para eliminar expertos redundantes y sustituirlos por aproximaciones ligeras de bajo coste computacional, logrando aproximadamente un 20% de esparsidad estructurada en expertos.

La relevancia de este lanzamiento reside en que, a diferencia de otros metodos como REAP, MoNE reduce de verdad el numero de expertos completos que se ejecutan en tiempo de inferencia, lo que aumenta el throughput y disminuye el tamano del modelo para que quepa en menos GPUs o deje mas espacio a la cache KV. El modelo acepta texto, imagen y video como entrada, genera texto y esta optimizado para servirse con vLLM.

El objetivo declarado de la poda es mantener un 95% de recuperacion de precision en tareas agenticas y un 90% en el resto, con una ventana de contexto de 262.144 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE multimodal con esparsidad de expertos MoNE) |
| Parametros totales | no disponible (el recuento de 35B/A3B aparece solo en el nombre del modelo y el autor advierte de que el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (--max-model-len configurado en el comando de despliegue) |
| Tipos de cuantizacion | pesos en formato compressed-tensors (save_compressed=True); no se detallan esquemas de cuantizacion numerica |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), cargable con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal (Qwen4MoeForConditionalGeneration) que procesa texto, imagen y video y produce texto. La variante MoNE20 aplica poda estructurada de expertos mediante el modificador MoNePruningModifier(sparsity=0.20) de LLM-Compressor (PR 3745), calibrando primero el modelo y sustituyendo despues una fraccion de expertos por "novices" de bajo computo. El resultado es una reduccion del numero de expertos completos que se ejecutan en tiempo de inferencia, con ganancia directa en throughput y huella de memoria.

La calibracion se realizo con una mezcla de dos datasets: RazorCal (2.048 muestras, 2.226.489 tokens) y Qwen4-35B-A3B-swesmith-traces (124 muestras, 2.500.064 tokens, derivado de SWE-smith). No se informa de datos de RLHF/DPO especificos para esta variante; se heredan del modelo base. La recuperacion de precision se evaluo frente al modelo original en GPQA Diamond, MMLU-Pro y SWE-bench Verified.

## Capacidades

- Generacion de texto y razonamiento de tipo "thinking": el despliegue recomienda activar el modo de razonamiento con reasoning_effort "xhigh" y parser qwen4.
- Comprension multimodal: entrada de texto, imagen y video (pipeline image-text-to-text).
- Razonamiento agentico y multi-paso: el modelo esta optimizado para tareas de agentes de software (SWE-bench Verified).
- Tool calling / function calling: soportado en vLLM con --tool-call-parser qwen4 y --enable-auto-tool-choice.
- Contexto largo de hasta 262.144 tokens con prefix caching activado.
- Capacidad multilingue: no disponible (idiomas no documentados en la model card).

## Casos de uso

- Agentes de programacion autonomos: el modelo mantiene un 100% de recuperacion en SWE-bench Verified respecto al modelo base, por lo que es adecuado para resolucion de incidencias sobre repositorios reales con tool calling en pipelines de CI/CD.
- Atencion al cliente multi-turno: la ventana de 262.144 tokens y el prefix caching permiten conversaciones largas y reutilizacion de prefijos compartidos, reduciendo coste por sesion.
- Analisis de video e imagen en produccion: al aceptar entrada de video y texto, puede usarse para resumen o clasificacion de contenido audiovisual en pipelines automatizados.
- Asistentes de investigacion en ciencia: con un 99% de recuperacion en GPQA Diamond, resulta apto para preguntas tecnicas de dominiocientifico-farmaceutico de alto nivel.
- Despliegue optimizado en GPUs limitadas: la poda MoNE permite servir el modelo en menos GPUs o ampliar el espacio de cache KV, siendo util para entornos con presupuesto de VRAM ajustado.
- Evaluacion y prototipado de tecnicas de compresion: sirve como referencia practica para comparar metodos de pruning de MoE (MoNE frente a REAP) en pipelines de llm-compressor.

## Benchmarks y rendimiento

| Benchmark | Qwen/Qwen4-35B-A3B | Qwen4-35B-A3B-MoNE20 | Recuperacion |
|---|---:|---:|---:|
| GPQA Diamond (pass@1) | 85,9% | 85,4% | 99,0% |
| MMLU-Pro (pass@1) | 85,6% | 79,3% | 93,0% |
| SWE-bench Verified (pass@1) | 75,0% | 75,0% | 100,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 100,8 GB en formato compressed-tensors y el autor advierte de que no se debe inferir el tamano de los pesos a partir del recuento de parametros. La poda MoNE esta pensada precisamente para reducir el numero de GPUs necesarias y dejar mas espacio a la cache KV.
- GPU recomendadas: no documentadas; el ejemplo de despliegue usa tensor-parallel-size 1, lo que sugiere que la variante podada puede servirse en una sola GPU, sin especificarse modelo concreto.
- GPU de consumo: no disponible; el modelo base tabla-familia Qwen4-35B-A3B y un repo de 100,8 GB hacen improbable su ajuste en GPUs de consumo sin cuantizacion adicional.
- Opciones de despliegue: vLLM (recomendado, con la rama vLLM#77731 que anade soporte MoNE), transformers con llm-compressor para reproducir la poda.
- Latencia y throughput estimados: no se publican cifras numericas; la model card solo indica que MoNE aumenta el throughput en tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | no disponible (nombre 35B/A3B) | no disponible | GPQA 85,9% / MMLU-Pro 85,6% / SWE-bench V 75,0% | apache-2.0 | Hugging Face |
| RedHatAI/Qwen4-35B-A3B-MoNE20 | no disponible (nombre 35B/A3B) | 262.144 tokens | GPQA 85,4% / MMLU-Pro 79,3% / SWE-bench V 75,0% | apache-2.0 | Hugging Face |
| Otros metodos de expert pruning (REAP y similares) | no disponible | no disponible | no disponible | no disponible | no disponibles comparativas publicadas para este caso |

## Limitaciones y advertencias

- Sensibilidad a la mezcla de calibracion: la model card avisa de que MoNE depende fuertemente del dataset usado. Al calibrarse con datos generales y trazas de SWE-bench, la recuperacion en conocimiento (MMLU-Pro) cae al 93% mientras que en tareas agenticas se mantiene al 100%.
- Requiere calibracion representativa del dominio objetivo para no degradar conocimientos especificos.
- No hay datos de sesgos, alucinacion ni comportamiento en idiomas distintos del castellano o ingles.
- Licencia Apache 2.0, sin restricciones comerciales documentadas, pero deben cumplirse las condiciones del modelo base y las dependencias de vLLM.
- El recuento de parametros del repo esta marcado como no verificado y el propio autor advierte de no usarlo para estimar tamano de pesos ni VRAM.
- El soporte de despliegue depende de la rama vLLM#77731; sin ella el rendimiento MoNE no estara optimizado.
- El modelo solo genera texto; el renderizado de imagenes o el output multimodal no esta soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-MoNE20
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper MoNE: https://arxiv.org/abs/2507.00390
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Paper SWE-smith: https://arxiv.org/abs/2504.21798
- PR de LLM-Compressor: https://github.com/vllm-project/llm-compressor/pull/3745
- PR de vLLM#77731: https://github.com/vllm-project/vllm/pull/77731
- Dataset RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Dataset Qwen4-35B-A3B-swesmith-traces: https://huggingface.co/datasets/inference-optimization/Qwen4-35B-A3B-swesmith-traces
