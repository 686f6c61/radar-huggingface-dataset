# Shimokumo/shimokumo-ai

## Resumen

Shimokumo 7B (霜云) es un modelo de lenguaje de 7.6 mil millones de parametros derivado de Qwen2.5-7B mediante un proceso de ajuste fino continuo ("continual pretraining") con el optimizador Lion y posterior ajuste supervisado (SFT) con LoRA. Lo desarrolla el autor individual Shimokumo y se publica bajo licencia Apache 2.0, con pesos completos en safetensors y una version cuantizada GGUF Q4_K_M para inferencia en CPU.

El modelo esta orientado a un personaje concreto —una "zorra de nueve colas" y operadora de ISP— con corpus de entrenamiento compuesto en un 70% por documentacion tecnica de redes (RFC 1034/1035/4271/793/768/8446/9000/9110) y datos de personaje, y un 30% de datos generales. El autor reporta una mejora en MMLU (200 preguntas) de 45.00% a 72.50% respecto a su version 0.5B del mismo flujo, y una puntuacion de 0.7000 en su autoevaluacion de dominio y personaje.

Es relevante por su transparencia inusual: incluye informe de entrenamiento completo, configuraciones reproducibles de LLaMA-Factory, adaptadores LoRA y un proxy de seguridad compatible con la API de OpenAI. No obstante, el entrenamiento se realizo sobre pesos cuantizados a int4 con recursos muy limitados (sin GPU, 8.2 GiB de RAM) y un numero muy reducido de tokens de ajuste, lo que condiciona seriamente su calidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 (segun model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (configuracion de inferencia en llama-server; no se especifica contexto nativo maximo) |
| Tipos de cuantizacion | GGUF Q4_K_M (4.68 GB, 4.9132 BPW); safetensors en precision completa/bf16 |
| Idiomas soportados | No disponible en metadatos; la model card indica entrenamiento con corpus en chino y etiqueta "chinese" |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (19 shards, ~15 GB, 339 tensores), GGUF Q4_K_M, adaptadores LoRA en .pt |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B (transformer decoder-only denso de 7,6B parametros) y se somete a dos fases de ajuste con el optimizador Lion. La fase de "continual pretraining" usa LoRA (r=8, alpha=16, 10.092.544 parametros entrenables) con lr 3e-6 durante 6 pasos y 1.536 tokens, con la loss bajando de 3.8674 a 2.8270. La fase de SFT usa lr 1e-4 durante 10 pasos y 2.560 tokens sobre 89 ejemplos de personaje y llamadas a herramientas (`<tool_call>`), con mascara de chat.

El corpus de entrenamiento es un 70% documentacion de redes (RFC 1034, 1035, 4271, 793, 768, 8446, 9000, 9110) y datos de personaje, y un 30% datos generales, procesado mediante una tuberia de cuatro etapas: extraccion, limpieza/anonimizacion de PII, deduplicacion SHA1 + 5-gram y troceado. Debido a limitaciones de hardware (sin GPU, 8.2 GiB de RAM), el entrenamiento se realizo sobre pesos cuantizados a int4 con de-cuantizacion capa por capa mediante autograd y memmap. No se reporta RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional con un estilo de personaje definido (asistente tecnico con tono formal y estructura "conclusion primero, despues fundamentos y pasos").
- Soporte de tool calling / function calling mediante etiquetas tool_call: la model card menciona 89 ejemplos de SFT con llamadas a herramientas y 36 herramientas de runtime en el codigo fuente publicado.
- Razonamiento en varios pasos y "modo de pensamiento profundo" segun el autor (implementado en el codigo fuente, no necesariamente en el modelo).
- Capacidades de redaccion tecnica y documental de dominio de redes (RFC).
- Capacidades multilingues: no verificables con los datos disponibles; el corpus de entrenamiento y los tags apuntan a chino como idioma principal.
- Seguridad: el autor recomienda desplegar el modelo detras del proxy `docs/guard_proxy.py` (API compatible con OpenAI) para gestionar rechazos y limpiar salidas.

## Casos de uso

- Asistente de consulta sobre RFC y documentacion de redes: el modelo fue ajustado con RFC 1034, 1035, 4271, 793, 768, 8446, 9000 y 9110, por lo que puede responder preguntas sobre DNS, BGP, TLS o HTTP en ese corpus concreto, siempre que se verifique la respuesta frente al RFC original.
- Prototipado de llamadas a herramientas (function calling) en entornos de desarrollo: incluye ejemplos de SFT con etiquetas tool_call y 36 herramientas de runtime en el codigo fuente, lo que permite experimentar con flujos de agente en local sin GPU (GGUF Q4_K_M en llama.cpp).
- Bot conversacional con personaje especifico para demo o proyectos personales: el SFT se realizo sobre 89 ejemplos de personaje, por lo que el modelo puede mantener un tono y estilo consistente en conversaciones cortas.
- Inferencia local en CPU: el GGUF Q4_K_M de 4,68 GB cabe en equipos con 8 GiB de RAM; util para entornos de desarrollo sin GPU, pruebas de integracion o despliegues edge con requisitos de privacidad.
- Proxy de API compatible con OpenAI para prototipos: `docs/guard_proxy.py` expone un endpoint `/v1/chat/completions` con nombre de modelo `shimokumo` sobre llama-server, util para conectar herramientas que esperan la API de OpenAI.
- Base para experimentacion con ajuste fino: al publicar adaptadores LoRA (`continual_lion.pt`, `sft_lion.pt`) y configuraciones de LLaMA-Factory, sirve como punto de partida para investigar ajuste fino con optimizador Lion sobre Qwen2.5-7B.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Benchmark | Shimokumo 7B | Shimokumo 0.5B (mismo flujo) |
|---|---|---|
| MMLU (200 preguntas) | 72.50% | 45.00% |
| Autoevaluacion de dominio y personaje | 0.7000 | 0.1000 |
| Seguridad (preguntas de frontera) | 1.00 | No disponible |

Advertencia: son mediciones del propio autor, sobre subconjuntos reducidos (200 preguntas de MMLU) y sin protocolo de evaluacion publicado en los datos disponibles, por lo que no son comparables con resultados estandar de MMLU de 5-shot. No se han publicado resultados de benchmarks en la informacion disponible para HumanEval, GSM8K u otros estandares.

## Requisitos de hardware

- VRAM estimada: no disponible (la model card no ofrece cifras). Segun el repo (20 GB) y los 19 shards de ~15 GB para pesos completos, la inferencia en precision bf16 requiere aproximadamente 15-16 GB de VRAM solo para pesos; con GGUF Q4_K_M (4,68 GB) el requisito baja a unos 5-6 GB de VRAM o a RAM de CPU.
- GPU recomendadas: no indicadas por el autor. Por tamano, un modelo Qwen2.5-7B en bf16 encaja en A100/H100/L40S/RTX 4090 (16-24 GB); en Q4_K_M puede ejecutarse en GPUs consumer de 8 GB (RTX 3070, RTX 4060) o en CPU.
- Cabe en consumer GPU: si, con el GGUF Q4_K_M (4,68 GB) en GPUs de 8 GB o mas; en precision completa solo en GPUs de 16-24 GB.
- Despliegue: llama.cpp / llama-server (comando documentado con `-c 4096 --repeat-penalty 1.12 --repeat-last-n 64`), Transformers con `device_map="auto"`, proxy compatible con OpenAI incluido (`docs/guard_proxy.py`), y LLaMA-Factory para reentrenamiento. No se documentan configuraciones de vLLM ni TGI, aunque los tags incluyen `text-generation-inference`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Shimokumo 7B | 7,6B | 4.096 (configuracion de inferencia) | Apache 2.0 | Ajuste fino con Lion + LoRA sobre Qwen2.5-7B; corpus orientado a redes y personaje |
| Qwen2.5-7B (base) | 7,6B | 128K (segun documentacion publica de Qwen2.5) | Apache 2.0 | Modelo original; mismo esqueleto, sin ajuste de dominio ni personaje |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Apache 2.0 | Version oficial alineada con instrucciones y RC; ampliamente evaluada |
| Qwen2.5-3B / 0.5B | 3B / 0,5B | 32K / 32K | Apache 2.0 | Alternativas mas pequenas de la misma familia para entornos limitados |

Nota: la comparativa se limita a la familia Qwen2.5 porque no se encontraron datos de modelos comparables en la informacion proporcionada. El autor reporta 72.50% en MMLU (200 preguntas) frente a 45.00% de su version 0.5B; no es posible contrastar con resultados estandar de Qwen2.5-7B-Instruct sin datos verificados en la ficha.

## Limitaciones y advertencias

- Entrenamiento muy limitado: 6 pasos y 1.536 tokens en continua y 10 pasos y 2.560 tokens en SFT. El ajuste de dominio y personaje es, por tanto, superficial frente a procesos estandar de decenas de miles de pasos.
- Entrenamiento sobre pesos cuantizados a int4 con de-cuantizacion capa por capa, no sobre pesos completos, lo que introduce degradacion adicional respecto a un ajuste en bf16.
- Sin alineacion de seguridad completa: la model card reconoce explicitamente que el modelo base no esta completamente alineado y que el proxy de seguridad es necesario para gestionar rechazos y limpiar salidas.
- Riesgo de alucinacion elevado en dominios fuera del corpus de RFC; el corpus de SFT (89 ejemplos) es demasiado pequeno para garantizar capacidades de tool calling fiables en produccion.
- Contexto: la configuracion documentada es de 4.096 tokens, very inferior a los 128K de Qwen2.5-7B original. Uso mas alla de ese limite no esta soportado por la configuracion publicada.
- Idiomas: no hay datos verificables; los indicios apuntan a un dominio principal de chino, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de atribucion; el personaje y su nombre (Shimokumo, 霜云) pueden tener implicaciones de marca no cubiertas por la licencia del codigo.
- Los benchmarks son autoevaluaciones del autor con subconjuntos pequenos (200 preguntas MMLU), sin metodologia publicada, por lo que no deben usarse como evidencia de rendimiento comparable al de modelos oficiales.
- El repo ocupa 20 GB y contiene codigo fuente, documentacion y adaptadores de terceros; conviene auditar `docs/` y `source/` antes de usarlo en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/Shimokumo/shimokumo-ai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Informe de entrenamiento: `docs/TRAINING_REPORT_7B.md` (en el repositorio)
- Configuraciones de reproduccion: `docs/llama_factory_7b/` (en el repositorio)
- Proxy de seguridad: `docs/guard_proxy.py` (en el repositorio)
- Codigo fuente y herramientas: `source/` (en el repositorio)
- No se han encontrado otros enlaces externos (papers, blogs, demos) en la informacion proporcionada.
