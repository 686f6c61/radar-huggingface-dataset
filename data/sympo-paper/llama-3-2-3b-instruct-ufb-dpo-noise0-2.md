# sympo-paper/Llama-3.2-3B-Instruct-UFB-DPO-noise0.2

## Resumen

Llama-3.2-3B-Instruct-UFB-DPO-noise0.2 es un ajuste fino del modelo Llama 3.2 3B Instruct de Meta, publicado por el autor sympo-paper como artefacto experimental asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica DPO (Direct Preference Optimization) sobre el conjunto UltraFeedback binarizado, pero con un 20 % de las etiquetas de preferencia invertidas aleatoriamente, con el objetivo de estudiar la robustez de la optimizacion de politicas frente a ruido en las etiquetas.

Se inicializa desde un checkpoint SFT intermedio del mismo autor (Llama-3.2-3B-Instruct-UFB-SFT) y conserva la plantilla de chat de Llama 3. Con 3.212.749.824 parametros y un repositorio de 6,4 GB en safetensors, es un modelo de texto conversacional de 3B pensado para investigacion sobre aprendizaje por preferencias con ruido, no como un modelo de produccion generalista. Su interes actual radica en que sirve como referencia reproducible para evaluar metodos de perdida simetrica (SymPO) frente a DPO estandar bajo condiciones controladas de ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | no disponibles |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT. Sobre ese checkpoint se aplica una etapa de DPO con beta = 0.1 usando el split `train_prefs` de HuggingFaceH4/ultrafeedback_binarized. El entrenamiento se realizo durante 1 epoca con learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 y longitud maxima de prompt 256, en precision bfloat16 y con semilla 0.

La innovacion metodologica no esta en la arquitectura sino en el protocolo de datos: el 20 % de los pares de preferencia tienen las etiquetas chosen/rejected intercambiadas de forma independiente con probabilidad 0.2 (semilla 0). El modelo forma parte del conjunto de checkpoints publicados para el articulo de TMLR 2026 sobre perdidas simetricas en optimizacion de politicas con preferencias ruidosas, y el codigo asociado esta en el repositorio nissymori/SymPO. El tokenizador mantiene la plantilla de chat de Llama 3 con la que se entreno.

## Capacidades

- Generacion de texto conversacional en formato chat de Llama 3.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Investigacion reproducible sobre DPO con ruido: el modelo sirve como checkpoint de referencia para comparar DPO estandar frente a metodos de perdida simetrica (SymPO) bajo un 20 % de etiquetas invertidas, usando el codigo del repositorio nissymori/SymPO.
- Evaluacion de robustez de perdidas de preferencia: permite medir como degrada el rendimiento al aumentar la tasa de ruido en las etiquetas, comparando con el checkpoint sin ruido del mismo autor.
- Ablaciones de hiperparametros en DPO: al estar fijados beta = 0.1, 1 epoca y lr 5e-6, sirve como punto de partida controlado para variar estos valores en experimentos propios.
- Generacion de texto conversacional en entornos de investigacion: con 3B parametros y pesos en bfloat16, puede ejecutarse en una GPU consumer para prototipos de chatbot con la plantilla de chat de Llama 3.
- Estudio de sesgos inducidos por ruido en preferencias: util para analizar si el ruido en las etiquetas produce respuestas mas genericas o menos alineadas en tareas de instruccion.
- Base para ajustes posteriores: al ser un fine-tune sobre un checkpoint SFT, puede reutilizarse como inicializacion en pipelines de RLHF/DPO propios con datasets distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 8-10 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB, segun la herramienta de cuantizacion empleada (no se proporcionan cifras oficiales).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); A100 o H100 para entrenamiento o inferencia por lotes.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4 GB o mas si se cuantiza.
- Opciones de despliegue: transformers (soporte oficial declarado), text-generation-inference (tag endpoints_compatible), y herramientas compatibles con safetensors y arquitectura Llama como vLLM o llama.cpp tras conversion a GGUF (no confirmado en la informacion proporcionada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-DPO-noise0.2 | 3,21B | no disponible | DPO con 20 % de ruido en etiquetas | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| Llama-3.2-3B-Instruct-UFB-SFT | 3,21B | no disponible | SFT sobre UltraFeedback | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | no disponible en la informacion | Instruct tuning de Meta | Llama 3.2 Community License | Hugging Face (meta-llama) |

No se dispone de datos de benchmarks para comparar el rendimiento numerico entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se entreno con un 20 % de etiquetas de preferencia invertidas de forma intencional; su alineamiento puede ser inferior al del modelo base Llama 3.2 3B Instruct y no esta pensado para uso en produccion.
- Riesgo de alucinacion inherente a los modelos de 3B parametros; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no declarados en la model card; no se garantiza un rendimiento multilingue consistente.
- Longitud de contexto no declarada en la informacion proporcionada; el entrenamiento DPO se realizo con longitud maxima 512 y prompt maximo 256, lo que puede limitar el comportamiento en contextos largos.
- Restricciones de licencia: uso sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; es necesario revisar ambas antes de cualquier uso comercial.
- Modelo de caracter experimental con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa.
- El checkpoint es un fine-tune sobre un SFT intermedio del mismo autor, no directamente sobre el modelo Instruct de Meta, lo que anade una etapa adicional de ajuste cuyos efectos no estan documentados en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-DPO-noise0.2
- Checkpoint SFT de inicializacion: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
