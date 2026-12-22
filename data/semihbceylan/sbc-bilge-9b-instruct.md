# semihbceylan/SBC-Bilge-9B-Instruct

## Resumen

SBC-Bilge-9B-Instruct es un ajuste fino por instrucciones en turco del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM y adaptado por el usuario semihbceylan. Con 9.031.693.312 parámetros, está orientado a generación de texto conversacional en turco: preguntas y respuestas, explicaciones, redacción, seguimiento de instrucciones y matemáticas básicas.

El modelo incorpora un modo de razonamiento híbrido: en preguntas difíciles genera primero una cadena de pensamiento dentro de etiquetas think y después la respuesta, mientras que en modo directo responde sin ese bloque. Se entrenó con QLoRA sobre 20.067 conversaciones turcas (unos 8,5 millones de tokens) procedentes de seis datasets públicos de SFT y razonamiento, y se distribuye también en formato GGUF cuantizado para ejecución local con llama.cpp.

Su relevancia radica en ser una alternativa abierta y ligera (9B) para turco, un idioma con menos cobertura que el inglés en modelos open source, con licencia comunitaria específica y soporte para despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tag `qwen3`), con modo de razonamiento híbrido |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card no declara la ventana; el entrenamiento usó secuencias de hasta 2.048 tokens) |
| Tipos de cuantizacion | GGUF (Q8_0 usado en benchmarks, Q4_K_M recomendado), 4-bit NF4 vía bitsandbytes, bf16 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License) con Acceptable Use Policy |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, una arquitectura transformer de 9B parámetros etiquetada como `qwen3` en el Hub. El ajuste se realizó con QLoRA (Unsloth) durante aproximadamente 7 horas sobre una única GPU Kaggle T4, con r=32, alpha=32, adaptadores en todas las capas de atención y MLP, 1 época, learning rate 1e-4 con decaimiento coseno, batch efectivo de 16 y longitud máxima de 2.048 tokens. Tras el entrenamiento, los adaptadores LoRA se fusionaron con el modelo base.

El dataset de SFT suma 20.067 conversaciones y unos 8,5 millones de tokens, compuesto por Marul-SFT-TR (8.000), Turkce-Atlas-Instruct (4.500), turkish-chat-max-25k (3.500), turkish-reasoning-distilled-sft (2.800), Turkish-CoT-Instruct-Dataset (1.500), turkish-chat-sft-v3 (500) y 500 conversaciones de identidad creadas por el autor. Los ejemplos de razonamiento se entrenaron con bloque de pensamiento y el resto con bloque vacío, de modo que el modelo aprende ambos modos. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en turco con soporte multi-turno mediante plantilla de chat.
- Razonamiento híbrido: modo con etiquetas think (cadena de pensamiento) y modo directo sin razonamiento, controlable con `enable_thinking`.
- Seguimiento de instrucciones, explicaciones y redacción de textos.
- Matemáticas básicas y problemas aritméticos de varios pasos (evaluado en GSM8K-TR).
- Razonamiento de sentido común y comprensión de lenguaje natural en turco (ARC-TR, PIQA-TR).
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional en turco: el modelo gestiona diálogos multi-turno mediante `apply_chat_template` y responde con registro natural en turco, adecuado para chatbots de atención al usuario en ese idioma.
- Tutoría educativa: con el modo de razonamiento activado, descompone problemas de matemáticas y ciencias paso a paso dentro de las etiquetas think antes de dar la respuesta final, útil para explicaciones didácticas.
- Generación de contenido en turco: redacción de correos, resúmenes y textos divulgativos gracias al entrenamiento en datasets de chat e instructivos turcos.
- Ejecución local en portátil: la versión GGUF Q4_K_M (5,5 GB) corre con llama.cpp en un Mac M4 a unos 19 tokens/s, lo que permite desplegar el modelo sin GPU dedicada para prototipos o uso personal.
- Despliegue en GPU de consumo: con cuantización 4-bit NF4 vía bitsandbytes cabe en unos 7 GB de VRAM, por lo que funciona en tarjetas de 8 GB para inferencia interactiva.
- Procesamiento por lotes de preguntas y respuestas en turco: el modo sin razonamiento reduce la longitud de salida y permite mayor throughput en tareas de clasificación o respuesta corta.
- Investigación en NLP turco: sirve como punto de partida para comparativas o ajustes adicionales sobre un modelo base abierto de 9B con licencia comunitaria.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de test completos en turco, cuantización Q8_0 y decodificación greedy:

| Test | Bilge-9B-Base | Instruct, sin pensar | Instruct, pensando |
|---|---|---|---|
| GSM8K-TR (1314 preguntas) | 56,2 % | 67,4 % | 74,0 % |
| ARC-TR (1167 preguntas) | 76,0 % | 71,3 % | 76,3 % |
| PIQA-TR (1833 preguntas) | 69,7 % | 69,8 % | no disponible |

El autor advierte de que estos resultados no son directamente comparables con las puntuaciones publicadas por BİLGEM.

## Requisitos de hardware

- VRAM en bf16: aproximadamente 18 GB de memoria GPU (indicado en la model card).
- VRAM en 4-bit NF4 (bitsandbytes): unos 7 GB, suficiente para una GPU NVIDIA de 8 GB.
- GGUF Q4_K_M: 5,5 GB de disco; ejecutable en CPU y en Apple Silicon (unos 19 tokens/s en un Mac M4).
- GPUs recomendadas: no se especifican modelos concretos; por tamaño, encaja en RTX 3090/4090 (24 GB) en bf16, en GPUs de 8 GB con cuantización 4-bit y en A100/H100 para mayor throughput.
- Opciones de despliegue: llama.cpp (soporte de Bilge desde la build b13209), transformers >= 5 con accelerate, bitsandbytes para cuantización, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: solo se reporta el dato de ~19 tokens/s en Mac M4 con GGUF; no hay cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SBC-Bilge-9B-Instruct | 9,03B | no disponible | Turco | bilge-community-1.0 | Ajuste SFT de Bilge-9B-base, razonamiento híbrido, GGUF disponible |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | Turco | bilge-community-1.0 | Modelo base sin ajuste conversacional; GSM8K-TR 56,2 % frente al 74,0 % del Instruct |
| Alternativas de 9B en turco | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinación: el autor advierte de que, con 9B parámetros, puede producir información errónea o inventada, especialmente en fechas, nombres y cifras.
- En modo de razonamiento las respuestas son largas y en preguntas difíciles pueden superar los 2.000 tokens, lo que afecta a latencia y coste.
- No se realizó entrenamiento de seguridad específico; no hay garantías de filtrado de contenido dañino.
- Cobertura lingüística limitada al turco; no se declara rendimiento en otros idiomas.
- La longitud de contexto no está documentada en la model card; el entrenamiento se limitó a 2.048 tokens, por lo que ventanas mayores no están garantizadas.
- Licencia restrictiva: bilge-community-1.0 con Acceptable Use Policy; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- El proyecto es una obra comunitaria independiente sin vinculación con TÜBİTAK BİLGEM.
- El modelo base tiene su propia licencia y los datasets de entrenamiento están sujetos a las suyas (Apache 2.0, MIT).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct
- Versión GGUF: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF
- Demo en Space: https://huggingface.co/spaces/semihbceylan/SBC-Bilge-9B-Instruct
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset turkish-reasoning-distilled-sft: https://huggingface.co/datasets/barandinho/turkish-reasoning-distilled-sft
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset turkish-chat-sft-v3: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v3
