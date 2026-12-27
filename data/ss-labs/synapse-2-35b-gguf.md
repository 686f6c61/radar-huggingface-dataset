# SS-Labs/Synapse-2-35B-GGUF

## Resumen
Synapse-2-35B-GGUF es la distribucion cuantizada en formato GGUF del modelo SS-Labs/Synapse-2-35B, publicado por SS Labs. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de Qwen/Qwen4-35B-A3B mediante una tecnica que el autor denomina "surgical expert upcycling", es decir, reemplazo quirurgico de pesos de expertos sobre la base de Qwen4. El repositorio contiene un unico archivo consolidado Q4_K_M de 36,1 GB (33,6 GiB) con 5,12 bits por peso (BPW) y 912 tensores.

El modelo resuelve el problema de ejecutar localmente un MoE de gran tamano en Ollama, LM Studio y llama.cpp sin necesidad de infraestructura de servidor. La relevancia actual radica en que los pesos GGUF contienen los pesos fusionados "planos" del experto Qwen4Moe, pero no la logica propietaria del autor (el router dinamico de entropia ni el runtime de atencion O(1) de 26,25 MB), lo que el propio autor declara honestamente en la model card. Por tanto, el rendimiento de este GGUF es inferior al del checkpoint completo SS-Labs/Synapse-2-35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (Qwen4Moe; pesos fusionados planos derivados de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se especifica de forma explicita; el modelo base se denomina Qwen4-35B-A3B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server con `-c 32768`); no disponible como limite maximo oficial |
| Tipos de cuantizacion | Q4_K_M unicamente (5,12 BPW, 912 tensores, 36,1 GB / 33,6 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico archivo consolidado); el modelo base tambien se exporta a formato vLLM mediante script |

## Arquitectura y entrenamiento
El modelo es un Mixture of Experts basado en la arquitectura Qwen4Moe de Alibaba, concretamente sobre el checkpoint Qwen/Qwen4-35B-A3B. Los pesos GGUF corresponden a los "plain merged Qwen4Moe surgical expert weights" del modelo SS-Labs/Synapse-2-35B, es decir, pesos de expertos fusionados en la arquitectura estandar de Qwen4 en lugar de la variante propietaria del autor. El checkpoint completo de Synapse-2 incorpora un router dinamico de entropia y un runtime de atencion de estado O(1) de 26,25 MB, que no se incluyen en este GGUF y que ningun runtime estandar (Ollama, LM Studio, llama.cpp) ejecuta: estos usan la cache KV O(T) estandar de Qwen4.

El autor no publica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El modelo se ejecuta por defecto con `enable_thinking=False` (0 etiquetas think) y recomienda `effort="off"` en la plantilla de chat Qwen4 ChatML. Segun la model card, todo el codigo de entrenamiento, calibracion y runtime O(1) es propietario de SS Labs, aunque los pesos publicados se liberan bajo Apache 2.0. Notese que el modelo base declarado en etiquetas es `qwen4` y el modelo base de referencia es Qwen/Qwen4-35B-A3B.

## Capacidades
- Generacion de texto conversacional con plantilla ChatML de Qwen4.
- Razonamiento y resolucion de problemas matematicos: el checkpoint completo gated alcanza 93,60% en MATH-500 (500 problemas); no hay dato equivalente para los pesos planos de este GGUF.
- Generacion de codigo: 87,80% en HumanEval (144/164) con los pesos planos de este GGUF.
- Razonamiento cientifico de nivel posgrado: el checkpoint completo gated alcanza 70,71% en GPQA Diamond (140/198); pendiente para los pesos planos.
- Modo "thinking" desactivado por defecto (`enable_thinking=False`); puede activarse mediante `effort` en la plantilla de chat.
- Compatibilidad con endpoints OpenAI (tag `endpoints_compatible`) y con los principales runtimes de inferencia local (Ollama, LM Studio, llama.cpp).
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible. Cualquier afirmacion al respecto queda como "no disponible".
- Capacidades multilingues: no disponibles.

## Casos de uso
- Asistente de programacion local: el GGUF puede cargarse en LM Studio o llama-server y usarse para autocompletado y resolucion de problemas de codigo, respaldado por el 87,80% en HumanEval de los pesos planos; el despliegue en estacion de trabajo con GPU de 24 GB y 32 GB de RAM del sistema es viable con `-ot per_layer_token_embd=CPU`.
- Generacion de codigo en pipelines locales: llama-server expone una API compatible con OpenAI (`--port 8080`) que puede conectarse a scripts de evaluacion o integracion continua sin depender de servicios en la nube.
- Prototipado conversacional con contexto largo: el servidor de llama.cpp se configura con `-c 32768` y cuantizacion de cache KV q8_0, lo que permite conversaciones multi-turno con hasta 32K tokens en hardware de consumo.
- Experimentacion con MoE en local: investigadores pueden estudiar el comportamiento de pesos fusionados de un MoE de 56,4B parametros lotes en una sola GPU de 24 GB aislando los tensores grandes en CPU mediante el parametro `-ot per_layer_token_embd=CPU`, sin necesidad de clúster.
- Comparacion de rendimiento frente al checkpoint gated: el autor publica el trace `plain_merged_humaneval164.jsonl` sin etiquetas think, util para delimitar la ganancia del runtime propietario O(1) frente a la cache KV O(T) estandar.
- Inferencia en Apple Silicon: el archivo unico de 33,6 GiB encaja en Mac con 48 GB o mas de RAM unificada, por lo que se puede usar como asistente offline en un portatil de gama alta.
- Aplicaciones de chat sin modo razonamiento: el `effort="off"` en la plantilla mantiene 0 etiquetas think, lo que minimiza latencia en tareas de respuesta directa (el autor reporta 25,1 tok/s en CPU y 69,8 tok/s de prompt).

