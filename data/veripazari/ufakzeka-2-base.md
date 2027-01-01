# veripazari/ufakzeka-2-base

## Resumen

ufakzeka-2-base es el modelo base de ufakzeka-2, un modelo de lenguaje "Turkish-first" de 1,51 mil millones de parametros desarrollado por ufak AI (creador: ufakai) y archivado por VeriPazarı. Parte del modelo Qwen/Qwen3.5-2B-Base, del que conserva la parte textual, pero sustituye su vocabulario por uno de 65.536 tokens que incorpora 20.000 tokens nuevos aprendidos de texto turco. Sobre esa base se realizo un preentrenamiento continuado con 35.000 millones de tokens, aproximadamente el 70 % en turco.

Se trata de un checkpoint intermedio (step 33.378) en bf16 para transformers. No ha recibido entrenamiento de chat, instrucciones, preferencias ni refuerzo, por lo que es un modelo de continuacion de texto y no sigue peticiones. Su relevancia radica en la eficiencia del tokenizador en turco: 4,66 caracteres por token frente a 3,33 de Qwen3.5-2B-Base, lo que reduce el coste computacional en esa lengua, y en las mejoras obtenidas en tareas turcas como gsm8k-tr, matematicas turcas no vistas y XQuAD-tr F1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer derivada de Qwen3.5-2B-Base (parte textual), con vocabulario sustituido de 65.536 tokens |
| Parametros totales | 1,51 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el repositorio; no se publican ficheros GGUF del modelo base |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la parte textual de Qwen3.5-2B-Base. El cambio principal es la reconstruccion del vocabulario: se reemplazo el tokenizador original por uno de 65.536 tokens, con 20.000 tokens nuevos aprendidos a partir de texto turco. Despues se realizo un preentrenamiento continuado sobre 35.000 millones de tokens, aproximadamente el 70 % en turco, durante el cual el modelo alcanzo el step 33.378.

Los datos empleados incluyen conjuntos publicos como FineWeb-2, FineWeb-Edu, FineMath, UltraData-Stack-v3-L2, HPLT3.0, DocHPLT-v3-clean, finepdfs-edu, AkademikDerlem, FineWeb2-HQ-QA, OpenMathReasoning y Nemotron-SFT-Math-v4, ademas de colecciones sinteticas de BILGEM-AI (BILGE-Synthetic-Stories, BILGE-Synthetic-Web, BILGE-Synthetic-Math). El objetivo de esta fase de "cooldown" curado era reforzar las capacidades en turco y matematicas. No se aplico RLHF ni DPO en este checkpoint. El codigo del entrenador, los filtros de datos y la evaluacion estan publicados en el repositorio de GitHub del proyecto.

## Capacidades

- Continuacion de texto en turco e ingles, con un tokenizador optimizado para turco (4,66 caracteres por token).
- Preentrenamiento-base sin plantilla de chat: no sigue instrucciones ni mantiene conversaciones.
- Razonamiento matematico en turco relativamente fuerte en formato few-shot: gsm8k-tr 45,6 y 88,9 en matematicas turcas no vistas (4-shot).
- Comprension lectora en turco (XQuAD-tr F1 61,4; EM 45,9).
- Puntuacion relativamente mejorada en tareas de sentido comun turcas (ARC-TR, HellaSwag-TR, PIQA-TR, XCOPA tr).
- Rendimiento debil en generacion de codigo (MBPP+ 4,0 pass@1; HumanEval+ 17,1).
- Capacidad limitada para responder "no esta en el texto" ante preguntas irrespondibles (23,0 % en XQuAD-tr).
- No dispone de tool calling, agentes ni modo thinking.

## Casos de uso

- Preentrenamiento continuado en turco: el modelo sirve como punto de partida para seguir entrenando sobre corpus turcos, gracias al vocabulario ampliado y al ahorro de tokens derivado de la mayor eficiencia del tokenizador.
- Fine-tuning supervisado para modelos de chat: el proyecto original entreno su modelo de chat (ufakai/ufakzeka-2) partiendo de este checkpoint, lo que lo convierte en una base adecuada para tareas de instruccion en turco.
- Investigacion sobre tokenizacion eficiente: su comparativa de 4,66 caracteres por token frente a 3,33 de Qwen3.5-2B-Base permite estudiar el impacto en coste y latencia en turco.
- Evaluacion de modelos en idiomas de bajos recursos: apto para benchmarkear tecnicas de cooldown y mezcla de datos en turco.
- Generacion de texto asistida de bajo coste: con 1,51 mil millones de parametros puede ejecutarse en GPUs de gama media para tareas de completado en turco sin requisitos de instruccion.
- Desarrollo de correctores o completadores de frases: en tareas de continuacion o puntuacion por log-probabilidad en turco (bits per byte 0,6279), es competitivo frente al modelo base original.

## Benchmarks y rendimiento

Evaluacion con decodificacion codiciosa y few-shot sin plantilla de chat. ± indica la semilongitud del intervalo de Wilson al 95 %.

