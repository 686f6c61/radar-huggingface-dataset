# ufakai/ufakzeka-2

## Resumen

ufakzeka-2 es un modelo de lenguaje de 1.510 millones de parámetros (1,51 B) desarrollado por ufak AI, orientado prioritariamente al turco y construido a partir de `Qwen/Qwen3.5-2B-Base`. El autor conserva la parte textual del modelo base, sustituye su vocabulario por uno de 65.536 tokens que incorpora 20.000 tokens nuevos aprendidos de texto turco, continúa el preentrenamiento con 35.000 millones de tokens (aproximadamente el 70 % en turco) y aplica un post-entrenamiento específico para chat en turco, tool calling nativo, respuesta fundamentada en texto aportado, respuestas breves para uso por voz y matemáticas.

El modelo se publica en pesos bf16 para transformers, con cuantizaciones GGUF (Q4_K_M y Q3_K_M) en un repositorio separado para su ejecución en CPU, GPU y navegador mediante llama.cpp. Su relevancia radica en ser un pequeño modelo de lenguaje (SLM) con foco en turco y soporte de function calling, una combinación poco habitual en modelos de menos de 2 B de parámetros. La model card documenta de forma explícita y cuantificada sus puntos débiles, lo que facilita una evaluación rápida antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (etiqueta `qwen3_5_text`), derivado de `Qwen/Qwen3.5-2B-Base` |
| Parametros totales | 1.507.483.456 (1,51 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (repo principal); GGUF Q4_K_M y Q3_K_M en `ufakai/ufakzeka-2-GGUF` |
| Idiomas soportados | tr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B-Base`, del que se mantiene la parte textual. El cambio principal es la sustitución del vocabulario por uno de 65.536 tokens que añade 20.000 tokens nuevos aprendidos de texto turco, lo que mejora la eficiencia de tokenización en turco. Tras ese cambio se realizó un preentrenamiento continuado con 35.000 millones de tokens, de los cuales alrededor del 70 % son turcos, empleando una mezcla de datasets que incluye FineWeb-2, FineWeb-Edu, FineMath, UltraData-Stack-v3-L2, HPLT 3.0, DocHPLT-v3-clean, finepdfs-edu, AkademikDerlem, los conjuntos sintéticos BILGE (Stories, Web y Math), FineWeb2-HQ-QA, OpenMathReasoning y Nemotron-SFT-Math-v4, entre otros.

Sobre el checkpoint resultante (`ufakai/ufakzeka-2-base`) se aplicó un post-entrenamiento con datos de instrucción, chat, tool calling, QA extractivo, matemáticas y alineamiento: EuroMultiSynth-Instruct, aya_dataset, turkish-chat-max-25k, muri-it, Marul-SFT-TR, Türkçe-Atlas-Instruct, Turkish-SFT-Dataset-v1.0, lavoir-dialogues-tr, los conjuntos de pasos de razonamiento matemático en turco de pandakingpunc, orca-math-word-problems-200k, gsm8k, WikiRAG-TR, turkish-extractive-qa-1.5m, turkish-tool-calling-10k, turkish-function-calling-20k, turkish-tool-calling, turkish-hermes-function-calling, Toucan-1.5M, oellm-eu-tooluse-v1, When2Call, Nemotron-SFT-Agentic-v4, OpenCodeInstruct, Magicoder-OSS-Instruct-75K, tulu-3-sft-mixture, smol-smoltalk, Nemotron-SFT-Safety-v2, tr-alignment-dataset y Nemotron-RL-instruction_following. Una última pasada de entrenamiento se dedicó a reducir la copia literal de respuestas previas cuando el usuario pide continuar, alargar o reescribir. La model card no detalla la composición exacta de tokens por fase ni si se usó RLHF o DPO; no disponible.

## Capacidades

- Generación de texto y conversación en turco e inglés, con soporte de chat multi-turno.
- Tool calling y function calling nativo, con entrenamiento específico en conjuntos de llamadas a funciones en turco y en inglés.
- Respuesta fundamentada en un texto aportado (grounded QA), con un formato de sistema específico para grounding.
- Respuestas breves orientadas a uso por voz.
- Razonamiento matemático y resolución de problemas aritméticos, con datos de entrenamiento específicos en turco (pasos de fracciones y ecuaciones).
- Comportamiento agéntico y multi-paso, derivado de datos como Nemotron-SFT-Agentic-v4, When2Call y Toucan-1.5M.
- Generación de código, aunque con rendimiento medido por debajo de la referencia Qwen3.5-2B instruct.
- Capacidades multilingües limitadas a turco e inglés.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode) según la información disponible.

## Casos de uso

- Asistente conversacional en turco: el modelo está entrenado específicamente para chat en turco con datos como turkish-chat-max-25k, muri-it y Marul-SFT-TR, por lo que es adecuado para atención al usuario en ese idioma con respuestas naturales y registro conversacional.
- Integración de function calling en aplicaciones turcas: con entrenamiento en turkish-tool-calling-10k, turkish-function-calling-20k y turkish-hermes-function-calling, puede invocar funciones con argumentos estructurados; la precisión estricta medida es del 54,0 % en el test turco de 150 ítems, y del 89,9 % en los 89 ítems con argumentos completamente especificados.
- QA extractivo sobre documentos: el modelo responde preguntas a partir de un texto proporcionado; con el formato de sistema de grounding alcanza 63,9 F1 en XQuAD-tr con un 3,7 % de rechazos incorrectos, adecuado para asistentes de documentación o base de conocimiento en turco.
- Asistentes de voz de baja latencia: las respuestas breves para uso hablado y el tamaño de 1,51 B permiten desplegarlo en GPUs de consumo o CPU con cuantización Q4_K_M, integrándolo en pipelines de TTS.
- Aplicaciones en navegador o entornos sin GPU: los GGUF Q4_K_M y Q3_K_M funcionan en llama.cpp mainline, incluido el navegador, lo que habilita asistentes locales en turco sin infraestructura de servidor.
- Tutoría de matemáticas básicas en turco: los conjuntos de pasos de fracciones y ecuaciones en turco y los datos de orca-math y GSM8K permiten resolver problemas aritméticos paso a paso, aunque el rendimiento en GSM8K en inglés es de 63,0 frente a 73,3 de la referencia.
- Generación de código asistida en proyectos pequeños: puede usarse para autocompletado o generación de fragmentos, pero HumanEval+ de 29,3 y MBPP+ de 39,2 están por debajo de la referencia Qwen3.5-2B instruct (50,6 y 46,3), por lo que no es recomendable como modelo principal de código.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con el modelo de referencia Qwen3.5-2B instruct sin podar ejecutado con el mismo harness:

| Benchmark | ufakzeka-2 | Qwen3.5-2B instruct (referencia) |
|---|---|---|
| GSM8K (inglés) | 63,0 | 73,3 |
| MMLU (inglés) | 52,6 | 58,9 |
| HumanEval+ | 29,3 | 50,6 |
| MBPP+ | 39,2 | 46,3 |
| IFEval (prompt strict) | 55,6 | 65,2 |
| XQuAD-tr F1 (con grounding) | 63,9 | no disponible |
| XQuAD-tr F1 (mensaje único) | 57,2 | no disponible |
| Tool calling estricto (test turco, 150 ítems) | 54,0 % | no disponible |
| Tool calling con argumentos completos (89 ítems) | 89,9 % | no disponible |
| Selección correcta de función | 96,0 % | no disponible |

La model card indica además que dos modelos de 4 B incluidos en su tabla comparativa superan a ufakzeka-2 en 16 de 24 filas medidas y en 15 de 20, respectivamente. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 3,0 GB de pesos más overhead de activaciones y KV cache; en GGUF Q4_K_M, del orden de 1,0-1,2 GB; en Q3_K_M, alrededor de 0,8-1,0 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para bf16; para cuantizaciones GGUF basta con GPUs de gama de entrada o incluso CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también en GPUs integradas con suficiente memoria compartida usando GGUF.
- Opciones de despliegue: transformers (bf16), llama.cpp (GGUF Q4_K_M y Q3_K_M, incluido el navegador), y servidores compatibles con la API de transformers; el repositorio está marcado como `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ufakzeka-2 | 1,51 B | no disponible | GSM8K 63,0; MMLU 52,6; HumanEval+ 29,3; tool calling estricto 54,0 % | Apache 2.0 | Hugging Face, GGUF, demo en navegador |
| Qwen3.5-2B instruct | ~2 B | no disponible | GSM8K 73,3; MMLU 58,9; HumanEval+ 50,6; IFEval 65,2 | no disponible en la información | Hugging Face |
| Dos modelos de 4 B de la comparativa del autor | ~4 B | no disponible | Superan a ufakzeka-2 en 16/24 y 15/20 filas medidas | no disponible | no disponible |

La comparativa se limita a los datos aportados por el autor; no se dispone de información sobre otros modelos turcos de tamaño similar en la búsqueda web proporcionada.

## Limitaciones y advertencias

- Inglés, código y seguimiento de instrucciones en inglés por debajo de la referencia Qwen3.5-2B instruct: GSM8K 63,0 frente a 73,3, MMLU 52,6 frente a 58,9, HumanEval+ 29,3 frente a 50,6, MBPP+ 39,2 frente a 46,3 e IFEval 55,6 frente a 65,2.
- Precisión estricta de tool calling del 54,0 % en el test turco de 150 ítems, por debajo del objetivo de 60; la selección de función del 96,0 % es un punto alto y no un nivel estable (checkpoints vecinos oscilaron entre 84,0 y 96,0).
- En QA fundamentado, el mejor resultado (63,9 F1 en XQuAD-tr) requiere el formato de sistema de grounding; sin él baja a 57,2 F1 y el rechazo incorrecto sube del 3,7 % al 10,3 %.
- La corrección de respuestas copiadas en peticiones de continuación es parcial: en 48 de 218 peticiones de seguimiento sigue copiando o repitiendo la respuesta previa, y 27 de 41 conversaciones encadenadas fallan. Alargar textos y escribir textos largos siguen siendo débiles: solo 4 de 41 peticiones nuevas de texto largo alcanzaron al menos el 90 % de los párrafos solicitados, y en aproximadamente el 14 % de conversaciones reales la longitud de la respuesta fue incorrecta, generalmente demasiado corta.
- Alucinación de hechos: en una lectura ciega de 280 conversaciones reales en turco, lectores de IA marcaron al menos un hecho erróneo en aproximadamente el 44 % de ellas, especialmente en preguntas especializadas de anatomía, religión, historia, derecho y química.
- Rechazo de peticiones legítimas: aproximadamente el 4 % de conversaciones, frente al 1,8 % del modelo antes de la última pasada.
- Código y aritmética fallan en aproximadamente el 5 % de conversaciones según la lectura ciega mencionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías y con los defectos medidos documentados por el autor.
- Longitud de contexto no documentada en la información disponible, lo que impide planificar despliegues con ventanas largas sin verificación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ufakai/ufakzeka-2
- Repositorio GGUF: https://huggingface.co/ufakai/ufakzeka-2-GGUF
- Checkpoint base (preentrenamiento continuado): https://huggingface.co/ufakai/ufakzeka-2-base
- Demo en navegador: https://sohbet.ufakzeka.com/en
- Página del modelo con documentación y post de investigación: https://ufakzeka.com/en/ufakzeka-2
- Código de construcción, entrenadores, cuantizador, harness de evaluación y registros de resultados: https://github.com/ufakai/ufakzeka-2
