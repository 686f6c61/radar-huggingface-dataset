# ronke21/rlcl-gemma-2-2b-cyber-s123

## Resumen

`ronke21/rlcl-gemma-2-2b-cyber-s123` es un ajuste fino (fine-tune) del modelo `google/gemma-2-2b` publicado por el usuario `ronke21` en Hugging Face. Por los tags de la model card (`rlcl`, `forgetting`, `lora-merged`, `cyber`), se trata de un experimento academico sobre aprendizaje continuo o regularizacion (probablemente *Replay/LoRA-based Continual Learning* o similar) orientado a mitigar el olvido catastrofico tras un ajuste especifico de dominio, en este caso el dominio "cyber". Los pesos resultantes se han fusionado con la base (`lora-merged`), por lo que el repositorio contiene un modelo completo listo para `transformers`.

El modelo hereda la arquitectura Gemma 2 de 2B parametros de Google DeepMind (transformer decoder-only con atencion por ventanas deslizantes y alternancia local/global, mas atencion con *soft-capping*). El repositorio pesa 5,3 GB y declara 2.614.341.888 parametros en los metadatos del Hub. Esta pensado como artefacto de investigacion: no hay informacion publica sobre dataset de entrenamiento, licencia o idiomas, y el acceso esta restringido (gated).

Su relevancia es limitada fuera de su contexto experimental: resulta util para quien investigue tecnicas de *continual learning* o evaluacion de olvido en modelos pequenos, pero no es un modelo recomendable para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), atencion local/global alternada con sliding window y soft-capping |
| Parametros totales | 2.614.341.888 (~2,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Gemma 2 2B soporta 8192 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser safetensors en bf16/fp16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | No disponible en la informacion proporcionada (acceso gated en el Hub) |
| Formato de pesos | safetensors (repo de 5,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-2b`, un transformer decoder-only de 2,6 B parametros con atencion por ventanas deslizantes alternada (capas locales y globales), *logit soft-capping* y normalizacion RMSNorm. El ajuste se ha realizado mediante LoRA (tag `lora-merged`) y posteriormente se han fusionado los adaptadores en los pesos base, generando un checkpoint completo compatible con `transformers` y `text-generation-inference`.

Los tags `rlcl`, `forgetting` y `cyber` sugieren un experimento de *continual learning* con regularizacion o replay sobre un corpus de dominio "cyber", disenado para medir el olvido catastrofico respecto al modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros del ajuste. Tampoco hay detalles sobre innovaciones tecnicas especificas mas alla de la fusion LoRA.

## Capacidades

- Generacion de texto conversacional en el dominio para el que fue ajustado (ciber seguridad, segun el nombre).
- Hereda las capacidades generales de Gemma 2 2B: razonamiento basico, generacion de codigo y comprension lectora en ingles principalmente.
- Soporte de `text-generation-inference` y endpoints compatibles con la API de Hugging Face.
- No hay evidencia publicada de soporte de tool calling, function calling ni modo agente especifico.
- Capacidades multilingues: no verificadas; el modelo base Gemma 2 esta entrenado principalmente en ingles.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en *continual learning*: el modelo sirve como punto de comparacion para medir olvido catastrofico frente a `google/gemma-2-2b` en tareas generales tras el ajuste de dominio.
- Evaluacion de tecnicas de fusion LoRA: permite reproducir el pipeline `lora-merged` y analizar el impacto de la fusion en pesos y rendimiento.
- Clasificacion y resumen de texto tecnico de ciberseguridad: el ajuste de dominio puede mejorar la terminologia especifica, aunque requiere validacion frente a alucinaciones.
- Generacion de documentacion tecnica de seguridad: util como asistente offline en entornos con GPU consumer (2,6 B parametros caben en 6-8 GB en cuantizacion 4 bits).
- Base para nuevos ajustes: al ser un checkpoint completo en safetensors, puede reutilizarse como punto de partida para otros experimentos de dominio.
- Benchmark de pipelines de despliegue: por su tamano reducido y compatibilidad TGI, es adecuado para probar infraestructura de inferencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: ~5,3 GB de pesos mas overhead de activaciones, aproximadamente 7-8 GB en total.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): ~1,8-2,2 GB, ejecutable en GPU consumer de 4 GB o superior.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para bf16; cualquier GPU con 6 GB o mas para cuantizacion 4 bits.
- Cabe en GPU consumer (RTX 3060, RTX 4060 Ti, RTX 4070, Apple Silicon con 8 GB unificados).
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), `vLLM`, `llama.cpp`/`Ollama` tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un modelo de 2,6 B en una RTX 4090 se esperan decenas de tokens por segundo en bf16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ronke21/rlcl-gemma-2-2b-cyber-s123` | 2,6 B | No disponible | No disponible (gated) | Hugging Face, acceso restringido |
| `google/gemma-2-2b` | 2,6 B | 8192 tokens | Gemma Terms of Use | Hugging Face, acceso gated |
| `google/gemma-2-2b-it` | 2,6 B | 8192 tokens | Gemma Terms of Use | Hugging Face, acceso gated |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5 B | 32 768 tokens | Apache 2.0 | Hugging Face, abierto |
| `meta-llama/Llama-3.2-1B-Instruct` | 1,2 B | 128 000 tokens | Llama 3.2 Community License | Hugging Face, gated |

Frente a la base `gemma-2-2b`, este checkpoint anade un ajuste de dominio y posiblemente tecnicas de mitigacion de olvido, pero carece de documentacion publica que permita comparar su rendimiento. Frente a alternativas abiertas como Qwen2.5-1.5B o Llama-3.2-1B, ofrece mayor numero de parametros pero menor contexto documentado y una licencia no verificable.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; el acceso esta restringido (gated) en el Hub.
- Sin model card detallada: no hay informacion sobre dataset, hiperparametros ni evaluacion, lo que impide auditar sesgos o calidad.
- Riesgo de alucinacion: al ser un ajuste de dominio pequeno, puede degradar capacidades generales (olvido catastrofico) y generar contenido tecnico incorrecto en ciberseguridad.
- Idiomas no verificados: probablemente solo ingles de forma fiable.
- Sin soporte documentado de tool calling ni agentes.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion externa.
- No recomendado para produccion sin evaluacion previa frente al modelo base en las tareas objetivo.
- El nombre del repositorio sugiere un experimento academico; puede contener artefactos no depurados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-2b-cyber-s123
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Documentacion de Gemma 2: https://ai.google.dev/gemma/docs/gemma_2
- Paper de Gemma 2: https://arxiv.org/abs/2408.00118
