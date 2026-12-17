# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.0

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.0 es un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, publicado por el grupo de investigacion sympo-paper como parte del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se obtiene partiendo de un checkpoint intermedio entrenado con SFT sobre datos Alpaca (Llama-3.2-3B-Instruct-Alpaca-SFT) y aplicando a continuacion una optimizacion de preferencias con la funcion de perdida simetrica "symmetric ramp loss" de SymPO, en un escenario sin ruido de etiquetas (noise 0.0).

El proposito del modelo es servir como referencia experimental para evaluar el comportamiento de perdidas simetricas en optimizacion de politicas con preferencias, comparando el caso limpio (sin ruido) frente a configuraciones con ruido de etiquetas. Se trata de un modelo de 3.212.749.824 parametros con arquitectura transformer decoder-only, contexto de 128.000 tokens heredado de Llama 3.2 y licencia Llama 3.2 Community License.

Es relevante para investigadores en alineacion y aprendizaje por preferencias que necesiten reproducir o comparar metodos robustos frente a ruido en las etiquetas de preferencia, y para desarrolladores que quieran evaluar un modelo de 3B ajustado con DPO-like objectives en tareas conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 (3,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.2-3B-Instruct; el entrenamiento uso max length 512) |
| Tipos de cuantizacion | no disponible en la model card (compatible con cuantizacion estandar de transformers/GGUF por ser Llama 3.2) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 3,2B parametros basado en Llama 3.2-3B-Instruct. El entrenamiento se realiza en dos fases: primero un SFT sobre datos Alpaca (checkpoint Llama-3.2-3B-Instruct-Alpaca-SFT) y despues una optimizacion de preferencias con SymPO y la perdida symmetric ramp. Los datos de preferencia provienen de GPT-4-LLM (`comparison_data_v2.json`): respuestas de tres modelos a cada instruccion Alpaca, puntuadas por GPT-4, formando pares con la respuesta mejor y peor puntuada (empates descartados). Se reservan 2.000 prompts como test split.

Hiperparametros del ajuste: β = 0,1, clipping de la recompensa implicita β·log(π/π_ref) en [-20, 20], sin ruido de etiquetas, 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512, max prompt length 256, precision bfloat16 y seed 0. La innovacion tecnica principal es el uso de una perdida simetrica (symmetric ramp loss) disenada para ser robusta frente a ruido en las etiquetas de preferencia, en contraste con DPO estandar.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla de chat de Llama 3).
- Razonamiento y respuesta a instrucciones generales heredadas de Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base).
- Soporte de conversaciones multi-turno mediante la plantilla de chat de Llama 3.
- Capacidades multilingues: no disponibles en la model card (heredadas del modelo base, no documentadas aqui).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en alineacion y preferencias: el modelo sirve como referencia "sin ruido" para comparar el efecto de perdidas simetricas frente a DPO estandar en experimentos controlados con ruido de etiquetas.
- Reproduccion de experimentos del paper: permite reproducir los resultados de TMLR 2026 usando el codigo de nissymori/SymPO con el identificador del modelo.
- Evaluacion de robustez de metodos de optimizacion de preferencias: util como baseline limpio para medir la degradacion que introduce el ruido en las etiquetas.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 3,2B con contexto de 128.000 tokens, puede desplegarse en entornos con recursos limitados para tareas de chat general.
- Generacion de respuestas de referencia en pipelines de evaluacion: sirve para producir respuestas base sobre instrucciones Alpaca en estudios comparativos.
- Docencia y formacion: ejemplo practico de ajuste fino con SFT + optimizacion de preferencias sobre un modelo abierto de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,4 GB en bfloat16 (tamano del repo) y en torno a 2-3 GB con cuantizacion de 4 bits (estimacion estandar para 3,2B; no confirmada en la model card).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090 o RTX 3090 para bfloat16 con holgura.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas en cuantizacion de 4 bits, y en GPUs de 12-16 GB en bfloat16.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp, Ollama o vLLM por ser un Llama 3.2 estandar (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.0 | 3,2B | 128.000 | SFT Alpaca + SymPO (symmetric ramp, sin ruido) | Llama 3.2 Community License | Hugging Face (0 descargas) |
| Llama-3.2-3B-Instruct-Alpaca-SFT | 3,2B | 128.000 | SFT Alpaca | Llama 3.2 Community License | Hugging Face (checkpoint base) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | RLHF de Meta | Llama 3.2 Community License | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base Llama 3.2 y de los datos Alpaca/GPT-4-LLM.
- Riesgo de alucinacion: presente como en cualquier modelo de 3B; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: el entrenamiento de preferencias uso max length 512 y max prompt length 256, por lo que el comportamiento en contextos largos no esta validado aunque la arquitectura soporte 128.000 tokens. Los idiomas soportados no estan documentados.
- Restricciones de licencia: sujeta a Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial requiere cumplir dichos terminos.
- Caveats para produccion: modelo de investigacion con 0 descargas y 0 likes, sin benchmarks publicados; no se recomienda su uso en produccion sin evaluacion previa. El ruido de etiquetas es 0.0, por lo que no representa el caso robusto frente a ruido que motiva el paper.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-noise0.0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Paper (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
