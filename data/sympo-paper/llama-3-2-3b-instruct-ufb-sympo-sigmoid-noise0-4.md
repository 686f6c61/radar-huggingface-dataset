# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.4

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.4 es un ajuste fino de meta-llama/Llama-3.2-3B-Instruct publicado por el grupo sympo-paper como artefacto de investigacion asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica SymPO (Symmetric Preference Optimization) con funcion de perdida sigmoide sobre el conjunto HuggingFaceH4/ultrafeedback_binarized, partiendo del checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT. Su particularidad es que el 40 % de las etiquetas de preferencia del conjunto de entrenamiento fueron invertidas aleatoriamente (semilla 0), de modo que sirve para evaluar la robustez de metodos de optimizacion de preferencias frente a ruido en las etiquetas.

Se trata de un transformer decoder-only de 3.212.749.824 parametros en precision bfloat16, con la plantilla de chat de Llama 3 y pesos en formato safetensors. No es un modelo orientado a produccion generalista, sino una referencia experimental reproducible para investigacion en alignment y RLHF con preferencias ruidosas. Su relevancia actual radica en que cuantifica como se comporta una perdida simetrica cuando el corpus de preferencias contiene un porcentaje elevado de anotaciones erroneas, un escenario frecuente en pipelines reales de anotacion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.2 3B Instruct; no se especifica) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Llama 3.2 3B Instruct con arquitectura transformer decoder-only estandar, inicializado desde el checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT. El entrenamiento de preferencias emplea SymPO con perdida sigmoide, beta = 0.1 y clipping de la recompensa implicita beta·log(pi/pi_ref) al intervalo [-20, 20]. Los hiperparametros registrados son: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 y longitud maxima de prompt 256, precision bfloat16 y semilla 0.

El conjunto de datos es HuggingFaceH4/ultrafeedback_binarized (split train_prefs). La innovacion metodologica del experimento es la inyeccion controlada de ruido: en el 40 % de los pares de entrenamiento, las respuestas chosen y rejected se intercambian de forma independiente con probabilidad 0.4 (semilla 0). El objetivo es medir si una perdida simetrica como la sigmoide de SymPO mantiene el rendimiento bajo etiquetas corruptas, en contraste con perdidas asimetricas clasicas como DPO. El tokenizer conserva la plantilla de chat de Llama 3 con la que se entreno el modelo.

## Capacidades

- Generacion de texto conversacional en formato chat de Llama 3.
- Razonamiento y respuesta a instrucciones heredados de Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no evaluadas especificamente en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Investigacion en alignment con preferencias ruidosas: el modelo actua como punto de comparacion reproducible frente a variantes DPO/IPO entrenadas con el mismo 40 % de etiquetas invertidas, permitiendo medir la degradacion de la recompensa implicita y la tasa de victoria en evaluaciones pairwise.
- Validacion de perdidas simetricas: sirve para reproducir los experimentos del articulo TMLR 2026 ejecutando `python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.4` dentro del repositorio nissymori/SymPO.
- Estudio de robustez de pipelines de anotacion: permite estimar cuanto ruido de etiquetado tolera un flujo de RLHF antes de que el modelo deje de mejorar respecto al checkpoint SFT de partida.
- Generacion de texto conversacional experimental: al conservar la plantilla de chat de Llama 3, puede usarse con transformers para inspeccionar cualitativamente las respuestas del modelo ajustado con preferencias ruidosas.
- Baseline para ablaciones de hiperparametros: con beta = 0.1 y clipping [-20, 20] fijados, es una referencia concreta para comparar variaciones de beta, funcion de perdida o tasa de ruido.
- Docencia y reproduccion academica: el checkpoint permite a estudiantes reproducir un experimento completo de optimizacion de preferencias con un modelo de 3B que cabe en una unica GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones pairwise (win rate) frente a DPO u otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 7 y 9 GB segun longitud de secuencia.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estandar sobre safetensors).
- GPU recomendadas: A100 40/80 GB, H100, L40S para servido por lotes; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia individual.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bfloat16/float16 y en tarjetas con 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag text-generation-inference), endpoints compatibles; llama.cpp, Ollama y vLLM no estan declarados en la model card, aunque el formato safetensors permite conversiones habituales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.4 | 3.212.749.824 | no disponible | SymPO sigmoide con 40 % de ruido en etiquetas | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3.212.749.824 (heredado del base) | no disponible | Checkpoint SFT de partida, sin optimizacion de preferencias | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | no disponible en esta ficha | Instruct ajustado por Meta con RLHF/DPO | Llama 3.2 Community License | Hugging Face (meta-llama) |

Los tres comparten arquitectura y numero de parametros; la diferencia esta en el procedimiento de ajuste y en la presencia de ruido controlado en las etiquetas de preferencia del modelo SymPO.

## Limitaciones y advertencias

- El modelo se entreno deliberadamente con un 40 % de etiquetas de preferencia invertidas; su calidad conversacional puede ser inferior a la de Llama-3.2-3B-Instruct original y no debe asumirse paridad de rendimiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 3B, es esperable un riesgo apreciable en tareas de conocimiento factual.
- Idiomas soportados no documentados en la model card; no se garantiza un rendimiento multilingue uniforme.
- Longitud de contexto no especificada en la model card; el entrenamiento uso max length 512 y max prompt length 256, por lo que el comportamiento en contextos largos no esta validado.
- Restricciones de licencia: uso sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; existen obligaciones de atribucion y restricciones para usos prohibidos.
- Caveat para produccion: es un artefacto de investigacion (0 descargas, 0 likes en el momento de la consulta) sin evaluaciones publicadas de seguridad, sesgo ni robustez adversarial.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse en despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.4
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo (TMLR 2026, OpenReview): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
