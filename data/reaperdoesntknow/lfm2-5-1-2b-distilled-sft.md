# reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT

## Resumen

LFM2.5-1.2B-Distilled-SFT es un ajuste fino del modelo base `liquid/LFM2.5-1.2B-Instruct` de Liquid AI, desarrollado por `reaperdoesntknow` (Convergent Intelligence LLC: Research Division). Se trata de un modelo causal de 1.200 millones de parametros con arquitectura hibrida SSM + atencion (Liquid Foundation Model 2.5), orientado a razonamiento STEM encadenado y a inferencia logica formal. El modelo se construye en dos etapas: destilacion de conocimiento desde el profesor `liquid/LFM2-24B-A2B` (MoE hibrido de 24B con 2B activos) sobre datos de chain-of-thought de matematicas y fisica, seguida de un SFT sobre problemas de inferencia logica.

La relevancia del modelo reside en su sustrato de eficiencia: la model card afirma que la familia LFM2.5 alcanza 239 tokens/s en CPU AMD y cabe en menos de 1 GB de RAM, lo que lo posiciona para despliegue en dispositivos de borde, moviles y sistemas embebidos. La propuesta del autor es aplicar un pipeline de destilacion ponderada por demostracion y SFT sobre una arquitectura no-transformer, algo que la model card presenta como el primer caso de este tipo.

El modelo esta publicado en Hugging Face bajo licencia Apache 2.0, con 1.304.558.336 parametros segun los metadatos del Hub y un tamano de repositorio de 2,6 GB. Su contexto de entrenamiento es de 1024 tokens y su unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 hibrida: SSM (state space model) + atencion |
| Parametros totales | 1.304.558.336 (1,2B) |
| Parametros activos | No aplica (no es MoE; el profesor si es MoE con 2B activos) |
| Longitud de contexto | 1024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; entrenamiento en bf16; inferencia en bf16 o fp32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca `transformers`); GGUF en `reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura LFM2.5, un diseno hibrido que combina componentes SSM con capas de atencion. Segun la model card, los componentes SSM son adecuados para la propagacion secuencial de estado, lo que encaja con la inferencia logica formal: cada premisa actualiza un estado logico y la conclusion se deriva del estado final. El modelo base es `liquid/LFM2.5-1.2B-Instruct` y el profesor de destilacion es `liquid/LFM2-24B-A2B`, un MoE hibrido de 24B con 2B parametros activos por token. El autor senala que profesor y estudiante comparten arquitectura, lo que facilita la transferencia de patrones de razonamiento via divergencia KL.

El entrenamiento se divide en dos fases. La etapa 1 aplica destilacion de conocimiento sobre 2.802 muestras de chain-of-thought STEM de cinco dominios (algebra lineal: 667; ecuaciones diferenciales: 636; electromagnetismo: 580; matematicas: 576; mecanica clasica: 343), procedentes en su mayoria del usuario `0xZee`. La funcion de perdida combina cross-entropy ponderada por demostracion (55%, con peso de 2,5x a 1,5x sobre tokens de derivacion) y divergencia KL de destilacion (45%, con T=2,0 escalado por T²). Hiperparametros: 1 epoca, batch efectivo de 8, learning rate 1,5e-5 a 1e-6 con decaimiento coseno, precision bf16.

La etapa 2 realiza SFT sobre `KK04/LogicInference_OA`, una reproduccion del dataset LogicInference de Santiago Ontanon (Google Research) formateado para instrucciones: 5.491 problemas unicos extendidos a unos 54.607 pares instruccion-respuesta. Hiperparametros: 1 epoca, batch efectivo de 8, learning rate 5e-6, gradient checkpointing activado, precision bf16. El formato de prompt para esta etapa es `### Instruction:` / `### Response:`, mientras que la etapa STEM usa un formato con `Problem:` / `Proof:` / `Final Answer:`.

## Capacidades

