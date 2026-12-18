# tekneenes/RaceOfTech-Bilge-9B-Instruct-v1

## Resumen

RaceOfTech-Bilge-9B-Instruct-v1 es un ajuste fino por instrucciones del modelo base BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM y con arquitectura Qwen3 (`Qwen3ForCausalLM`). Lo publica el usuario `tekneenes` como una iniciativa comunitaria independiente, no oficial ni respaldada por TÜBİTAK, y está orientado a conversación, generación de código y razonamiento en turco e inglés.

El modelo se ha entrenado mediante QLoRA de 4 bits en NF4 con `r=64` sobre 29.164 ejemplos únicos (13,91 millones de tokens), con una división de 28.564 ejemplos de entrenamiento y 600 de validación. El resultado es un checkpoint fusionado en `bfloat16` con 9.220.436.992 parámetros totales, de los que 188.743.680 (un 2,047 %) fueron entrenables durante el ajuste.

Su relevancia radica en que cubre un hueco poco poblado: modelos de 9B con buen soporte de turco y código, publicados bajo una licencia comunitaria específica (bilge-community-1.0) y con pesos abiertos en safetensors, además de una variante LoRA separada y modelos hermanos especializados en ciberseguridad y en uso de herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (`Qwen3ForCausalLM`) |
| Parámetros totales | 9.220.436.992 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos nativos en `bfloat16`; cuantización de 4 bits NF4 documentada para inferencia (BitsAndBytes) |
| Idiomas soportados | Turco (`tr`), inglés (`en`) |
| Licencia | bilge-community-1.0 (`other`) |
| Formato de pesos | safetensors (checkpoint fusionado en `bfloat16`) |

## Arquitectura y entrenamiento

El modelo parte de `BILGEM-AI/Bilge-9B-base`, una arquitectura Qwen3 densa de 9.220.436.992 parámetros. El ajuste se realizó con QLoRA de 4 bits en NF4 y cálculo nativo en `bfloat16`, con `r=64`, `lora_alpha=128`, `lora_dropout=0.05` y adaptadores aplicados a las siete proyecciones lineales. Los adaptadores se fusionaron posteriormente en los pesos `bfloat16`, de modo que el repositorio contiene un checkpoint autónomo sin necesidad de cargar LoRA por separado. El enmascaramiento de pérdida se limitó a los tokens del asistente (`completion_only_loss=True`).

El entrenamiento consistió en una única época de 893 pasos con batch efectivo de 32, longitud máxima de 1.536 tokens y tasa de aprendizaje coseno de 1.0e-4, ejecutado en una NVIDIA L4 de 22 GB con un pico de VRAM de 8,53 GB y una duración de 543,4 minutos. La pérdida de validación descendió desde 1,0617 en el paso 100 hasta un mínimo de 1,0058 en el paso 700, cerrando en 1,0061 en el paso 893, con una precisión media por token del 73,72 % y una entropía final de 0,9735.

El conjunto de datos está compuesto por 29.164 filas únicas procedentes de seis fuentes: `m-a-p/CodeFeedback-Filtered-Instruction` (en dos bloques: Python corto verificado con AST y código multilingüe), `kd13/CodeDebug-Instruct-v2-Reasoning`, `cisimcik/turkish-chat-max-25k`, `serhatkagans/turkish-chat-sft-v4`, `AlicanKiraz0/Turkish-CoT-Instruct-Dataset` y `HuggingFaceH4/ultrachat_200k`. Se descartaron datasets corruptos, sin licencia o redundantes antes del entrenamiento, se deduplicó por hash MD5 del texto completo y se eliminaron etiquetas think y cadenas de persona ajenas. El autor declara cero solapamiento con los benchmarks evaluados. Una innovación práctica del repositorio es el `generation_config.json` incluido, que fija `repetition_penalty` en 1.0 en lugar del 1.1 del modelo base, valor que suprimía el token de parada `<|im_end|>` y degradaba las salidas de matemáticas y código en prompts con formato ChatML.

## Capacidades

- Generación de texto conversacional en formato ChatML (bloques `im_start` / `im_end`).
- Generación de código en Python y otros lenguajes, con ejemplos de depuración y razonamiento sobre código.
- Razonamiento de cadena de pensamiento en turco, derivado del dataset Turkish CoT.
- Conversaciones multiturno en turco e inglés.
- Ajuste específico para instrucciones y chat, con pérdida enmascarada solo en turnos del asistente.
- Soporte de cuantización de 4 bits para despliegue en GPUs de 8 a 16 GB.
- Compatibilidad con `text-generation-inference` y endpoints compatibles, según las etiquetas del repositorio.

