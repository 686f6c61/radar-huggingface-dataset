# Rumilhz0/Chime-G-1.7B

## Resumen

Chime-G-1.7B es un modelo de reranking y "puerta de memoria" (memory gate) para agentes, desarrollado por Rumilhz0 como parte de la serie Chime (junto a Chime-S-0.3B) para el sistema Chimera Memory. Deriva de Qwen/Qwen3-1.7B (Apache-2.0) mediante un ajuste fino con LoRA en BF16 más una cabeza Set-Transformer denominada LBNL-v2, todo empaquetado en un único `.safetensors` de 219 MB con arquitectura Qwen3 unificada.

Resuelve un problema concreto en pipelines de agentes: decidir qué documentos de la memoria del agente son relevantes para el contexto actual (reranking y enrutado "spinal"), con un sesgo claro hacia el despliegue local en hardware modesto. El autor lo posiciona en un "Tier 2" de 6 GB de VRAM para portátiles, con cuantización 4-bit NF4 que reduce la huella a 1,85 GB y latencias medidas de 257 ms típicas y 749-827 ms de mediana para 28 documentos.

Su relevancia ahora es la de un reranker ligero, de licencia permisiva y con benchmarks ciegos publicados por el autor (ROC-AUC 0,9162 en el conjunto ciego), pensado para integrarse en flujos de memoria de agentes sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (1.7B) con cabeza Set-Transformer LBNL-v2, ajuste fino LoRA en BF16 |
| Parametros totales | 1.7B (modelo base Qwen3-1.7B); empaquetado de 219 MB en safetensors con LoRA + cabeza |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos base/LoRA) y 4-bit NF4 (requiere bitsandbytes >= 0.45.0) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (0,2 GB de repositorio; 219 MB de pesos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y se adapta mediante LoRA en BF16 acoplado a una cabeza Set-Transformer denominada LBNL-v2, que procesa conjuntos de documentos para producir puntuaciones de relevancia. El paquete resultante mantiene la arquitectura unificada Qwen3-1.7B y se distribuye como safetensors limpios; el autor indica que soporta "stream-merge" local de 12 segundos mediante su CLI `chime-merge`.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. El autor declara que los pesos se distribuyen sin registros privados ni datasets propietarios. La pieza tecnica diferenciadora es la cabeza de conjunto (Set-Transformer) orientada a reranking y a la funcion de "memory gate" dentro de Chimera Memory, compatible con un modelo complementario de enrutado (Chime-S-0.3B).

## Capacidades

- Reranking de texto (`pipeline_tag: text-ranking`): puntua un conjunto de documentos frente a una consulta o contexto.
- Puerta de memoria para agentes ("memory gate"): decide qué fragmentos de la memoria del agente entran en el contexto activo.
- Enrutado "spinal" en combinacion con Chime-S-0.3B dentro del servidor `chime-server`.
- Procesamiento por lotes de conjuntos de documentos (el benchmark informa de 28 documentos por consulta y de evaluaciones de 10 documentos en CPU).
- Manejo de cambios de tema (Topic-Switch) y resolucion de correferencias (Coref), segun los benchmarks del autor.
- Soporte multilingue limitado a chino e ingles.
- No se documentan capacidades de tool calling, generacion de codigo, vision ni modo de razonamiento explicito.

## Casos de uso

- Reranking en RAG local: ordenar los fragmentos recuperados de una base vectorial antes de construir el prompt, usando las puntuaciones del modelo para quedarse con los N mejores. Su latencia de 257 ms tipicos lo hace viable en linea.
- Gestion de memoria de agentes conversacionales: actuar como puerta que decide qué recuerdos recuperados se incorporan al contexto en cada turno, usando la metrica de Topic-Switch (0,9935) para evitar arrastrar informacion de temas anteriores.
- Asistentes en portatiles con GPU de 6-8 GB: ejecucion con cuantizacion NF4 (1,85 GB de huella) para equipos sin acceso a APIs en la nube.
- Resolucion de correferencias en historiales de conversacion: el rendimiento en Coref (0,9190) permite puntuar pasajes que dependen de referencias previas antes de pasarlos a un modelo generador mayor.
- Enrutado de consultas en un sistema multiagente: combinado con Chime-S-0.3B como modelo "spinal", distribuir solicitudes hacia el subagente o herramienta adecuada.
- Filtrado previo en corpus documentales bilingues chino-ingles: descartar documentos irrelevantes antes de enviarlos a modelos de mayor coste, reduciendo tokens de entrada.
- Deteccion de ruido en memoria a largo plazo: el dato de "Hard-split @Rec80% FP = 136" indica que el autor mide el numero de falsos positivos a un 80 % de recall, util para calibrar umbrales en produccion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (benchmark ciego):

| Metrica | Valor |
|---|---|
| Blind ROC-AUC | 0.9162 |
| Blind ROC-AUC (1P) | 0.9140 |
| Hard-split @Rec80% FP | 136 |
| Topic-Switch | 0.9935 |
| Coref | 0.9190 |
| Latencia p50 (28 documentos) | 749-827 ms |
| Latencia tipica | 257 ms |
| Latencia p95 | 9.36 s |
| CPU x86, 10 documentos | 16.9-30.2 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible. No hay comparacion con modelos de terceros en la model card.

## Requisitos de hardware

- VRAM: 6 GB como minimo recomendado (el autor lo clasifica como "Tier 2 - 6 GB Laptop GPU Daily Driver").
- Huella de memoria: 1,85 GB con 4-bit NF4 fusionado; en BF16 el paquete de pesos es de 219 MB más el modelo base.
- GPU recomendadas: no se especifican modelos concretos; el rango objetivo son GPU de portatil o de escritorio con 6-8 GB de VRAM (por ejemplo, clase RTX 3060/4060 Laptop).
- Consumer GPU: si, cabe en GPU de 6 GB con cuantizacion NF4; requiere `bitsandbytes>=0.45.0`.
- CPU pura: viable pero lenta; 16,9-30,2 s para 10 documentos en x86, por lo que el autor recomienda GPU.
- Despliegue: repositorio `chime-models` con los comandos `chime-merge` y `chime-server` (puerto por defecto 18474); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 749-827 ms para 28 documentos, 257 ms tipicos y p95 de 9,36 s. El throughput no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chime-G-1.7B | 1.7B | No disponible | Reranking / memory gate | Apache 2.0 | Hugging Face (Rumilhz0) |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en la informacion | Generacion de texto | Apache 2.0 | Hugging Face (Qwen) |
| Chime-S-0.3B | 0.3B | No disponible | Enrutado "spinal" (complementario) | Apache 2.0 | Hugging Face (Rumilhz0) |

No se dispone en la informacion proporcionada de datos de otros rerankers (por ejemplo, familia BGE o cross-encoders de tamano similar) para una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Alucinacion: es un modelo de ranking, no generativo en su uso previsto; el riesgo se traslada a la calidad de los umbrales de puntuacion, no a la generacion de texto.
- Calibracion de umbrales: el dato de 136 falsos positivos a 80 % de recall en el split dificil indica que un umbral agresivo puede introducir ruido en la memoria del agente; requiere calibracion por caso de uso.
- Latencia en cola: el p95 de 9,36 s es muy superior a la mediana, lo que puede afectar a despliegues con requisitos estrictos de tiempo real.
- Dependencia de ecosistema: el flujo documentado depende del repositorio `chime-models` y de `bitsandbytes` para NF4; no hay soporte declarado en motores de inferencia estandar.
- Estado del proyecto: 0 descargas y 1 "like" en el momento de la consulta, creado y actualizado el mismo dia; es un modelo recien publicado, sin validacion independiente.
- Licencia: Apache 2.0 permite uso comercial, pero el autor aclara que es un derivado comunitario no afiliado ni respaldado por Qwen Team / Alibaba Cloud.
- Datos ausentes: no se publican detalles de dataset de entrenamiento, longitud de contexto ni evaluaciones con benchmarks estandar, lo que limita la comparabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumilhz0/Chime-G-1.7B
- Repositorio Chime Models: https://github.com/rumilhz/chime-models
- Coleccion Chime Series: https://huggingface.co/collections/Rumilhz0/chime-series-chime-g-and-chime-s-6b3726754f7d48cd927f26da
- Proyecto Chimera Memory: https://github.com/rumilhz/chimera-memory
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
