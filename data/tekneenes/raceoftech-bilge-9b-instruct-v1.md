# tekneenes/RaceOfTech-Bilge-9B-Instruct-v1

## Resumen

RaceOfTech-Bilge-9B-Instruct-v1 es un ajuste fino de instrucciones y código sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM y basado en la arquitectura Qwen3 (`Qwen3ForCausalLM`). El modelo ha sido entrenado por el usuario independiente `tekneenes` mediante QLoRA de 4 bits con rango 64, fusionando posteriormente los adaptadores en un checkpoint autónomo en `bfloat16`. No es una publicación oficial de TÜBİTAK ni de BİLGEM.

El modelo está orientado a conversación en turco e inglés, generación de código y razonamiento de tipo cadena de pensamiento. El entrenamiento se realizó sobre 29.164 ejemplos únicos (13,91 millones de tokens) procedentes de seis datasets de instrucciones y chat, con especial énfasis en código Python verificado mediante AST y conversación en turco. El checkpoint pesa 18,1 GB en el repositorio y cuenta con 9.220.436.992 parámetros totales.

Su relevancia radica en ser uno de los pocos ajustes de instrucciones publicados sobre la familia Bilge, con una licencia comunitaria específica (`bilge-community-1.0`) y con una configuración de generación corregida (`repetition_penalty=1.0`) que evita la supresión del token de parada `<|im_end|>` en prompts con formato ChatML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`) |
| Parametros totales | 9.220.436.992 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; QLoRA 4-bit NF4 durante entrenamiento; carga en 4-bit NF4 con BitsAndBytes |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | `bilge-community-1.0` (other) |
| Formato de pesos | safetensors (checkpoint fusionado en bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `BILGEM-AI/Bilge-9B-base`, una arquitectura Qwen3 de tipo decoder-only con 9.220 millones de parámetros. El ajuste se realizó con QLoRA en 4 bits NF4 combinado con `bfloat16` nativo, con rango `r=64`, `lora_alpha=128` y `lora_dropout=0.05` aplicado a las siete proyecciones lineales. Los parámetros entrenables fueron 188.743.680, un 2,047% del total. Tras el entrenamiento, los adaptadores se fusionaron en pesos `bfloat16` para producir un checkpoint autónomo.

El entrenamiento consistió en una época de 893 pasos con batch efectivo de 32, longitud máxima de 1536 tokens y LR coseno de 1,0e-4, ejecutado en una NVIDIA L4 de 22 GB durante 543,4 minutos con un pico de VRAM de 8,53 GB. Se aplicó `completion_only_loss=True` para enmascarar los tokens del asistente. La pérdida de validación final fue 1,0061 con una precisión media de token del 73,72%. La composición del dataset (29.164 filas únicas, 28.564 de entrenamiento y 600 de validación) incluye código Python verificado con AST (12,0%), código multilingüe (25,7%), depuración de código (8,6%), chat en turco (17,1% y 12,0%) y cadena de pensamiento en turco (14,3%). Se eliminaron datasets corruptos o sin licencia y se verificó que no hubiera fuga de benchmarks.

## Capacidades

- Generación de texto conversacional en turco e inglés con formato ChatML.
- Generación de código en múltiples lenguajes, con énfasis en Python.
- Depuración y corrección de código (dataset `CodeDebug-Instruct-v2-Reasoning`).
- Razonamiento de tipo cadena de pensamiento en turco (`Turkish-CoT-Instruct-Dataset`).
- Instrucciones generales y chat multi-turno (`ultrachat_200k`, datasets de chat en turco).
- Parada limpia mediante el token `<|im_end|>` con `repetition_penalty=1.0` configurado por defecto.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente de programación en turco: el modelo puede generar funciones Python completas y comentadas en turco, aprovechando el entrenamiento específico con ejemplos verificados con `ast.parse()`.
- Depuración de código: dado un fragmento con errores, el modelo puede identificar el fallo y proponer una corrección, gracias a los 2.500 ejemplos de depuración incluidos en el entrenamiento.
- Chat de atención al cliente en turco: su entrenamiento con datasets de conversación turca (más de 12.000 filas de chat) permite mantener diálogos multi-turno en ese idioma.
- Generación de explicaciones paso a paso en turco: el dataset de cadena de pensamiento en turco (4.164 filas) habilita respuestas razonadas en ese idioma para tareas educativas o técnicas.
- Prototipado de scripts en entornos con GPU limitada: con cuantización 4-bit NF4 ocupa aproximadamente 5,98 GB de VRAM, lo que permite desplegarlo en GPUs de 8-16 GB.
- Evaluación comparativa de ajustes sobre Bilge: sirve como referencia para comparar con los modelos hermanos `CyberSec-Bilge-9B-v1` y `Agent-Bilge-9B-v1` del mismo autor.
- Integración en pipelines de generación de código con `transformers` y endpoints compatibles con text-generation-inference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento (pérdida de entrenamiento 0,9406, pérdida de validación 1,0061, precisión media de token 73,72% en el paso final 893).

## Requisitos de hardware

- VRAM estimada en BF16: el checkpoint pesa 18,1 GB, por lo que requiere aproximadamente 18-20 GB de VRAM para inferencia sin cuantizar.
- VRAM estimada en 4-bit NF4: aproximadamente 5,98 GB según la model card.
- GPU recomendadas: NVIDIA L4 (22 GB) fue usada para el entrenamiento con pico de 8,53 GB; para inferencia en BF16 se recomiendan A100, H100 o GPUs con al menos 24 GB.
- Compatibilidad con GPU de consumo: sí, en GPUs de 8-16 GB usando `BitsAndBytesConfig` con `load_in_4bit=True` y `bnb_4bit_quant_type="nf4"`.
- Opciones de despliegue: `transformers` (documentado en la model card), text-generation-inference y endpoints compatibles. No se documenta soporte explícito de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Instruct-v1 | 9,22B | No disponible | bilge-community-1.0 | Ajuste QLoRA sobre Bilge-9B-base, foco en turco y código |
| BILGEM-AI/Bilge-9B-base | 9,22B | No disponible | bilge-community-1.0 | Modelo base sin ajuste de instrucciones |
| tekneenes/CyberSec-Bilge-9B-v1 | 9,22B (base) | No disponible | bilge-community-1.0 | Modelo hermano especializado en ciberseguridad (55K ejemplos BF16, 17/20 CyberSec) |
| tekneenes/Agent-Bilge-9B-v1 | 9,22B (base) | No disponible | bilge-community-1.0 | Modelo hermano orientado a tool calling y agentes (30,5K ejemplos BF16, 11/13 tool calls) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico frente a estas alternativas.

## Limitaciones y advertencias

- El modelo no es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM; no está respaldado ni certificado por dichas entidades.
- La licencia `bilge-community-1.0` es de tipo "other" y puede imponer restricciones específicas para uso comercial; debe consultarse en https://bilge.gov.tr/license antes de desplegarlo en producción.
- El entrenamiento se limitó a una época con 29.164 ejemplos, lo que puede provocar sobreajuste en dominios poco representados y una cobertura limitada de temas fuera de código y chat en turco.
- Solo se documentan capacidades para turco e inglés; el rendimiento en otros idiomas no está verificado.
- No se documenta soporte de tool calling, visión, audio ni modo thinking; usarlo en esos escenarios puede dar resultados poco fiables.
- La ventana de contexto no está especificada en la información disponible, lo que dificulta planificar tareas de contexto largo.
- Es necesario mantener `repetition_penalty=1.0` para evitar la supresión del token `<|im_end|>` y una degradación en salidas matemáticas y de código.
- Riesgo de alucinación inherente a modelos de 9B ajustados con SFT; no se documenta entrenamiento con RLHF ni DPO.
- El recuento de parámetros no está verificado según la información de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- [Hugging Face: tekneenes/RaceOfTech-Bilge-9B-Instruct-v1](https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1)
- [Modelo base: BILGEM-AI/Bilge-9B-base](https://huggingface.co/BILGEM-AI/Bilge-9B-base)
- [Licencia Bilge](https://bilge.gov.tr/license)
- [Adaptador LoRA: tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA](https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA)
- [Modelo hermano: tekneenes/CyberSec-Bilge-9B-v1](https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1)
- [Modelo hermano: tekneenes/Agent-Bilge-9B-v1](https://huggingface.co/tekneenes/Agent-Bilge-9B-v1)
