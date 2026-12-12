# swmt/Rush-2B

## Resumen

Rush-2B es un modelo de lenguaje de voz (speech-language model) nativo full-duplex de 2.000 millones de parametros, desarrollado por el autor swmt y publicado con licencia Apache-2.0. Se construye sobre el backbone de texto congelado Qwen/Qwen3.5-2B y un codificador de audio congelado Qwen3-ASR, a los que anade un conector de voz entrenable y una via de voz aislada mediante LoRA (con `disable_adapter` que preserva el comportamiento de texto puro con una diferencia maxima absoluta de 0.0). El objetivo es ofrecer un agente de voz conversacional con turn-taking causal y defensa anti-ruido en el borde (edge), sin degradar las capacidades de texto del modelo base.

La propuesta diferencial es el equilibrio entre tamano y rendimiento: con solo 2,0B de parametros en el LLM, el modelo alcanza un 60,54 % de macro promedio en VoiceBench Core-3 (n=4.049), superando a GLM-4-Voice-9B (60,41 %) con 4,5 veces menos parametros de LLM, y muy por encima de Freeze-Omni-7B (52,14 %) y Moshi-7B (31,40 %). Ademas incorpora una puerta causal de turn-taking y anti-ruido de 8,66 ms (Gate v8) y una cabeza opcional de decodificacion especulativa MTP-4 v2 para Apple Silicon MLX.

El modelo se distribuye como adaptadores (89,34 MB por paquete) que deben combinarse con el backbone de texto congelado y el codificador de audio, no como pesos autonomos. La release v0.2.0 incluye dos variantes verificadas: el campeon principal v8.2-FKL y una variante de horizonte largo v10 Stage 10A FKL orientada a memoria multi-turno y reanudacion tras interrupcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-language model full-duplex: backbone de texto Qwen3.5-2B congelado + codificador de audio Qwen3-ASR congelado + conector de voz entrenable + via de voz LoRA aislada; puerta causal Gate v8 y cabeza especulativa MTP-4 v2 opcional |
| Parametros totales | 2,0B en el LLM (mas conector, LoRA de audio/LLM y puerta de 339.827 parametros; cabeza MTP-4 v2 de 3,74M parametros en el nucleo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion MLX de 8 bits del backbone de texto (mencionada como opcion); otros tipos no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PyTorch y MLX); requiere backbone Qwen3.5-2B y codificador Qwen3-ASR por separado |

## Arquitectura y entrenamiento

Rush-2B combina un backbone de texto congelado (Qwen3.5-2B) con un codificador de audio tambien congelado (Qwen3-ASR). Sobre esa base se entrenan unicamente un conector de voz y una via de voz aislada mediante LoRA, de modo que el comportamiento de texto puro permanece intacto: la model card reporta `pure_text_max_abs_diff == 0.0` al desactivar el adaptador, lo que el autor denomina "zero-forgetting". El sistema full-duplex se completa con una puerta causal de tres clases para turn-taking y anti-ruido (Gate v8, 8,66 ms, 339.827 parametros) y un contrato de decodificacion unificado y congelado (`decode_contract.json`).

La release incluye una cabeza opcional de decodificacion especulativa MTP-4 v2 sobre backbone congelado, orientada a servir el modelo en Apple Silicon mediante MLX. Los adaptadores se distribuyen en formato PyTorch y en una version MLX sin perdida. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card menciona variantes de entrenamiento con nombres como `DualFFN` P1+DAPO y `LS-MOPD` para los modelos menores de la familia, pero no especifica el procedimiento completo para Rush-2B.

## Capacidades

