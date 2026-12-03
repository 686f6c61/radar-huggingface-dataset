# Zaeenic/weblens-ai-v1

## Resumen

Weblens-ai-v1 es un ajuste fino (finetune) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario Zaeenic y publicado bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), derivado concretamente de la version cuantizada en 4 bits `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, y entrenado con la libreria Unsloth junto con TRL de Hugging Face. La model card es extremadamente escueta: no documenta el dataset de ajuste, el proposito concreto del finetune ni los hiperparametros empleados.

El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5, con un contexto nativo de 32.768 tokens en el modelo original (aunque la model card no lo confirma explicitamente para este finetune). Su relevancia practica es limitada pero clara: al ser un modelo pequeno y ligero, puede ejecutarse en hardware de consumo y servir como base para experimentacion rapida con tecnicas de ajuste eficiente en parametros (LoRA/QLoRA via Unsloth). El nombre "weblens" sugiere un posible enfoque hacia tareas relacionadas con analisis web o extraccion de contenido, pero no hay documentacion que lo respalde.

En el momento de la consulta acumula 394 descargas y 0 likes, lo que indica un uso muy marginal dentro del ecosistema. No dispone de paper, blog tecnico ni evaluaciones publicadas por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el Qwen2.5-1.5B-Instruct base soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el modelo base de partida estaba en bnb-4bit; el repo contiene safetensors) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion por query/key/value agrupadas (GQA), normalizacion RMSNorm pre-atencion, activacion SwiGLU y embeddings de tipo rotary (RoPE). El modelo base original fue entrenado por Alibaba Qwen sobre un corpus multilingue de varios billones de tokens, con fases de preentrenamiento, ajuste supervisado y optimizacion por preferencias (DPO). El modelo del que parte este finetune, `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, es una version cuantizada en 4 bits con bitsandbytes publicada por Unsloth para facilitar el ajuste con QLoRA.

Sobre el proceso de ajuste de Weblens-ai-v1 solo se sabe lo que declara la model card: se entreno "2x faster with Unsloth and Huggingface's TRL library". No se especifica el numero de pasos, la composicion del dataset, la longitud de secuencia, el rango de LoRA, la tasa de aprendizaje ni si hubo fases de RLHF o DPO adicionales. Tampoco se indica si el resultado se fusiono (merged) en precision completa o se mantiene en un formato mixto; el repo contiene safetensors de 3,1 GB, lo que sugiere pesos en fp16/bf16 fusionados con el adaptador.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja o media, acorde al tamano de 1,5 B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas breves, con calidad limitada por el tamano.
- Capacidad matematica basica (aritmetica y problemas de varios pasos simples).
- Soporte de conversaciones multi-turno con formato de chat de Qwen (roles system/user/assistant).
- No se documenta soporte de tool calling, function calling ni modo agente especifico para este finetune.
- No dispone de vision, audio ni modo "thinking" extendido.
- Capacidad multilingue: la model card declara solo ingles; el modelo base soporta mas idiomas, pero este finetune no lo garantiza.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: al ocupar pocos recursos (3,1 GB en safetensors), puede desplegarse en una unica GPU de consumo para validar flujos de chat antes de escalar a modelos mayores.
- Experimentacion con QLoRA y Unsloth: sirve como ejemplo funcional de un pipeline de ajuste eficiente sobre Qwen2.5-1.5B, util para equipos que quieran replicar el proceso con sus propios datos.
- Generacion de respuestas cortas en aplicaciones de bajo coste (formularios, FAQs, resumenes de una o dos frases) donde la latencia y el coste por token son criticos y no se requiere razonamiento profundo.
- Base para ajustes especificos de dominio en ingles (soporte, documentacion tecnica, clasificacion ligera) partiendo de un checkpoint ya afinado y con licencia permisiva.
- Educacion y demos: su tamano permite ejecutarlo en portatiles con GPU modesta o incluso en CPU con cuantizacion, lo que lo hace adecuado para talleres y tutoriales sobre finetuning.
- Evaluacion comparativa de tecnicas de ajuste: al estar entrenado con Unsloth + TRL, puede usarse como referencia para medir el impacto de distintas configuraciones de LoRA frente al modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas (MMLU, HumanEval, GSM8K ni otras) en la model card, y no existen evaluaciones independientes localizadas para este finetune concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-5 GB para contextos cortos.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M o similar): alrededor de 1-1,2 GB de pesos, con un consumo total tipico de 2-3 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 o superiores permiten ejecutarlo con holgura. En el ambito profesional, una A10G, L4 o incluso una T4 son suficientes.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM, y en CPU con cuantizacion GGUF.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM si se convierte a un formato compatible, llama.cpp/Ollama previa conversion a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput: no disponibles; por el tamano, se espera un throughput alto en GPU consumer (del orden de cientos de tokens por segundo en RTX 4090 con batching), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zaeenic/weblens-ai-v1 | ~1,5 B | no disponible (base: 32.768) | Apache 2.0 | Hugging Face, 394 descargas | Finetune sin documentar; solo ingles declarado |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, multilingue, con benchmarks publicados |
| unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit | ~1,5 B (4 bits) | 32.768 tokens | Apache 2.0 | Hugging Face | Version cuantizada para QLoRA; punto de partida de este finetune |
| meta-llama/Llama-3.2-1B-Instruct | ~1,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar con contexto mucho mayor y restricciones de licencia |

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no se describe el dataset de ajuste, el objetivo del finetune ni los hiperparametros, lo que impide evaluar que mejora aporta sobre el modelo base.
- Riesgo elevado de alucinacion y de respuestas incorrectas en tareas de razonamiento o matematicas, propio de un modelo de 1,5 B parametros.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior al del modelo base original.
- Sesgos: al no documentarse la composicion del dataset de ajuste, no es posible evaluar sesgos introducidos por el finetune; hereda los sesgos del corpus de Qwen2.5.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la procedencia de los datos de ajuste antes de un despliegue en produccion.
- No se distribuyen pesos en GGUF ni cuantizaciones listas para llama.cpp/Ollama; habria que generarlas.
- Sin evaluaciones independientes ni comunidad activa (0 likes), por lo que no hay senales externas de calidad.
- El nombre "weblens" sugiere un dominio de aplicacion no documentado; no asumir capacidades especificas de analisis web sin validacion empirica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zaeenic/weblens-ai-v1
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
