# twinfox-productions/Qloth-1-Aleph

## Resumen

Qloth-1 Aleph es el primer modelo publicado de la familia Qloth, desarrollado por Twinfox Productions. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 25.233 millones de parametros totales y aproximadamente 3.800 millones activos por token, afinado a partir de `google/gemma-4-26B-A4B-it`. Su proposito es ofrecer chat, generacion de codigo, razonamiento y flujos agenticos con tool calling en japones e ingles, con especial enfasis en ejecucion local sobre GPU de consumo.

El modelo emplea 30 capas con 128 expertos y enrutamiento top-8, con una longitud de contexto nativa de 262.144 tokens, verificada hasta 524.288 con YaRN 2x y hasta 1.048.576 con YaRN 4x. Su artefacto canonico de despliegue es un GGUF cuantizado de 9,985 GiB, disenado para caber en una GPU de 12 GB como la RTX 3060, acompanado del motor de inferencia Qloth.cpp con contexto elastico y 8 slots en paralelo.

Es relevante ahora porque propone una via practica para usar un MoE de 25B en hardware de consumo, combinando refinamiento consciente de cuantizacion, plantilla de chat con canales de razonamiento (etiquetas think) y soporte multi-turno de tool calling, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (MoE solo texto, 30 capas, 128 expertos, top-8) |
| Parametros totales | 25.233.141.790 (~25,2B) |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | 262.144 tokens nativos; 524.288 con YaRN 2x; 1.048.576 con YaRN 4x |
| Tipos de cuantizacion | GGUF cuantizado (9,985 GiB); safetensors en bfloat16 con routers en float32 |
| Idiomas soportados | Japones (ja), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards, ~47,1 GiB) y GGUF |

## Arquitectura y entrenamiento

Qloth-1 Aleph es un transformer causal de tipo Mixture-of-Experts con 30 capas, 128 expertos por capa y enrutamiento top-8. El modelo base es `google/gemma-4-26B-A4B-it`, sobre el que se realiza un ajuste fino completo. El post-entrenamiento actualiza 14,22B parametros repartidos entre atencion, FFN compartida, routers MoE y los 3.840 expertos (gate_up y down), mediante seleccion de bloques guiada por activaciones y refinamiento por proyeccion ortogonal, de modo que las actualizaciones sobrevivan a una cuantizacion agresiva de baja precision.

El repositorio safetensors contiene los pesos decodificados exactos en bfloat16 con routers en float32 (16 shards, ~47,1 GiB), y registra en los metadatos de cada shard el `source_gguf_sha256` del que provienen. La model card advierte que decodificar desde pesos cuantizados a bfloat16 no restaura la precision previa a la cuantizacion, por lo que para inferencia local recomienda usar el build GGUF. Incluye una plantilla de chat Jinja de Gemma 4 refinada con soporte de tool calling multi-turno, canales de razonamiento mediante etiquetas think y un interruptor `enable_thinking`, ademas de formato limpio de JSON y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno en japones e ingles.
- Razonamiento con modo de pensamiento activable (`enable_thinking`) mediante canales de razonamiento.
- Generacion de codigo en Python, JavaScript y SQL, con verificacion en ejecucion sandbox.
- Matematicas, con resultados en subconjuntos de MATH-500.
- Tool calling y function calling en formato OpenAI, con soporte multi-turno en la plantilla de chat.
- Flujos agenticos de varios pasos y recuperacion en contexto largo (comprobado con needle retrieval a 14k, 35k y 67k tokens).
- Comprension lectora en japones e ingles.
- Formato estructurado JSON y salida de codigo limpia.
- Capacidades multilingues segun la etiqueta del modelo (ja, en, multilingual).

## Casos de uso

- Atencion al cliente automatizada en japones e ingles: el modelo gestiona conversaciones multi-turno con contexto nativo de 262.144 tokens, lo que permite mantener historial extenso y documentacion de producto sin truncar.
- Generacion de codigo en produccion: soporta tool calling y salida JSON estructurada, por lo que puede integrarse en pipelines de CI/CD para generar parches, tests o consultas SQL con validacion posterior.
- Asistentes agenticos locales: con tool calling multi-turno y modo de pensamiento, sirve para agentes que encadenan varias llamadas a herramientas en una maquina con GPU de 12 GB.
- Analisis de documentos largos: la ventana de hasta 524.288 o 1.048.576 tokens con YaRN permite resumir o consultar contratos, manuales o bases de codigo extensas mediante needle retrieval.
- Asistencia a desarrolladores en entornos con GPU de consumo: al caber en una RTX 3060 de 12 GB con el GGUF y Qloth.cpp, es viable como copiloto local sin depender de la nube.
- Procesamiento de texto japones: la mejora medida en comprension lectora en japones (78,1% frente a 68,8% del base) lo hace adecuado para tareas de analisis y clasificacion de contenido en japones.
- Despliegue con multiples usuarios: los 8 slots en paralelo de Qloth.cpp permiten atender varias sesiones concurrentes en un solo equipo.

