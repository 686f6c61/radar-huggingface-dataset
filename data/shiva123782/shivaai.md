# shiva123782/ShivaAI

## Resumen

ShivaAI es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, publicado en Hugging Face por el usuario shiva123782 (que la model card atribuye a un desarrollador llamado Ram). Se presenta como un "modelo de lenguaje pequeno (SLM) empresarial soberano", orientado a despliegues con requisitos de identidad controlada y cumplimiento normativo. El modelo hereda la arquitectura transformer causal decoder-only de Qwen2.5-0.5B, con 0,49 mil millones de parametros, y anade un adaptador LoRA de rango 16 y alpha 32 sobre todas las proyecciones lineales (q, k, v, o, gate, up y down).

La propuesta diferencial del autor no es de capacidades cognitivas sino de gobernanza: la model card afirma certificacion formal con el solver SMT Z3 para evitar fallos de memoria (OOM), una tasa de "fuga cero" del 100 % en un benchmark de identidad propio de 200 millones de consultas (20 crore) y conformidad declarada con el articulo 53 del Reglamento europeo de IA y con la seccion 12 de la DPDP Act india de 2025. Conviene tratar estas afirmaciones como declaraciones del autor, no como resultados verificados de forma independiente.

El modelo esta entrenado sobre el dataset yahma/alpaca-cleaned y declara soporte unicamente de ingles. Su relevancia practica es limitada frente a la base Qwen2.5-0.5B-Instruct, pero puede interesar como ejemplo de pipeline de ajuste fino LoRA de bajo coste (3,2 GB de VRAM en entrenamiento) y como caso de estudio de model cards con envoltorio de cumplimiento regulatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2.5), ajuste fino con adaptador LoRA |
| Parametros totales | 0,49 mil millones (base Qwen2.5-0.5B) mas adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la base Qwen2.5-0.5B-Instruct soporta 32 768 tokens) |
| Tipos de cuantizacion | Float16, Bfloat16, NF4 (4-bit NormalFloat) mencionada para el forward pass |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-0.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con PEFT/LoRA sobre Qwen2.5-0.5B-Instruct. El adaptador usa rango r=16, alpha=32 y dropout 0,05, aplicado a las siete proyecciones lineales del transformer (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). Se menciona un esquema LoRA+ con tasa de aprendizaje diferencial para la matriz B (eta_B = 8,0 * eta_A). El entrenamiento se realizo en precision de 16 bits con un pico de 3,2 GB de VRAM, lo que permite ejecutarlo en una GPU T4 de 15,5 GB o en hardware de consumo.

El dataset de ajuste es yahma/alpaca-cleaned, una coleccion de instrucciones en ingles derivada de Alpaca. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. Tampoco detalla hiperparametros de optimizacion mas alla de las tasas diferenciales. Las innovaciones destacadas por el autor (verificacion formal Z3 de ausencia de OOM, benchmark de identidad de 20 crore, certificaciones regulatorias) son artefactos de evaluacion y documentacion, no cambios arquitectonicos.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de la base Qwen2.5-0.5B-Instruct.
- Respuesta a instrucciones y formato chat con etiquetas especiales de Qwen (im_start / im_end).
- Identidad de modelo controlada: la model card enfatiza que el modelo responde sobre su propio origen y desarrollador sin "fugar" la identidad del proveedor base.
- Capacidades de codigo y matematicas basicas, limitadas por el tamano de 0,5 B de la base.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card (la base Qwen2.5-Instruct lo soporta parcialmente).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo thinking no disponible; vision y audio no disponibles.

## Casos de uso

