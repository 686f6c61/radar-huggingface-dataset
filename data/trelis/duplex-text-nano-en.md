# Trelis/duplex-text-nano-en

## Resumen

Duplex-Text-Nano-EN es un modelo de lenguaje de texto en ingles disenado para conversacion full-duplex en tiempo real, desarrollado por Trelis. Deriva del modelo base Qwen/Qwen3.5-0.8B, del que conserva unicamente la torre de texto de 24 capas, y anade modulos especificos de duplexacion que le permiten operar sobre un reloj fijo de 80 ms (12,5 Hz). Su proposito es servir como backbone ligero para agentes conversacionales por voz o texto en streaming que necesitan turn-taking nativo, backchanneling y tool calling asincrono sin bloquear la escucha.

El modelo resuelve el problema de la gestion de turnos en conversaciones en tiempo real: detecta de forma continua cuando el interlocutor ha terminado de hablar (endpointing), tolera pausas a mitad de frase, cede el turno ante interrupciones (barge-in) y ejecuta llamadas a herramientas de forma asincrona mientras sigue escuchando. Todo ello con un tamano muy reducido: 752.393.024 parametros totales, lo que lo hace desplegable en hardware modesto.

Es relevante ahora porque combina en un unico modelo compacto capacidades que habitualmente requieren pipelines de varios componentes (detector de fin de turno, orquestador de herramientas, gestor de interrupciones). Su licencia Apache 2.0 y sus variantes de precision (BF16, FP8, INT4) facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 18 capas Gated DeltaNet + 6 capas de atencion completa (torre de texto de Qwen3.5-0.8B) con modulos duplex (EmitHead de 2 capas) y MRoPE de 4 canales |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8 (FineGrainedFP8 block-128), INT4 (BitsAndBytes NF4 double-quant) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 en raiz, FP8 en fp8/, INT4 en int4/; duplex_heads.safetensors en FP32) |

## Arquitectura y entrenamiento

El modelo parte de la torre de texto de Qwen3.5-0.8B, compuesta por 24 capas: 18 capas Gated DeltaNet (atencion lineal) y 6 capas de atencion completa, con tamano oculto de 1024 y vocabulario atado de 248.320 tokens. Sobre esta base se anaden los modulos duplex, almacenados en duplex_heads.safetensors (unos 2,1 MB en FP32): vectores aditivos de stream aprendidos (partner_emb, self_emb, tool_emb, tick_emb) y una EmitHead binaria de 2 capas con cuello de botella de 512 que predice la probabilidad de emision P(emit) a partir del estado oculto de cada tick.

El protocolo de avance empaqueta los distintos flujos en canales de stream: el prefijo de sistema con los esquemas de herramientas JSON entra por STREAM_SYSTEM = 0, los tokens del interlocutor por STREAM_PARTNER = 1, un token de avance tick_emb por STREAM_TICK = 2, los tokens emitidos por el asistente por STREAM_SELF = 3 y las respuestas de herramientas por STREAM_TOOL = 4. Se emplea un MRoPE de 4 canales con position_ids = [seq_pos, frame_pos, frame_pos, frame_pos], donde el canal 0 avanza de forma monotona por token y los canales 1 a 3 llevan system_len + frame_idx, fijado durante toda la rafaga atomica de una llamada a herramienta. La decodificacion usa un esquema de "single-forward deferred-self": cada token emitido se empaqueta al frente del siguiente pase forward, y las rafagas de tool call se decodifican de forma greedy dentro del mismo tick.

La model card no detalla el volumen ni la composicion de los datos de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la emision atomica de llamadas a herramienta dentro de un unico tick de 80 ms, eliminando la latencia inter-token en los argumentos estructurados, junto con la ejecucion asincrona no bloqueante mientras el modelo sigue escuchando.

## Capacidades

- Generacion de texto en streaming en ingles sobre un reloj fijo de 80 ms (12,5 Hz).
- Endpointing continuo nativo: deteccion de fin de turno con tolerancia a pausas a mitad de frase.
- Backchanneling: emision de reconocimientos breves y naturales durante el turno del interlocutor.
- Barge-in: cesion del turno ante interrupciones del interlocutor a mitad de utterance.
- Tool calling y function calling asincrono, con emision atomica de la rafaga `<tool_call>...</tool_call>` sin latencia inter-token en los argumentos.
- Orquestacion multi-turno de herramientas y razonamiento multi-paso en el contexto de una conversacion.
- Entrada de texto en streaming sin necesidad de marcas de tiempo por palabra.
- Soporte de esquemas de herramientas JSON mediante el prefijo de sistema nativo de Qwen3.5.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo gestiona conversaciones multi-turno en streaming, detecta cuando el cliente termina de hablar y responde o invoca herramientas (consultar pedidos, cambiar direcciones) sin bloquear la escucha mientras la herramienta se ejecuta.
- Asistentes telefonicos con interrupciones: gracias a su capacidad de barge-in y a la cesion del turno en menos de un segundo, el asistente se detiene de forma natural cuando el usuario le interrumpe a mitad de frase.
- Orquestacion de herramientas en tiempo real: la emision atomica de llamadas permite integrar el modelo en pipelines donde la latencia de los argumentos estructurados es critica, como reservas o consultas a APIs durante una llamada.
- Agentes conversacionales de bajo coste: con 752 M de parametros y variantes INT4 de 0,71 GB en disco, puede desplegarse en GPUs de consumo para prototipos y entornos con presupuesto de hardware limitado.
- Sistemas de dictado o transcripcion interactiva: el endpointing nativo permite segmentar el habla y generar respuestas o anotaciones en tiempo real sobre texto temporizado.
- Backchanneling en avatares o asistentes virtuales: el modelo puede emitir reconocimientos breves mientras el usuario habla, mejorando la naturalidad percibida en interfaces conversacionales.
- Investigacion en duplexacion de LLM: sirve como referencia compacta para estudiar tecnicas de turn-taking, calibracion de emision y tool calling asincrono sobre un reloj de 80 ms.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion held-out):