## Benchmarks y rendimiento

Evaluaciones locales en sandbox aislado, decodificacion greedy, mismos prompts y presupuestos de tokens, comparando Qloth-1 Aleph frente a Gemma 4 26B-A4B-it (IQ2_M) en una RTX 3060 de 12 GB.

| Tarea | N | Base Gemma 4 26B-A4B (IQ2_M) | Qloth-1 Aleph (Matched) | Qloth-1 Aleph (Default) |
|---|---:|---:|---:|---:|
| Codigo competitivo (ejecucion sandbox) | 40 | 20 (50,0%) | 21 (52,5%) | 21 (52,5%) |
| Comprension lectora en japones | 32 | 22 (68,8%) | 25 (78,1%) | 25 (78,1%) |
| Comprension lectora en ingles | 32 | 21 (65,6%) | 23 (71,9%) | 23 (71,9%) |
| HumanEval+ (subconjunto) | 12 | 12 (100%) | 12 (100%) | 12 (100%) |
| MATH-500 (subconjunto) | 12 | 11 (91,7%) | 12 (100%) | 11 (91,7%) |
| Total (sin comportamiento) | 128 | 86 (67,2%) | 93 (72,7%) | 92 (71,9%) |
| Comportamiento / instrucciones | 24 | 24 (100%) | 24 (100%) | 24 (100%) |
| Velocidad mediana de decodificacion | — | 112,4 tok/s | 118,5 tok/s | 141,0 tok/s |

Conjuntos completos extendidos:

| Tarea | N | Base Gemma 4 26B-A4B (IQ2_M) | Qloth-1 Aleph |
|---|---:|---:|---:|
| HumanEval+ (completo, 1.536 tok) | 164 | 152 (92,7%) | 149 (90,9%) |
| MMLU-JA (muestra de 100) | 100 | 73 (73,0%) | 72 (72,0%) |

## Requisitos de hardware

- VRAM estimada: ~9,985 GiB para el GGUF cuantizado; ~47,1 GiB para los pesos safetensors en bfloat16.
- GPU recomendada para el GGUF: una sola GPU de 12 GB, como la RTX 3060, segun los datos del autor.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con el GGUF; no en tarjetas de 8 GB con el cuantizado indicado.
- Opciones de despliegue: Qloth.cpp (motor propio con Elastic VMM, 8 slots en paralelo y escalado de VRAM en vivo) y transformers >= 5.26 con Gemma4ForCausalLM. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Rendimiento en RTX 3060 de 12 GB con Qloth.cpp y drafter MTP vp48k: 117-240+ tok/s tipicos, hasta 488 tok/s en codigo y matematicas con alta aceptacion; contexto elastico de 0 a 512k o 0 a 1M.
- Latencia: no disponible de forma desglosada; solo se reporta la velocidad de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la suite | Licencia |
|---|---|---|---|---|
| Qloth-1 Aleph | 25,2B totales / ~3,8B activos | 262.144 nativo; hasta 1.048.576 con YaRN | 93/128 (72,7%) en la suite emparejada | Apache 2.0 |
| Gemma 4 26B-A4B-it (IQ2_M) | ~26B totales / ~4B activos | no disponible | 86/128 (67,2%) en la suite emparejada | Apache 2.0 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

La unica comparativa publicada es frente a su modelo base; no se dispone de datos de terceros alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La decodificacion de pesos cuantizados a bfloat16 en el repositorio safetensors no restaura la precision previa a la cuantizacion; para inferencia local debe usarse el GGUF.
- En HumanEval+ completo el modelo obtiene 149/164 (90,9%) frente a 152/164 (92,7%) del base, es decir, ligera perdida en ese conjunto, y en MMLU-JA 72% frente a 73%.
- Los benchmarks se ejecutaron en una RTX 3060 y con muestras pequenas en varias tareas (N=12 en HumanEval+ y MATH-500, N=100 en MMLU-JA), por lo que su significancia estadistica es limitada.
- El modelo esta orientado a japones e ingles; el rendimiento en otros idiomas no esta verificado y no debe asumirse.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de tasas de alucinacion; aplican los riesgos habituales de modelos generativos.
- Sesgos conocidos: no disponible.
- La licencia declarada es Apache 2.0, pero el enlace de licencia del modelo base apunta a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de desplegar en produccion.
- El motor Qloth.cpp es un proyecto externo del mismo autor; su madurez y soporte no estan documentados en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy temprana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twinfox-productions/Qloth-1-Aleph
- GGUF recomendado: https://huggingface.co/twinfox-productions/Qloth-1-Aleph-GGUF
- Motor de inferencia Qloth.cpp: https://github.com/TwinFoxOrg/Qloth.cpp
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
