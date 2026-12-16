# openeurollm/prelude-sft-v0.1

## Resumen

OpenEuroLLM Prelude SFT v0.1 es un modelo de lenguaje de 9.093.567.488 parámetros (aproximadamente 9B) publicado por el proyecto OpenEuroLLM. Se trata de un ajuste supervisado (SFT) del modelo base `openeurollm/prelude-anneal300b-256k-rope20m-cont`, orientado a generación de texto multilingüe con soporte para 35 idiomas de publicación de OpenEuroLLM (34 idiomas europeos no ingleses más inglés) y una ventana de contexto nativa de 262.144 tokens.

El modelo emplea la arquitectura `Qwen3ForCausalLM` con `rope_theta = 20.000.000` y un vocabulario de 262.145 entradas (262.144 piezas SentencePiece más un slot de padding). Incorpora dos modos de razonamiento seleccionables mediante etiquetas think (`/think` y `/no_think`), lo que permite alternar entre respuestas directas y cadenas de razonamiento extendidas según la tarea.

Su relevancia radica en que es una de las primeras releases del proyecto OpenEuroLLM con licencia Apache 2.0, foco explícito en lenguas europeas y un contexto de 256K tokens, lo que lo posiciona como alternativa abierta para aplicaciones multilingües europeas que requieren procesamiento de documentos largos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parámetros totales | 9.093.567.488 (~9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativa), rope_theta = 20.000.000 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 35 (34 lenguas europeas no inglesas + inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo `Qwen3ForCausalLM` con un vocabulario de 262.145 tokens (262.144 piezas SentencePiece más un slot de padding) y `rope_theta = 20.000.000`, lo que habilita la ventana de contexto de 262.144 tokens. El entrenamiento se estructuró en dos fases.

La fase 1 (Stage-1 SFT Trunk) consistió en 5.572 pasos a 65k de contexto, con 23.070 millones de tokens almacenados. El corpus SFT materializado representó el 94,80% (21.870 millones de tokens, 8.089.478 filas) y se complementó con un 5,20% (1.200 millones de tokens, 378.875 filas) de replay de prosa `FinePDFs` en los 34 idiomas europeos no ingleses, con aproximadamente 35 millones de tokens por idioma y pares de continuación de documento de entre 2.000 y 16.000 tokens. Este replay se incluyó para preservar la fluidez nativa en prosa europea durante un SFT mayoritariamente en inglés orientado al modo think.

La fase 2 aplicó tres cooldowns especialistas independientes seguidos de un merge lineal con pesos 0,55 / 0,25 / 0,20: `S2-2s-Safe` (55%, 545 pasos a 32k), `S2-4 Short-Think` (25%, 532 pasos a 32k) y `S2-LC-Specialist` (20%, 242 pasos a 65k). El replay de FinePDFs se descartó por completo (0%) en esta fase. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en 35 idiomas (34 lenguas europeas no inglesas más inglés).
- Razonamiento con dos modos conmutables mediante etiquetas think: `/think` para cadenas de razonamiento extendidas y `/no_think` para respuestas directas.
- Conversación multi-turno (tag `conversational`).
- Procesamiento de contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y tareas de recuperación sobre corpus grandes.
- Capacidad multilingüe nativa con especial énfasis en lenguas europeas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo think facilita cadenas de razonamiento.
- Capacidades de visión o audio: no disponibles (pipeline text-generation).

## Casos de uso

- Atención al cliente multilingüe en Europa: el modelo puede gestionar conversaciones multi-turno en 35 idiomas con hasta 262.144 tokens de contexto, lo que permite mantener el historial completo de interacciones y documentación de producto sin truncar.
- Procesamiento de documentos legales o administrativos europeos: la ventana de 256K tokens permite analizar contratos, expedientes o normativa extensa en su idioma original (por ejemplo, alemán, francés o polaco) sin fragmentación.
- Generación de código asistida con razonamiento: el modo `/think` permite cadenas de razonamiento antes de emitir código, útil en pipelines de revisión o generación de parches, aunque no se documenta soporte específico de tool calling.
- Traducción y localización entre lenguas europeas: el entrenamiento con replay de prosa en 34 idiomas europeos busca preservar fluidez nativa, lo que lo hace adecuado para tareas de traducción y adaptación de contenido.
- Sistemas de preguntas y respuestas sobre corpus largos (RAG con contexto extendido): la combinación de 256K de contexto y multilingüismo permite ingerir múltiples documentos de referencia en una sola llamada.
- Asistentes de razonamiento con control de coste: el modo `/no_think` reduce la longitud de salida para consultas simples, mientras que `/think` se reserva para tareas complejas, permitiendo ajustar latencia y consumo según la consulta.
- Análisis y resumen de documentación técnica en varios idiomas europeos: útil en entornos industriales o de investigación donde la documentación está distribuida en distintas lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.093.567.488 parámetros, en bf16/fp16 se requieren aproximadamente 18,2 GB de pesos (coincide con el tamaño del repo de 18,2 GB), más overhead de KV cache para contexto largo. En cuantización de 8 bits se estiman ~9-10 GB y en 4 bits ~5-6 GB, aunque los tipos de cuantización concretos no están documentados.
- GPU recomendadas: para bf16 completo, GPU con 24 GB o más (RTX 4090, A6000, L40S); para despliegue en producción con contexto largo, A100 40/80 GB o H100.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, o en GPUs de 12-16 GB si se aplica cuantización (no documentada oficialmente).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| OpenEuroLLM Prelude SFT v0.1 | ~9B | 262.144 | 35 (europeos + inglés) | Apache 2.0 | SFT con modo think, foco europeo |
| Qwen3 8B | ~8B | no disponible en esta ficha | multilingüe amplio | Apache 2.0 (según versión) | Arquitectura base similar (Qwen3ForCausalLM) |
| Llama 3.1 8B | ~8B | 128.000 | multilingüe (8 idiomas oficiales) | Llama 3.1 Community License | Contexto menor y cobertura europea más limitada |
| Gemma 2 9B | ~9B | 8.192 | multilingüe | Gemma Terms of Use | Contexto muy inferior |

La comparativa con Qwen3 8B es la más directa por compartir arquitectura `Qwen3ForCausalLM`. Los datos de benchmarks de los modelos comparados no se incluyen en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo SFT sin datos de evaluación publicados, el riesgo no está medido.
- Limitaciones de contexto o idioma: aunque declara 35 idiomas, la cobertura efectiva por idioma no está cuantificada; el entrenamiento SFT fue mayoritariamente en inglés según la model card, con replay de prosa europea al 5,20% en fase 1.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los términos del modelo base `openeurollm/prelude-anneal300b-256k-rope20m-cont`.
- Caveats para producción: no se han publicado benchmarks ni evaluaciones de seguridad; el modelo tiene pocas descargas (77) y likes (1), lo que sugiere una release muy reciente y con poca validación comunitaria. No se documentan tipos de cuantización oficiales ni soporte de motores de inferencia distintos de transformers y TGI.
- El modelo está marcado como `text-generation`; no soporta visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/openeurollm/prelude-sft-v0.1
- Modelo base: https://huggingface.co/openeurollm/prelude-anneal300b-256k-rope20m-cont
- Dataset fase 1: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-1
- Dataset fase 2 S2-2s-Safe: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-2-S2-2s-safe
- Dataset fase 2 S2-4 Short-Think: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-2-S2-4-short-think
- Dataset fase 2 S2-LC-Specialist: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-2-S2-LC-specialist
- Dataset FinePDFs: https://huggingface.co/datasets/HuggingFaceFW/finepdfs
- Repositorio post-training-hub: https://github.com/OpenEuroLLM/post-training-hub
- Informe técnico (handoff): https://github.com/OpenEuroLLM/post-training-hub/blob/main/docs/prelude-v0.1-tech-report-handoff.md
- Script de materialización de datasets: https://github.com/OpenEuroLLM/post-training-hub/blob/main/scripts/release/materialize_prelude_v01_datasets.py
- Script de replay FinePDFs EU-34: https://github.com/OpenEuroLLM/post-training-hub/blob/main/scripts/clean/prepare_finepdfs_eu35_replay.py
- Script de merge: https://github.com/OpenEuroLLM/post-training-hub/blob/main/scripts/stage2/merge_bf16_linear.py
- Configuraciones SFT: https://github.com/OpenEuroLLM/post-training-hub/blob/main/configs/sft-v3/
