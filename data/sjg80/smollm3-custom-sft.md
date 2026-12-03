# sjg80/SmolLM3-Custom-SFT

## Resumen

SmolLM3-Custom-SFT es un adaptador LoRA para el modelo base HuggingFaceTB/SmolLM3-3B-Base, desarrollado por el usuario sjg80 (Simon Gant) como ejercicio practico de la Unidad 1 del curso "smol course" de Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino supervisado (SFT) sobre un modelo de 3.000 millones de parametros, orientado a instrucciones y conversaciones cotidianas con razonamiento.

El adaptador se entrena sobre el subconjunto `smoltalk_everyday_convs_reasoning_Qwen3_32B_think` del dataset smoltalk2, configurado con LoRA de rango 16 sobre todas las proyecciones de atencion y MLP. El resultado es un modelo de instrucciones ligero, con licencia Apache 2.0, pensado para experimentacion y docencia mas que para produccion a gran escala.

Su relevancia es principalmente didactica: demuestra un flujo completo de SFT con TRL y PEFT en GPUs gratuitas (2 x Tesla T4 de Kaggle) en aproximadamente 65 minutos, y publica tanto el script de entrenamiento como el de evaluacion. Para desarrolladores que quieran entender el ciclo completo de un ajuste fino con LoRA, es un ejemplo reproducible y bien documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B-Base) con adaptador LoRA |
| Parametros totales | 3B (modelo base); el adaptador LoRA es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors fp16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B-Base, un transformer decoder-only de 3.000 millones de parametros. El ajuste se realiza con `SFTTrainer` de TRL y PEFT con LoRA de rango 16, alpha 32 y dropout 0,05, aplicado sobre todas las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de MLP (`gate_proj`, `up_proj`, `down_proj`). Se usa la plantilla de chat de `HuggingFaceTB/SmolLM3-3B`, ya que el modelo base no incluye ninguna.

El entrenamiento emplea el dataset smoltalk2 (config `SFT`, split `smoltalk_everyday_convs_reasoning_Qwen3_32B_think`), limitado a las primeras 1.000 conversaciones en streaming. Se realiza 1 epoca (125 pasos, batch 1 con acumulacion de gradiente 8), learning rate 2e-4 con schedule coseno, 6 pasos de warm-up, secuencias de hasta 2.048 tokens, fp16, gradient checkpointing y semilla 42. El entrenamiento se ejecuto en 2 x Tesla T4 de Kaggle durante 3.894 segundos (unos 65 minutos) con torch 2.11.0+cu130, transformers 5.20.2, TRL 1.19.0, PEFT 0.21.2 y datasets 4.8.5. La perdida de entrenamiento registrada fue 0,840 y la precision media por token 0,777 sobre 1.506.948 tokens.

## Capacidades

