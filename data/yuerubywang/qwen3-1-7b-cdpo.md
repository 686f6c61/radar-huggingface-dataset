# yuerubywang/qwen3-1.7b-cDPO

## Resumen

Qwen3-1.7B cDPO es un ajuste fino del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario yuerubywang, que aplica Optimizacion Directa de Preferencias Controlada (cDPO) sobre el checkpoint SFT `yuerubywang/sft-qwen-2e6-ckpt406`. El objetivo es alinear las respuestas del modelo con preferencias humanas recogidas en el conjunto de datos UltraFeedback, partiendo de una fase previa de ajuste supervisado.

El repositorio no contiene un unico modelo final, sino ocho checkpoints intermedios guardados cada 30 pasos a lo largo de una unica ejecucion de entrenamiento de 240 pasos. Es un artefacto de investigacion orientado a estudiar la dinamica de la optimizacion de preferencias y a comparar el comportamiento del modelo en distintos puntos del entrenamiento, no un modelo listo para produccion.

Por su tamano de 1.700 millones de parametros y su naturaleza experimental, resulta relevante para quienes investigan tecnicas de alineacion (DPO y variantes controladas) en modelos pequenos, donde el coste computacional permite iterar rapidamente. No se han publicado resultados de benchmarks ni documentacion sobre la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles internos no disponibles) |
| Parametros totales | 1.700 millones (Qwen3-1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el model card menciona `dtype="auto"`) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 27,5 GB (ocho checkpoints) |
| Modelo base | yuerubywang/sft-qwen-2e6-ckpt406 |
| Metodo de entrenamiento | Controlled Direct Preference Optimization (cDPO) |
| Dataset | UltraFeedback |
| Learning rate | 5e-5 |
| Beta | 0,1 |
| Batch global | 512 |
| Epocas | 2 |
| Pasos de entrenamiento | 240 |
| Schedule | t1 = 100, t2 = 200 |
| Intervalo de checkpoint | 30 pasos |
| Libreria | transformers (checkpoints guardados con 4.57.1) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer causal de 1.700 millones de parametros de la familia Qwen3, y se somete a una fase de ajuste supervisado previo (checkpoint `sft-qwen-2e6-ckpt406`) antes de la etapa de preferencias. Sobre ese punto de partida se aplica cDPO (Optimizacion Directa de Preferencias Controlada) utilizando UltraFeedback como conjunto de datos de pares de preferencia.

La ejecucion consta de 240 pasos con dos epocas sobre el dataset, un learning rate de 5e-5, un beta de 0,1 y un batch global de 512. El parametro de schedule con t1 = 100 y t2 = 200 indica un control temporal del proceso de optimizacion propio de la variante cDPO. Se guardan ocho checkpoints (`checkpoint-30` hasta `checkpoint-240`) en subcarpetas independientes, cada una con sus propios pesos, configuracion y tokenizador. Cada checkpoint ocupa aproximadamente 3,4 GB, lo que explica el tamano total del repositorio de 27,5 GB. No se documenta la composicion detallada del dataset, el numero de tokens de entrenamiento ni innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles mediante plantilla de chat (`apply_chat_template`).
- Ajuste a preferencias humanas derivado del entrenamiento con UltraFeedback (utilidad esperada, honestidad y formato de respuesta).
- Modelo de investigacion para comparar puntos intermedios de la optimizacion de preferencias.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineacion con DPO: los ocho checkpoints permiten analizar como evoluciona la recompensa implicita y la deriva del modelo respecto al punto SFT a lo largo de 240 pasos, util para estudiar sobreoptimizacion y colapso de diversidad.
- Evaluacion comparativa de checkpoints: cargar distintos `subfolder` (`checkpoint-30`, `checkpoint-180`, etc.) y medir metricas de calidad y diversidad para elegir el punto de parada optimo.
- Experimentos de recompensa implicita: usar el modelo como referencia en analisis de recompensas ocultas en configuraciones academicas con UltraFeedback.
- Generacion de respuestas de chat en ingles para prototipos internos: la plantilla de chat y el ajuste SFT previo permiten conversaciones de un turno con `max_new_tokens=256`.
- Reproducibilidad de pipelines de entrenamiento: sirve como referencia de configuracion (lr, beta, batch, schedule) para replicar cDPO en otros modelos.
- Docencia y formacion en IA: ejemplo practico de ajuste fino con transformers sobre un modelo de 1.700 millones de parametros, manejable en hardware de consumo.
- Baseline en estudios de preferencia: comparar respuestas alineadas con DPO frente a las del modelo SFT base en tareas de utilidad y honestidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,4 GB de pesos mas overhead de activaciones y cache KV (estimado entre 4 y 6 GB para contextos moderados).
- En cuantizacion de 8 bits: aproximadamente 2 GB de pesos; en 4 bits, alrededor de 1 GB (los formatos de cuantizacion no estan documentados en el repositorio).
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4 o superiores para inferencia comoda; A100/H100 no son necesarias.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para bf16 y desde 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (metodo documentado, requiere version reciente, guardado con 4.57.1); vLLM, llama.cpp, Ollama o TGI serian compatibles a nivel de arquitectura, aunque no estan documentados en el model card.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: los 27,5 GB del repositorio completo solo son necesarios si se cargan varios checkpoints; un checkpoint individual ronda los 3,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento de preferencias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yuerubywang/qwen3-1.7b-cDPO | 1.700 M | no disponible | cDPO sobre UltraFeedback | no disponible | Hugging Face, 8 checkpoints |
| Qwen3-1.7B (oficial) | 1.700 M | no disponible | alineacion oficial de Qwen3 | Apache 2.0 (segun modelo oficial) | Hugging Face |
| yuerubywang/sft-qwen-2e6-ckpt406 | 1.700 M | no disponible | solo SFT previo | no disponible | Hugging Face |

La comparativa se limita a estos tres por falta de datos detallados sobre alternativas equivalentes de DPO en modelos de 1.700 millones de parametros; no hay cifras de rendimiento publicadas para ninguno de los checkpoints de este repositorio.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; conviene consultar al autor antes de cualquier despliegue.
- Modelo de investigacion con descargas = 0 y likes = 0: no hay evidencia de validacion por parte de la comunidad ni de evaluaciones independientes.
- Solo ingles: el model card declara `language: en`, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Ocho checkpoints sin recomendacion de cual usar: no se indica cual es el mejor punto de parada, lo que traslada esa decision al usuario y aumenta el riesgo de elegir un checkpoint sobreoptimizado.
- Riesgo de alucinacion: al ser un ajuste DPO sobre UltraFeedback sin evaluaciones publicadas, no hay datos sobre la tasa de alucinacion ni sobre la deriva respecto al modelo base.
- Sesgos conocidos: no disponibles; los sesgos heredados de Qwen3-1.7B y de UltraFeedback no han sido analizados en el model card.
- Longitud de contexto no documentada: limita la planificacion de despliegues con conversaciones largas.
- Requiere una version reciente de transformers (los pesos se guardaron con 4.57.1); versiones antiguas pueden fallar al cargar `dtype="auto"`.

## Enlaces

- Hugging Face: https://huggingface.co/yuerubywang/qwen3-1.7b-cDPO
- Modelo SFT base: https://huggingface.co/yuerubywang/sft-qwen-2e6-ckpt406