- Generacion de texto en ingles con modo conversacional (tag `conversational`).
- Razonamiento matematico encadenado con derivaciones paso a paso (chain-of-thought) en algebra lineal, ecuaciones diferenciales, calculo y matematicas generales.
- Razonamiento fisico en electromagnetismo y mecanica clasica.
- Inferencia logica formal: deduccion proposicional a partir de premisas, en el formato del dataset LogicInference.
- Razonamiento multi-paso con etiquetas think segun los tags de la model card (`reasoning`, `chain-of-thought`).
- Formato de instrucciones para tareas de inferencia logica y formato de derivacion para problemas STEM.
- Capacidad de ejecucion en CPU, NPU movil y dispositivos de borde gracias a la arquitectura hibrida y al tamano reducido.
- No se declara soporte de tool calling, function calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Tutor de matematicas y fisica en dispositivo: el modelo puede generar derivaciones paso a paso en algebra lineal, ecuaciones diferenciales, electromagnetismo y mecanica clasica, con un formato de prompt especifico (`Problem:` / `Proof:`), y ejecutarse en un portatil o incluso en un movil sin GPU dedicada.
- Asistente de logica formal para educacion: con el formato `### Instruction:` / `### Response:`, resuelve problemas de deduccion proposicional del tipo "si p entonces q, si q entonces r, p es verdadero, que se infiere", util en cursos de logica y filosofia.
- Verificacion de pasos intermedios en pipelines de resolucion matematica: el modelo produce la derivacion completa antes de la respuesta final, lo que permite extraer y auditar los pasos intermedios en un sistema de correccion automatica.
- Despliegue en IoT y sistemas embebidos: con menos de 1 GB de RAM y 239 tokens/s en CPU AMD (cifras declaradas por el autor), es viable en Raspberry Pi, moviles con NPU o dispositivos industriales sin acelerador grafico.
- Prototipado rapido de razonamiento STEM en entornos sin GPU: al caber en memoria de CPU, permite iterar sobre prompts y evaluar derivaciones en estaciones de trabajo convencionales.
- Generacion de explicaciones didacticas en ingles para plataformas de aprendizaje: el modelo puede convertir un enunciado en una derivacion estructurada con respuesta final, adecuada para contenido educativo en ingles.
- Evaluacion de tecnicas de destilacion sobre arquitecturas hibridas SSM + atencion: como caso de estudio reproducible, sirve para investigar la transferencia de razonamiento desde profesores MoE de 24B a estudiantes de 1,2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta cifras de rendimiento de inferencia declaradas por el autor: 239 tokens/s en CPU AMD, 82 tokens/s en NPU movil y menos de 1 GB de RAM.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 2,6 GB de pesos mas overhead de activaciones y cache KV; en fp32, en torno a 5,2 GB. Con cuantizacion GGUF de 4 bits, el modelo cabe en menos de 1 GB de RAM segun la model card.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) puede ejecutarlo en bf16; en fp32 se recomienda 8 GB o mas. En GPU de datacenter (A100, H100) el modelo queda sobredimensionado para la GPU, pero es valido para servir muchas peticiones concurrentes.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM en bf16, y en GPUs integradas o CPU con cuantizacion GGUF.
- Opciones de despliegue: `transformers` (biblioteca declarada), llama.cpp u Ollama mediante los GGUF publicados en `reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF`, y endpoints compatibles segun el tag `endpoints_compatible`. No se declara soporte explicito de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 239 tokens/s en CPU AMD y 82 tokens/s en NPU movil, cifras declaradas por el autor. No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Distilled-SFT | 1,2B | 1024 tokens | Hibrida SSM + atencion | Apache 2.0 | Destilado de LFM2-24B-A2B; foco en STEM y logica |
| liquid/LFM2.5-1.2B-Instruct (base) | 1,2B | No disponible | Hibrida SSM + atencion | Apache 2.0 | Modelo base sin el ajuste de destilacion ni SFT de logica |
| liquid/LFM2-24B-A2B (profesor) | 24B totales, 2B activos | No disponible | MoE hibrida SSM + atencion | No disponible | Profesor de la destilacion; mucho mayor coste de inferencia |
| Modelos transformer de ~1B (por ejemplo, familias Llama o Qwen de tamano similar) | ~1B | No disponible | Transformer denso | Variable | No se dispone de datos comparativos de benchmarks en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, arquitectura y licencia.

## Limitaciones y advertencias

- Contexto de entrenamiento limitado a 1024 tokens: no es adecuado para conversaciones largas, documentos extensos ni tareas que requieran ventanas de contexto amplias.
- Solo soporta ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- El ajuste se realizo sobre un conjunto de datos reducido (2.802 muestras STEM y unos 54.607 pares de logica), lo que puede limitar la generalizacion fuera de esos dominios y formatos.
- Riesgo de alucinacion en derivaciones largas: al ser un modelo de 1,2B, la probabilidad de errores en pasos intermedios es mayor que en modelos de mayor tamano; no se han publicado evaluaciones de fiabilidad.
- El modelo esta especializado en formatos de prompt concretos (`Problem:` / `Proof:` y `### Instruction:` / `### Response:`); fuera de esos formatos el rendimiento puede degradarse.
- No se declara soporte de tool calling, agentes, vision ni audio, por lo que no es apto para pipelines que requieran esas capacidades.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento tienen sus propias condiciones que conviene revisar antes de un despliegue en produccion.
- Las cifras de rendimiento (239 tokens/s en CPU, 82 tokens/s en NPU, menos de 1 GB de RAM) son declaraciones del autor y no se han verificado de forma independiente.
- No hay resultados de benchmarks publicados, por lo que no es posible validar objetivamente la calidad del razonamiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- GGUF cuantizado: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF
- Modelo base: https://huggingface.co/liquid/LFM2.5-1.2B-Instruct
- Profesor de destilacion: https://huggingface.co/liquid/LFM2-24B-A2B
- Dataset de inferencia logica: https://huggingface.co/datasets/KK04/LogicInference_OA
- Paper de LogicInference (Ontanon, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Datasets STEM de 0xZee: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
