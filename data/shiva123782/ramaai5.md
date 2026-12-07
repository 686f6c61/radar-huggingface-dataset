# shiva123782/RamaAi5

## Resumen

RamaAi5 es un ajuste fino mediante LoRA sobre el modelo base Qwen2.5-0.5B-Instruct, publicado por el usuario shiva123782 bajo la marca Shiva AI Labs. Se presenta como un "Small Language Model" orientado a entornos empresariales y soberanos, con un enfasis declarado en trazabilidad, verificacion formal y cumplimiento normativo (EU AI Act, DPDP Act india). El modelo resuelve, segun su autor, la necesidad de un asistente conversacional ligero con identidad de marca propia y garantias documentadas de no fuga de identidad del proveedor base.

Tecnicamente es un adaptador PEFT (LoRA de rango 16 y alpha 32) sobre una arquitectura transformer causal de 0,5 mil millones de parametros, entrenado con el dataset yahma/alpaca-cleaned. El repositorio ocupa 0,0 GB, lo que confirma que solo se distribuyen los pesos del adaptador, no el modelo fusionado. La ventana de contexto heredada del base es de 32 768 tokens, aunque la model card no la explicita.

La relevancia del modelo es limitada desde el punto de vista tecnico: se trata de un fine-tuning pequeno sobre un base ya existente y ampliamente disponible, con un unico idioma declarado (ingles) y sin benchmarks estandar publicados. Su interes principal reside en la documentacion de cumplimiento y en el aparato de verificacion formal que acompania a la model card, no en capacidades nuevas medibles frente al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base: 32 768 tokens) |
| Tipos de cuantizacion | 16-bit BFloat16/Float16; 4-bit NormalFloat (NF4) en forward pass segun la model card |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen2.5-0.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un fine-tuning por adaptacion de bajo rango (LoRA) sobre Qwen2.5-0.5B-Instruct, un transformer causal denso de 0,5 mil millones de parametros. El adaptador usa rango r=16, alpha=32, dropout 0,05 y se aplica sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. La model card menciona el uso de LoRA+ con balanceo dinamico de matrices (eta_B = 8,0 * eta_A). El entrenamiento se realizo con precision de 16 bits y un pico de VRAM de 3,2 GB, lo que sugiere ejecucion en GPUs de consumo o instancias tipo Kaggle T4.

El dataset de ajuste es yahma/alpaca-cleaned, un corpus de instrucciones en ingles derivado de Alpaca. No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. La model card describe verificacion formal con el solver Z3 SMT para acotar el pico de VRAM y una "auditoria" de identidad mediante una red Feistel de 28 bits sobre 200 millones de consultas; estos artefactos son afirmaciones del autor y no constituyen benchmarks de calidad del modelo. No se documenta ninguna innovacion arquitectonica propia: el modelo hereda la arquitectura del base sin modificaciones estructurales.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del base Qwen2.5-0.5B-Instruct.
- Instrucciones de un solo turno y multi-turno basicas, con formato de chat ChatML (etiquetas im_start / im_end).
- Identidad de marca propia: el autor afirma que el modelo se presenta como "RamaAi5, desarrollado por Shiva AI Labs" sin system prompt.
- Razonamiento basico y tareas de conocimiento general, limitadas por el tamano de 0,5 mil millones de parametros.
- Generacion de codigo sencillo, sin garantias de calidad en tareas complejas.
- Soporte de tool calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Asistente conversacional ligero en ingles para integracion en aplicaciones web o moviles: el modelo cabe en GPUs de consumo y su latencia declarada (18,2 ms P99, 198+ tok/s) permite respuestas interactivas en un portatil con GPU.
- Prototipado rapido de chatbots con identidad de marca propia: el ajuste LoRA permite que el modelo adopte el nombre y la identidad corporativa sin coste de entrenamiento completo, util para demos y validacion de producto.
- Clasificacion y extraccion de informacion en ingles sobre textos cortos: con 0,5 mil millones de parametros puede ejecutarse en CPU o GPU modesta para tareas de etiquetado y resumen de baja complejidad.
- Generacion de respuestas en entornos con requisitos de cumplimiento documental: el autor proporciona artefactos de conformidad (EU AI Act, DPDP Act) que pueden servir como base para auditorias internas, aunque deben validarse de forma independiente.
- Educacion y experimentacion: el modelo sirve como ejemplo didactico de fine-tuning LoRA sobre un base abierto, con codigo de carga en la propia model card.
- Despliegue en entornos con recursos limitados: al requerir solo el adaptador y un base de 0,5 mil millones, el coste de almacenamiento y memoria es minimo, adecuado para edge devices o contenedores pequenos.
- Base para fine-tunings posteriores: el adaptador puede combinarse o sustituirse por otros adaptadores PEFT sobre el mismo base, facilitando experimentacion con bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas internas del autor:

| Metrica | Valor declarado |
|---|---|
| Latencia de inferencia | 18,2 ms (P99) |
| Throughput | 198+ tok/s en estacion de trabajo estandar |
| Pico de VRAM en entrenamiento | 3,2 GB |
| Tasa de no fuga de identidad (20Cr) | 100,0% segun el autor |
| Verificacion Z3 SMT | UNSAT_SAFE (segun el autor) |

Estas cifras no son comparables con benchmarks publicos de calidad y no deben interpretarse como medida de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 para el modelo base de 0,5 mil millones; menos de 1 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, T4, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers + PEFT (segun la model card), llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF, y vLLM o TGI tras fusionar el adaptador.
- Latencia y throughput: el autor declara 18,2 ms P99 y 198+ tok/s en una estacion de trabajo estandar; no se especifica el hardware exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RamaAi5 | 0,5 B (base) + LoRA | no disponible (base: 32 768) | Apache 2.0 | Fine-tuning de identidad sobre Qwen2.5-0.5B-Instruct |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32 768 | Apache 2.0 | Modelo base, con benchmarks publicos y amplio soporte |
| TinyLlama-1.1B-Chat | 1,1 B | 2 048 | Apache 2.0 | Alternativa de tamano similar con contexto menor |
| SmolLM2-360M-Instruct | 0,36 B | 8 192 | Apache 2.0 | Alternativa mas pequena orientada a dispositivos |
| Phi-2 | 2,7 B | 2 048 | MIT | Mayor tamano y capacidad, mas exigente en hardware |

RamaAi5 no aporta mejoras medibles frente a su base y carece de benchmarks publicos, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Con 0,5 mil millones de parametros, la calidad de razonamiento, codigo y matematicas es limitada y muy inferior a modelos de mayor tamano.
- Riesgo de alucinacion alto en tareas de conocimiento factual, inherente al tamano y al dataset de ajuste (Alpaca).
- Las afirmaciones de la model card sobre verificacion Z3, "zero OOM" y "100% zero leak" no han sido validadas de forma independiente y deben tratarse con cautela.
- La "identidad soberana" del modelo es un comportamiento inducido por el ajuste, no una garantia de seguridad; puede degradarse con prompts adversarios.
- No se documentan sesgos especificos; al derivar de Alpaca y Qwen2.5, hereda los sesgos de ambos.
- Licencia Apache 2.0 permisiva para uso comercial, pero el adaptador depende del base Qwen2.5-0.5B-Instruct, cuya licencia tambien debe respetarse.
- El repositorio no incluye pesos fusionados; el usuario debe cargar el base por separado y aplicar el adaptador, lo que anade complejidad operativa.
- No hay soporte documentado de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- La fecha de creacion del repositorio (2026-11-20) y el bajo numero de descargas (68) sugieren un proyecto reciente y poco contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shiva123782/RamaAi5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Referencia de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