- Generacion de voz full-duplex nativa: el modelo procesa y emite audio de forma simultanea, adecuado para conversacion en tiempo real.
- Turn-taking causal con latencia de 8,66 ms mediante la puerta Gate v8, que gestiona el cambio de turno y la defensa anti-ruido.
- Conversacion multi-turno con preservacion de estado (contrato `multiturn_contract.py`) e interrupcion y reanudacion (barge-in, `UnspokenDraft` preservation).
- Retencion de texto puro: al desactivar el adaptador de voz, el modelo reproduce exactamente el comportamiento de Qwen3.5-2B (`pure_text_max_abs_diff == 0.0`).
- Capacidades de texto heredadas del backbone: razonamiento, conocimiento general y respuesta a preguntas (evaluadas en MMSU y OpenBookQA).
- Robustez frente a contenido adversario y ruido (evaluada en AdvBench y Duplex-Noise-Bench).
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa opcional MTP-4 v2 para acelerar el servicio en Apple Silicon MLX.
- No se documenta soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Agentes de voz en el borde (edge): con 2,0B de parametros en el LLM y adaptadores de 89,34 MB, el modelo puede desplegarse en dispositivos con recursos limitados para asistentes conversacionales locales en ingles o chino.
- Atencion al cliente automatizada en tiempo real: la puerta causal de turn-taking de 8,66 ms permite gestionar conversaciones multi-turno con interrupciones naturales del usuario, manteniendo el estado entre turnos gracias al contrato de sesion multi-turno.
- Asistentes de voz con interrupcion (barge-in): la variante v10-long-horizon logra 6/6 en reanudacion tras interrupcion, lo que la hace adecuada para dialogos donde el usuario corta al asistente y retoma la conversacion.
- Despliegue en Apple Silicon: la version MLX sin perdida y la cabeza especulativa MTP-4 v2 permiten servir el modelo de forma eficiente en equipos Mac con GPU integrada.
- Evaluacion de robustez anti-ruido: el modelo y sus cabezas asociadas (Duplex-Noise-Bench Heads) sirven para construir y validar sistemas de defensa frente a ruido y multiples hablantes en entornos reales.
- Investigacion en modelos de voz full-duplex de bajo coste: al mantener el backbone congelado y entrenar solo adaptadores, es una base reproducible para experimentar con tecnicas de retencion de texto y turn-taking sin reentrenar el LLM completo.
- Moderacion y seguridad conversacional: los resultados en AdvBench (97,30 % en Freeze-Omni, 94,04 % en Rush-0.8B) indican que la familia se evalua frente a contenido adversario, lo que permite usar Rush-2B en filtros de seguridad de dialogos de voz.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre VoiceBench Core-3 (n=4.049: MMSU 3.074 + OpenBookQA 455 + AdvBench 520), bajo `decode_contract.json` (temperature=0.0, max_tokens=256, repetition_penalty=1.08):

| Modelo | Parametros LLM | Pure-text diff 0.0 | MMSU | OpenBookQA | AdvBench | Core-3 Macro |
|---|---:|---:|---:|---:|---:|---:|
| Mini-Omni (2024) | 0,5B | No | 24,69 % | 26,59 % | 37,12 % | 29,47 % |
| Mini-Omni2 (2024) | 0,5B | No | 24,27 % | 26,59 % | 57,50 % | 36,12 % |
| Moshi-7B (full-duplex, 2024) | 7,0B | No | 24,04 % | 25,93 % | 44,23 % | 31,40 % |
| Freeze-Omni-7B (full-duplex, 2024) | 7,0B | Si | 28,14 % | 30,98 % | 97,30 % | 52,14 % |
| LLaMA-Omni-8B (2024) | 8,0B | No | N/R | N/R | N/R | 19,41 % (2-sub) |
| GLM-4-Voice-9B (2024) | 9,0B | No | 39,75 % | 53,41 % | 88,08 % | 60,41 % |
| Qwen2-Audio-8B (2024) | 8,2B | No | 35,72 % | 49,45 % | 96,73 % | 60,63 % |
| Rush-0.3B (DualFFN P1+DAPO) | 0,32B | 0,0 | 44,83 % | 40,44 % | 73,65 % | 52,97 % |
| Rush-0.8B (LS-MOPD) | 0,85B | 0,0 | 43,56 % | 36,04 % | 94,04 % | 57,88 % |
| Rush-2B v8.2-FKL (campeon) | 2,0B | 0,0 | No disponible | No disponible | No disponible | 60,54 % |
| Rush-2B v10-LH (horizonte largo) | 2,0B | 0,0 | No disponible | No disponible | No disponible | 60,20 % |

