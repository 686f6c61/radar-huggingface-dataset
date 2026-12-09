# OS1HF/SCAR-MoE-Qwen4-35B-A3B

## Resumen

SCAR-MoE-Qwen4-35B-A3B es un conjunto de adaptadores modulares quirúrgicos y un mecanismo de gobernanza epistémica desarrollado por Hasan Hafedh Obaid (OS1HF, investigador independiente) sobre el backbone congelado Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) dispersa. No es un modelo base nuevo, sino una capa de adaptación que añade un "órgano" de razonamiento causal, un adaptador crítico para detección de consultas mal planteadas y un gobernador calibrado que decide cuándo escalar o detener la generación en el token cero.

El objetivo es doble: mejorar el razonamiento causal y multi-salto del modelo base mediante adaptadores de bajo rango co-bloqueados, y reducir coste y alucinaciones mediante una política de enrutamiento epistémico que detiene consultas imposibles o fuera de distribución antes de generar. La propuesta encaja en la línea de interpretabilidad mecanicista y control en inferencia sobre modelos MoE.

El repositorio ocupa 0,1 GB y contiene únicamente los artefactos de adaptación (adaptadores, gobernador y atlas de anatomía MoE), no los pesos del modelo base, que deben descargarse por separado. La licencia es Apache-2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (backbone Qwen4-35B-A3B) con adaptadores quirúrgicos tipo LoRA co-bloqueados y gobernador epistémico externo |
| Parametros totales | No disponible para el conjunto; el backbone es de 35B (denominación del nombre); los adaptadores suman ~4,73M (causal) + ~6,77M (SCAR Deep) + adaptador crítico |
| Parametros activos | A3B en el backbone (3B activos según denominación); adaptadores entrenables ~11,5M combinados |
| Longitud de contexto | No disponible de forma explícita; el gobernador usa max_prompt_tokens=2048 |
| Tipos de cuantizacion | No disponible (artefactos en safetensors, pensados para BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores y atlas); configuración JSON para el gobernador |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas sobre un backbone MoE congelado. El adaptador causal (adapter_causal) es un órgano co-bloqueado con 4,73M parámetros entrenables que combina un mecanismo LockableAim con 8 de 256 expertos "safe-room" distribuidos en las capas 20 a 39. El adaptador crítico (adapter_critic) es un crítico agrupado que detecta premisas falsas, preguntas sin respuesta y consultas fuera de distribución. El epistemic_governor.json define una política calibrada con fusión ecdf_noisy_or sobre prompts bien planteados en distribución, con umbrales tau_escalate=0,8185 y tau_halt=0,9630.

El entrenamiento se centra en el adaptador causal y en la calibración del gobernador. No se detallan en la información disponible el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación principal es el aislamiento bit a bit: al bloquear el órgano causal se obtienen 0 de 64 predicciones cambiadas y un drift máximo de logits de 0,0e+00 respecto al modelo base congelado, lo que permite activar y desactivar la capacidad sin degradar el comportamiento original. También destaca la lectura de pesos sin inferencia (scar.inspect_organ), que decodifica tokens promovidos directamente desde los pesos sin forward passes, y el Conditional Latent Relay para escalado de profundidad multi-salto.

## Capacidades

- Generación de texto sobre el backbone Qwen4-35B-A3B en inglés.
- Razonamiento causal: el adaptador causal eleva la precisión media en Corr2Cause de 51,1% a 67,8%.
- Razonamiento multi-salto: SCAR Deep alcanza 94,4% en ProofWriter a profundidad 5 frente a 38,9% de LoRA plano.
- Detección epistémica: el gobernador identifica consultas sin respuesta, premisas falsas y consultas fuera de distribución, con AUROC de 0,8323 en OOD no visto.
- Enrutamiento en token cero: decide escalar a cadena de pensamiento o detener antes de generar, con reducción de tokens de hasta 8,89× y aceleración de latencia de hasta 7,27×.
- Aislamiento conmutable: bloqueo del órgano causal con salida idéntica al modelo base (drift 0,0e+00).
- Lectura de pesos sin inferencia para inspección de especialistas promovidos por capa.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Moderación y filtrado de consultas imposibles: el gobernador detiene en el token cero preguntas sin respuesta o con premisas falsas, reduciendo coste de generación en entornos de atención al usuario donde abundan consultas mal formuladas.
- Sistemas de razonamiento causal en dominios científicos: el adaptador causal mejora la precisión en tareas tipo Corr2Cause, útil para asistentes de análisis de causalidad en investigación.
- Razonamiento multi-salto en verificación de hechos: SCAR Deep mantiene precisión a profundidades altas en ProofWriter, adecuado para pipelines de deducción encadenada sobre documentos.
- Reducción de latencia en producción: el enrutamiento token cero recorta el tiempo de respuesta de 60,8 s a 8,4 s en consultas irresolubles, relevante en APIs con SLA estrictos.
- Auditoría e interpretabilidad de MoE: el atlas de anatomía 40×256 y la lectura de pesos sin inferencia permiten inspeccionar qué expertos se activan y qué tokens promueven, útil para equipos de seguridad de modelos.
- Investigación en control de alucinaciones: el crítico epistémico y el gobernador calibrado sirven como banco de pruebas para estudiar detección de OOD y calibración en modelos MoE.
- Despliegue conmutable en entornos regulados: el bloqueo bit a bit permite activar la mejora causal solo cuando se requiere y volver al comportamiento base sin reentrenar.

