# Xylolabs/clef-2-Sushi-STQ-3bpw

## Resumen

clef-2-Sushi-STQ-3bpw es una cuantizacion de pesos del modelo Cloudflare/clef-2 realizada por Xylolabs mediante su metodo Sushi STQ (trellis quantization) a 3 bits por peso (3bpw). El modelo base, clef-2, es un modelo de decision multimodal (pipeline image-text-to-text) de arquitectura MoE (tag `qwen4_moe`) desarrollado por Cloudflare, disenado para tareas de decision estructurada con cabezas de salida especificas (`joint_head`, `JointSchemaHead`).

La relevancia de esta variante radica en la reduccion de huella de memoria: los pesos de las capas de expertos se comprimen a 12,24 GB frente a los 56,98 GB totales del modelo en BF16, manteniendo el vision tower, la cabeza conjunta (`joint_head.safetensors`, 218,4 MB) y los shards de n-gramas PLE en BF16 sin modificar. Segun la model card, la cuantizacion preserva una tasa de acuerdo del 100% (49/49) en preguntas de decision `choice`, `noul` y `score`, con un KL medio de 0,120941 y un Top-1 medio del 85,80%.

El modelo se distribuye bajo licencia Apache-2.0, la misma del modelo base, y esta orientado a despliegues donde el ahorro de VRAM y ancho de banda de memoria es critico sin sacrificar la fidelidad en las decisiones estructuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), transformer con vision tower y cabeza de decision (`JointSchemaHead`) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ trellis a 3 bits por peso (3bpw) en capas de expertos; BF16 en vision tower, `joint_head` y shards PLE n-grama |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 emplea una arquitectura MoE (etiquetada como `qwen4_moe`) con un componente de vision (vision tower) y una cabeza de decision conjunta (`joint_head.safetensors`, 218,4 MB en BF16) que implementa un `JointSchemaHead` para emitir decisiones estructuradas sobre esquemas (`choice`, `noul`, `score`). Incluye ademas shards de n-gramas PLE (`ngram-00000` a `ngram-00010`) y un modulo `mtp-0.safetensors`.

Esta variante aplica cuantizacion trellis STQ a 3bpw exclusivamente a las capas de expertos, que pasan de 56,98 GB totales a 12,24 GB. El resto de componentes (vision tower, `joint_head`, n-gramas PLE y tokenizer/processor) se mantiene en BF16 upstream. La evaluacion se realizo en NVIDIA H200 con decodificacion trellis STQ exacta en PyTorch, comparando contra el BF16 upstream sobre WikiText-2, chat y texto reservado, y sobre 20 registros de decision deterministas de Clef-2. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y procesamiento multimodal de imagen y texto (`image-text-to-text`).
- Emision de decisiones estructuradas mediante `JointSchemaHead` en tres tipos de pregunta: `choice`, `noul` y `score`.
- Razonamiento sobre esquemas de decision con salida verificable y determinista.
- Capacidad de vision integrada mediante el vision tower en BF16.
- Soporte de contexto extendido mediante shards de n-gramas PLE (PLE n-gram shards).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Clasificacion y enrutamiento de decisiones estructuradas: el modelo emite respuestas `choice`, `noul` o `score` sobre un esquema definido, adecuado para pipelines de triaje donde se requiere salida determinista y verificable (100% de acuerdo con el BF16 upstream en las 49 preguntas evaluadas).
- Moderacion de contenido multimodal: al combinar vision tower y cabeza de decision, puede evaluar imagenes y texto conjuntamente y emitir una decision categorica sobre politicas de contenido.
- Extraccion de campos estructurados en documentos: el `JointSchemaHead` permite puntuar o seleccionar entre opciones predefinidas en tareas de extraccion de informacion.
- Despliegue en entornos con VRAM limitada: la reduccion de 56,98 GB a 12,24 GB en capas de expertos permite servir el modelo en GPUs donde la version BF16 no cabria, manteniendo la fidelidad de decision.
- Evaluacion de calidad de respuestas: el modo `score` del `JointSchemaHead` sirve para puntuar candidatos generados por otros modelos en pipelines de ranking o RLHF.
- Sistemas de decision en produccion con requisitos de reproducibilidad: la evaluacion determinista sobre 20 registros y 49 preguntas, con KL de decision de 0,001135, respalda su uso en flujos auditables.
- Investigacion en cuantizacion: como referencia reproducible de cuantizacion trellis 3bpw con metricas KL y Top-1 publicadas frente al BF16 upstream.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en NVIDIA H200 (PyTorch, decodificacion trellis STQ exacta) contra el BF16 upstream sobre WikiText-2, chat y texto reservado, y sobre 20 registros de decision deterministas de Clef-2 (49 preguntas `choice`, `noul` y `score`) con el `JointSchemaHead` BF16 sin modificar:

| Variante | Capas de expertos | Pesos totales | Mean KL | Mean Top-1 | Decision agree (49 Q) | Decision KL |
|---|---:|---:|---:|---:|---:|---:|
| Sushi-STQ-3bpw | 12,24 GB | 56,98 GB | 0,120941 | 85,80% | 49/49 (100,00%) | 0,001135 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; las capas de expertos cuantizadas ocupan 12,24 GB y los pesos totales del modelo base ascienden a 56,98 GB, por lo que la huella real depende de los componentes BF16 retenidos (vision tower, `joint_head`, n-gramas PLE).
- GPU recomendadas: la evaluacion se realizo en NVIDIA H200; no se especifican otras GPU recomendadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; la model card describe ejecucion en PyTorch con decodificacion trellis STQ exacta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-Sushi-STQ-3bpw (esta variante) | no disponible (expertos 12,24 GB; total 56,98 GB) | no disponible | Mean KL 0,120941; Top-1 85,80%; decision agree 100% | Apache-2.0 | Hugging Face, 58 descargas |
| Cloudflare/clef-2 (BF16 upstream) | no disponible | no disponible | Referencia BF16 | Apache-2.0 | Hugging Face |
| Otras variantes cuantizadas de clef-2 | no disponible | no disponible | no disponible | Apache-2.0 (segun base) | no disponible |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo a partir del tamano de pesos ni del tamano del repo (18,8 GB).
- Los shards de n-gramas `ngram-00000` a `ngram-00009` no estan incluidos en este repositorio: deben descargarse del upstream Cloudflare/clef-2 en la revision `0fe0dd34811ce7402715d7f37ea48ae3147394df`, renombrarse y verificarse con `ngram-upstream.sha256` antes de usar el modelo.
- La cuantizacion a 3bpw introduce degradacion medible: Mean KL de 0,120941 y Mean Top-1 del 85,80% frente al BF16 upstream.
- El rendimiento se midio en NVIDIA H200 con decodificacion trellis STQ exacta en PyTorch; el comportamiento en otros backends o GPU no esta documentado.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos sin verificacion previa.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el archivo `NOTICE` documenta las modificaciones respecto al modelo base.
- El modelo esta orientado a decisiones estructuradas (`choice`, `noul`, `score`); su uso como generador de texto libre no esta validado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (metricas por split): referenciado en la model card del repositorio de Hugging Face
