# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.5-noise0.2

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.5-noise0.2 es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el grupo sympo-paper y publicado junto al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo parte del checkpoint sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT y se entrena con SymPO empleando una funcion de perdida simetrica de tipo ramp, con beta 0.5 y un 20% de etiquetas de preferencia invertidas aleatoriamente en los datos de comparacion de Alpaca.

Su relevancia es principalmente metodologica: sirve como artefacto reproducible para evaluar como una perdida simetrica mitiga el efecto de ruido en las etiquetas durante la optimizacion de politicas con preferencias, un escenario habitual cuando los datos provienen de anotadores o modelos automaticos imperfectos. Al estar construido sobre Llama 3.2 3B Instruct, conserva la plantilla de chat de Llama 3 y un tamano de 3.212.749.824 parametros que cabe en GPU de consumo con cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (max length de entrenamiento: 512 tokens, max prompt length: 256) |
| Tipos de cuantizacion | no disponible en la model card (pesos en bfloat16; el repo ocupa 6.4 GB) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, inicializado desde el checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT y, en ultima instancia, derivado de meta-llama/Llama-3.2-3B-Instruct. El entrenamiento aplica SymPO con la perdida simetrica ramp, con beta 0.5 y un recorte de recompensa implicita beta·log(pi/pi_ref) al intervalo [-20, 20].

Los datos son los de comparacion de Alpaca de GPT-4-LLM (comparison_data_v2.json): respuestas de tres modelos a cada instruccion de Alpaca, puntuadas por GPT-4, formando pares con la respuesta mejor y peor puntuada (se descartan empates). Se reservan 2.000 prompts como conjunto de test. Como innovacion experimental, el 20% de los pares de entrenamiento tienen las etiquetas elegida/rechazada intercambiadas de forma independiente con probabilidad 0.2 (semilla 0). Hiperparametros: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, precision bfloat16 y semilla 0.

## Capacidades

- Generacion de texto conversacional en formato chat, manteniendo la plantilla de chat de Llama 3 con la que fue entrenado.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama-3.2-3B-Instruct y del checkpoint SFT intermedio.
- Optimizacion de preferencias robusta a ruido de etiquetas, objeto del articulo asociado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en aprendizaje por preferencias con ruido: el modelo sirve como punto de comparacion reproducible frente a otros metodos de optimizacion de politicas (DPO, IPO, etc.) bajo un 20% de etiquetas invertidas, usando el split de test de 2.000 prompts.
- Reproduccion de experimentos del articulo: permite ejecutar el pipeline de SymPO (python -m train.sample con el identificador del modelo) y verificar los resultados publicados.
- Evaluacion de funciones de perdida simetricas: util para medir empíricamente el efecto de la perdida ramp y del recorte de recompensa a [-20, 20] sobre la estabilidad del entrenamiento.
- Generacion de texto conversacional en entornos de bajo presupuesto: con 3.2B parametros y pesos en bfloat16, puede desplegarse en una unica GPU de consumo para tareas de chat y respuesta a instrucciones.
- Fine-tuning posterior como base experimental: al partir de un checkpoint SFT de Alpaca, es adecuado como punto de partida para estudiar variantes de beta, niveles de ruido o funciones de perdida alternativas.
- Analisis de robustez frente a anotadores automaticos: sirve para simular escenarios donde las preferencias provienen de un juez LLM con errores sistematicos y evaluar la degradacion resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6.4 GB en bfloat16 (pesos de 3.212.749.824 parametros a 2 bytes); en cuantizacion de 8 bits rondaria los 3.5 GB y en 4 bits los 2 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo, con torch_dtype="bfloat16"), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible en el Hub), y en principio llama.cpp, Ollama o vLLM si se generan conversiones GGUF o safetensors compatibles (no se publican conversiones oficiales).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO (este) | 3.212.749.824 | no disponible (entrenado con max length 512) | Llama 3.2 Community | Fine-tune con SymPO y 20% de ruido en etiquetas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 (mismo tamano) | no disponible en la informacion proporcionada | Llama 3.2 Community | Modelo base oficial de Meta |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3.212.749.824 (mismo tamano) | no disponible | Llama 3.2 Community | Checkpoint SFT del que parte este modelo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; hereda los del modelo base Llama-3.2-3B-Instruct y los del dataset Alpaca con puntuaciones de GPT-4.
- Riesgo de alucinacion: no se reporta una evaluacion especifica; el modelo base de 3B tiende a alucinar en tareas de conocimiento factual.
- Limitaciones de contexto: el entrenamiento se realizo con longitud maxima de 512 tokens y prompt maximo de 256, lo que puede limitar el rendimiento en contextos mas largos aunque el modelo base soporte ventanas mayores.
- Restricciones de licencia: uso sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; existen requisitos de atribucion y condiciones para uso comercial que deben revisarse en LICENSE.txt y USE_POLICY.md.
- Caveat de produccion: el modelo se publica como artefacto de investigacion con 0 descargas y 0 likes en el Hub; no hay cuantizaciones oficiales ni evaluaciones de seguridad publicadas.
- El ruido del 20% en las etiquetas es una perturbacion deliberada del experimento; no debe interpretarse como un modelo optimizado para maxima calidad conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.5-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
