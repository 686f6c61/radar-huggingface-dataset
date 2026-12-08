# weqxz1/cilek-ai-model

## Resumen

Cilek-ai-model es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario weqxz1 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de 3.085.938.688 parametros (aproximadamente 3,09 mil millones), derivado especificamente de la version cuantizada a 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit), y entrenado con la libreria Unsloth junto con TRL de Hugging Face, lo que permite un entrenamiento aproximadamente dos veces mas rapido que un flujo estandar.

El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5, ampliamente utilizada por su equilibrio entre rendimiento y coste computacional en el rango de los 3.000 millones de parametros. Al estar basado en la variante Instruct, incorpora las capacidades conversacionales y de seguimiento de instrucciones del modelo original, aunque el autor no detalla en la model card el conjunto de datos ni el objetivo concreto del ajuste fino.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo de comunidad con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica adicional. Resulta util como ejemplo de fine-tuning ligero con Unsloth sobre una base solida, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este fine-tuning) |
| Tipos de cuantizacion | no disponible (el modelo base de partida estaba cuantizado a 4 bits con bitsandbytes; los pesos publicados son safetensors) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen2.5-3B-Instruct en su variante cuantizada a 4 bits de Unsloth. La arquitectura subyacente es un transformer decoder-only con atencion causal, tipica de la familia Qwen2, que emplea atencion con query-key normalization, RoPE (Rotary Positional Embeddings) y capas feed-forward con activacion SwiGLU. El modelo base Qwen2.5-3B-Instruct incorpora tecnicas como Grouped Query Attention (GQA) para reducir el coste de memoria del KV cache, aunque la model card no confirma explicitamente estos detalles para el fine-tuning.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que segun el autor permitio un entrenamiento aproximadamente dos veces mas rapido. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO adicionales, ni la configuracion de hiperparametros (learning rate, epochs, LoRA rank). Tampoco se documenta si el ajuste fino se realizo mediante LoRA/QLoRA y si los adaptadores se fusionaron con los pesos base. Esta ausencia de documentacion impide reproducir el entrenamiento o evaluar su calidad de forma rigurosa.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del modelo base Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a preguntas en ingles.
- Generacion de codigo y tareas de matematicas simples, dentro de las capacidades del modelo base de 3B.
- Soporte de conversaciones multi-turno (la model card no detalla el formato de chat ni si se preserva la plantilla ChatML de Qwen2.5).
- Capacidad multilingue limitada: la model card declara unicamente ingles, aunque el modelo base Qwen2.5 soporta multiples idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo, con 3,09 B de parametros, puede desplegarse en una GPU consumer y sirve para validar flujos de chat antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: su tamano permite ejecutarlo en GPUs de gama media o incluso en CPU con cuantizacion, adecuado para demos y pruebas de concepto.
- Fine-tuning adicional sobre dominios especificos: al ser un modelo pequeno y con licencia Apache 2.0, puede reajustarse con Unsloth o TRL para tareas concretas sin costes de licencia.
- Educacion e investigacion sobre pipelines de ajuste fino: sirve como ejemplo reproducible del flujo Unsloth + TRL sobre una base Qwen2.5.
- Generacion de borradores y resumenes de texto corto en ingles, donde la latencia es prioritaria frente a la calidad maxima.
- Experimentacion con tecnicas de cuantizacion y despliegue (llama.cpp, Ollama) para medir el rendimiento de un modelo de 3B en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,2 GB solo para los pesos, mas overhead de activaciones y KV cache (estimacion orientativa de 8-10 GB en total).
- VRAM estimada con cuantizacion a 8 bits: alrededor de 3,5-4 GB para los pesos.
- VRAM estimada con cuantizacion a 4 bits (GGUF Q4): alrededor de 2-2,5 GB para los pesos.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPUs consumer: si, en modelos con 8 GB o mas de VRAM en FP16, y en GPUs con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (previa conversion a formato compatible), llama.cpp y Ollama (requiere conversion a GGUF).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cilek-ai-model (este modelo) | 3,09 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning de comunidad sin benchmarks |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (segun documentacion oficial del modelo base) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base original, con benchmarks publicados |
| Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado | Requiere aceptar licencia de Meta |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face, ampliamente usado | Mayor contexto y licencia permisiva |

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se detallan dataset, hiperparametros, metodo de ajuste (LoRA/QLoRA/full) ni evaluacion, lo que impide validar la calidad del fine-tuning.
- Sin benchmarks publicados: no hay evidencia de que el ajuste fino mejore o degrade las capacidades del modelo base.
- Riesgo de alucinacion: como todo modelo de 3B, tiende a inventar datos, especialmente en tareas de conocimiento factual o matematicas complejas.
- Sesgos: al no documentarse el dataset de ajuste, no es posible evaluar sesgos introducidos; el modelo base Qwen2.5 tiene sesgos conocidos de sus datos de entrenamiento.
- Limitacion idiomatica: la model card declara solo ingles, por lo que el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto no confirmado: aunque el modelo base soporta 32.768 tokens, no se verifica que el fine-tuning preserve esa ventana.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de evaluar el modelo antes de desplegarlo en produccion.
- Modelo de comunidad sin traccion: cero descargas y cero likes en el momento de la consulta, sin mantenimiento ni soporte documentado.
- Fecha de creacion futura (2026-12-08) en los metadatos de Hugging Face, lo que sugiere posible manipulacion de metadatos o un error de la plataforma; conviene tratar la informacion con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weqxz1/cilek-ai-model
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
- Documentacion de Qwen2.5: https://qwen.readthedocs.io/
