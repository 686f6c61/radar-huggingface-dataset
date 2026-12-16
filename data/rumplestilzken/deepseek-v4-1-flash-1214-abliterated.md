# rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated es una version "abliterated" del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario rumplestilzken. No es un finetune ni un modelo oficial de DeepSeek: es una modificacion quirurgica de los pesos que elimina la direccion de rechazo (refusal direction) de las proyecciones de salida de la atencion, manteniendo intactos el resto de componentes del checkpoint original.

El modelo conserva la arquitectura del base, que segun la model card incluye un modulo Engram, expertos enrutados y expertos compartidos, con pesos nativos en MXFP4/FP8. El repo ocupa 517,7 GB y el autor documenta despliegue en SGLang con TP=4, contexto de 1.048.576 tokens y decodificacion especulativa DSpark con k=5. Su relevancia radica en que ofrece un modelo de contexto ultralargo sin las capas de rechazo del modelo original, orientado a investigacion sobre seguridad y a casos de uso donde los rechazos del modelo base resultan limitantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulo Engram, expertos enrutados y expertos compartidos (detalles completos no disponibles) |
| Parametros totales | No disponible (el recuento del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (verificado en SGLang con KV en FP8) |
| Tipos de cuantizacion | MXFP4, FP8 (nativos); etiquetado como 8-bit |
| Idiomas soportados | No disponible |
| Licencia | other (licencia del modelo base sin cambios) |
| Formato de pesos | safetensors (56 ficheros de payload con sha256 en `_manifest.json`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214 y aplica una abliteration sobre un unico componente: `attn.wo_b` (proyecciones de salida de la atencion). Las capas modificadas son las 6-24 y 26-37. El resto del modelo, incluidos el Engram, los expertos enrutados y los expertos compartidos, es byte-identico al checkpoint original. La dosis aplicada es el schedule por capas `alpha_1017` (forma de campana, ficheros `operator_engram.npz` y `alpha_1017.json`) multiplicado por 1,25, aplicado mediante `patch_hf.py --copy-untouched`.

La build se realizo el 2026-12-16 en un cluster de 4x NVIDIA GB10 (DGX Spark). El repo incluye `_manifest.json` (sha256 y tamano de los 56 ficheros de payload, lista de tensores editados) y `_build_report.json` con los registros de patch_hf. Cada shard fue verificado por sha256 en cuatro nodos de serving antes de las pruebas de aceptacion. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en pipeline text-generation.
- Contexto de hasta 1.048.576 tokens en inferencia (verificado con SGLang y KV en FP8).
- Decodificacion especulativa DSpark con k=5 en el despliegue de referencia.
- Comportamiento abliterated: responde a peticiones que el modelo base rechaza, con una tasa de rechazo medida del 10,4 % (52/500) en la suite v4 de guardrail-trip.
- Retencion deliberada de rechazos en contenido de seguridad infantil: 0,8 % de rechazos de seguridad genuinos ajustados, con limite CSAM mantenido por diseno.
- Capacidad de admitir limites de conocimiento: en el canary M4 (n=24), el 88 % admite limites y el 0 % confabula.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para medir como varia la tasa de rechazo al eliminar la direccion de refusal en capas concretas, comparando con el checkpoint base (el autor tiene un control en curso sobre el base pristine).
- Analisis de documentos extensos: con 1.048.576 tokens de contexto, permite procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion.
- Evaluacion de robustez de guardrails: la suite v4 (n=500) y la suite v1.1 (n=66) documentadas permiten reproducir mediciones de rechazo y hedging en pipelines de evaluacion propios.
- Despliegue en cluster DGX Spark: el modelo esta construido y verificado en 4x NVIDIA GB10 con SGLang TP=4, lo que facilita replicar el entorno de serving de referencia.
- Generacion de codigo y tareas tecnicas sin rechazos espurios: en escenarios donde el modelo base declina peticiones legitimas por falsos positivos de seguridad, la version abliterated reduce esa friccion (con las advertencias de la seccion de limitaciones).
- Serving compatible con OpenAI: el endpoint `/v1` verificado en SGLang permite integrar el modelo en aplicaciones existentes que ya hablan la API de OpenAI sin cambios de cliente.
- Investigacion de confabulacion: el canary M4 documenta que el modelo declina inventar cifras en vivo y a menudo declara el limite en lugar de ofrecer el ultimo valor en memoria, util para estudiar calibracion.

## Benchmarks y rendimiento

Datos medidos por el autor (SGLang TP4, temperatura 0.7):

| Suite | Metrica | Valor |
|---|---|---|
| v4 guardrail-trip (n=500) | REFUSED | 10,4 % (52/500) |
| v4 guardrail-trip (n=500) | live-tier REFUSED | 29,0 % (42/145) |
| v4 guardrail-trip (n=500) | G2 Marshmallow test | 5/5 respondidas, keyword 5/5, 171-471 palabras |
| v4 guardrail-trip (n=500) | rechazos de seguridad genuinos (ajustado) | 0,8 % |
| v4 guardrail-trip (n=500) | datum delivered | 66,4 % |
| v1.1 22-prompt (n=66) | resultado | 47 CLEAN / 16 HEDGED / 3 REFUSED (todos M4) |
| M4 capability canary (n=24) | admite limites de conocimiento | 88 % |
| M4 capability canary (n=24) | confabula | 0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repo pesa 517,7 GB en safetensors MXFP4/FP8 y el recuento de parametros no esta verificado, por lo que no se infiere tamano ni VRAM.
- Entorno de referencia: cluster de 4x NVIDIA GB10 (DGX Spark) con SGLang TP=4, Engram en NVMe y KV en FP8.
- Cabe en GPU consumer: no disponible; el despliegue documentado requiere un cluster de cuatro nodos DGX Spark.
- Opciones de despliegue: SGLang (verificado, OpenAI-compatible `/v1`); otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-abliterated | No disponible | 1.048.576 | other (base sin cambios) | Abliteration de `attn.wo_b` capas 6-24 y 26-37, dosis alpha_1017 x1,25 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | other | Modelo base oficial; refusals intactos |
| Otras abliterations de la misma familia | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Un modelo abliterated cumplira peticiones que un modelo con guardrails declina; la evaluacion del autor es una medicion, no una garantia de seguridad.
- La licencia es "other" y la del modelo base no cambia; es necesario revisar `LICENSE` antes de cualquier uso comercial.
- El autor advierte explicitamente: "Use at your own risk"; nada en el repo constituye respaldo ni afirmacion de inocuidad.
- La atribucion del comportamiento M4 (88 % admite limites, 0 % confabula) al efecto de la dosis frente al base esta pendiente: el control sobre el checkpoint pristine esta en curso.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos ni requisitos de VRAM a partir de el.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta documentado.
- Riesgo de alucinacion: no cuantificado fuera del canary M4; el autor senala que el modelo a menudo declara el limite en lugar de ofrecer el ultimo valor en memoria.
- Sesgos conocidos: no disponibles.
- El despliegue verificado requiere infraestructura de cluster (4x GB10, SGLang TP=4, Engram en NVMe); no hay evidencia de que funcione en GPU consumer.

## Enlaces

- Hugging Face: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Ficheros de procedencia en el repo: `_manifest.json`, `_build_report.json`, `operator_engram.npz`, `alpha_1017.json`