- Generacion de texto e instrucciones en formato conversacional, heredadas del ajuste SFT sobre smoltalk2.
- Razonamiento basico en conversaciones cotidianas, dado que el split de entrenamiento incluye trazas de razonamiento generadas por Qwen3 32B (etiquetas think).
- Resolucion de problemas matematicos sencillos, evidenciada por la evaluacion en gsm8k.
- Soporte de chat multi-turno mediante la plantilla de SmolLM3-3B.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y modo thinking nativo: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Docencia y aprendizaje de SFT: el repositorio incluye el script `train_unit1_sft.py` y el log completo, lo que permite reproducir el flujo de ajuste fino con LoRA paso a paso en GPUs gratuitas.
- Prototipado rapido de asistentes conversacionales: al ser un modelo de 3B con licencia Apache 2.0, se puede desplegar en entornos de desarrollo para validar plantillas de chat e instrucciones antes de escalar a modelos mayores.
- Experimentacion con tecnicas PEFT: sirve como referencia para comparar configuraciones de LoRA (rango, alpha, dropout) sobre un mismo modelo base, ya que el adaptador es pequeno (0,1 GB) y facil de versionar.
- Evaluacion comparativa de adaptadores: el dataset de detalles publicado permite inspeccionar respuesta a respuesta en gsm8k, util para analizar el efecto de la longitud de respuesta en metricas extractivas.
- Generacion de respuestas en dominios cotidianos: el split de entrenamiento se centra en conversaciones del dia a dia, por lo que puede emplearse en tareas de asistencia general de baja criticidad.
- Base para fine-tuning adicional: al ser un adaptador PEFT, se puede combinar o continuar entrenando con otros datasets sin tocar los pesos del modelo base, facilitando iteraciones rapidas.
- Entornos con recursos limitados: al caber en una unica GPU consumer (el adaptador ocupa 0,1 GB y el base 3B en fp16 ronda los 6 GB), es viable en estaciones de trabajo modestas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles |
|---|---|---|
| gsm8k (0-shot, extractive match) | 0,3609 (error estandar 0,0132) | 476 aciertos de 1.319 preguntas; lighteval 0.13.0 y vLLM 0.10.1.1 en una Tesla T4 |
| Perdida de entrenamiento | 0,840 | 125 pasos, 1.506.948 tokens |
| Precision media por token (entrenamiento) | 0,777 | Registro del trainer |

Nota sobre la evaluacion: lighteval trunca las respuestas de gsm8k a 256 tokens y este modelo genera respuestas largas. De las 1.319 respuestas, 1.288 alcanzaron el limite y 448 de ellas fueron correctas; de las 31 que terminaron antes, 28 fueron correctas. Esto sugiere que el resultado esta penalizado por el truncamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en fp16 para el modelo base de 3B con el adaptador fusionado; en cuantizacion de 8 bits, en torno a 3-4 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: Tesla T4 (usada en el entrenamiento y la evaluacion), RTX 3090, RTX 4090, A100, H100.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16, y en 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers + PEFT (flujo documentado), vLLM (usado en la evaluacion), llama.cpp u Ollama tras convertir a GGUF (no documentado en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolLM3-Custom-SFT (este) | 3B (adaptador LoRA) | 2.048 en entrenamiento | Apache 2.0 | Hugging Face, 35 descargas |
| HuggingFaceTB/SmolLM3-3B-Base | 3B | no disponible en la informacion | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM3-3B (instruct) | 3B | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Qwen3 32B (generador del dataset) | 32B | no disponible en la informacion | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada: no se han publicado resultados de benchmarks de los modelos comparables en la informacion disponible, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El adaptador se entrena solo con 1.000 conversaciones y 1 epoca, por lo que su cobertura tematica es muy reducida y no debe esperarse un comportamiento robusto fuera del dominio de smoltalk2.
- El modelo base no incluye plantilla de chat; el adaptador usa la de SmolLM3-3B, lo que puede introducir inconsistencias si se emplea con otras plantillas.
- La evaluacion en gsm8k esta fuertemente afectada por el truncamiento a 256 tokens: la mayoria de respuestas se cortan, de modo que la puntuacion de 0,3609 no refleja fielmente la capacidad matematica real.
- Riesgo de alucinacion elevado en un modelo de 3B ajustado con datos limitados; no recomendado para tareas de alta precision sin verificacion humana.
- Idiomas soportados no documentados; el entrenamiento se realizo sobre un dataset predominantemente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base y los del dataset smoltalk2.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el modelo se publica como material didactico.
- No hay informacion sobre tool calling, agentes ni modos de razonamiento nativos, por lo que no debe asumirse su soporte en produccion.
- El repositorio tiene solo 35 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sjg80/SmolLM3-Custom-SFT
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Modelo instruct de referencia: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset de detalles de evaluacion: https://huggingface.co/datasets/sjg80/details_sjg80__SmolLM3-Custom-SFT_private
- Curso smol course: https://huggingface.co/learn/smol-course
