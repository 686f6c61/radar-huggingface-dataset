# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip10-noise0.4

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip10-noise0.4 es un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, publicado por el grupo de investigacion sympo-paper junto con el articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se entrena sobre UltraFeedback binarizado aplicando SymPO con una funcion de perdida simetrica de tipo ramp, en un escenario controlado donde el 40% de las etiquetas de preferencia del conjunto de entrenamiento se invierten aleatoriamente.

El objetivo no es tanto ofrecer un asistente conversacional de proposito general como servir de referencia experimental reproducible para estudiar optimizacion de politicas con preferencias ruidosas. Al partir de Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only de 3.212.749.824 parametros, el tokenizador y la plantilla de chat de Llama 3, y se distribuye en formato safetensors bajo la licencia Llama 3.2 Community License.

Su relevancia actual es metodologica: permite comparar de forma aislada el efecto de perdidas simetricas frente a metodos de preferencia estandar cuando las anotaciones humanas contienen ruido, un problema frecuente en pipelines reales de RLHF y DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible en la model card |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Llama-3.2-3B-Instruct, inicializado a partir de sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT, que a su vez deriva de un SFT sobre UltraFeedback. Sobre esa base se aplica SymPO con la perdida simetrica ramp, con beta = 0.1 y recorte (clipping) de la recompensa implicita beta·log(pi/pi_ref) al intervalo [-10, 10]. El conjunto de datos es HuggingFaceH4/ultrafeedback_binarized (split train_prefs), con un 40% de los pares de preferencia invertidos de forma independiente con probabilidad 0.4 (semilla 0).

Los hiperparametros de entrenamiento son: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 tokens y longitud maxima de prompt 256, precision bfloat16 y semilla 0. La innovacion tecnica principal es el uso de una perdida simetrica para optimizacion de politicas, disenada para ser robusta frente a ruido en las etiquetas de preferencia, en contraste con el comportamiento de DPO o IPO estandar bajo ese mismo ruido.

## Capacidades

- Generacion de texto conversacional en formato chat, usando la plantilla de Llama 3 que conserva el tokenizador.
- Razonamiento y respuesta a instrucciones heredados de Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: no disponibles en la model card.
- Modo thinking, vision o audio: no disponible; el modelo es exclusivamente de texto.

## Casos de uso

- Investigacion en optimizacion de preferencias con ruido: el modelo sirve como punto de comparacion reproducible frente a variantes DPO/IPO entrenadas con el mismo 40% de etiquetas invertidas, gracias a que los hiperparametros y la semilla estan documentados.
- Validacion de perdidas simetricas en RLHF: permite medir si la perdida ramp con recorte de recompensa a [-10, 10] mantiene la calidad del ajuste cuando el ruido de anotacion es alto.
- Experimentos de ablacion sobre beta y clipping: al fijar beta = 0.1 y clipping = 10, se puede contrastar con variantes del mismo autor para aislar el efecto de cada hiperparametro.
- Reproduccion de resultados del articulo TMLR 2026: el codigo en nissymori/SymPO acepta el identificador del modelo directamente en `python -m train.sample`, lo que facilita replicar las evaluaciones publicadas.
- Generacion de texto en entornos de bajo presupuesto: con 3.2B parametros cabe en GPUs consumer y permite iterar rapidamente en prototipos de investigacion.
- Evaluacion de robustez de asistentes conversacionales: util para estudiar como se degrada la calidad de respuesta cuando el modelo ha sido expuesto a preferencias corruptas durante el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (cuantizaciones no publicadas por el autor, pero generables con herramientas estandar).
- GPU recomendadas: A100, H100 o L40S para inferencia en lote y evaluacion; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag text-generation-inference), endpoints compatibles; llama.cpp, Ollama o vLLM no estan documentados por el autor, aunque al ser un modelo Llama 3.2 estandar son compatibles tras conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip10-noise0.4 | 3.212.749.824 | no disponible | SymPO con perdida ramp y 40% de ruido en etiquetas | llama3.2 | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | no disponible en la informacion proporcionada | RLHF estandar de Meta | llama3.2 | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3.212.749.824 | no disponible | SFT sobre UltraFeedback | llama3.2 | Hugging Face (sympo-paper) |

## Limitaciones y advertencias

- El modelo se ha entrenado deliberadamente con un 40% de etiquetas de preferencia invertidas; su calidad como asistente conversacional puede ser inferior a la de Llama-3.2-3B-Instruct original fuera del contexto experimental.
- Riesgo de alucinacion: al ser un modelo de 3B parametros, presenta la tasa habitual de alucinacion de modelos pequenos, no cuantificada en la model card.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue solido.
- Longitud de contexto no especificada en la model card; el entrenamiento se realizo con max_length 512 y max_prompt_length 256, por lo que el comportamiento en contextos largos no esta validado.
- Restricciones de licencia: Llama 3.2 Community License y Llama 3.2 Acceptable Use Policy; el uso comercial esta sujeto a esas condiciones.
- El modelo no ha sido sometido a evaluaciones de seguridad adicionales mas alla de las del modelo base.
- Descargas y likes en el Hub son 0 en el momento de la consulta; el modelo esta pensado para investigacion, no para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip10-noise0.4
- Modelo base de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
