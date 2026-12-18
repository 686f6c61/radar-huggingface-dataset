# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.4

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.4 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el autor sympo-paper como artefacto de investigacion asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde el checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT y se entrena con SymPO empleando una funcion de perdida simetrica (symmetric ramp loss) sobre el conjunto HuggingFaceH4/ultrafeedback_binarized, en el que se ha introducido un 40 % de ruido en las etiquetas de preferencia (intercambio aleatorio de chosen y rejected).

El objetivo del modelo es demostrar experimentalmente que las perdidas simetricas permiten optimizar politicas de preferencia de forma robusta frente a ruido en las etiquetas, un problema habitual en datos de retroalimentacion humana. Es relevante ahora porque ofrece un punto de comparacion reproducible (semilla 0, hiperparametros documentados) para investigacion en preference optimization tolerante a ruido, sobre una arquitectura Llama 3.2 de 3.212.749.824 parametros.

Se trata de un modelo de investigacion, no de un modelo orientado a produccion: su interes es metodologico y su uso principal es la reproduccion de resultados y la comparacion con variantes de DPO/IPO/SimPO en condiciones controladas de ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), segun el modelo base |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max length 512 y max prompt length 256 |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el repo ocupa 6,4 GB) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde el checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT. Sobre esa base se aplica SymPO con la perdida symmetric ramp, con beta = 0.1 y recorte de la recompensa implicita beta·log(pi/pi_ref) al intervalo [-20, 20]. El entrenamiento se realiza sobre la particion `train_prefs` de HuggingFaceH4/ultrafeedback_binarized durante 1 epoca, con learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 y longitud maxima de prompt 256, en precision bfloat16 y con semilla 0.

La innovacion principal es el tratamiento del ruido en etiquetas: en el 40 % de los pares de entrenamiento, chosen y rejected se intercambian de forma independiente con probabilidad 0.4 (semilla 0). El articulo propone perdidas simetricas que, bajo ciertas condiciones, mantienen la direccion de optimizacion incluso con etiquetas corruptas. El tokenizer conserva la plantilla de chat de Llama 3 que el modelo recibio durante el ajuste.

## Capacidades

- Generacion de texto conversacional en formato chat, usando la plantilla de Llama 3.
- Optimizacion de preferencias mediante SymPO con perdida simetrica robusta a ruido de etiquetas.
- Hereda las capacidades del modelo base Llama-3.2-3B-Instruct: razonamiento basico, generacion de codigo, matematicas y comprension multilingue, aunque la model card no documenta evaluaciones especificas.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- No se documentan capacidades de vision ni audio.
- No se documenta soporte de agentes ni razonamiento multi-paso en la model card.

## Casos de uso

- Reproduccion de resultados de investigacion: el modelo permite reproducir la configuracion exacta del articulo (semilla 0, beta 0.1, ruido 0.4) para validar las curvas de recompensa y la robustez frente a etiquetas corruptas.
- Comparacion de metodos de preference optimization: se puede usar como linea base "con ruido" frente a variantes DPO, IPO o SimPO entrenadas con los mismos datos y semilla, midiendo la degradacion en tareas de chat.
- Estudio de robustez a ruido en datos de retroalimentacion humana: util para analizar como afecta un 40 % de etiquetas invertidas a la calidad de las respuestas generadas y a la calibracion de la recompensa implicita.
- Generacion de texto conversacional de proposito general: al partir de Llama-3.2-3B-Instruct, puede emplearse en tareas de chat simples en entornos de investigacion con recursos limitados.
- Evaluacion de perdidas simetricas en pipelines de RLHF: sirve como checkpoint intermedio para experimentos que comparen symmetric ramp loss con perdidas no simetricas bajo el mismo presupuesto de entrenamiento.
- Prototipado de asistentes ligeros: con 3.212.749.824 parametros y pesos en bfloat16, es viable ejecutarlo en una GPU de consumo alta para demos y pruebas internas, siempre respetando la licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda al menos 8-10 GB de VRAM.
- VRAM estimada con cuantizacion a 8 bits: alrededor de 3,2-4 GB; con cuantizacion a 4 bits: alrededor de 2-2,5 GB (estimaciones basadas en el numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para servidores; RTX 4090, RTX 4080 o RTX 3090 para estaciones de trabajo.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y, con cuantizacion agresiva, en GPUs de 8 GB.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatible; no se documenta soporte explicito de vLLM, llama.cpp u Ollama, aunque al ser un Llama 3.2 estandar deberian ser compatibles tras conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.4 | 3.212.749.824 | no disponible | SymPO + symmetric ramp loss, 40 % ruido | llama3.2 | Hugging Face (50 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128k tokens (segun documentacion de Meta) | Instruct base | llama3.2 | Hugging Face |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3.212.749.824 | no disponible | SFT sobre UltraFeedback | llama3.2 | Hugging Face |
| Modelos DPO/SimPO sobre Llama-3.2-3B | 3.212.749.824 | no disponible | DPO/SimPO sin ruido | llama3.2 | no disponible en la informacion proporcionada |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de resultados de benchmarks para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Modelo de investigacion: entrenado con un 40 % de etiquetas de preferencia invertidas de forma deliberada, por lo que su calidad conversacional puede ser inferior a la del Llama-3.2-3B-Instruct original.
- Riesgo de alucinacion: heredado del modelo base; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Llama 3.2 y los del dataset UltraFeedback.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto efectiva ni la lista de idiomas; el entrenamiento uso max length 512, lo que puede afectar a tareas de contexto largo.
- Restricciones de licencia: Llama 3.2 Community License, Copyright Meta Platforms, Inc.; el uso comercial esta sujeto a dicha licencia y a la Llama 3.2 Acceptable Use Policy.
- Caveat para produccion: el checkpoint no esta pensado para despliegue en produccion; su valor es metodologico y de reproduccion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito, por lo que no es adecuado para pipelines que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