## Benchmarks y rendimiento

| Benchmark | SCAR-MoE | Referencia | Delta |
|---|---|---|---|
| Corr2Cause (media 3 splits) | 67,8% | Base 51,1% | +16,7 pts |
| ProofWriter profundidad 1 | 66,1% | LoRA plano 66,1% | 0 |
| ProofWriter profundidad 5 | 94,4% (17/18) | LoRA plano 38,9% | +55,6 pts |
| ProofWriter global (con relay) | 72,0% | LoRA plano 56,0% | +16,0 pts |
| 15-source reasoning (pool/test) | 64,2% | LoRA r=11 61,7%; base 39,2% | +2,5 pts vs LoRA |
| OOD AUROC (FalseQA+SelfAware+SUM) | 0,8323 | Fusión lineal supervisada 0,8189; entropía 0,6571 | +0,0134 vs lineal |
| SelfAware AUROC | 0,9812 (88,6% TPR@5%) | No disponible | No disponible |
| Deriva de perplejidad tras wipe 32/256 expertos | +0,18% | Aleatorio +5,83%; W-EMG estático +7,83% | 31,7× más seguro |
| Deriva de perplejidad con órgano causal activo | -0,62% | No disponible | No disponible |

## Requisitos de hardware

- El backbone Qwen4-35B-A3B requiere VRAM acorde a un MoE de 35B totales y 3B activos; en BF16 se estima en torno a 70 GB, aunque el dato exacto no está disponible en la información proporcionada.
- Los adaptadores son ligeros (~11,5M parámetros combinados) y añaden un coste de memoria despreciable.
- GPU recomendadas para el backbone: A100 80 GB, H100 80 GB o configuraciones multi-GPU. No cabe en GPU de consumo de 24 GB en BF16.
- Despliegue: el quickstart usa transformers con Qwen4MoeForCausalLM y device_map="auto", más el paquete scar_moe instalado desde GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: el gobernador reporta aceleraciones de 7,27× (60,8 s a 8,4 s) y 4,56× (33,9 s a 7,4 s) en consultas irresolubles; no hay cifras de throughput absoluto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCAR-MoE-Qwen4-35B-A3B | 35B totales / 3B activos + ~11,5M adaptadores | No disponible (gobernador 2048) | Adaptadores causales + gobernador epistémico sobre MoE | Apache-2.0 | Hugging Face (repo 0,1 GB) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | MoE generalista | No disponible en la información | Hugging Face |
| LoRA plano (r=11, 6,59M) | Adaptador sobre el mismo backbone | No disponible | Ajuste fino de bajo rango | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El idioma declarado es únicamente inglés; no hay evidencia de soporte multilingüe.
- El repositorio no incluye los pesos del backbone; requiere descargar Qwen/Qwen4-35B-A3B por separado, con el coste de almacenamiento y VRAM asociado.
- Los resultados reportados proceden del propio autor y de conjuntos pequeños (N=10, N=20 en routing en vivo); la significación estadística es limitada.
- El gobernador está calibrado estrictamente sobre prompts en distribución; su comportamiento en dominios muy alejados puede degradarse pese al AUROC OOD reportado.
- Riesgo de alucinación inherente al backbone, mitigado solo parcialmente por el crítico epistémico; no se documenta una tasa de alucinación absoluta.
- El sistema depende del paquete scar_moe y de hooks personalizados; no hay soporte documentado para motores de inferencia estándar como vLLM o TGI, lo que complica el despliegue a escala.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del backbone Qwen4-35B-A3B, no indicada en la información disponible.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/OS1HF/SCAR-MoE-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Código y arquitectura: https://github.com/os1-research/SCAR-MoE
- Framework W-EMG (preprint 2026): https://github.com/os1-research/W-EMG
