# PaoAI/Qwen4-35B-A3B-PaoAI-STRIX-GGUF

## Resumen

Qwen4-35B-A3B-PaoAI-STRIX-GGUF es una cuantizacion comunitaria del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen. El modelo base combina una arquitectura MoE con capacidades multimodales de vision (image-text-to-text), una ventana de contexto nativa de 1.048.576 tokens y decodificacion especulativa multi-token (MTP). PaoAI publica esta version optimizada especificamente para el hardware AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151), con un motor de inferencia propio basado en llama.cpp.

El paquete se distribuye en cuatro niveles de cuantizacion del tronco (Q4, Q5, Q6 y Q8, todos etiquetados 1.0) junto con dos shards de embeddings compartidos (PLE) en Q8_0 e IQ4_NL, lo que permite ajustar el consumo de memoria entre 32 GB y 128 GB de RAM unificada. Incluye ademas un proyector multimodal F16 para vision. La relevancia actual radica en que demuestra que un MoE con contexto de un millon de tokens puede ejecutarse en un mini-PC con memoria unificada, alcanzando velocidades de lectura superiores a 2.000 t/s y de escritura de entre 60 y 160 t/s segun la carga.

El modelo conserva la licencia Apache 2.0 del modelo base y esta pensado para despliegues conversacionales, generacion de codigo, edicion de codigo y tareas de razonamiento con contexto muy largo. No esta afiliado al equipo Qwen y el codigo del motor de inferencia utilizado permanece privado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GQA (8 cabezas), vision multimodal y decodificacion especulativa MTP |
| Parametros totales | 20.480.458.752 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q4-1.0, Q5-1.0, Q6-1.0, Q8-1.0 (tronco); PLE en Q8_0 e IQ4_NL; proyector vision F16 |
| Idiomas soportados | en (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con atencion de tipo grouped-query (GQA=8) y soporte nativo de contexto de 1.048.576 tokens. Incluye una torre de vision que permite entrada image-text-to-text y un mecanismo de decodificacion especulativa multi-token (MTP) con lista de borradores de 65K, que segun el autor mantiene cero deriva del sampler (0.000000) en modo sin perdida. La cuantizacion comunitaria emplea tecnicas de imatrix y separa los embeddings por capa (PLE, per-layer embedding) en shards independientes para reducir el pico de memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La model card del autor se centra en el proceso de cuantizacion, el motor de inferencia y las mediciones de rendimiento, no en el entrenamiento. La innovacion principal de esta ficha es el motor `paoai-engine:2.1.0`, que acelera la lectura de contexto largo entre 1,97x y 5,40x frente a llama.cpp estandar y desbloquea contextos de 512K y 1M que en la version estandar agotan el tiempo de espera.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) segun los benchmarks de carga "Think" reportados.
- Generacion y edicion de codigo, con velocidades de escritura de hasta 127-161 t/s en tareas de edicion.
- Vision multimodal (image-text-to-text) mediante el proyector `mmproj-F16.gguf`.
- Decodificacion especulativa MTP sin perdida de calidad.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de agentes y tool calling: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir un proyecto entero y responder preguntas sobre arquitectura, dependencias o deuda tecnica sin trocear el codigo.
- Edicion de codigo asistida en local: las velocidades de 127-161 t/s en tareas de edicion permiten iteraciones rapidas sobre parches y refactorizaciones en un mini-PC Strix Halo.
- Asistente conversacional de contexto largo: gestion de conversaciones multi-turno con historiales extensos (documentacion, transcripciones) sin perder informacion previa.
- Procesamiento de documentos extensos con vision: extraccion y resumen de informacion a partir de imagenes y texto combinados mediante el proyector multimodal.
- Razonamiento sobre grandes volumenes de datos: tareas de "needle in a haystack" verificadas hasta 1M de tokens, utiles para auditoria de contratos o informes.
- Despliegue en hardware de consumo: ejecucion en equipos de 32, 64 o 128 GB de memoria unificada (Strix Halo) sin GPU dedicada, con paquetes de 35,30 GB a 60,02 GB.
- Generacion de codigo en pipelines locales: integracion en flujos de CI/CD autoalojados donde no se permite enviar codigo a la nube.

