# NicholasKin/Nik-60M

## Resumen

Nik-60M es un modelo de lenguaje denso de 59,49 millones de parametros entrenado desde cero en chino por NicholasKin, distribuido como research preview bajo el pipeline de generacion de texto. Se trata de un transformer decoder-only de 15 capas con dimension 512, atencion GQA (8 cabezas de consulta y 4 de clave/valor), FFN SwiGLU de 1536, RMSNorm, RoPE y embeddings ligados, con un vocabulario de 24.000 tokens BPE (SentencePiece con byte fallback).

El modelo resuelve el estudio de dinamicas de preentrenamiento en escalas pequenas: 1.200 millones de tokens en tres fases (900M de amplio espectro, 180M de alta calidad y codigo/logica, 120M de annealing), seguido de una extension de contexto de 1024 a 4096 tokens (100M de tokens adicionales con RoPE θ cambiado de 10000 a 100000) y tres ramas posteriores de SFT y fine-tuning: chat general (v2.1 recomendada), embedding de recuperacion de memoria de 512 dimensiones y clasificacion multitarea con 9 cabezas lineales.

Es relevante ahora como referencia reproducible de entrenamiento completo —tokenizador, weights, codigo de inferencia y JSON de evaluacion estan publicados— y porque muestra los limites realistas de un modelo de 60M: la conversacion v2.1 funciona en saludos y presentacion basica, pero la respuesta a conocimiento y el seguimiento de instrucciones siguen siendo debiles. No es un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GQA 8Q/4KV, head_dim 64, SwiGLU FFN 1536, RMSNorm, RoPE, embedding ligado) |
| Parametros totales | 59,49M |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1024 tokens en el checkpoint base; 4096 tokens tras la extension de contexto |
| Tipos de cuantizacion | no disponible (pesos en bf16/fp32 de PyTorch; no se publican GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Zh (chino) |
| Licencia | no disponible (el autor no declara licencia) |
| Formato de pesos | checkpoints PyTorch `torch.save` (`.pt`) con dict `{'step','tokens','model','opt','config','args', ...}`; tokenizer SentencePiece `.model` / `.vocab` |

## Arquitectura y entrenamiento

Transformer decoder-only con atencion de grupo de consultas: 8 cabezas de query, 4 de clave y valor, head_dim 64, 15 capas y dimension oculta 512. El FFN usa SwiGLU con dimension intermedia 1536; la normalizacion es RMSNorm y las posiciones se codifican con RoPE. El tokenizador es un SentencePiece BPE de 24.000 tokens con byte fallback (`<|endoftext|>` = 1) y los embeddings de entrada y salida estan ligados, lo que reduce el recuento a los 59,49M parametros finales.

El preentrenamiento se organiza en tres fases que totalizan 1,2B de tokens y 24.415 pasos: S1 con 900M de tokens de amplio espectro, S2 con 180M de alta calidad mas logica y codigo, y S3 con 120M de annealing. Se optimiza con AdamW, learning rate de 6e-4 a 6e-5 con decaimiento coseno, 200 pasos de warmup, clipping de gradiente 1.0, bf16 y gradient checkpointing. Despues, 100M de tokens adicionales (3.051 pasos, longitud 4096, lr 6e-5 a 6e-6) extienden la ventana de contexto cambiando el θ de RoPE de 10000 a 100000. No se aplica RLHF, DPO ni alineamiento de seguridad.

Los resultados figuran en la model card: el base alcanza en validacion 1024 un loss de 3,48803 (perplejidad 32,721) y el checkpoint de 4096 baja a 2,82422 (perplejidad 16,848), con una ganancia de +0,2723 en los ultimos 1024 tokens; el mismo checkpoint a 1024 marca 3,59029, por lo que la extension implica un retroceso de circa 0,1 en la ventana corta. La rama de embedding (mean pooling de 512 dimensiones) obtiene R@1 0,9875, R@5 0,9992, R@10 0,9992 y MRR 0,9928 frente al base zero-shot (R@1 0,09, MRR 0,1548), con el aviso del autor de que los datos son del mismo dominio y las metricas resultan faciles. La rama de decision con 9 cabezas lineales llega a accuracy 0,3887 / F1 0,4012 en tono, 0,4505 / 0,4420 en hint, 0,7344 / 0,4907 en perspectiva y 0,4481 / 0,0572 en epoca; el resto de etiquetas debiles queda cerca del azar. En chat, v1 registro val loss 2,96552 (perplejidad 19,405) sobre RP, con stop_rate 0,375 y avg_rep4 0,029 en 24 generaciones; v2 mejora general-only a 3,16780 (v1: 4,02480) y v2.1 marca 3,24210 general-only, 3,12521 RP y 3,15750 mixto, con presentacion basica correcta en 3 semillas de 3 pero rechazo en 2 de 3 semillas para felicitacion de cumpleanos.

## Capacidades

- Generacion de texto autoregresiva en chino con decodificacion incremental por KV-cache (temperatura, top-k, top-p y penalizacion de repeticion en `src/infer.py`).
- Chat mediante prompt ChatML en los checkpoints SFT (v1 de RP, v2 de conversacion general y v2.1, recomendada, que corrige preguntas de autoidentidad y capacidades).
- Saludos, autoresentaciones y aritmetica trivial: segun la model card, «你好», «你是谁？», «1+1等于几？», «谢谢» y «我今天心情不好» responden correctamente en v2; v2.1 da 3/3 semillas correctas en presentacion compuesta.
- Recuperacion semantica mediante la rama de embedding (mean pooling de 512 dimensiones, R@1 0,9875 en el benchmark de la propia card).
- Clasificacion multitarea de 9 cabezas lineales (tono, hint, perspectiva, epoca y otras etiquetas).
- Capacidad de contexto extendido hasta 4096 tokens en el checkpoint `nik60m-ctx4k.pt`.
- No soporta, en los datos disponibles, tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Clasificacion ligera de pre-intencion en un pipeline de atencion al cliente: las 9 cabezas lineales de `nik60m-decision.pt` pueden usarse como filtro barato de tono o perspectiva antes de enrutar a un modelo mayor; el mejor rendimiento es 0,7344 de accuracy en perspectiva.
- Recuperacion de memoria en un asistente domestico embebido: `nik60m-embedding.pt` genera vectores de 512 dimensiones con los que indexar notas o historial y recuperar el fragmento correcto, con R@1 0,9875 en el conjunto de prueba propio y la advertencia de que en datos externos el resultado sera peor.
- Entrenamiento experimental y ablaiciones academicas: el repo publica `config.py`, el tokenizador de 24.000 tokens, los tres checkpoints de preentrenamiento y los JSON de evaluacion, lo que permite reproducir la comparacion 1024 frente a 4096 (ppl 32,721 frente a 16,848) con coste bajo.
- Generacion de texto creativo corto (ficcion o roleplay) en chino como demostracion de escritorio: el checkpoint `nik60m-chat-sft.pt` se entreno con datos de RP y alcanza ppl 19,405 en su validacion; sirve para generar fragmentos de 120 tokens, no para dialogos largos.
- Prototipado de un tutor de autocompletado de frases en una aplicacion web sin GPU: con 60M de parametros y contexto de 4096, la inferencia en CPU es viable para completar enunciados cortos con latencia aceptable en un entorno de pruebas.
- Evaluacion de tecnicas de extension de contexto: `nik60m-ctx4k.pt` permite medir el desplazamiento de RoPE (θ 10000→100000) y la perdida en la ventana corta (loss 3,48803→3,59029) sin tener que entrenar un modelo de base grande.
- Tests de ingenieria de efectos adversos y robustez: se recomienda correr pruebas de repeticion (avg_rep4 0,029) y de stop_rate (0,375) sobre prompts nuevos para ilustrar riesgos de deriva antes de adoptar modelos mayores.

## Benchmarks y rendimiento

Los datos publicados son evaluaciones propias del autor; no hay resultados tipo MMLU, HumanEval, GSM8K ni equivalentes estandar.

| Evaluacion | Resultado |
|---|---|
| Base 1.2B, val loss 1024 | 3,48803 (ppl 32,721) |
| Base 1.2B, val loss 4096 | 5,02416 (ppl 152) |
| Ext 4096, val loss 4096 | 2,82422 (ppl 16,848) |
| Ext 4096, val loss 1024 | 3,59029 |
| Embedding, R@1 / R@5 / R@10 / MRR | 0,9875 / 0,9992 / 0,9992 / 0,9928 |
| Base zero-shot, R@1 / MRR | 0,09 / 0,1548 |
| Decision, tono (acc / F1) | 0,3887 / 0,4012 |
| Decision, hint (acc / F1) | 0,4505 / 0,4420 |
| Decision, perspectiva (acc / F1) | 0,7344 / 0,4907 |
| Decision, epoca (acc / F1) | 0,4481 / 0,0572 |
| Chat SFT v1, RP val loss / ppl | 2,96552 / 19,405 |
| Chat SFT v1, stop_rate / avg_rep4 | 0,375 / 0,029 (24 generaciones) |
| Chat SFT v2, general-only val | 3,16780 (v1: 4,02480) |
| Chat SFT v2.1, general-only / RP / mixto | 3,24210 / 3,12521 / 3,15750 |

Las cifras del embedding y de la rama de decision provienen de datos del mismo dominio y de etiquetas debiles, como admite el propio autor; no son comparables con benchmarks de modelos mayores.

## Requisitos de hardware

- VRAM estimada: los checkpoints SFT y de rama ocupan 238 MB en disco y los de preentrenamiento 714 MB; en ejecucion con bf16 y KV-cache de 4096 tokens el consumo queda en el rango de 1 a 2 GB, no disponible como cifra oficial.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer, incluidas RTX 4090, RTX 3090, RTX 4060 Ti y unidades integradas con memoria compartida; no hay requisito de A100 ni H100.
- Despliegue: el repo proporciona `src/infer.py` y `src/chat.py` sobre Python 3.12 con PyTorch 2.11.0+cu130 y sentencepiece; no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber GGUF tampoco hay ruta de cuantizacion lista.
- Latencia y throughput: no disponible; con 60M de parametros y decodificacion incremental por KV-cache se espera inferencia muy rapida, pero no hay mediciones publicadas.
- Carga de pesos: `torch.load(..., map_location='cpu', weights_only=False)` porque el checkpoint es un dict con `step`, `tokens`, `model`, `opt`, `config` y `args`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Evaluacion publicada |
|---|---|---|---|---|---|---|
| Nik-60M | 59,49M | 1024 (4096 tras extension) | Chino | no disponible | PyTorch en Hugging Face y GitHub | validacion propia (loss, perplejidad), sin MMLU ni HumanEval |
| Qwen2.5-0.5B | 0,49B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en esta ficha | Hugging Face | no consultada en esta ficha |
| SmolLM2-135M | no disponible en la informacion proporcionada | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | no consultada en esta ficha |
| Gemma-2-2B | no disponible en la informacion proporcionada | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | no consultada en esta ficha |

La comparativa cuantitativa con alternativas no esta disponible: los datos de esta ficha solo cubren Nik-60M, y no se han consultado las fichas de los modelos de la misma categoria. A igualdad de orden de magnitud, Nik-60M se distingue por publicar tokenizador, codigo, JSON de evaluacion y tres ramas de SFT, pero su licencia sin declarar y su caracter de research preview lo sitúan por detras de modelos similares con licencia y evaluacion estandar.

## Limitaciones y advertencias

- Escala insuficiente: 60M de parametros y 1,2B de tokens son propios de una base de investigacion, no de un asistente utilizable; el autor lo indica expresamente.
- Conocimiento debil: las respuestas de conocimiento y el seguimiento de instrucciones fallan o son inestables incluso en el checkpoint v2.1 recomendado.
- Comportamiento no determinista: en presentacion compuesta acierta 3 de 3 semillas, pero en felicitacion de cumpleanos rechaza en 2 de 3 semillas.
- Sin alineamiento ni seguridad: no se aplico RLHF, DPO ni filtros de seguridad, por lo que no hay garantia de respuestas apropiadas en produccion.
- Retroceso de contexto: la extension a 4096 empeora la ventana de 1024 (loss 3,48803→3,59029) porque solo se entreno con 100M de tokens adicionales.
- Evaluacion sesgada a lo facil: embedding y clasificacion proceden de datos del mismo dominio y de etiquetas debiles; la cifra R@1 0,9875 no debe extrapolarse a corpus externos.
- Idiomas: solo chino; no hay informacion sobre cobertura multilingue ni sobre rendimiento en castellano.
- Licencia ausente: el repositorio no declara licencia, lo que impide asumir uso comercial; el autor remite a evaluar la conformidad de los datos de entrenamiento (corpus locales y publicos de solo lectura).
- Riesgo de repeticion y alucinacion: v1 medido con stop_rate 0,375 y avg_rep4 0,029 en 24 generaciones; no hay evaluacion sistematica de alucinacion.
- Formato de pesos no portable: solo hay checkpoints `.pt` de PyTorch, sin safetensors ni GGUF, y hay que cargarlos con `weights_only=False`.

## Enlaces

- Hugging Face: https://huggingface.co/NicholasKin/Nik-60M
- GitHub: https://github.com/Nicholas023/Nik-60M
- Release v1.0.0: https://github.com/Nicholas023/Nik-60M/releases/tag/v1.0.0
- Informe completo: https://github.com/Nicholas023/Nik-60M/blob/main/REPORT.md
- JSON de evaluacion: carpetas `eval/` y `branches/*/` del repositorio de GitHub
