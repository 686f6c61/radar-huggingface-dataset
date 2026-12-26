# ufakai/ufakzeka-2

## Resumen
ufakzeka-2 es un modelo de lenguaje de 1.507 millones de parámetros orientado al turco, publicado por ufak AI como fine-tuning de Qwen3.5-2B-Base. La principal intervención técnica sobre el modelo base es la sustitución del vocabulario por uno de 65.536 tokens que añade 20.000 tokens nuevos aprendidos de texto turco, seguida de un preentrenamiento continuado de 35.000 millones de tokens (aproximadamente el 70 % en turco) y un post-entrenamiento específico para chat en turco, uso de herramientas (tool calling), respuesta a partir de un texto dado, respuestas cortas para voz y matemáticas.

El modelo viene en pesos bf16 para transformers, con versiones cuantizadas GGUF Q4_K_M y Q3_K_M en un repositorio separado (ufakai/ufakzeka-2-GGUF) que funcionan en CPU, GPU y navegador mediante llama.cpp. La ficha incluye una advertencia explícita de debilidades medidas por el propio autor en inglés, código, aritmética y tool calling estricto.

Es relevante en el ecosistema open source por ser un modelo pequeño (1,51 B) con licencia Apache 2.0, recursos y peso reducidos, pero con un enfoque de ajuste muy especializado en lengua turca, además de publicar de forma abierta su paper, código, harness de evaluación y registros de resultados por puntuación.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5_text), derivado de Qwen/Qwen3.5-2B-Base |
| Parámetros totales | 1.507.483.456 (~1,51 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (repo principal); GGUF Q4_K_M y Q3_K_M en el repo GGUF |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento
ufakzeka-2 parte de Qwen/Qwen3.5-2B-Base, conserva la parte textual del modelo base y le sustituye el vocabulario por uno de 65.536 tokens que incorpora 20.000 tokens nuevos aprendidos de texto turco. Tras ello se realizó un preentrenamiento continuado con 35.000 millones de tokens, alrededor del 70 % de ellos en turco. El modelo base intermedio tras este preentrenamiento continuado se publica aparte como ufakai/ufakzeka-2-base y los pesos de esta ficha corresponden al fine-tuning posterior sobre el mismo.

El post-entrenamiento se orienta a seis capacidades: chat en turco, tool calling nativo, respuesta a partir de texto dado (grounded QA), respuestas cortas para voz, matemáticas y una pasada final para reducir la tendencia a copiar o repetir respuestas propias anteriores cuando el usuario pide continuar, alargar o reescribir. Los datasets citados incluyen fuentes generalistas y turcas como FineWeb-2, FineWeb-Edu, FineMath, UltraData-Stack-v3-L2, HPLT3.0, DocHPLT-v3-clean, FinePDFs-Edu, AkademikDerlem, HPLT/Turkish-NLP, BILGE-Synthetic (Stories, Web, Math), FineWeb2-HQ-QA, OpenMathReasoning, Nemotron-SFT-Math-v4, EuroMultiSynth, aya_dataset, conjuntos turcos de chat e instrucciones (cisimcik, SoAp9035, akoksal, MarulAI, AlicanKiraz0, moganai), datasets específicos de matemáticas formato paso a paso en turco, orca-math, GSM8K, WikiRAG-TR, turkish-extractive-qa-1.5m, varios conjuntos de tool calling y function calling turco y europeo (atasoglu, ituperceptron, Tuguberk, Toucan-1.5M, oellm-eu-tooluse-v1, When2Call), Nemotron-SFT-Agentic-v4, OpenCodeInstruct, Magicoder-OSS-Instruct-75K, tulu-3-sft-mixture, smol-smoltalk, Nemotron-SFT-Safety-v2, ritterlich/tr-alignment-dataset y Nemotron-RL-instruction_following.

## Capacidades
- Generación de texto conversacional en turco e inglés.
- Razonamiento aritmético y resolución de problemas de matemáticas de nivel escolar (entrenado con datasets curados en turco del tipo kesir/denklem y con orca-math y GSM8K).
- Respuesta extractiva a partir de un texto proporcionado, con un formato de sistema orientado a grounded QA.
- Tool calling y function calling nativo, con soporte para selección de función y generación de argumentos.
- Respuestas cortas pensadas para uso en voz.
- Follow-up conversacional con gestión de peticiones de continuación, alargado o reescritura (parcial, según el propio autor).
- Capacidades multilingües: turco e inglés (con el inglés por debajo del modelo de referencia).
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Atención al cliente en turco: el modelo maneja diálogos multi-turno en turco con la terminología local cubierta en el post-entrenamiento; su tamaño permite desplegarlo en infraestructura modesta. La longitud de contexto exacta no está publicada, así que conviene diseñar sesiones acotadas.
- Asistente con ejecución de funciones en turco: tool calling nativo permite integrar consultas a APIs como partes reutilizables en asistentes domésticos, agendas o consultas de datos, con la cautela de la tasa de exactitud argumental (54 % estricto en el test del autor).
- Extracción de respuestas sobre documentos: en el formato grounded system + texto + pregunta alcanza 63,9 F1 en XQuAD-tr con un 3,7 % de rechazos incorrectos; útil para resúmenes breves y QA sobre contratos, informes o artículos.
- Despliegue local y en navegador: la versión GGUF (Q4_K_M y Q3_K_M) puede ejecutarse en CPU, GPU de consumo o en el navegador con llama.cpp, lo que facilita demos, formación y uso offline.
- Respuestas cortas para voz: el ajuste específico para réplicas breves encaja con pipelines de voz a texto + texto a voz en aplicaciones de asistencia por voz en turco.
- Entrenamiento de matemáticas de nivel escolar: útil para un tutor de ejercicios en turco (fracciones, ecuaciones) si se acompaña de verificación externa, dado que el propio autor advierte de fallos aritméticos.

## Benchmarks y rendimiento
Resultados publicados por el autor en la model card. La comparación es frente al modelo de referencia Qwen3.5-2B instruct sin podar, ejecutado con el mismo harness.

| Benchmark | ufakzeka-2 | Qwen3.5-2B instruct (referencia) |
|---|---|---|
| GSM8K (inglés) | 63,0 | 73,3 |
| MMLU (inglés) | 52,6 | 58,9 |
| HumanEval+ | 29,3 | 50,6 |
| MBPP+ | 39,2 | 46,3 |
| IFEval (prompt strict) | 55,6 | 65,2 |

| Evaluación turca | Resultado |
|---|---|
| Exactitud estricta de tool call (150 ítems) | 54,0 % |
| Selección correcta de función | 96,0 % (variación 84,0–96,0 en checkpoints vecinos) |
| Exactitud en ítems con todos los argumentos en la petición (89) | 89,9 % |
| Invención de argumentos en ítems no puntuables exactamente (61) | 4 de 61 (6,6 %) |
| Grounded QA, formato system + texto + pregunta (XQuAD-tr F1) | 63,9 / 3,7 % rechazos incorrectos |
| Grounded QA, todo en un mensaje de usuario (XQuAD-tr F1) | 57,2 / 10,3 % rechazos incorrectos |
| Repetición/copia en follow-ups (218) | 48 (antes de la última pasada: 132) |
| Conversaciones encadenadas fallidas (41) | 27 |
| Peticiones de texto largo con ≥90 % de párrafos (41) | 4 |
| Respuestas de longitud incorrecta en conversaciones reales | ~14 % |
| Hechos erróneos en lectura ciega (280 conversaciones) | ~44 % con al menos un hecho incorrecto |
| Rechazo a peticiones legítimas | ~4 % (1,8 % antes de la última pasada) |

## Requisitos de hardware
- VRAM estimada en bf16: aproximadamente 3,0-3,2 GB de pesos más activaciones y caché KV; el repo ocupa 3,0 GB.
- VRAM estimada en GGUF Q4_K_M: alrededor de 1,0-1,1 GB de pesos, lo que permite ejecución en GPU de consumo de 4 GB o más.
- VRAM estimada en GGUF Q3_K_M: en torno a 0,8-0,9 GB de pesos, apto para GPU integradas y CPU.
- GPU recomendadas: cualquier GPU con ≥4 GB para cuantización Q4_K_M; A100, H100 o RTX 4090 sobran para inferencia; RTX 3060/4060 y similares son suficientes.
- Cabe en GPU de consumo (RTX 3060/4060, Apple Silicon con Metal) y en CPU mediante llama.cpp; el modelo está desplegado también en el navegador vía llama.cpp mainline.
- Opciones de despliegue: transformers (bf16), llama.cpp con los GGUF del repo ufakai/ufakzeka-2-GGUF, endpoints compatibles (tag endpoints_compatible). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ufakzeka-2 | 1,51 B | no disponible | Apache 2.0 | Foco turco, tool calling, GGUF ligero |
| Qwen3.5-2B instruct (sin podar) | ~2 B | no disponible | no disponible | Referencia con la que se compara; mejor en inglés, código e IF (GSM8K 73,3; MMLU 58,9; HumanEval+ 50,6; MBPP+ 46,3; IFEval 65,2) |
| Modelos 4B de la tabla comparativa del autor | 4 B | no disponible | no disponible | Según el autor, uno de ellos supera a ufakzeka-2 en 16 de 24 filas y el otro en 15 de 20 |

## Limitaciones y advertencias
- Ingles, código e instrucciones en inglés por debajo de la referencia Qwen3.5-2B instruct: no alcanzó el objetivo de mantenerse a 3 puntos y en varios benchmarks queda 5-20 puntos por detrás.
- Tool calling estricto al 54 % en el test turco de 150 ítems (objetivo 60). La selección de función es alta (96 %) pero inestable entre checkpoints (84–96). En 61 ítems la referencia del test era inconsistente; el modelo inventó un valor en 4 casos.
- Grounded QA funciona mejor con el formato de system text + texto + pregunta que con el packed en un solo mensaje de usuario.
- Repetición de respuestas en follow-ups: 48 de 218 peticiones siguen copiando o repitiendo; 27 de 41 conversaciones encadenadas fallan.
- Textos largos: solo 4 de 41 peticiones nuevas alcanzaron el 90 % de los párrafos pedidos; alrededor del 14 % de respuestas en conversaciones reales tienen longitud incorrecta.
- Riesgo de alucinación de hechos: en una lectura ciega de 280 conversaciones se marcó al menos un hecho incorrecto en ~44 %, especialmente en anatomía, religión, historia, derecho y química.
- Rechaza peticiones legítimas en ~4 % de conversaciones (empeoró desde 1,8 % antes de la última pasada).
- Código y aritmética son puntos débiles manifiestos, coherentes con los resultados de HumanEval+ (29,3), MBPP+ (39,2) y GSM8K (63,0).
- Licencia Apache 2.0: permite uso comercial, con la obligación habitual de conservar avisos de licencia.
- El autor describe este modelo como pequeño y con debilidades medidas; recomienda verificar outputs sensibles.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/ufakai/ufakzeka-2
- Repositorio GGUF: https://huggingface.co/ufakai/ufakzeka-2-GGUF (citado en la model card)
- Modelo base (tras preentrenamiento continuado): https://huggingface.co/ufakai/ufakzeka-2-base (citado en la model card)
- Demo en navegador: https://sohbet.ufakzeka.com/en
- Página del modelo y post de investigación: https://ufakzeka.com/en/ufakzeka-2
- Paper: https://arxiv.org/abs/2612.39131
- Código, trainers, cuantizador, harness de evaluación y registros: https://github.com/ufakai/ufakzeka-2
