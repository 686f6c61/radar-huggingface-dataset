# shiva123782/SITAAI

## Resumen
SITAAI es un ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por el autor shiva123782 (identificado en la model card como rama143) bajo licencia Apache 2.0. Se presenta como un "Sovereign Enterprise Small Language Model" orientado a despliegues empresariales con requisitos de identidad propia y cumplimiento normativo. El repositorio contiene únicamente el adaptador PEFT (0.0 GB), no los pesos fusionados.

El modelo resuelve el problema de la personalización de identidad y el anclaje de marca en asistentes conversacionales de bajos recursos: según la model card, responde con una identidad propia ("SITAAI... desarrollado por rama143") sin instrucciones de sistema, y declara una tasa de fuga del 0 % frente a la identidad del proveedor base. Incorpora además artefactos de cumplimiento declarados (EU AI Act Article 53, DPDP Act 2025) y una verificación formal con Z3 SMT sobre el pico de VRAM.

La relevancia es limitada técnicamente: se trata de un adaptador LoRA de rango 16 sobre un modelo de 0,5 mil millones de parámetros, entrenado sobre yahma/alpaca-cleaned. Las afirmaciones de la model card (benchmark de 200 millones de identidades, certificación Z3, conformidad regulatoria) no están respaldadas por resultados de benchmarks estándar publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (heredada de Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, pero la model card no lo especifica) |
| Tipos de cuantizacion | Bfloat16/Float16 y NF4 (4-bit NormalFloat) mencionados en la model card; no se listan pesos GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino con LoRA (rango r=16, alpha=32, dropout=0,05) y LoRA+ con eta_B = 8,0 · eta_A sobre Qwen/Qwen2.5-0.5B-Instruct. Los modulos objetivo son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizo en precision bfloat16/float16 con un pico de VRAM declarado de 3,2 GB, lo que permite ejecutarlo en una GPU T4 de Kaggle.

El dataset de ajuste es yahma/alpaca-cleaned, un corpus de instrucciones en ingles de proposito general. No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. La model card menciona verificacion formal con Microsoft Z3 SMT para acotar el pico de VRAM y un "benchmark de identidad biyectiva" basado en una red Feistel de 28 bits, pero no se aportan detalles reproducibles del procedimiento de evaluacion ni del pipeline de entrenamiento mas alla de los hiperparametros LoRA.

## Capacidades
- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Seguimiento de instrucciones basicas y respuesta a preguntas generales.
- Identidad de modelo anclada: responde como "SITAAI" desarrollado por rama143 sin necesidad de system prompt, segun la model card.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Tool calling / function calling: no documentado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no documentado; el tamano del modelo base (0,5B) limita estas capacidades.
- Modo thinking, vision o audio: no disponible.
- Capacidades de codigo y matematicas: no evaluadas en la informacion proporcionada; el modelo base tiene rendimiento modesto en estas areas por su tamano.

## Casos de uso
- Asistente conversacional de marca blanca: el adaptador permite desplegar un chatbot que se identifica con una identidad corporativa concreta sin ingenieria de prompts, util para demos y prototipos de producto.
- Clasificacion y etiquetado de texto ligero: con 0,5B de parametros puede ejecutarse en CPU o GPU de gama baja para tareas de extraccion de entidades o categorizacion en lotes.
- Generacion de respuestas FAQ: adecuado para bases de conocimiento cerradas donde el contexto requerido es corto y el coste de inferencia debe ser minimo.
- Despliegue en entornos con restricciones de hardware: el pico de 3,2 GB de VRAM permite ejecutarlo en GPUs consumer (T4, RTX 3060) o incluso en CPU con cuantizacion NF4.
- Prototipado rapido de productos conversacionales: sirve como baseline antes de escalar a modelos mayores, gracias a su licencia Apache 2.0 sin restricciones comerciales.
- Pruebas de concepto de cumplimiento normativo: los artefactos declarados (EU AI Act, DPDP Act) pueden usarse como plantilla para documentar conformidad en pipelines internos, aunque su validez legal no esta verificada de forma independiente.
- Investigacion sobre identidad de modelo: util para estudiar como el ajuste fino con LoRA modifica el comportamiento de auto-identificacion del modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas internas del autor:

| Metrica declarada | Resultado | Nota |
|---|---|---|
| Tasa de no fuga de identidad (20Cr) | 100,0 % | Benchmark propio no estandarizado |
| Identidad retenida | 100,0 % | Benchmark propio no estandarizado |
| Latencia de inferencia | 18,2 ms (P99) | 198+ tok/s en estacion de trabajo, sin especificar hardware |
| Pico de VRAM en entrenamiento | 3,2 GB | Verificado con Z3 SMT segun el autor |

Estos datos no son comparables con benchmarks publicos de la comunidad.

## Requisitos de hardware
- VRAM para inferencia: aproximadamente 1-1,5 GB en fp16 para el modelo base de 0,5B, mas el adaptador LoRA (despreciable). En NF4 puede bajar de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers + peft (documentado en la model card), vLLM y TGI tras fusionar el adaptador, llama.cpp/Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput: el autor declara 18,2 ms P99 y 198+ tok/s en una estacion de trabajo sin especificar; no verificable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SITAAI | 0,5B (adaptador LoRA) | No disponible | Apache 2.0 | Identidad anclada, solo ingles, sin benchmarks publicos |
| Qwen2.5-0.5B-Instruct | 0,5B | 32 768 tokens | Apache 2.0 | Modelo base; benchmarks publicos disponibles; multilingue |
| SmolLM2-360M-Instruct | 0,36B | 8 192 tokens | Apache 2.0 | Alternativa de Hugging Face para edge; benchmarks publicos |
| TinyLlama-1.1B-Chat | 1,1B | 2 048 tokens | Apache 2.0 | Mayor tamano, comunidad amplia, benchmarks publicos |

SITAAI no aporta mejoras medibles frente a su modelo base en tareas estandar; su valor diferencial es la identidad personalizada y los artefactos de cumplimiento declarados.

## Limitaciones y advertencias
- El repositorio contiene solo el adaptador LoRA, no los pesos fusionados; es necesario descargar el modelo base Qwen2.5-0.5B-Instruct por separado.
- Solo soporta ingles segun la etiqueta de idioma; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Riesgo elevado de alucinacion por el tamano reducido del modelo base (0,5B) y el dataset de ajuste generico (alpaca-cleaned).
- Las afirmaciones de la model card (certificacion Z3, benchmark de 200 millones de identidades, conformidad con EU AI Act Article 53 y DPDP Act 2025) no estan verificadas de forma independiente y no deben interpretarse como certificaciones regulatorias reales.
- No se han publicado resultados en benchmarks estandar, lo que impide evaluar su calidad objetiva frente a alternativas.
- Capacidades de razonamiento, codigo, matematicas y agentes muy limitadas por el tamano del modelo base.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre el rendimiento ni sobre el cumplimiento normativo declarado.
- El modelo tiene 95 descargas y 0 likes en el momento de la ficha, lo que indica escasa validacion por parte de la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/shiva123782/SITAAI
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Referencia a evaluation_report.md y trust_certificate.json: mencionados en la model card, pero no se proporcionan URLs directas en la informacion disponible.
- Referencia a EU_AI_ACT_MODEL_CARD.md: mencionado en la model card, sin URL directa disponible.