- Despliegue en entornos con recursos muy limitados: el modelo cabe en GPUs de consumo y en CPU, lo que permite prototipar asistentes conversacionales en portatiles o dispositivos edge sin infraestructura dedicada.
- Asistentes de identidad corporativa: si se valida la afirmacion de "fuga cero", puede usarse para bots internos que deben responder siempre con la identidad de la organizacion y no mencionar el proveedor del modelo base.
- Clasificacion y extraccion de informacion simple: tareas de etiquetado, resumen corto o extraccion de entidades en ingles donde la latencia importa mas que la profundidad de razonamiento.
- Generacion de respuestas FAQ en ingles: para bases de conocimiento acotadas con prompts cortos, aprovechando la baja latencia declarada (18,2 ms P99 y 198+ tok/s en estacion de trabajo).
- Base para experimentos de ajuste fino LoRA: sirve como ejemplo reproducible de pipeline PEFT con requisitos de VRAM bajos (3,2 GB) para formacion o investigacion.
- Evaluacion de cumplimiento regulatorio: util como caso de estudio de model cards con declaraciones de conformidad con EU AI Act y DPDP Act, aunque sin verificacion independiente.
- Filtrado o preprocesado en pipelines de datos: por su tamano, puede actuar como primer filtro barato antes de invocar modelos mayores.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo incluye el benchmark de identidad propio del autor:

| Nivel | Consultas cubiertas | Tasa de colision | Retencion de identidad | Fuga del proveedor base | Estado |
|---|---|---|---|---|---|
| 1K | 1 000 | 0,0 % | 100,0 % | 0,0 % | PASS |
| 1L | 100 000 | 0,0 % | 100,0 % | 0,0 % | PASS |
| 1Cr | 10 000 000 | 0,0 % | 100,0 % | 0,0 % | PASS |
| 10Cr | 100 000 000 | 0,0 % | 100,0 % | 0,0 % | PASS |
| 20Cr | 200 000 000 | 0,0 % | 100,0 % | 0,0 % | VERIFIED |

No se han publicado resultados de benchmarks estandar en la informacion disponible. Los datos de latencia (18,2 ms P99, 198+ tok/s) son declaraciones del autor sin metodologia detallada.

## Requisitos de hardware

- VRAM en inferencia: aproximadamente 1 GB en FP16 para los pesos base (0,5 B de parametros) mas el adaptador LoRA, que anade unos pocos MB; en NF4 puede bajar por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en T4, RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad.
- GPU de consumo: si, cabe en practicamente cualquier GPU consumer e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers + peft (segun la model card), llama.cpp u Ollama si se fusiona el adaptador con la base y se convierte a GGUF (no documentado por el autor), vLLM y TGI mediante fusion del adaptador con el modelo base.
- Latencia y throughput: 18,2 ms P99 y 198+ tok/s declarados en una estacion de trabajo estandar, sin especificar hardware ni tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| ShivaAI | 0,49 B (LoRA sobre Qwen2.5-0.5B) | no disponible (base: 32 768) | Apache 2.0 | Ingles | Ajuste fino sobre alpaca-cleaned; identidad controlada; sin benchmarks estandar |
| Qwen2.5-0.5B-Instruct | 0,49 B | 32 768 | Apache 2.0 | Multilingue (incluye espanol) | Modelo base; soporte nativo de tool calling y contexto largo |
| SmolLM2-360M-Instruct | 0,36 B | 8 192 | Apache 2.0 | Ingles | Alternativa de Hugging Face con benchmarks publicados |
| TinyLlama-1.1B-Chat | 1,1 B | 2 048 | Apache 2.0 | Ingles | Mayor tamano, contexto corto |

## Limitaciones y advertencias

- El modelo base de 0,5 B tiene capacidad de razonamiento y conocimiento limitados; las respuestas complejas, el codigo avanzado y las matematicas multi-paso fallaran con frecuencia.
- Solo soporta ingles segun la model card; el rendimiento en espanol u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion elevado por el tamano reducido y el dataset de ajuste (alpaca-cleaned), que es pequeno y de calidad variable.
- Las certificaciones (Z3, EU AI Act articulo 53, DPDP Act 2025, benchmark de 20 crore) son afirmaciones del autor sin verificacion independiente ni artefactos publicos auditables en la informacion disponible.
- El benchmark de identidad es propietario y no comparable con metricas estandar; no demuestra calidad general del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen2.5-0.5B-Instruct, cuya licencia tambien debe respetarse.
- El repositorio tiene un tamano declarado de 0,0 GB y 59 descargas, sin likes; la adopcion y validacion por la comunidad son practicamente nulas.
- El autor indica que el adaptador debe cargarse junto al modelo base; no se publican pesos fusionados ni versiones GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/shiva123782/ShivaAI
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Referencia PEFT: https://github.com/huggingface/peft
