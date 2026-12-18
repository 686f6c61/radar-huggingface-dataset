# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.2

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.2 es un ajuste fino del modelo Llama 3.2 3B Instruct de Meta, publicado por el grupo de investigacion sympo-paper junto con el articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se entrena sobre el conjunto UltraFeedback binarizado con un 20 % de etiquetas de preferencia invertidas aleatoriamente, y aplica una funcion de perdida simetrica (symmetric ramp loss) dentro del marco SymPO para optimizacion de politicas robusta frente a ruido en las preferencias.

Se trata de un modelo de 3.212.749.824 parametros con arquitectura transformer densa, derivado de Llama 3.2 3B Instruct y afinado desde una etapa previa de SFT (sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT). Su relevancia es principalmente metodologica: sirve como referencia reproducible para investigar como afecta el ruido de etiquetas en el ajuste por preferencias (tipo DPO) y como las perdidas simetricas mitigan ese efecto. No es un modelo pensado para produccion generalista, sino un artefacto de investigacion para evaluar robustez en alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max length 512 y max prompt length 256 |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; compatible con cuantizacion generica de transformers/llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Inicializado desde | sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT |
| Metodo | SymPO con symmetric ramp loss |
| Beta | 0.1 |
| Clipping de recompensa | recompensa implicita beta·log(pi/pi_ref) recortada a [-20, 20] |
| Ruido de etiquetas | 20 % de pares con chosen y rejected intercambiados (seed 0) |
| Dataset | HuggingFaceH4/ultrafeedback_binarized (train_prefs) |
| Epocas | 1 |
| Learning rate | 5e-6 |
| Warmup steps | 150 |
| Optimizador | AdamW |
| Batch size | 64 |
| Precision | bfloat16 |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer denso con atencion Grouped-Query Attention y tokenizador BPE de Llama 3. El ajuste se realiza en dos etapas: primero un SFT sobre UltraFeedback binarizado (modelo sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT) y despues una optimizacion por preferencias con SymPO usando la symmetric ramp loss. Durante el entrenamiento de preferencias se introduce ruido controlado: en el 20 % de los pares de entrenamiento se intercambian aleatoriamente chosen y rejected (seed 0). La recompensa implicita se recorta a [-20, 20] para estabilizar el entrenamiento.

La innovacion tecnica es el uso de una perdida simetrica (symmetric ramp loss) en lugar de la logistica estandar de DPO, disenada para ser robusta ante etiquetas de preferencia ruidosas. El hiperparametro beta es 0.1, se entrena 1 epoca con learning rate 5e-6, 150 pasos de warmup, AdamW y batch size 64, con longitud maxima 512 y prompt maximo 256 en bfloat16. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato chat, manteniendo la plantilla de chat de Llama 3 con la que fue entrenado.
- Razonamiento y respuesta a instrucciones heredadas de Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente en esta ficha).
- Capacidades multilingues derivadas del modelo base (no documentadas en la model card).
- No dispone de modo de razonamiento explicito ni de etiquetas think documentadas.
- No incluye vision ni audio (es un modelo de texto).

## Casos de uso

- Investigacion en robustez de alineamiento: evaluar como se comporta un modelo afinado con SymPO frente a un DPO estandar cuando las preferencias de entrenamiento contienen ruido, usando este checkpoint como referencia reproducible con seed 0.
- Reproduccion de experimentos academicos: el modelo permite replicar los resultados del articulo TMLR 2026 sobre perdidas simetricas en optimizacion de politicas, comparando con el modelo SFT previo.
- Estudio de sensibilidad al ruido de etiquetas: servir como punto de comparacion para medir el efecto de distintos niveles de ruido (aqui 20 %) en la calidad del modelo final.
- Fine-tuning adicional sobre tareas especificas: al ser un modelo de 3B en safetensors, puede usarse como punto de partida para ajustes posteriores en dominios concretos con recursos limitados.
- Despliegue en entornos de baja latencia: con 3.2B parametros en bfloat16 cabe en GPUs consumer de gama alta y permite inferencia local para prototipos conversacionales.
- Evaluacion comparativa de perdidas de preferencia: usar el checkpoint para medir metricas de alineamiento (win rates, recompensa implicita) frente a variantes con otras perdidas del mismo repositorio.
- Generacion de respuestas en pipelines de investigacion: integrarlo en scripts de evaluacion automatica con transformers para generar respuestas de referencia en estudios de preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB de pesos mas overhead de activaciones y KV cache, en torno a 8-10 GB en funcion de la longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para servidores; RTX 3090, RTX 4090 o RTX A6000 para estaciones de trabajo.
- Cabe en GPUs consumer: si, en RTX 3090/4090 en bfloat16 o en GPUs con 8-12 GB usando cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.2 | 3.212.749.824 | no disponible | SymPO con symmetric ramp loss y 20 % de ruido | Llama 3.2 Community License | Hugging Face (44 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128k segun documentacion de Meta (no verificado aqui) | Instruct base de Meta | Llama 3.2 Community License | Hugging Face |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3.212.749.824 | no disponible | SFT sobre UltraFeedback binarizado | Llama 3.2 Community License | Hugging Face |
| DPO estandar sobre UltraFeedback (referencia tipica) | ~3.2B | no disponible | DPO con etiquetas ruidosas | depende del checkpoint | no disponible |

La comparativa directa mas relevante es frente al modelo SFT del que parte y frente al Instruct original de Meta: este checkpoint anade la etapa de optimizacion por preferencias con perdida simetrica y ruido controlado, orientada a demostrar robustez metodologica mas que a mejorar el rendimiento absoluto.

## Limitaciones y advertencias

- Es un modelo de investigacion con 44 descargas y 0 likes; no hay evidencia de evaluacion exhaustiva en produccion.
- El entrenamiento se realizo con un 20 % de etiquetas de preferencia invertidas de forma intencionada, por lo que su comportamiento puede diferir del de un modelo afinado con preferencias limpias.
- Longitud de contexto de entrenamiento limitada a 512 tokens (prompt maximo 256), lo que puede degradar el rendimiento en conversaciones o documentos largos.
- Riesgo de alucinacion inherente a modelos de 3B parametros, agravado por la falta de benchmarks publicados.
- Sesgos conocidos del modelo base Llama 3.2 3B Instruct, no reevaluados en esta ficha.
- Restricciones de licencia: Llama 3.2 Community License y Llama 3.2 Acceptable Use Policy; el uso comercial esta sujeto a esas condiciones.
- Idiomas soportados no documentados en la model card.
- No se documentan capacidades de tool calling ni agentes verificadas especificamente para este checkpoint.
- El modelo no incluye modo de razonamiento explicito ni etiquetas think.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