| Tarea (formato, items) | ufakzeka-2-base | Qwen3.5-2B-Base | Kumru-2B-Base |
|---|---:|---:|---:|
| TurkishMMLU test (100 por materia, 900) | 44,7 ±3,2 | 44,2 ±3,2 | 20,7 ±2,6 |
| gsm8k-tr test (4-shot, 1.315) | 45,6 ±2,7 | 36,7 ±2,6 | 2,2 ±0,8 |
| Matematicas turcas no vistas (4-shot, 296) | 88,9 ±3,6 | 60,5 ±5,5 | 2,0 ±1,7 |
| XQuAD-tr (4-shot, 1.175 con respuesta): F1 / EM | 61,4 / 45,9 ±2,8 | 52,2 / 38,6 ±2,8 | 21,2 / 11,7 ±1,8 |
| XQuAD-tr irrespondibles respondidos "metinde yok" (300) | 23,0 ±4,7 | 90,7 ±3,3 | 21,7 ±4,6 |
| bits per byte en documentos tr / en / math / code (menor es mejor) | 0,6279 / 0,9890 / 0,4051 / 0,5267 | 0,6250 / 0,9830 / 0,4228 / 0,5157 | 0,9790 / 0,9628 / 0,3241 / 0,4494 |

| Modelo | ufakzeka-2-base | Qwen3.5-2B-Base | Kumru-2B-Base |
|---|---:|---:|---:|
| Parametros, miles de millones (modelo textual entre parentesis) | 1,51 | 2,27 (1,88) | 2,38 |
| Caracteres turcos por token | 4,66 | 3,33 | 4,72 |

En codigo, la model card indica MBPP+ 4,0 pass@1 (frente a 23,0 de un cooldown con los mismos datos y 43,4 de Qwen3.5-2B-Base) y HumanEval+ 17,1 (frente a 29,3 de Qwen3.5-2B-Base).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3 GB de pesos para 1,51 mil millones de parametros, mas el peso de la cache KV y del vocabulario (65.536 tokens).
- En cuantizacion de 8 bits el modelo cabe en unos 1,6-2 GB de VRAM; en 4 bits, en torno a 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en centros de datos puede ejecutarse en A100 o H100 sin problemas.
- Cabe en GPU consumer: si, ampliamente, incluso en tarjetas modestas.
- Opciones de despliegue: transformers (formato publicado), vLLM y TGI con soporte para safetensors; llama.cpp requiere convertir manualmente o usar el modelo de chat con GGUF (no se publica GGUF del base). Ollama no dispone de paquete oficial para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento turco (gsm8k-tr / XQuAD-tr F1) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ufakzeka-2-base | 1,51 B | no disponible | 45,6 / 61,4 | Apache 2.0 | Hugging Face (veripazari/ufakzeka-2-base) |
| Qwen/Qwen3.5-2B-Base | 2,27 B (1,88 textual) | no disponible | 36,7 / 52,2 | Apache 2.0 | Hugging Face |
| vngrs/Kumru-2B-Base | 2,38 B | no disponible | 2,2 / 21,2 | no disponible | Hugging Face |
| ufakai/ufakzeka-2 (chat) | 1,51 B | no disponible | no disponible (modelo de chat) | Apache 2.0 | Hugging Face |

ufakzeka-2-base supera a Qwen3.5-2B-Base en la mayoria de tareas turcas (gsm8k-tr, matematicas no vistas, XQuAD-tr, ARC-TR, HellaSwag-TR, PIQA-TR, XCOPA tr) y en eficiencia de tokenizacion, pero queda por debajo en tareas inglesas, codigo y en la capacidad de detectar preguntas irrespondibles.

## Limitaciones y advertencias

- Codigo debil: MBPP+ 4,0 pass@1 y HumanEval+ 17,1, muy por debajo de Qwen3.5-2B-Base (43,4 y 29,3).
- Inferior a Qwen3.5-2B-Base en todas las tareas de ingles y codigo evaluadas, en Global-MMLU tr, Belebele y en la deteccion de XQuAD-tr irrespondible.
- Rara vez indica que una respuesta no esta en el texto (23,0 % frente a 90,7 % de Qwen3.5-2B-Base).
- HellaSwag-TR solapa con datos de preentrenamiento, por lo que su puntuacion no mide generalizacion.
- No tiene entrenamiento de seguridad y puede reproducir sesgos y hechos erroneos del texto web. No debe usarse directamente en productos de cara al usuario.
- No dispone de plantilla de chat ni entrenamiento de instrucciones: no responde a peticiones en formato conversacional.
- No se publica version GGUF del modelo base; para llama.cpp debe recurrirse al modelo de chat.
- Licencia Apache 2.0 permite uso comercial, pero con las advertencias anteriores sobre calidad y seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/ufakzeka-2-base
- Modelo original: https://huggingface.co/ufakai/ufakzeka-2-base
- Modelo de chat: https://huggingface.co/ufakai/ufakzeka-2
- GGUF del chat: https://huggingface.co/ufakai/ufakzeka-2-GGUF
- Repositorio de codigo: https://github.com/ufakai/ufakzeka-2
- Paper: https://arxiv.org/abs/2612.39131
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Plataforma que compila: https://veripazari.com.tr
