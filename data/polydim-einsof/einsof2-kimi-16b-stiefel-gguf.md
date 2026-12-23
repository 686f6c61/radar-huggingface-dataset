# Polydim-Einsof/einsof2-kimi-16b-stiefel-gguf

## Resumen

EINSOF-II Moonlight-16B-A3B Stiefel (GGUF) es una publicacion de la iniciativa independiente POLYDIM-EinsofOS Research (Ariel Garcia Traba) que redistribuye en formato GGUF el modelo Moonshot AI `moonshotai/Moonlight-16B-A3B-Instruct`, un transformer MoE de 15.960.110.208 parametros totales con 3.000 millones de parametros activos (segun la nomenclatura A3B del modelo base). El repositorio se presenta como un merge del modelo base con un adaptador propio (`Polydim-Einsof/einsof2-kimi-16b-stiefel-adapter`) bajo el nombre de "Stiefel manifold", orientado a inferencia local con Ollama y llama.cpp.

El slug del repositorio (`kimi-16b`) es enganoso: la propia model card aclara que el modelo subyacente es Moonlight-16B-A3B-Instruct y no Kimi K2 o K3.1. A pesar de ese aviso, la model card no publica metricas de evaluacion posteriores al merge, ni la licencia, ni los idiomas soportados, lo que limita seriamente la evaluacion de la calidad real de esta variante frente al modelo base.

Su relevancia es, por tanto, la de una cuantizacion GGUF de un MoE de ~16B con 3B activos que puede ejecutarse en hardware de consumo con 12-16 GB de RAM/VRAM, pero con trazabilidad tecnica incompleta y sin verificacion publicada del efecto del merge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Moonlight-16B-A3B-Instruct) |
| Parametros totales | 15.960.110.208 (~16B) |
| Parametros activos | ~3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (9,82 GiB), Q8_0 (15,81 GiB) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (mas `Modelfile` para Ollama) |

## Arquitectura y entrenamiento

El modelo subyacente es `moonshotai/Moonlight-16B-A3B-Instruct`, una arquitectura Mixture-of-Experts de Moonshot AI con ~16B parametros totales y ~3B activos por token. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos detalles corresponden a la model card original de Moonshot AI y no se reproducen aqui.

Sobre esa base, el autor aplica un adaptador propio (`Polydim-Einsof/einsof2-kimi-16b-stiefel-adapter`) y publica el resultado como GGUF. La model card menciona "stiefel-manifold" como etiqueta, pero no documenta la tecnica de merge, el metodo de optimizacion sobre la variedad de Stiefel ni hiperparametros. Tampoco se publican metricas held-out posteriores al merge, por lo que el efecto real del adaptador sobre el modelo base no esta verificado.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: heredados del modelo base Moonlight-16B-A3B-Instruct, aunque no verificados en esta variante.
- Inferencia eficiente por token gracias a la activacion de ~3B parametros de un total de ~16B.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue local via Ollama mediante el `Modelfile` incluido.
- Soporte de tool calling, agentes, modo thinking o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con 12-16 GB de RAM/VRAM y la cuantizacion Q4_K_M (9,82 GiB) se puede servir un chat multi-turno en local sin depender de la nube, aprovechando la activacion de solo ~3B parametros por token.
- Prototipado de agentes con Ollama: el `Modelfile` incluido permite levantar el modelo con `ollama run` y conectarlo a frameworks de agentes para pruebas de razonamiento multi-paso, siempre que se valide la calidad del merge.
- Generacion de codigo en entornos con GPU de gama media: la relacion 16B totales / 3B activos reduce el coste por token frente a un denso de 16B, lo que lo hace adecuado para autocompletado y generacion de fragmentos en IDE.
- Evaluacion comparativa de merges: util como caso de estudio para investigadores que quieran medir el impacto de adaptadores tipo Stiefel sobre un MoE base, comparando Q4_K_M y Q8_0 contra el Moonlight original.
- Servicio de texto en edge o portatil: la variante Q4_K_M cabe en portatiles con 16 GB de RAM unificada, permitiendo tareas de resumen y redaccion offline.
- Base para fine-tuning posterior: al estar en GGUF es apto para inferencia, pero el modelo base en safetensors seria el punto de partida adecuado para reentrenar; este repo sirve como referencia de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas held-out posteriores al merge no estan publicadas.

## Requisitos de hardware

- VRAM/RAM estimada: >=12-16 GB segun la model card. Q4_K_M ocupa 9,82 GiB en disco; Q8_0 ocupa 15,81 GiB.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en RTX 4090 (24 GB) con Q8_0 y en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, A10) con Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 12 GB o superiores; Q8_0 requiere ~16 GB.
- Opciones de despliegue: Ollama (via `Modelfile`), llama.cpp y cualquier runtime compatible con GGUF (por ejemplo, servidores GGUF de vLLM o TGI cuando soportan el formato).
- No se sirve de forma gratuita en HF Serverless Inference, segun la propia model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| EINSOF-II Moonlight-16B-A3B Stiefel | ~16B | ~3B | no disponible | no disponible | GGUF |
| moonshotai/Moonlight-16B-A3B-Instruct | ~16B | ~3B | no disponible | no disponible en esta ficha | safetensors (modelo base) |
| Mixtral 8x7B (referencia MoE) | ~47B | ~13B | 32k (segun su model card) | Apache 2.0 | safetensors / GGUF |
| Qwen2.5-14B (referencia densa) | ~14B | ~14B | 128k (segun su model card) | Apache 2.0 (variantes) | safetensors / GGUF |

La comparativa con Mixtral y Qwen2.5 se incluye solo como referencia de categoria; los datos de esos modelos provienen de sus respectivas model cards y no de esta busqueda. No hay datos de rendimiento de esta variante que permitan comparar calidad.

## Limitaciones y advertencias

- Nombre enganoso: el slug `kimi-16b` sugiere Kimi, pero el modelo base real es Moonlight-16B-A3B-Instruct; conviene no confundirlo con Kimi K2/K3.1.
- Sin metricas de evaluacion post-merge: no hay evidencia publicada de que el adaptador Stiefel mejore o al menos preserve el rendimiento del modelo base.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Moonlight-16B-A3B-Instruct antes de usarlo en produccion.
- Idiomas no disponibles: no se puede asumir soporte multilingue sin verificar el modelo base.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta para diseno de aplicaciones.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks no hay forma de acotarlo.
- Repositorio de investigacion independiente con 0 likes y 424 descargas: trazabilidad y mantenimiento limitados.
- Requiere 12-16 GB de RAM/VRAM; no es apto para entornos con menos memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-kimi-16b-stiefel-gguf
- Adaptador referenciado: https://huggingface.co/Polydim-Einsof/einsof2-kimi-16b-stiefel-adapter
- Modelo base: https://huggingface.co/moonshotai/Moonlight-16B-A3B-Instruct