## Benchmarks y rendimiento

| Benchmark | Pesos planos fusionados (este GGUF / vLLM) | Checkpoint completo gated O(1) (SS-Labs/Synapse-2-35B) |
|---|---|---|
| openai/openai_humaneval (164) | 87,80% (144/164) | 92,07% (151/164, +4,27 pp por el runtime gated) |
| Idavidrein/gpqa Diamond (198) | pendiente de ejecucion rapida en vLLM | 70,71% (140/198) |
| HuggingFaceH4/MATH-500 (500) | pendiente de ejecucion rapida en vLLM | 93,60% (468/500) |

Notas del autor: en `transformers` con Qwen4 estandar y batching eager (bs=32), GPQA provoco un OOM de 29,39 GiB dentro del indexador de atencion QSA de Qwen4 (`modeling_qwen4_moe.py:1359`), lo que ilustra la inflacion de memoria O(T) que el runtime O(1) de Synapse-2 pretende evitar. El trace raw de HumanEval-164 con pesos planos esta en `plain_merged_humaneval164.jsonl` con 0 etiquetas think y `temp=0`.

## Requisitos de hardware
- Tamano en disco: 36,1 GB (33,6 GiB) para el archivo unico Q4_K_M.
- VRAM y RAM recomendada por el autor: 48 GB o mas de RAM unificada en Mac; alternativamente 24 GB o mas de GPU mas 32 GB de RAM del sistema descargando los tensores grandes a CPU con `-ot per_layer_token_embd=CPU`.
- Cabe en GPU de consumo tipo RTX 4090 de 24 GB si se combina con 32 GB de RAM del sistema y se descarga `per_layer_token_embd` a CPU; no cabe entera en una GPU consumer por si sola.
- Opciones de despliegue verificadas: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/SS-Labs/Synapse-2-35B-GGUF:Q4_K_M` o con Modelfile incluido) y LM Studio. vLLM se puede usar aplicando el parche local con `quickstart.py` sobre `Qwen/Qwen4-35B-A3B` y la imagen `vllm/vllm-openai:qwen4`.
- Rendimiento medido por el autor: 25,1 tok/s en CPU y 69,8 tok/s de procesamiento de prompt en llama.cpp.
- Opciones de cuantizacion: solo Q4_K_M publicado; no se ofrecen Q8_0, Q5_K_M ni IQ variantes.
- Cache KV: soporte de cuantizacion `-ctk q8_0 -ctv q8_0` en llama-server para el contexto de 32.768 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SS-Labs/Synapse-2-35B-GGUF (este) | 56,4B totales (MoE) | 32.768 tokens (ejemplo) | Apache 2.0 | Hugging Face, Ollama, LM Studio, llama.cpp | Pesos planos fusionados, Q4_K_M unico, 87,80% HumanEval |
| SS-Labs/Synapse-2-35B | 56,4B totales (MoE) | no disponible | Apache 2.0 (pesos); runtime propietario | Hugging Face; servidor Docker OpenAI-compatible cerrado | Incluye router dinamico y runtime O(1); 92,07% HumanEval, 70,71% GPQA, 93,60% MATH-500 |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (MoE, segun nombre) | no disponible | no disponible en la informacion | Hugging Face | Modelo base oficial de Alibaba sobre el que se construye Synapse-2; sin metricas en la informacion |

## Limitaciones y advertencias
- Los pesos GGUF contienen unicamente los pesos fusionados planos: el router dinamico de entropia y el runtime de atencion O(1) de 26,25 MB no estan incluidos ni son ejecutables con Ollama, LM Studio o llama.cpp. Hay una brecha documentada de 4,27 puntos porcentuales en HumanEval respecto al checkpoint completo.
- El runtime propietario que ofrece el rendimiento completo (servidor Docker OpenAI-compatible `synapse-2-35b-o1`) es de codigo cerrado; si se requiere O(1) real hay que aceptar una dependencia de un componente cerrado.
- La model card no publica datos de sesgos, composicion del dataset ni proceso de alineacion (RLHF/DPO); no se pueden evaluar riesgos de sesgo ni de alucinacion con evidencia.
- No hay informacion sobre idiomas soportados; la cobertura multilingue es desconocida.
- El modo thinking viene desactivado por defecto (`enable_thinking=False`); activarlo puede alterar el formato y aumentar el consumo de tokens.
- En Qwen4 estandar con batching eager (bs=32), GPQA provoca un OOM de 29,39 GiB dentro del indexador QSA; el entrenamiento y la calibracion no estan documentados, por lo que no se puede garantizar estabilidad en cargas de alta concurrencia.
- La licencia Apache 2.0 cubre los pesos publicados; el codigo de entrenamiento y runtime sigue siendo propietario de SS Labs, lo que limita su republicacion o auditoria.
- Solo existe una cuantizacion (Q4_K_M): no hay variantes de mayor precision ni de menor tamano, lo que restringe el ajuste a hardware.
- El modelo depende de la arquitectura Qwen4Moe y de Qwen/Qwen4-35B-A3B; su evolucion esta ligada a la de esos componentes de Alibaba.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SS-Labs/Synapse-2-35B-GGUF
- Checkpoint completo: https://huggingface.co/SS-Labs/Synapse-2-35B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de exportacion a vLLM: https://huggingface.co/SS-Labs/Synapse-2-35B/blob/main/quickstart.py
- Trace de HumanEval-164 con pesos planos: `plain_merged_humaneval164.jsonl` (referenciado en la model card del repositorio Synapse-2-35B-GGUF)