| Metrica | Duplex-Text-Nano-EN (0.8B) | Duplex-Text-1 (4B, referencia) |
|---|---:|---:|
| Precision en decision de tool call por voz (263 intentos en vivo, 80 ms) | 82,89% | 93,28% |
| Precision / recall de herramientas | 66,67% / 59,38% | 90,16% / 97,35% |
| Precision en no invocar herramienta | 86,22% | 91,85% |
| Llamadas a herramienta malformadas | 1/263 | 0/789 |
| Orquestacion multi-turno de herramientas (harness offline 80 ms) | 9/18 (50,0%) | 15/18 (83,3%) |
| Sondas full-duplex con herramienta asincrona (16 sondas) | 12/16 (75,0%) | 15/16 (93,8%) |
| Calibracion de emision en test held-out (ratio pred/obs) | 0,931 | 1,000 |
| Calibracion OOD en corpus no visto (ratio emit / BCE) | 0,962 / 0,2349 | 1,000 / 0,2194 |
| Barge-in a mitad de frase (8 sondas): cesion en 1,0 s / uptake | 100,0% / 100,0% | 100,0% / 100,0% |
| Formato solo hablado en 24 escenarios de politica (fugas markdown / reglas) | 0 fugas (83,3%) | 0 fugas (91,7%) |

Rendimiento por variante de precision, medido en una NVIDIA RTX PRO 6000 Blackwell Server Edition con stepping deferred-self de un solo forward:

| Variante | Formato | Disco | VRAM | Top-1 vocab vs BF16 | BCE de emision held-out | ms/tick en vivo (presupuesto 80 ms) |
|---|---|---:|---:|---:|---:|---:|
| BF16 | safetensors BF16 fusionado | 1,42 GB | 1,43 GB | 100,0% | 0,2385 | 26,6 ms (3,01x RT) |
| FP8 | FineGrainedFP8 (block-128) | 0,94 GB | 2,46 GB | 95,2% | 0,2386 | 52,8 ms (1,52x RT) |
| INT4 | BitsAndBytes NF4 double-quant | 0,71 GB | 1,75 GB | 85,8% | 0,2393 | 28,3 ms (2,82x RT) |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,43 GB en BF16, 2,46 GB en FP8 y 1,75 GB en INT4 (segun la model card).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell para las cifras de latencia publicadas; cualquier GPU moderna con al menos 2-3 GB de VRAM libre deberia poder ejecutar las variantes cuantizadas.
- Cabe en GPU de consumo: si, dado el tamano de 752 M de parametros y las variantes INT4/FP8.
- Opciones de despliegue: la model card proporciona un script propio duplex_inference.py con la clase DuplexText1 y el streamer DuplexStreamer, que requiere transformers>=5.24, safetensors, huggingface_hub, kernels>=0.18.2 y bitsandbytes. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 26,6 ms por tick en BF16 (3,01x tiempo real), 52,8 ms en FP8 (1,52x) y 28,3 ms en INT4 (2,82x) sobre RTX PRO 6000 Blackwell, dentro del presupuesto de 80 ms por tick.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duplex-Text-Nano-EN | 752 M | no disponible | Texto full-duplex en streaming a 80 ms con tool calling asincrono | Apache 2.0 | Hugging Face |
| Duplex-Text-1 (referencia del autor) | 4 B | no disponible | Full-duplex con tool calling; mejores metricas de decision y orquestacion | no disponible | Referenciado en la model card |
| Qwen3.5-0.8B (modelo base) | 0,8 B | no disponible | LLM de texto generalista | no disponible | Hugging Face |

La comparativa directa solo es posible con el modelo de referencia del propio autor (Duplex-Text-1), que supera a Nano-EN en todas las metricas de tool calling y orquestacion, a costa de un tamano cinco veces mayor. Frente al modelo base Qwen3.5-0.8B, la diferencia es funcional: Nano-EN anade duplexacion y tool calling en tiempo real, pero no se dispone de datos comparativos de benchmarks generalistas.

## Limitaciones y advertencias

- Solo soporta ingles; no se han publicado capacidades multilingues.
- No se ha publicado la longitud de contexto soportada, lo que dificulta planificar conversaciones largas.
- La precision de herramientas es notablemente inferior a la del modelo de referencia de 4B: precision/recall de 66,67%/59,38% frente a 90,16%/97,35%, y tasa de exito en orquestacion multi-turno del 50% frente al 83,3%.
- Se han observado llamadas a herramienta malformadas (1 de 263) y una calibracion de emision por debajo del ideal (ratio 0,931), lo que puede producir respuestas fuera de turno o silencios inesperados.
- La model card no detalla sesgos conocidos, datos de entrenamiento ni riesgo de alucinacion; al derivar de Qwen3.5-0.8B, hereda los sesgos del modelo base.
- Para entornos ruidosos o interrupciones acusticas inferiores a 300 ms con retardo de ASR, el autor recomienda combinar el modelo con un detector acustico de barge-in externo (Trelis/barge-in-detector).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre el cumplimiento normativo en dominios regulados.
- El despliegue requiere el script de inferencia propio y versiones concretas de dependencias (transformers>=5.24,<6, kernels>=0.18.2,<0.19.0), lo que limita la portabilidad a otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/duplex-text-nano-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Detector de barge-in recomendado: https://huggingface.co/Trelis/barge-in-detector
