# semihbceylan/SBC-Bilge-9B-Instruct

## Resumen

SBC-Bilge-9B-Instruct es un ajuste fino de tipo instruct/chat en turco del modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM y adaptado por el autor de la comunidad semihbceylan. Resuelve el problema de disponer de un asistente conversacional nativo en turco con seguimiento de instrucciones, explicaciones, redacción y matemáticas básicas, partiendo de un backbone de 9.031.693.312 parámetros (~9B) con arquitectura tipo Qwen3.

El modelo destaca por su modo de razonamiento híbrido: en preguntas difíciles razona paso a paso dentro de etiquetas think y, si se desactiva esa opción (`enable_thinking=False`), responde directamente. El ajuste se realizó con QLoRA sobre 20.067 conversaciones en turco (~8,5 millones de tokens) procedentes de seis datasets comunitarios, y se distribuye bajo la licencia `bilge-community-1.0` de TÜBİTAK.

Es relevante ahora porque cubre un hueco poco poblado —modelos instruct de calidad en turco con licencia comunitaria y soporte en llama.cpp vía GGUF— y porque su versión cuantizada Q4_K_M (5,5 GB) permite ejecutarlo en portátiles Apple Silicon a ~19 tokens/s según el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3` en el Hub) |
| Parámetros totales | 9.031.693.312 (~9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | bf16 (transformers), 4-bit NF4 (bitsandbytes), GGUF Q4_K_M (5,5 GB), Q8_0 (usado en benchmarks) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | `bilge-community-1.0` (TÜBİTAK Bilge Community License) + Acceptable Use Policy |
| Formato de pesos | safetensors (repo de 18,1 GB), GGUF (repo separado SBC-Bilge-9B-Instruct-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-Base de TÜBİTAK BİLGEM, un transformer denso de ~9B parámetros etiquetado como `qwen3` en el Hub. Sobre esa base se aplicó un ajuste fino supervisado mediante QLoRA con Unsloth en una única GPU Kaggle T4 durante aproximadamente 7 horas: rango LoRA r=32, alpha=32, aplicado a todas las capas de atención y MLP, 1 época, learning rate 1e-4 con scheduler cosine, batch efectivo de 16 y longitud máxima de 2.048 tokens. Tras el entrenamiento, el adaptador LoRA se fusionó con el modelo base.

El conjunto de entrenamiento suma 20.067 conversaciones (~8,5 millones de tokens) provenientes de seis datasets comunitarios en turco: Marul-SFT-TR (8.000), Turkce-Atlas-Instruct (4.500), turkish-chat-max-25k (3.500), turkish-reasoning-distilled-sft (2.800), Turkish-CoT-Instruct-Dataset (1.500), turkish-chat-sft-v3 (500) y 500 conversaciones de identidad generadas por el autor. Las muestras de razonamiento se entrenaron con bloque de pensamiento relleno y el resto con bloque vacío, de modo que el modelo aprende a operar en ambos modos. Se descartaron ejemplos que superaban los 2.048 tokens. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en turco con seguimiento de instrucciones.
- Razonamiento híbrido: modo con etiquetas think (cadena de pensamiento paso a paso) y modo directo sin razonamiento (`enable_thinking=False`).
- Explicaciones didácticas, redacción de textos y respuesta a preguntas.
- Matemáticas básicas y problemas aritméticos de varios pasos (mejora notable en GSM8K-TR con razonamiento activado).
- Razonamiento de sentido común y comprensión de enunciados (ARC-TR, PIQA-TR).
- Plantilla de chat compatible con `apply_chat_template` de transformers, con parámetro `enable_thinking`.
- Compatible con endpoints de text-generation-inference según los tags del Hub.
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso.
- Capacidad multilingüe limitada al turco declarado (`tr`).

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo mantiene diálogos multi-turno con plantilla de chat y responde en registro natural, adecuado para soporte de primer nivel en mercados turcoparlantes.
- Tutor educativo de matemáticas y ciencias: con el modo de razonamiento activado, el modelo descompone problemas aritméticos paso a paso (74,0 % en GSM8K-TR), útil para explicaciones escolares.
- Generación de contenido editorial en turco: redacción de borradores, resúmenes y textos divulgativos, aprovechando el ajuste sobre datasets instruct en turco.
- Ejecución local en portátil para desarrolladores: la versión GGUF Q4_K_M (5,5 GB) corre en un M4 Mac a ~19 tokens/s con llama.cpp, lo que permite prototipar asistentes offline sin GPU dedicada.
- Clasificación y reescritura de textos turcos en pipelines: uso como componente de generación en flujos de datos que requieren salida en turco sin depender de APIs externas.
- Investigación en NLP turco: punto de partida para comparativas de fine-tuning instruct y para estudiar el efecto del modo de razonamiento híbrido sobre benchmarks en turco.
- Integración en prototipos con transformers: carga en bf16 (~18 GB de VRAM) o 4-bit NF4 (~7 GB) mediante bitsandbytes para entornos de desarrollo con GPU de 8 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con conjuntos de test completos en turco, cuantización Q8_0 y decodificación greedy, con los mismos prompts y criterios de puntuación para todas las filas:

| Test | Bilge-9B-Base | Instruct, sin pensar | Instruct, pensando |
|---|---|---|---|
| GSM8K-TR (1314 preguntas) | 56,2 % | 67,4 % | 74,0 % |
| ARC-TR (1167 preguntas) | 76,0 % | 71,3 % | 76,3 % |
| PIQA-TR (1833 preguntas) | 69,7 % | 69,8 % | no disponible |

El propio autor advierte de que estos resultados no son directamente comparables con las puntuaciones publicadas por BİLGEM. No hay datos de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM en bf16: ~18 GB según el autor (transformers con `dtype=torch.bfloat16`).
- VRAM en 4-bit NF4 (bitsandbytes): ~7 GB, suficiente para una GPU NVIDIA de 8 GB.
- GGUF Q4_K_M: 5,5 GB de pesos; el autor reporta ~19 tokens/s en un Mac con chip M4.
- GPU recomendadas: cualquier GPU con ≥8 GB para 4-bit; ≥24 GB (RTX 4090, A100, H100) para bf16 sin cuantizar.
- Cabe en GPU consumer: sí, en RTX 3060/4060 de 8 GB con cuantización 4-bit; en Apple Silicon con GGUF Q4_K_M.
- Despliegue: llama.cpp (soporte de Bilge en la rama `master`, instalación con `brew install llama.cpp --HEAD` en macOS), transformers ≥5 con accelerate, bitsandbytes para 4-bit, y text-generation-inference según los tags del Hub. LM Studio y Ollama no pueden abrir el modelo hasta que el soporte de Bilge llegue a una release de llama.cpp.
- Latencia y throughput: ~19 tokens/s en M4 con Q4_K_M (dato del autor); no se proporcionan cifras para GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. A modo orientativo estructural:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SBC-Bilge-9B-Instruct | ~9B | no disponible | bilge-community-1.0 | Hugging Face (safetensors + GGUF) |
| Bilge-9B-Base | ~9B | no disponible | bilge-community-1.0 | Hugging Face |
| Alternativas instruct en turco de ~7-9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de 9B parámetros: puede generar información errónea o inventada, especialmente en fechas, nombres propios y cifras.
- En modo de razonamiento escribe respuestas largas y en preguntas difíciles puede superar los 2.000 tokens.
- No se realizó entrenamiento de seguridad separado; no hay garantías frente a contenido dañino.
- Licencia `bilge-community-1.0` con Acceptable Use Policy: revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de uso comercial; no es una licencia permisiva estándar.
- Los datos de entrenamiento están sujetos a sus propias licencias (Apache 2.0, MIT).
- Es un trabajo comunitario independiente, sin vínculo ni aprobación de TÜBİTAK BİLGEM.
- Soporte de idioma limitado al turco declarado; el rendimiento en otros idiomas no está documentado.
- El soporte en llama.cpp requiere la rama `master`; LM Studio y Ollama no son compatibles todavía.
- La longitud de contexto no está especificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct
- Versión GGUF: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset turkish-reasoning-distilled-sft: https://huggingface.co/datasets/barandinho/turkish-reasoning-distilled-sft
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset turkish-chat-sft-v3: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v3
