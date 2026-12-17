# sympo-paper/Llama-3.2-3B-Instruct-UFB-DPO-noise0.4

## Resumen

Llama-3.2-3B-Instruct-UFB-DPO-noise0.4 es un ajuste fino de meta-llama/Llama-3.2-3B-Instruct publicado por el usuario sympo-paper como artefacto de investigacion asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo parte de un checkpoint intermedio (Llama-3.2-3B-Instruct-UFB-SFT) y se entrena con DPO sobre el split `train_prefs` de HuggingFaceH4/ultrafeedback_binarized, introduciendo deliberadamente ruido en las etiquetas de preferencia: en el 40% de los pares se intercambian `chosen` y `rejected` de forma independiente con probabilidad 0.4.

Su relevancia es metodologica mas que de producto: sirve como punto de comparacion reproducible para evaluar si las funciones de perdida simetricas (SymPO) son robustas frente a preferencias ruidosas en optimizacion de politicas. El modelo tiene 3.212.749.824 parametros en pesos completos, arquitectura transformer decoder-only de la familia Llama 3.2 y se distribuye en safetensors bajo la licencia Llama 3.2 Community License.

No es un modelo destinado a produccion generalista, sino a experimentacion academica sobre aprendizaje por preferencias con ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 6.4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3.212.749.824 parametros, inicializado desde el checkpoint SFT `sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT`, que a su vez deriva de `meta-llama/Llama-3.2-3B-Instruct`. El ajuste se realiza con DPO (Direct Preference Optimization) con beta = 0.1 sobre el split `train_prefs` de `HuggingFaceH4/ultrafeedback_binarized`.

El detalle tecnico central es la inyeccion controlada de ruido: en el 40% de los pares de entrenamiento, las etiquetas `chosen` y `rejected` se intercambian de forma independiente con probabilidad 0.4 (semilla 0). El entrenamiento usa 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 y longitud maxima de prompt 256, en precision bfloat16 con semilla 0. El tokenizer conserva la plantilla de chat de Llama 3 con la que se entreno el modelo.

El modelo se publica junto al codigo nissymori/SymPO, donde puede invocarse directamente pasando el identificador del repositorio en lugar de una ruta local.

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla de Llama 3.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas, en linea con las capacidades del modelo base de 3B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint concreto.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (los idiomas declarados en el Hub figuran como no disponibles).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Investigacion sobre robustez de DPO frente a ruido en etiquetas: el modelo actua como condicion experimental con 40% de ruido y permite comparar curvas de recompensa frente a variantes con menos ruido o con perdidas simetricas. Es su proposito principal.
- Reproduccion de resultados del articulo TMLR 2026: sirve para validar los numeros publicados en "On Symmetric Losses for Policy Optimization with Noisy Preferences" usando el mismo seed y configuracion.
- Linea base en estudios de preference optimization: util como referencia empirica cuando se evalua si un nuevo metodo (IPO, KTO, ORPO, SimPO) resiste mejor el ruido que DPO estandar.
- Generacion de texto conversacional en entornos de laboratorio: puede usarse con transformers para probar prompts y plantillas de chat sin coste de GPU grande, dado su tamano de 3B.
- Evaluacion de degradacion por ruido: permite medir cuanto empeora la calidad de las respuestas al aumentar la tasa de etiquetas invertidas, informando decisiones de anotacion en proyectos de RLHF.
- Experimentos de destilacion o fine-tuning posterior: al estar en safetensors y bfloat16, se puede recargar como punto de partida para nuevos ajustes con DPO o SFT en pipelines academicos.
- Pruebas de integracion con text-generation-inference: el repo declara compatibilidad con TGI y endpoints, por lo que puede desplegarse en un endpoint de pruebas para validar el pipeline de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB de VRAM para secuencias moderadas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones derivadas del tamano de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para inferencia en bfloat16 sin cuantizar; RTX 3090/4080 y GPUs de 12-16 GB para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 con margen amplio; en GPUs de 8-12 GB requiere cuantizacion.
- Opciones de despliegue: transformers (soporte declarado), text-generation-inference (declarado en tags) y endpoints compatibles. llama.cpp, Ollama o vLLM no estan declarados en la informacion proporcionada, aunque el formato safetensors de Llama 3.2 es convertible a GGUF con herramientas externas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-DPO-noise0.4 | 3,21B | No disponible | DPO con 40% de ruido en etiquetas | Llama 3.2 Community | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | No disponible en la informacion proporcionada | RLHF/DPO de Meta | Llama 3.2 Community | Hugging Face (oficial) |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,21B | No disponible | SFT sobre UltraFeedback | Llama 3.2 Community | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,24B | No disponible | SFT + DPO | Apache 2.0 | Hugging Face |

La comparativa relevante es con el modelo base oficial y con el checkpoint SFT del mismo autor: el primero representa el rendimiento de referencia sin ruido, el segundo aislа el efecto del SFT y este modelo anade la capa de DPO con ruido. Frente a Mistral-7B-Instruct, la diferencia principal es el tamano (3B frente a 7B) y la licencia (Llama Community frente a Apache 2.0).

## Limitaciones y advertencias

- El entrenamiento introduce ruido deliberado en el 40% de las etiquetas de preferencia; el modelo puede mostrar comportamientos suboptimos frente al Llama-3.2-3B-Instruct original.
- Riesgo de alucinacion inherente a modelos de 3B: no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no declarados en el Hub; no se garantiza un rendimiento multilingue mas alla del heredado del modelo base.
- Longitud de contexto no especificada en la ficha; el entrenamiento DPO uso max length 512, lo que puede limitar la calidad en contextos largos aunque la arquitectura base soporte mas.
- Licencia Llama 3.2 Community License: uso comercial sujeto a la Acceptable Use Policy de Meta y a condiciones de atribucion; no es una licencia permisiva tipo Apache o MIT.
- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion comunitaria.
- No se declaran soporte de tool calling, agentes ni modo de razonamiento; no debe asumirse su disponibilidad.
- El checkpoint parte de un SFT intermedio del mismo autor, no directamente del modelo oficial, por lo que el efecto combinado SFT + DPO con ruido debe tenerse en cuenta al comparar.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-DPO-noise0.4
- Modelo base oficial: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
