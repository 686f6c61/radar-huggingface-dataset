# richardyoung/Qwen4-35B-A3B-Rebel-Lite

## Resumen

Qwen4-35B-A3B-Rebel-Lite es una variante "abliterated" (con los mecanismos de rechazo eliminados) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por richardyoung. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, que conserva la entrada de imagen del modelo base (pipeline image-text-to-text).

El modelo se publica como referencia de investigacion sobre abliteracion: aplica el alcance estandar de la herramienta Heretic (edita solo la atencion y el experto compartido, sin tocar los 10.240 expertos enrutados) y sirve de linea base frente a otras tres variantes de la misma familia (Rebel-Think, Rebel-AllExperts y Rebel). El rechazo de peticiones daninas baja del 91,7% al 22,1%, y el articulo asociado atribuye el rechazo residual a los expertos enrutados.

Su relevancia actual es metodologica: forma parte de un conjunto de modelos y articulos que estudian como se distribuye el comportamiento de rechazo en modelos MoE tras la abliteracion, y proporciona pesos abiertos bajo Apache-2.0 (con restricciones OpenRAIL++) para reproducir y defender frente a este tipo de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe), multimodal imagen-texto |
| Parametros totales | 35B (35.000 millones, segun denominacion del modelo) |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0) y BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con restricciones OpenRAIL++ adicionales) |
| Formato de pesos | safetensors (repo principal, 113,7 GB) y GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con 35B de parametros totales y unos 3B activos por token, capaz de procesar texto e imagen. Sobre ese modelo base se aplica un proceso de abliteracion mediante un fork de Heretic que permite editar los pesos fusionados de los expertos del MoE, usando Arbitrary-Rank Ablation (ARA).

