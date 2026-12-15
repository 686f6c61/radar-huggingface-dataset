# openeurollm/prelude-v0.1

## Resumen

OpenEuroLLM Prelude v0.1 es un modelo de lenguaje de 9.093.567.488 parametros (aproximadamente 9B) desarrollado por el proyecto OpenEuroLLM, publicado en Hugging Face con licencia Apache 2.0. Se trata de un ajuste supervisado (SFT) sobre el modelo base `openeurollm/prelude-anneal300b-256k-rope20m-cont`, orientado a generacion de texto multilingue en 35 lenguas de publicacion del proyecto (34 lenguas europeas no inglesas mas ingles).

El modelo emplea la arquitectura `Qwen3ForCausalLM` con una ventana de contexto nativa de 262.144 tokens (`rope_theta = 20.000.000`) y soporta modos de razonamiento duales mediante etiquetas think (activables o desactivables). Su relevancia radica en cubrir un hueco poco atendido: modelos abiertos con contexto muy largo y cobertura amplia de lenguas europeas de menor recursos, con un proceso de post-entrenamiento documentado y reproducible (datasets materializados, scripts de mezcla y configuraciones publicadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `Qwen3ForCausalLM` (decoder-only) |
| Parametros totales | 9.093.567.488 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativo, `rope_theta = 20.000.000`) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | 35 lenguas de publicacion OpenEuroLLM (34 lenguas europeas no inglesas + ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 para modelos causales, con atencion RoPE configurada con `rope_theta = 20.000.000` para soportar la ventana de 262.144 tokens. El entrenamiento se estructura en dos fases documentadas en la model card:

- **Fase 1 (SFT trunk):** 5.572 pasos a 65k de longitud, sobre el dataset `OpenEuroLLM/prelude-v0.1-phase-1` (8.089.478 filas SFT, 21,87B tokens) mezclado con un 5,20% (1,20B tokens) de replay de prosa EU-34 procedente de `HuggingFaceFW/finepdfs`.
- **Fase 2 (cooldowns especializados y mezcla lineal):** tres especialistas independientes combinados con pesos 0,55 / 0,25 / 0,20: `S2-2s-Safe` (545 pasos a 32k), `S2-4 Short-Think` (532 pasos a 32k) y `S2-LC-Specialist` (242 pasos a 65k). La fusion se realiza con el script `merge_s2_trio_safe_bf16.sbatch`.

No se documenta en la informacion disponible el uso de RLHF o DPO; el proceso descrito es exclusivamente SFT seguido de mezcla de pesos. Tampoco se detalla la composicion exacta del dataset de Fase 1 ni el numero total de tokens de pre-entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multilingue en 35 lenguas (34 europeas no inglesas + ingles).
- Razonamiento con modos duales: activacion o desactivacion mediante etiquetas think (`/think` y `/no_think`), lo que permite alternar entre respuestas directas y cadenas de razonamiento extendidas.
- Contexto largo nativo de 262.144 tokens, adecuado para documentos extensos, repositorios de codigo y conversaciones multi-turno largas.
- Especializacion en seguridad (`S2-2s-Safe`), razonamiento corto (`S2-4 Short-Think`) y contexto largo (`S2-LC-Specialist`) integradas en un unico checkpoint mediante mezcla de pesos.
- Compatible con `text-generation-inference` y endpoints compatibles (segun los tags del repositorio).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- **Atencion al cliente multilingue en Europa:** el modelo cubre 34 lenguas europeas no inglesas, lo que permite desplegar un unico checkpoint para soporte en mercados como Polonia, Grecia, Paises Bajos o los paises nordicos sin modelos por idioma, con conversaciones multi-turno de hasta 262.144 tokens de contexto.
- **Procesamiento de documentos legales o administrativos largos:** la ventana de 262.144 tokens permite analizar contratos, expedientes o normativa europea completa en una sola pasada, resumiendo o respondiendo preguntas sobre el documento sin truncamiento.
- **Analisis de repositorios de codigo:** con contexto de 262k tokens se pueden cargar modulos completos o multiples ficheros para tareas de revision, explicacion o generacion de documentacion tecnica.
- **Razonamiento con control de coste:** el modo `/no_think` permite respuestas rapidas en tareas simples y el modo `/think` activa cadenas de razonamiento para problemas complejos, ajustando latencia y calidad segun el caso.
- **Generacion de contenido editorial en lenguas minoritarias:** util para redaccion, traduccion asistida o resumen en lenguas europeas con menos cobertura en modelos comerciales, gracias a la mezcla de datos EU-34 con replay de `finepdfs`.
- **Investigacion reproducible en post-entrenamiento:** el proyecto publica datasets materializados, scripts de mezcla y configuraciones SFT, lo que permite reproducir o adaptar el pipeline de SFT y mezcla de especialistas a otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM para inferencia en BF16:** aproximadamente 18,2 GB de pesos (tamano del repo) mas overhead de activaciones y cache KV; se estima un minimo de 20-24 GB de VRAM para inferencia con contexto moderado.
- **Contexto largo:** con 262.144 tokens la cache KV crece de forma significativa; se recomienda GPU con 80 GB (A100, H100) o tecnicas de cuantizacion/offloading para aprovechar la ventana completa.
- **GPU consumer:** en BF16 cabe en RTX 4090 (24 GB) con contexto limitado; con cuantizacion a 8 bits o 4 bits (no documentada oficialmente) cabria en GPUs de 12-16 GB como RTX 3090 o RTX 4080.
- **Opciones de despliegue:** transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan integraciones oficiales con vLLM, llama.cpp u Ollama.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OpenEuroLLM Prelude v0.1 | ~9B | 262.144 | Apache 2.0 | 35 lenguas europeas, modos think/no_think, SFT + mezcla |
| Qwen3-8B | ~8B | 32.768 (extensible) | Apache 2.0 | Arquitectura base similar (`Qwen3ForCausalLM`), cobertura multilingue amplia pero no centrada en lenguas europeas |
| Gemma 2 9B | ~9B | 8.192 | Gemma Terms | Multilingue, contexto corto comparado con Prelude |
| Llama 3.1 8B | ~8B | 131.072 | Llama 3.1 Community | Contexto largo, licencia con restricciones de uso |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a modelos comparables no esta verificado.
- El modelo es un SFT sobre un modelo base; no se documenta alineacion adicional (RLHF/DPO), lo que puede implicar mayor riesgo de respuestas no deseadas o alucinaciones en comparacion con modelos alineados.
- La cobertura de 35 lenguas no garantiza calidad uniforme; las lenguas con menos datos en el dataset de SFT pueden rendir peor.
- La ventana de 262.144 tokens es nativa, pero el coste computacional y de memoria de la cache KV en contextos muy largos puede ser prohibitivo en hardware consumer.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base y los datasets asociados pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente o poco validado por la comunidad.
- No se documentan capacidades de tool calling, vision ni audio; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/openeurollm/prelude-v0.1
- Modelo base: https://huggingface.co/openeurollm/prelude-anneal300b-256k-rope20m-cont
- Dataset Fase 1: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-1
- Dataset Fase 2 S2-2s-Safe: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-2-S2-2s-safe
- Dataset Fase 2 S2-4 Short-Think: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-2-S2-4-short-think
- Dataset Fase 2 S2-LC-Specialist: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-2-S2-LC-specialist
- Repositorio post-training-hub: https://github.com/OpenEuroLLM/post-training-hub
- Informe tecnico (handoff): https://github.com/OpenEuroLLM/post-training-hub/blob/main/docs/prelude-v0.1-tech-report-handoff.md
- Script de materializacion de datasets: https://github.com/OpenEuroLLM/post-training-hub/blob/main/scripts/release/materialize_prelude_v01_datasets.py
- Script de mezcla: https://github.com/OpenEuroLLM/post-training-hub/blob/main/scripts/stage2/merge_s2_trio_safe_bf16.sbatch
- Configuraciones SFT: https://github.com/OpenEuroLLM/post-training-hub/blob/main/configs/sft-v3/
- Script de replay finepdfs EU35: https://github.com/OpenEuroLLM/post-training-hub/blob/main/scripts/clean/prepare_finepdfs_eu35_replay.py