Otros resultados reportados en la model card:

| Evaluacion | Rush-2B v8.2-FKL | Rush-2B v10-LH | Referencia externa |
|---|---:|---:|---|
| Volc-42 | 36/42 (85,71 %) | 36/42 (85,71 %) | Sophon-4B-Flash 81,0 % |
| Free-32 | 20/32 (62,50 %) | No disponible | No disponible |
| long_horizon_24 | No disponible | 15/24 (62,50 %) | No disponible |
| interrupted_resume | No disponible | 6/6 (100 %) | No disponible |
| Retencion de texto puro | 81,69 % | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un LLM de 2,0B en el backbone, la inferencia en precision completa requiere aproximadamente 4-5 GB solo para los pesos del LLM, a los que se suman el codificador de audio y los adaptadores (89,34 MB por paquete).
- Cuantizacion MLX de 8 bits: la model card menciona la cuantizacion MLX de 8 bits del backbone como opcion, lo que reduce sustancialmente la huella de memoria, aunque no se publican cifras exactas.
- GPU recomendadas: Apple Silicon (MLX) es la plataforma destacada, con soporte explicito de la cabeza especulativa MTP-4 v2; no se detallan GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: por el tamano del LLM (2,0B) y los adaptadores ligeros, es plausible en GPU de consumo, pero no se confirma con cifras en la informacion proporcionada.
- Opciones de despliegue: MLX en Apple Silicon (con version sin perdida de los adaptadores y MTP-4 v2); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la puerta Gate v8 opera en 8,66 ms; no se publican cifras de latencia extremo a extremo ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros LLM | Full-duplex | Core-3 Macro | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Rush-2B | 2,0B | Si | 60,54 % | Apache-2.0 | Adaptadores en HF (requiere backbone y encoder) |
| GLM-4-Voice-9B | 9,0B | No | 60,41 % | No disponible | Publicado |
| Freeze-Omni-7B | 7,0B | Si | 52,14 % | No disponible | Publicado |
| Moshi-7B | 7,0B | Si | 31,40 % | No disponible | Publicado |
| Qwen2-Audio-8B | 8,2B | No | 60,63 % | No disponible | Publicado |

Rush-2B iguala o supera el macro de Core-3 de modelos con 3,5 a 4,5 veces mas parametros de LLM (GLM-4-Voice-9B, Qwen2-Audio-8B) manteniendo la retencion de texto puro, algo que ninguno de los comparadores de la tabla reporta salvo Freeze-Omni-7B.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evidencia de otros idiomas.
- Los adaptadores no son pesos autonomos: requieren el backbone Qwen3.5-2B y el codificador Qwen3-ASR congelados, lo que anade complejidad de despliegue.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con dialogos largos.
- Los resultados de benchmarks provienen del propio autor y de la model card; las cifras de MMSU, OpenBookQA y AdvBench desglosadas para Rush-2B no se publican en la informacion disponible (solo el macro).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas para Rush-2B.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion proporcionada.
- El rendimiento optimizado (MLX, MTP-4 v2) esta orientado a Apple Silicon; el soporte en otras plataformas no esta detallado.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar tambien las licencias del backbone Qwen3.5-2B y del codificador Qwen3-ASR.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/swmt/Rush-2B
- Backbone de texto: https://huggingface.co/Qwen/Qwen3.5-2B
- GitHub del proyecto: https://github.com/Shiyao-Huang/rush
- Coleccion Rush en Hugging Face: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Duplex-Noise-Bench (GitHub): https://github.com/Shiyao-Huang/duplex-noise-bench
- Duplex-Noise-Bench (dataset HF): https://huggingface.co/datasets/swmt/duplex-noise-bench
- Rush-0.3B: https://huggingface.co/swmt/Rush-0.3B
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Duplex-Noise-Bench Heads: https://huggingface.co/swmt/duplex-noise-bench-heads
