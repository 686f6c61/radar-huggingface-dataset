# ronke21/rlcl-Qwen2.5-1.5B-Instruct-chem-s124

## Resumen

`ronke21/rlcl-Qwen2.5-1.5B-Instruct-chem-s124` es un ajuste fino (fine-tune) del modelo instructivo Qwen2.5-1.5B-Instruct, publicado por el usuario ronke21 en Hugging Face. Los tags del repositorio indican que se trata de un experimento de aprendizaje continuo con regularizacion tipo RLCL (Replay-based Learning with Continual Learning, segun la nomenclatura habitual en este tipo de trabajos) orientado a mitigar el olvido catastrofico ("forgetting") al especializar el modelo en un dominio concreto, aparentemente quimica ("chem"). El sufijo "s124" sugiere un checkpoint o paso concreto de una secuencia de entrenamiento.

El modelo conserva la arquitectura Qwen2 de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) del modelo base, con pesos en formato safetensors y una fusión de adaptadores LoRA ya integrada en los pesos ("lora-merged"). El repositorio ocupa 3,1 GB y esta etiquetado como compatible con text-generation-inference y endpoints de Hugging Face. Su relevancia es principalmente metodologica: sirve como artefacto reproducible para estudiar tecnicas de aprendizaje continuo sobre modelos pequenos, aunque su adopcion practica es muy limitada (0 descargas, 0 likes, acceso restringido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only denso de la familia Qwen2.5 con atencion por grupos (GQA), normalizacion RMSNorm y embeddings RoPE. Sobre esa base se aplico un ajuste fino con LoRA que posteriormente se fusiono en los pesos ("lora-merged"), de modo que el checkpoint resultante es un modelo estandar de 1,5B parametros sin adaptadores separados.

El tag "rlcl" y "forgetting" indican que el entrenamiento se diseno para estudiar o mitigar el olvido catastrofico durante el ajuste continuo en el dominio quimico ("chem"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, si hubo RLHF/DPO adicional ni sobre hiperparametros del LoRA (rango, alpha, pasos). Tampoco se documenta ninguna innovacion tecnica mas alla de la propia metodologia RLCL.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones multi-turno.
- Generacion de codigo y matematicas a nivel de modelo pequeno (capacidades del base, no verificadas tras el fine-tune).
- Soporte de tool calling / function calling heredado del chat template de Qwen2.5-Instruct (no confirmado explicitamente en esta ficha).
- Capacidades multilingues del modelo base (Qwen2.5 soporta varios idiomas), aunque no se documentan en el repositorio.
- Especializacion declarada en dominio quimico ("chem"), sin detalle sobre el alcance exacto (formulacion, nomenclatura, reacciones, etc.).
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en aprendizaje continuo: el checkpoint sirve como punto de comparacion para medir olvido catastrofico frente al modelo base Qwen2.5-1.5B-Instruct en tareas generales y quimicas.
- Evaluacion de metodologias RLCL: permite reproducir experimentos de regularizacion con replay sobre un modelo pequeno y un dominio acotado.
- Prototipado de asistentes de quimica en entornos de laboratorio: con 1,5B parametros puede desplegarse en una GPU consumer para consultas basicas de nomenclatura o formulacion, siempre que se valide la calidad del fine-tune.
- Generacion de texto en pipelines de bajo coste: al ser un modelo denso de 1,5B, es adecuado para tareas de clasificacion, resumen o extraccion en entornos con VRAM limitada.
- Fine-tuning posterior como base experimental: al estar los LoRA fusionados, puede usarse como punto de partida para nuevos ajustes sin gestionar adaptadores.
- Docencia y formacion: ejemplo practico de como se estructura un repositorio de fine-tune con metadatos de aprendizaje continuo en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y cache KV (en torno a 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantizacion 4-bit (si se generara GGUF/AWQ, no publicada): en torno a 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070) es suficiente en fp16; en cuantizacion 4-bit cabe en GPUs de 4 GB.
- GPU de datacenter (A100, H100) no son necesarias; el modelo es adecuado para inferencia en edge o en una unica GPU consumer.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama solo si se convierte a GGUF (no se publica variante).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un modelo de 1,5B en una RTX 4090 se espera un throughput alto (cientos de tokens por segundo), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-1.5B-Instruct-chem-s124 | 1,5B | No disponible | No disponible | Gated, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens | Apache 2.0 (segun el modelo base) | Publico, ampliamente usado |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Apache 2.0 | Publico |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Publico, gated |

El modelo de ronke21 es un derivado experimental del primero; su principal diferencia es la especializacion quimica y la metodologia RLCL, a costa de una licencia no declarada y un acceso restringido que limita su comparabilidad directa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el acceso esta restringido (gated), lo que exige aceptar condiciones en Hugging Face.
- Idiomas soportados no documentados: no se garantiza el comportamiento multilingue del modelo base tras el fine-tune.
- Riesgo de olvido catastrofico: precisamente el fenomeno que el tag "forgetting" sugiere que se intenta mitigar; el fine-tune en dominio quimico puede degradar capacidades generales del base.
- Riesgo de alucinacion en contenido quimico: sin documentacion del dataset ni evaluacion, no hay garantia de precision en nomenclatura, reacciones o propiedades.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base.
- Contexto no confirmado en el repositorio: aunque el base soporta 32.768 tokens, no se documenta si el fine-tune preserva esa ventana.
- Repositorio con 0 descargas y 0 likes: no hay senales de uso comunitario ni validacion externa.
- No se publican variantes cuantizadas (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en entornos de bajos recursos sin conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-chem-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