## Benchmarks y rendimiento

Datos medidos por el autor en Strix Halo de 128 GB (gfx1151, KV en F16, `-b 8192 -ub 8192`, MTP n_max=2), en t/s (pp / tg):

| Contexto | Stock llama.cpp | PaoAI engine-35b | Aceleracion pp | Aceleracion tg |
|---|---:|---:|---:|---:|
| 8K (prosa) | 1.162,2 / 51,8 | 2.290,9 / 74,1 | 1,97x | 1,43x |
| 64K | 836,5 / 37,6 | 2.286,1 / 68,8 | 2,73x | 1,83x |
| 256K | 383,7 / 18,4 | 2.071,9 / 68,3 | 5,40x | 3,71x |
| 512K | timeout (>1.800 s) | 1.806,3 / 58,6 | desbloqueado | desbloqueado |
| 1M | timeout (>1.800 s) | 1.550,4 / 46,9 | desbloqueado | desbloqueado |

Calidad de cuantizacion frente a BF16 (KLD a 4x4096 y coincidencia Top-1):

| Tier | KLD vs BF16 | Top-1 |
|---|---:|---:|
| Q4-1.0 + PLE-Q8_0 | 0,040448 | 91,88% |
| Q4-1.0 + PLE-IQ4_NL | 0,042246 | 92,07% |
| Q5-1.0 | 0,028603 | 93,28% |
| Q6-1.0 | 0,021374 | 94,06% |
| Q8-1.0 | 0,019371 | 94,46% |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 35,30 GB (Q4 + PLE-IQ4_NL) para equipos de 32 GB; 45,54 GB (Q4 + PLE-Q8_0) para 64 GB; hasta 60,02 GB (Q8 + PLE-Q8_0) para 128 GB.
- Hardware objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con memoria unificada de 32, 64 o 128 GB.
- GPU dedicadas: no se reportan mediciones en A100, H100 ni RTX 4090; el motor esta optimizado para gfx1151.
- Cabe en hardware de consumo con memoria unificada; no se confirma compatibilidad con GPU de consumo discretas.
- Despliegue: llama.cpp y el motor `ghcr.io/guevae2/paoai-engine:2.1.0` (contenedor). No se mencionan vLLM, Ollama ni TGI.
- Rendimiento: lectura de 1.550-2.365 t/s y escritura de 43,7-161,7 t/s segun contexto y carga; a 1M de tokens mantiene 1.550,4 pp / 46,9 tg.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 20,48B (MoE) | 1.048.576 | Apache 2.0 | Hugging Face |
| PaoAI STRIX Q4-1.0 | 20,48B (MoE) | 1.048.576 | Apache 2.0 | Hugging Face (GGUF) |
| PaoAI STRIX Q8-1.0 | 20,48B (MoE) | 1.048.576 | Apache 2.0 | Hugging Face (GGUF) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- El motor de inferencia `paoai-engine` tiene codigo fuente privado, lo que limita la auditabilidad y la portabilidad.
- Las mediciones estan tomadas exclusivamente en AMD Strix Halo (gfx1151); no hay datos para NVIDIA, Apple Silicon ni otras plataformas.
- Los numeros de rendimiento provienen del autor del modelo y no han sido replicados de forma independiente.
- La cuantizacion Q4 pierde aproximadamente un 8% de coincidencia Top-1 frente a BF16; para tareas sensibles a la precision conviene usar Q6 o Q8.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- El modelo no esta afiliado al equipo Qwen; la calidad de la cuantizacion es responsabilidad del autor comunitario.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/PaoAI/Qwen4-35B-A3B-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia (contenedor): ghcr.io/guevae2/paoai-engine:2.1.0 (sin URL publica en la informacion disponible)
- Paper, blog o demo: no disponible
