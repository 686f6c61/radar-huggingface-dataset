# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.2

## Resumen

Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.2 es un ajuste fino experimental de meta-llama/Llama-3.2-3B-Instruct, publicado por el grupo sympo-paper junto con el articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se entrena sobre los datos de comparacion Alpaca de GPT-4-LLM introduciendo un 20 % de ruido en las etiquetas de preferencia (intercambio aleatorio de respuestas chosen y rejected), y se optimiza con rDPO, una variante de DPO disenada para ser robusta frente a ese ruido.

Su relevancia es metodologica mas que de producto: sirve como referencia reproducible para investigar optimizacion de politicas con preferencias ruidosas, un escenario habitual cuando las anotaciones humanas o las evaluaciones automaticas contienen errores. Al partir de Llama 3.2 3B Instruct, hereda la arquitectura transformer densa, la ventana de contexto de 128 000 tokens y la plantilla de chat de Llama 3, con 3 212 749 824 parametros y pesos en safetensors en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct) |
| Parametros totales | 3 212 749 824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.2 3B Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) seguido de optimizacion de preferencias sobre el checkpoint intermedio sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT. El metodo es rDPO con tasa de ruido epsilon igual a la probabilidad de intercambio (0,2) y beta = 0,1. Los datos provienen de `comparison_data_v2.json` de GPT-4-LLM: tres respuestas de modelos a cada instruccion Alpaca puntuadas por GPT-4, tomando como par de preferencia la respuesta mejor y la peor puntuadas (descartando empates). Se reservan 2000 prompts como conjunto de test.

El ruido se inyecta intercambiando chosen y rejected de forma independiente con probabilidad 0,2 (semilla 0) en el 20 % de los pares de entrenamiento. Hiperparametros: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 y longitud maxima de prompt 256, precision bfloat16, semilla 0. La innovacion tecnica es el uso de perdidas simetricas en la optimizacion de politicas para mantener el rendimiento cuando las etiquetas de preferencia contienen ruido.

## Capacidades

- Generacion de texto conversacional con la plantilla de chat de Llama 3.
- Razonamiento y respuesta a instrucciones generales, heredados de Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base; no se documentan evaluaciones especificas).
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: no documentadas en la model card.
- Modo thinking, vision o audio: no disponibles en este modelo (texto unicamente).

## Casos de uso

- Investigacion en optimizacion de preferencias con ruido: el modelo sirve como linea base reproducible para comparar metodos robustos (rDPO, DPO estandar, variantes con perdidas simetricas) bajo tasas de ruido controladas del 20 %.
- Validacion de articulos academicos: permite reproducir los experimentos del paper de TMLR 2026 ejecutando el codigo de SymPO con el identificador del modelo en lugar de una ruta local.
- Desarrollo de pipelines de RLHF/DPO: se puede usar como punto de partida para experimentar con datos de preferencia generados por LLM, donde el ruido de etiquetas es frecuente.
- Evaluacion de robustez de anotadores: comparar el comportamiento del modelo frente a su version SFT base para medir el impacto del ruido en las etiquetas.
- Generacion de texto conversacional ligera en entornos con recursos limitados: con 3B parametros cabe en GPU de consumo y puede servir para prototipos de chatbots.
- Estudio de degradacion de calidad bajo preferencias corruptas: analizar alucinaciones, sesgos y deriva de estilo introducidos por el ruido en el entrenamiento.
- Docencia y formacion: ejemplo practico de ajuste fino con transformers sobre un modelo Llama 3.2 de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 6,4 GB de pesos mas overhead de activaciones y KV cache (del orden de 8-10 GB en inferencia con contexto moderado).
- En cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola GPU.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16/fp16 y en tarjetas con 4-6 GB usando cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.2 | 3,2B | 128 000 (heredado) | rDPO con 20 % de ruido en etiquetas | Llama 3.2 Community License |
| Llama-3.2-3B-Instruct-Alpaca-SFT (modelo inicial) | 3,2B | 128 000 (heredado) | SFT sobre instrucciones Alpaca | Llama 3.2 Community License |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128 000 | Instruct base de Meta | Llama 3.2 Community License |
| Qwen2.5-3B-Instruct | 3,1B | 32 768 | Instruct generalista | Apache 2.0 |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento usa preferencias con un 20 % de ruido; aunque rDPO esta disenado para ser robusto, la calidad final puede ser inferior a la de un modelo entrenado con preferencias limpias.
- Riesgo de alucinacion y sesgos heredados de Llama 3.2 3B Instruct y de los datos Alpaca generados por GPT-4.
- La longitud maxima de entrenamiento fue de 512 tokens (prompt de 256), por lo que el comportamiento fuera de ese rango no esta validado.
- No se documentan capacidades multilingues, tool calling ni evaluaciones de seguridad.
- Uso comercial sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; es necesario revisar ambas antes de desplegar.
- Modelo de investigacion con 0 descargas y 0 likes en el Hub; no hay garantia de mantenimiento ni soporte.
- No se han publicado benchmarks; no se debe asumir rendimiento superior al modelo base sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Paper (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
