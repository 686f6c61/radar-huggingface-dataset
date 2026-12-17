# Xylolabs/Qwen2.5-3B-Instruct-NVFP4

## Resumen
Xylolabs/Qwen2.5-3B-Instruct-NVFP4 es una version cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo Qwen/Qwen2.5-3B-Instruct, desarrollado por Xylolabs. El objetivo es reducir el tamano de los pesos a 2,184 GB (un solo shard) manteniendo una fidelidad numerica alta respecto al modelo original en BF16, lo que facilita el despliegue en GPU con soporte para NVFP4 y reduce los requisitos de memoria.

La cuantizacion se ha realizado con ModelOpt en el esquema W4A16_NVFP4: los pesos se almacenan en 4 bits mientras que las activaciones permanecen en 16 bits. Los `embed_tokens` y `lm_head` estan atados (tied) y las layer norms se mantienen en BF16. Segun el autor, la divergencia KL media frente a BF16 es de aproximadamente 0,03-0,07 en distintos conjuntos de evaluacion, con una tasa de coincidencia top-1 superior al 90 %.

El modelo base Qwen2.5-3B-Instruct es un transformer autoregresivo de 3.000 millones de parametros orientado a generacion de texto conversacional. Esta ficha describe la variante cuantizada; para detalles del entrenamiento original conviene consultar la model card de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16_NVFP4, ModelOpt); pesos en 4 bits, activaciones en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | other (ver LICENSE y NOTICE del repo) |
| Formato de pesos | safetensors (1 shard, 2,184 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen2 del Qwen2.5-3B-Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y embeddings atados entre `embed_tokens` y `lm_head`. Sobre esa base, Xylolabs aplica cuantizacion post-entrenamiento con ModelOpt en formato NVFP4 (W4A16): los pesos lineales se comprimen a 4 bits en punto flotante, mientras que las activaciones se mantienen en 16 bits y las layer norms en BF16. Esto reduce el peso del checkpoint a 2,184 GB en un unico shard safetensors.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO en el modelo base. La revision del modelo base citada por el autor es `aa8e72537993ba99e69dfaafa59ed015b17504d1`. La cuantizacion se valido en una NVIDIA H200 con PyTorch y `transformers 5.27.0`, comparando frente a BF16 en WikiText-2, conversacion y texto held-out.

## Capacidades
- Generacion de texto conversacional en ingles y otros idiomas (segun el modelo base Qwen2.5-3B-Instruct; la lista concreta de idiomas no esta disponible en esta ficha).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de conversaciones multi-turno mediante plantilla de chat de Qwen2.5.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun los tags del repo.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion proporcionada.

## Casos de uso
- Despliegue en GPU con soporte NVFP4: el checkpoint de 2,184 GB permite cargar el modelo en GPUs con memoria limitada o servir varias instancias en paralelo en una misma GPU, aprovechando el ahorro de memoria frente a BF16.
- Prototipado de asistentes conversacionales: el modelo base Instruct responde a instrucciones en formato chat, adecuado para pruebas rapidas de chatbots y asistentes de proposito general.
- Generacion de texto en entornos con restricciones de VRAM: al ocupar menos de 2,2 GB en pesos, cabe en GPUs consumer con soporte para NVFP4 o en configuraciones con cuantizacion adicional.
- Evaluacion de cuantizacion: util como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de generacion y chat, gracias a las metricas KL y top-1 publicadas.
- Integracion en pipelines de `transformers`: al usar la libreria estandar y safetensors, se puede cargar con `AutoModelForCausalLM` en flujos existentes.
- Experimentacion en investigacion: modelo pequeno (3B) y cuantizado para estudios de eficiencia, comparativas de cuantizacion o ablations sin requerir hardware de gran escala.

## Benchmarks y rendimiento
El autor publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` (W4A16):

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,029930 | 91,85 % |
| Chat | 0,065291 | 90,68 % |
| Held-out | 0,026886 | 92,25 % |
| Answer check | — | 27/33 (BF16: 27/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,2 GB solo para pesos; el total depende del contexto y del overhead de activaciones y KV cache. El autor no publica cifras de VRAM total.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones); se requiere soporte de NVFP4 para aprovechar el formato, por lo que GPUs sin esa capacidad pueden no ejecutar el checkpoint directamente.
- GPU consumer: no se confirma compatibilidad con GPUs consumer en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` y endpoints compatibles segun los tags. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-NVFP4 | 3B | no disponible | NVFP4 (W4A16) | other | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (BF16) | 3B | no disponible | ninguna (BF16) | Qwen license (segun modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | ninguna | Qwen license | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de otros modelos cuantizados en NVFP4 comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La licencia es `other`; es necesario revisar LICENSE y NOTICE del repositorio antes de cualquier uso comercial.
- La cuantizacion NVFP4 introduce divergencia respecto a BF16 (KL de hasta 0,065 en chat), lo que puede afectar a tareas sensibles a la precision.
- El formato NVFP4 requiere hardware y software compatibles; no se garantiza su ejecucion en GPUs sin soporte.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma especificas de esta variante; deben evaluarse a partir del modelo base.
- El recuento de descargas (74) y likes (0) indica un modelo poco validado por la comunidad.
- La longitud de contexto no esta indicada en la informacion disponible; conviene consultar la model card del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