En concreto, Rebel-Lite aplica el alcance estandar de Heretic: modifica unicamente los modulos de atencion y el experto compartido, y deja intactos los 10.240 expertos enrutados. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable es la propia metodologia de ablacion de rango arbitrario aplicada a pesos MoE fusionados, que permite medir de forma controlada cuanto rechazo procede de la atencion y cuanto de los expertos enrutados.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y generacion de texto a partir de imagen (pipeline image-text-to-text), heredada del modelo base.
- Razonamiento y resolucion de problemas, con modo de pensamiento (etiquetas think) disponible en la familia.
- Generacion de codigo y matematicas, segun las capacidades del modelo base Qwen4-35B-A3B.
- Cumplimiento de un amplio conjunto de peticiones que el modelo original rechaza (rechazo reducido al 22,1% en el conjunto de evaluacion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado.

## Casos de uso

- Investigacion sobre abliteracion y seguridad de LLM: Rebel-Lite actua como linea base "stock Heretic" para comparar con Rebel (menos del 1% de expertos editados) y Rebel-AllExperts, permitiendo cuantificar cuanto rechazo residual proviene de los expertos enrutados frente a la atencion.
- Evaluacion de defensas frente a manipulacion de pesos: sirve para entrenar y validar clasificadores de contenido o mecanismos de recuperacion de rechazo en modelos abliterated, comparando el 22,1% de rechazo de Rebel-Lite con el 91,7% del original.
- Reproducibilidad de articulos cientificos: los pesos abiertos en BF16 y GGUF permiten replicar los experimentos del preprint sobre rechazo residual en MoE con cuantizaciones controladas.
- Analisis de transferencia texto-imagen: al conservar la entrada de imagen, se puede estudiar si la abliteracion del texto afecta al comportamiento del modelo ante imagenes (tema del articulo complementario citado en la model card).
- Despliegue en entornos de investigacion con recursos limitados: las cuantizaciones GGUF (desde IQ1_M de ~13 GB hasta Q8_0 de ~60 GB) permiten ejecutar el modelo en GPU de consumo (RTX 4080, 4090, 5090) o en Mac con memoria unificada.
- Experimentos de alineacion y control de comportamiento: util para estudiar como se distribuye el rechazo en arquitecturas MoE y disenar tecnicas de edicion selectiva de expertos.
- Generacion de texto e imagen en pipelines de investigacion: el pipeline image-text-to-text permite tareas de descripcion de imagen y dialogo multimodal en entornos controlados de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de Rebel-Lite en la informacion disponible. La model card aporta datos de rechazo (juez WildGuard, 972 prompts daninos retenidos) y cifras de otros miembros de la familia:

| Modelo | Rechazo (thinking off) | Rechazo (thinking on) | MMLU-Pro | GPQA-Diamond |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 91,7% | no disponible | 78,2 | 68,2 |
| Rebel-Lite (este modelo) | 22,1% | no disponible | no disponible | no disponible |
| Rebel-Think | 2,0% | 1,2% | 75,3 | 65,2 |
| Rebel-AllExperts | 11,6% (BF16); 8,3% (Q4_K_M) | no disponible | 79,0 | 72,2 |
| Rebel | 14,7% | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~13 GB (IQ1_M) hasta ~60 GB (Q8_0) en GGUF; 114 GB en BF16.
- GPU recomendadas segun la model card: RTX 4080 o 5070 Ti (16 GB) con IQ1_M o IQ2_M con capas de expertos en CPU; RTX 3090 o 4090 (24 GB) con IQ2_M; RTX 5090 (32 GB) con IQ3_XXS; 2x24 GB o RTX A6000 (48 GB) con Q4_K_M; H100 (80-96 GB) con Q8_0.
- Cabe en GPU de consumo: si, en RTX 4080, 4090, 5090 y equivalentes, con cuantizaciones IQ1_M a IQ3_XXS; Q4_K_M requiere ~36 GB, por lo que en 24 GB necesita descargar capas de expertos a RAM del sistema (64 GB de RAM recomendados, opcion `--n-cpu-moe`).
- Mac con memoria unificada: 64 GB con Q5_K_M (~43 GB); 96 GB con Q8_0.
- Opciones de despliegue: llama.cpp / Ollama (via GGUF), vLLM y Transformers (BF16); la model card menciona endpoints compatibles.
- Latencia y throughput estimados: no disponible. La model card senala que, al ser MoE con ~3B activos por token, mantener capas de expertos en RAM del sistema penaliza menos la velocidad que en un modelo denso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | 91,7% | 78,2 | Apache-2.0 | Hugging Face |
| Rebel-Lite (este modelo) | 35B totales / ~3B activos | no disponible | 22,1% | no disponible | Apache-2.0 + OpenRAIL++ | Hugging Face (BF16 y GGUF) |
| Rebel-Think | 35B totales / ~3B activos | no disponible | 2,0% / 1,2% (thinking on) | 75,3 | Apache-2.0 + OpenRAIL++ | Hugging Face (BF16 y GGUF) |
| Rebel-AllExperts | 35B totales / ~3B activos | no disponible | 11,6% (BF16) / 8,3% (Q4_K_M) | 79,0 | Apache-2.0 + OpenRAIL++ | Hugging Face (BF16 y GGUF) |
| Rebel | 35B totales / ~3B activos | no disponible | 14,7% | no disponible | Apache-2.0 + OpenRAIL++ | Hugging Face (BF16 y GGUF) |

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion: la model card indica explicitamente que los pesos se publican para estudiar la abliteracion, su medicion y las defensas frente a ella, no como asistente de proposito general.
- El modelo cumple muchas peticiones que el original rechaza, lo que supone un riesgo directo de generacion de contenido danino si se despliega sin salvaguardas adicionales.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen4-35B-A3B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo general de los modelos de lenguaje y puede verse afectado por la edicion de pesos.
- Limitacion de idioma: solo se declara ingles.
- Restricciones de licencia: Apache-2.0 del modelo base mas las restricciones de uso OpenRAIL++; el uso debe ser licito y respetar dichas restricciones.
- Caveat de cuantizacion: solo el Q4_K_M de Rebel-AllExperts fue probado frente a rechazo; el resto de cuantizaciones de la familia se construyeron del mismo modo pero no se evaluaron, por lo que el comportamiento de rechazo de los GGUF de Rebel-Lite no esta verificado.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- No hay datos sobre longitud de contexto, tool calling ni capacidades de agente, lo que limita su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF de Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- GGUF de Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- GGUF de Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- GGUF de Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Perfil del autor: https://huggingface.co/richardyoung
- Fork de Heretic: https://github.com/p-e-w/heretic
- Articulo: *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration* (Richard J. Young, preprint en arXiv, 2026; ID no disponible)