## Casos de uso

- Asistente de código en turco: el modelo se ha entrenado con ejemplos de depuración y generación de Python verificado sintácticamente, por lo que puede integrarse en editores o revisiones de código para desarrolladores turcoparlantes que prefieren explicaciones en su idioma.
- Atención al cliente en turco: el ajuste sobre `turkish-chat-max-25k` y `turkish-chat-sft-v4` lo hace adecuado para bots conversacionales multi-turno en turco con formato ChatML.
- Generación de código en pipelines de producción: los bloques de `CodeFeedback-Filtered-Instruction` cubren varios lenguajes, lo que permite usarlo para autocompletado, generación de pruebas o explicación de fragmentos en revisiones de pull requests.
- Tutoría de programación: la combinación de razonamiento CoT y depuración de código permite explicar por qué falla un fragmento y proponer correcciones paso a paso.
- Prototipado en entornos con GPU modesta: con cuantización NF4 y un consumo documentado de aproximadamente 5,98 GB de VRAM, se puede ejecutar en GPUs de 8 GB para experimentación local.
- Evaluación de modelos en turco: al estar publicado con pesos abiertos y licencia comunitaria, sirve como referencia para comparar calidad de instrucciones en turco frente a otros modelos de 9B.
- Base para ajustes especializados: el autor publica modelos hermanos (ciberseguridad y uso de herramientas) derivados del mismo base, lo que demuestra que este checkpoint puede servir de punto de partida para dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta versión v1. La model card menciona cifras de la versión posterior v2.2 (56,12 % de media en cuatro tareas, 50,26 % en ARC-Challenge completo y 59,0 % en GSM8K), pero no se deben atribuir a v1.

## Requisitos de hardware

- VRAM estimada en `bfloat16`: el checkpoint completo ocupa 18,1 GB en disco, por lo que la inferencia sin cuantizar requiere del orden de 18 a 20 GB de VRAM.
- VRAM con cuantización de 4 bits NF4: aproximadamente 5,98 GB, según la propia model card.
- GPU recomendadas: NVIDIA L4 (22 GB) fue la usada en entrenamiento; para inferencia en `bfloat16` son adecuadas A100, H100 o L40S. Con cuantización de 4 bits cabe en RTX 4090, RTX 4080 y GPUs de 8 a 16 GB.
- Despliegue: compatible con `transformers`, `text-generation-inference` y endpoints compatibles según las etiquetas. No se documenta soporte de GGUF para esta versión (sí para v2.2).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Instruct-v1 | 9,22B | No disponible | tr, en | bilge-community-1.0 | Hugging Face, safetensors |
| BILGEM-AI/Bilge-9B-base | 9,22B | No disponible | tr, en (base) | bilge-community-1.0 | Hugging Face, safetensors |
| RaceOfTech-Bilge-9B-Instruct-v2.2 | No disponible | No disponible | tr, en | bilge-community-1.0 | Hugging Face, safetensors y GGUF |
| Qwen3-8B (referencia de arquitectura) | No disponible en la información | No disponible | multilingüe | No disponible en la información | Hugging Face |

La comparativa se limita a los modelos citados en la información proporcionada; no hay datos de benchmarks de v1 que permitan comparar rendimiento con las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado mayoritariamente con datos en turco e inglés, el comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo de 9B ajustado por SFT, puede inventar hechos o APIs inexistentes.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible; el entrenamiento usó `max_length=1536`, lo que sugiere que el rendimiento puede degradarse en prompts muy largos.
- Restricciones de licencia: la licencia bilge-community-1.0 es de tipo `other`; antes de uso comercial es obligatorio revisar los términos en https://bilge.gov.tr/license. El modelo es un ajuste comunitario no oficial y no está respaldado ni validado por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Caveat de producción: es imprescindible mantener `repetition_penalty=1.0` en la generación; con el valor 1.1 del modelo base se suprime el token de parada `<|im_end|>` y empeoran las salidas de matemáticas y código.
- El modelo está superado por la versión v2.2 del mismo autor, que incluye entrenamiento con DPO, DAPO-GRPO y Micro-DPO, además de pesos GGUF.
- La cuantización de 4 bits reduce la calidad respecto a `bfloat16`; para tareas de código sensible conviene usar pesos completos si el hardware lo permite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Adaptador LoRA: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA
- Versión posterior v2.2: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2
- Versión v2.2 en GGUF: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2-GGUF
- Modelo hermano de ciberseguridad: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1
- Modelo hermano de agentes y function calling: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1
- Licencia: https://bilge.gov.tr/license
