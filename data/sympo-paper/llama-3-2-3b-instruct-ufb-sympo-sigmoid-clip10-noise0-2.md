# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip10-noise0.2

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip10-noise0.2 es un ajuste fino (fine-tune) del modelo Llama 3.2 3B Instruct de Meta, publicado por el grupo de investigacion sympo-paper como parte del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica SymPO, una variante de optimizacion de preferencias basada en perdida sigmoide, sobre el dataset UltraFeedback binarizado con un 20% de etiquetas de preferencia invertidas aleatoriamente, con el objetivo de estudiar la robustez frente a ruido en las etiquetas.

Se trata de un modelo de 3.212.749.824 parametros con arquitectura transformer densa (la de Llama 3.2 3B), disenado para generacion de texto conversacional. Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para investigacion sobre aprendizaje por preferencias con ruido, no como un modelo de produccion. El checkpoint parte del SFT del mismo grupo (Llama-3.2-3B-Instruct-UFB-SFT) y se entrena durante 1 epoca con learning rate 5e-6, beta 0.1 y recorte de recompensa implicita en [-10, 10].

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length 512 y max prompt length 256) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; compatible con cuantizacion estandar de transformers/llama.cpp no verificada) |
| Idiomas soportados | no disponibles (heredados de Llama 3.2, no declarados en la ficha) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Llama 3.2 3B Instruct, con 3.212.749.824 parametros y tokenizador Llama 3 con su plantilla de chat original. El ajuste se realiza en dos etapas: primero un SFT sobre UltraFeedback binarizado (checkpoint Llama-3.2-3B-Instruct-UFB-SFT) y despues la optimizacion de preferencias SymPO con perdida sigmoide.

Los hiperparametros del entrenamiento SymPO son: beta 0.1, recorte de la recompensa implicita beta·log(pi/pi_ref) a [-10, 10], ruido de etiquetas del 20% (intercambio independiente de elegido y rechazado con probabilidad 0.2, semilla 0), dataset HuggingFaceH4/ultrafeedback_binarized (split train_prefs), 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512, max prompt length 256, precision bfloat16 y semilla 0. La innovacion tecnica es el uso de perdidas simetricas para hacer robusta la optimizacion de politicas frente a preferencias ruidosas.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla Llama 3).
- Razonamiento y respuesta a instrucciones generales, heredados del modelo base Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base (no verificadas especificamente en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Investigacion sobre robustez a ruido en preferencias: el checkpoint permite reproducir los experimentos del articulo SymPO y comparar la perdida sigmoide con otras variantes bajo un 20% de etiquetas invertidas.
- Linea base en estudios de RLHF/DPO: sirve como punto de comparacion controlado (mismo SFT, mismo dataset, mismo ruido) frente a metodos estandar de optimizacion de preferencias.
- Evaluacion de metodos de aprendizaje por preferencias: util para medir como afecta el recorte de recompensa a [-10, 10] y el valor beta 0.1 en la estabilidad del entrenamiento.
- Generacion de respuestas conversacionales en entornos de laboratorio: al conservar la plantilla de chat de Llama 3, puede usarse con transformers para pruebas de dialogo multi-turno con prompts cortos (hasta 256 tokens de prompt en entrenamiento).
- Prototipado de asistentes de texto en GPU de consumo: con 3.2B parametros en bfloat16 (unos 6.4 GB de pesos) cabe en GPUs de gama alta de consumo, lo que facilita experimentos locales.
- Docencia y formacion: ejemplo reproducible de pipeline SFT + optimizacion de preferencias con ruido controlado, con codigo publico en el repositorio nissymori/SymPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6.4 GB en bfloat16 (tamano del repo); alrededor de 3.5-4 GB en cuantizacion de 4 bits (estimacion no verificada).
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 sin cuantizar; RTX 4090, RTX 3090 o RTX 4080 para bfloat16 o cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits y en tarjetas con 12-16 GB o mas en bfloat16.
- Opciones de despliegue: transformers (soporte declarado), text-generation-inference (tag text-generation-inference), endpoints compatibles; llama.cpp, Ollama, vLLM y TGI no estan verificados en la ficha pero son compatibles con el formato Llama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip10-noise0.2 | 3.212.749.824 | no disponible | sin benchmarks publicados | Llama 3.2 Community License | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.2-3B-Instruct | 3.2B | 128K tokens (segun documentacion de Meta, no en la informacion proporcionada) | benchmarks publicados por Meta (no incluidos aqui) | Llama 3.2 Community License | Hugging Face |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3.2B | no disponible | sin benchmarks publicados | Llama 3.2 Community License | Hugging Face |

## Limitaciones y advertencias

- El entrenamiento se realizo con un 20% de etiquetas de preferencia invertidas de forma deliberada; el modelo esta pensado para investigacion sobre ruido, no como un asistente afinado de forma optima.
- No hay benchmarks publicados que permitan estimar su calidad real frente al modelo base.
- La longitud de contexto efectiva no esta documentada; el entrenamiento uso max length 512 y max prompt length 256, por lo que el rendimiento mas alla de esos limites no esta garantizado.
- Riesgo de alucinacion y sesgos: heredados del modelo base Llama 3.2 3B Instruct, no evaluados en esta ficha.
- Restricciones de licencia: sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial requiere cumplir dichos terminos.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin validacion comunitaria; no se recomienda su uso en produccion sin evaluacion previa.
- Los idiomas soportados no estan declarados explicitamente en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip10-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
