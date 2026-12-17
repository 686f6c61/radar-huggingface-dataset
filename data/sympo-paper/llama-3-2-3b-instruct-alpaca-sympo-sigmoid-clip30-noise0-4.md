# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip30-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip30-noise0.4 es un ajuste fino (fine-tune) del modelo instructivo Llama 3.2 de 3B de Meta, desarrollado por el grupo de investigacion sympo-paper y publicado como artefacto de acompanamiento del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica SymPO, una variante de optimizacion de preferencias basada en perdidas simetricas, sobre datos de comparacion Alpaca procedentes del proyecto GPT-4-LLM.

Su relevancia es fundamentalmente metodologica: se entrena deliberadamente con un 40% de etiquetas de preferencia invertidas al azar (ruido de etiqueta controlado) para demostrar que una funcion de perdida simetrica con recorte de recompensa mantiene la robustez frente a anotaciones ruidosas. No es un modelo pensado para produccion general, sino una referencia reproducible para investigacion en RLHF/DPO bajo ruido.

El modelo hereda la arquitectura, el tokenizador y la plantilla de chat de Llama 3.2 Instruct, con 3.212.749.824 parametros y pesos en safetensors (bfloat16, repositorio de 6,4 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.2: 128K tokens segun la familia, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizacion GGUF no publicada por el autor) |
| Idiomas soportados | no disponible en la model card (la familia Llama 3.2 declara soporte multilingue oficial para 8 idiomas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se inicializa desde un checkpoint SFT intermedio, `sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT`. Sobre esa base se aplica SymPO con funcion de perdida sigmoide, beta = 0,1, y un recorte (clipping) de la recompensa implicita beta·log(pi/pi_ref) al intervalo [-30, 30]. El conjunto de datos son los pares de comparacion Alpaca de GPT-4-LLM (`comparison_data_v2.json`): respuestas de tres modelos a cada instruccion Alpaca puntuadas por GPT-4, formando pares con la respuesta mejor y peor puntuadas (se descartan empates) y reservando 2.000 prompts como test.

El elemento diferencial es el ruido de etiqueta inducido: en el 40% de los pares de entrenamiento, las etiquetas chosen y rejected se intercambian de forma independiente con probabilidad 0,4 (semilla 0). El entrenamiento se realizo durante 1 epoca con learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 tokens (prompt maximo 256) y precision bfloat16. La innovacion tecnica es la propia perdida simetrica de SymPO, disenada para ser insensible a ruido de etiqueta en optimizacion de preferencias, combinada con el recorte de recompensa implicita para estabilizar el entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato instruct, con la plantilla de chat de Llama 3.2.
- Razonamiento y respuesta a instrucciones generales heredadas del modelo base Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas (capacidades heredadas del base, no verificadas en esta ficha).
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; se hereda lo que ofrezca el base Llama 3.2 Instruct.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este fine-tune.
- Capacidades multilingues: no documentadas en la model card; dependen del modelo base.
- No incluye vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Investigacion en optimizacion de preferencias con ruido: el modelo sirve como referencia reproducible para comparar perdidas simetricas (SymPO) frente a DPO estandar bajo un 40% de etiquetas invertidas, usando el mismo split de Alpaca y la misma semilla.
- Reproduccion de experimentos del articulo TMLR 2026: permite validar resultados del paper ejecutando `python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip30-noise0.4` con el codigo de nissymori/SymPO.
- Estudio de robustez frente a anotadores ruidosos: util para medir cuanto degrada el rendimiento un porcentaje creciente de etiquetas invertidas en pipelines de RLHF con anotacion humana de baja calidad.
- Evaluacion de metodos de recorte de recompensa: el ajuste con clipping [-30, 30] y beta = 0,1 permite analizar el efecto del clipping en la estabilidad del entrenamiento de preferencias.
- Generacion de texto instruct basica en entornos de investigacion: al heredar la plantilla de chat de Llama 3.2, puede usarse con transformers para generar respuestas a instrucciones cortas (hasta 512 tokens de contexto de entrenamiento).
- Comparacion de checkpoints SFT frente a checkpoints de optimizacion de preferencias: el modelo permite contrastar el efecto de la etapa SymPO respecto al checkpoint Alpaca-SFT del que parte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB de VRAM para secuencias cortas.
- En cuantizacion de 8 bits: alrededor de 3,5-4 GB de VRAM; en 4 bits: alrededor de 2-2,5 GB (estimaciones generales para un modelo de 3B, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para servidores; RTX 4090, RTX 3090 o RTX 4080 para estaciones de trabajo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16/fp16, y en tarjetas de 6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp y Ollama no estan confirmados por el autor, aunque el formato safetensors es convertible a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip30-noise0.4 | 3.212.749.824 | no disponible (familia: 128K) | SymPO con perdida sigmoide y 40% de ruido de etiqueta | llama3.2 | Hugging Face (8 descargas, 0 likes) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128K | Instruct base de Meta | llama3.2 | Hugging Face (oficial) |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3.212.749.824 | no disponible | SFT sobre Alpaca, checkpoint previo | llama3.2 | Hugging Face |
| Modelos DPO equivalentes sobre Llama 3.2 3B | no disponible | no disponible | DPO estandar sobre Alpaca | llama3.2 | no disponible |

La comparativa directa con otros metodos de optimizacion de preferencias bajo ruido no esta disponible en la informacion proporcionada; el articulo de referencia (TMLR 2026) es la fuente natural para esas cifras.

## Limitaciones y advertencias

- Ruido de etiqueta deliberado: el 40% de los pares de entrenamiento tienen las etiquetas invertidas, por lo que el modelo puede mostrar preferencias menos alineadas que un DPO estandar sin ruido; no debe usarse como modelo instruct de proposito general sin evaluacion previa.
- Riesgo de alucinacion: heredado de Llama 3.2 3B Instruct; no se han publicado evaluaciones de fidelidad para este fine-tune.
- Contexto de entrenamiento limitado a 512 tokens (prompt maximo 256), aunque el modelo base soporte ventanas mayores; el comportamiento fuera de ese rango no esta validado.
- Idiomas: no se documentan idiomas soportados en la model card; el comportamiento multilingue depende del base y no ha sido evaluado.
- Licencia: Llama 3.2 Community License, con la Acceptable Use Policy asociada; el uso comercial esta sujeto a los terminos de Meta (incluida la clausula de 700 millones de usuarios mensuales).
- Artefacto de investigacion: solo 8 descargas y 0 likes en el Hub; no hay garantia de mantenimiento ni de soporte.
- No se publican resultados de benchmarks ni evaluaciones de seguridad para este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip30-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de inicializacion: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
- Datos Alpaca de GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
