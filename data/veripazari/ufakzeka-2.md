# veripazari/ufakzeka-2

## Resumen

ufakzeka-2 es un modelo de lenguaje de 1.507 millones de parámetros orientado al turco como idioma principal, desarrollado por ufak AI y archivado en Hugging Face por VeriPazarı. Parte del modelo base Qwen3.5-2B-Base, del que conserva la parte de texto, y sustituye su vocabulario por uno de 65.536 tokens que incorpora 20.000 tokens nuevos aprendidos de texto turco. Tras el preentrenamiento continuado sobre 35.000 millones de tokens (aproximadamente el 70 % en turco), se aplicó un postentrenamiento específico para chat en turco, llamada nativa a herramientas, respuesta anclada a un texto dado, respuestas breves para uso por voz y matemáticas.

La ficha corresponde a los pesos bf16 para transformers, fine-tuneados desde ufakai/ufakzeka-2-base (el checkpoint posterior al preentrenamiento continuado, publicado por separado). Los cuantizados GGUF Q4_K_M y Q3_K_M se distribuyen en el repositorio ufakai/ufakzeka-2-GGUF y funcionan con llama.cpp en CPU, GPU y navegador. El modelo es relevante porque documenta con transparencia sus debilidades medidas (inglés, código e instrucciones en inglés por debajo de la referencia Qwen3.5-2B instruct, y una precisión estricta de tool calling del 54 % en turco), lo que facilita una evaluación realista antes de llevarlo a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (parte de texto de Qwen/Qwen3.5-2B-Base, transformer) |
| Parámetros totales | 1.507.483.456 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (transformers); GGUF Q4_K_M y Q3_K_M en ufakai/ufakzeka-2-GGUF |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo reutiliza la parte de texto del base Qwen3.5-2B-Base y sustituye su vocabulario por uno de 65.536 tokens que añade 20.000 tokens nuevos aprendidos de texto turco, lo que reduce el coste de tokenización en turco y mejora la eficiencia del contexto útil. Sobre esa base se hizo un preentrenamiento continuado con 35.000 millones de tokens, aproximadamente el 70 % de ellos en turco. El checkpoint resultante es ufakai/ufakzeka-2-base, publicado por separado con sus propias evaluaciones.

El postentrenamiento combina conjuntos de datos supervisados y de alineamiento muy heterogéneos: datos turcos de instrucciones y conversación (tohum-tr-talimat, Marul-SFT-TR, Turkish-SFT-Dataset-v1.0, everyday-conversations-tur, lavoir-dialogues-tr), matemáticas (OpenMathReasoning, Nemotron-SFT-Math-v4, orca-math-word-problems-200k, gsm8k, megazeka-kesir-tr-steps, megazeka-denklem-tr-steps), tool calling en turco e inglés (turkish-tool-calling-10k, turkish-function-calling-20k, ituperceptron/turkish-tool-calling, turkish-hermes-function-calling, oellm-eu-tooluse-v1, When2Call, Nemotron-SFT-Agentic-v4), código (OpenCodeInstruct, Magicoder-OSS-Instruct-75K), QA anclada a texto (WikiRAG-TR, turkish-extractive-qa-1.5m), mezclas generales (tulu-3-sft-mixture, smol-smoltalk) y seguridad (Nemotron-SFT-Safety-v2). Se realizó una última pasada de entrenamiento para reducir que el modelo copiase sus respuestas anteriores cuando se le pide continuar, alargar o reescribir. No se indica en la información disponible si hubo RLHF o DPO; la única referencia a RL es el uso del conjunto Nemotron-RL-instruction_following en el postentrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno en turco, con inglés como idioma secundario.
- Razonamiento matemático, con entrenamiento específico en problemas de aritmética, fracciones y ecuaciones.
- Llamada nativa a herramientas (tool calling / function calling) en turco e inglés, con selección de función y generación de argumentos.
- Respuesta anclada a un texto proporcionado (grounded QA), optimizada para el formato de texto de sistema con contexto que se describe en la documentación de uso.
- Respuestas breves orientadas a uso por voz.
- Capacidad parcial de seguir instrucciones de reescritura, continuación y alargamiento de texto.
- Generación de código: presente en el entrenamiento, pero medida como punto débil.

## Casos de uso

- Asistente de chat en turco para atención al cliente: el modelo gestiona conversaciones multi-turno con un vocabulario optimizado para turco (65.536 tokens, 20.000 nuevos) y respuestas breves adecuadas para interfaces conversacionales y de voz.
- Agente con herramientas en entornos turcohablantes: con una precisión de selección de función del 96,0 % en el conjunto de prueba turco de 150 ítems, es viable para flujos donde la función se identifica con fiabilidad y los argumentos se validan antes de ejecutar.
- Preguntas y respuestas sobre documentación en turco (RAG): usando el formato de texto de sistema anclado con el que fue entrenado, alcanza 63,9 F1 en XQuAD-tr con un 3,7 % de rechazos incorrectos, adecuado para asistentes de base documental.
- Dictado y asistentes de voz: las respuestas cortas para uso hablado reducen la latencia percibida y el coste de síntesis de voz en asistentes de audio en turco.
- Despliegue en navegador o en entornos sin GPU: los GGUF Q4_K_M y Q3_K_M permiten ejecutar el modelo con llama.cpp en CPU y en el navegador, útil para demos y aplicaciones cliente sin infraestructura.
- Apoyo educativo en matemáticas básicas en turco: el entrenamiento con fracciones y ecuaciones en turco (megazeka-kesir-tr-steps, megazeka-denklem-tr-steps) lo hace apto para ejercicios guiados de nivel escolar, con verificación humana de resultados.
- Clasificación y extracción ligera en pipelines turcos: con 1.507 millones de parámetros en bf16 y cuantización a 4 bits, puede ejecutarse en hardware modesto para tareas de extracción de campos o resumen de documentos, siempre con validación posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card frente a la referencia Qwen3.5-2B instruct ejecutada con el mismo harness:

| Benchmark | ufakzeka-2 | Qwen3.5-2B instruct (referencia) |
|---|---|---|
| GSM8K (inglés) | 63,0 | 73,3 |
| MMLU (inglés) | 52,6 | 58,9 |
| HumanEval+ | 29,3 | 50,6 |
| MBPP+ | 39,2 | 46,3 |
| IFEval (prompt strict) | 55,6 | 65,2 |
| XQuAD-tr (formato grounded) | 63,9 F1 | no disponible |
| XQuAD-tr (instrucción, texto y pregunta en un mensaje) | 57,2 F1 | no disponible |

Otros resultados comunicados:

| Prueba | Resultado |
|---|---|
| Tool calling estricto en turco (150 ítems) | 54,0 % |
| Tool calling con todos los argumentos presentes en la petición (89 ítems) | 89,9 % |
| Selección de función correcta (turco) | 96,0 % (rango de checkpoints vecinos: 84,0-96,0) |
| Rechazo incorrecto en XQuAD-tr, formato grounded | 3,7 % |
| Rechazo incorrecto en XQuAD-tr, formato empaquetado | 10,3 % |
| Copia o repetición en peticiones de continuación (218 casos) | 48 (antes de la última pasada: 132) |
| Conversaciones encadenadas fallidas | 27 de 41 |
| Peticiones de texto largo con al menos el 90 % de los párrafos pedidos | 4 de 41 |
| Conversaciones reales con longitud incorrecta de respuesta | aproximadamente 14 % |

En la tabla comparativa publicada por los autores, dos modelos de 4B superan a ufakzeka-2: uno en 16 de 24 filas medidas y el otro en 15 de 20.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 3 GB solo para pesos, más el coste de la caché KV; el repositorio ocupa 3,0 GB.
- Cuantización Q4_K_M: aproximadamente 1 GB de pesos, ejecutable en CPU con llama.cpp.
- Cuantización Q3_K_M: por debajo de 1 GB, adecuada para entornos con memoria muy limitada o navegador.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM en bf16; en cuantización Q4_K_M y Q3_K_M funciona en GPU con 2 GB y en CPU sin GPU dedicada.
- Opciones de despliegue: transformers (pesos bf16), llama.cpp (GGUF Q4_K_M y Q3_K_M), y endpoints compatibles; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (según fuentes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ufakzeka-2 | 1.507 M | no disponible | GSM8K EN 63,0; MMLU EN 52,6; HumanEval+ 29,3; tool calling estricto TR 54,0 % | apache-2.0 | Hugging Face (bf16 y GGUF), demo web |
| Qwen3.5-2B instruct (referencia) | no disponible | no disponible | GSM8K EN 73,3; MMLU EN 58,9; HumanEval+ 50,6; MBPP+ 46,3; IFEval 65,2 | no disponible | no disponible en la información |
| Modelos comparados de 4B (sin identificar) | 4B | no disponible | Superan a ufakzeka-2 en 16 de 24 filas (uno) y en 15 de 20 (otro) | no disponible | no disponible |
| ufakai/ufakzeka-2-base | 1.507 M | no disponible | Publicado con sus propias evaluaciones | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Inglés, código y seguimiento de instrucciones en inglés están por debajo de la referencia Qwen3.5-2B instruct: GSM8K 63,0 frente a 73,3; MMLU 52,6 frente a 58,9; HumanEval+ 29,3 frente a 50,6; MBPP+ 39,2 frente a 46,3; IFEval 55,6 frente a 65,2. Los autores no alcanzaron su objetivo de mantenerse a 3 puntos o menos.
- La precisión estricta de tool calling en turco es del 54,0 %, por debajo del objetivo del 60 %. En los 61 ítems no puntuables exactamente, el modelo inventó un valor en 4 casos (6,6 %); en el resto pidió el dato.
- La selección de función del 96,0 % corresponde a un máximo entre checkpoints vecinos (rango 84,0-96,0) y no debe leerse como nivel estable.
- El QA anclado funciona mejor con el formato de texto de sistema grounded; en el formato empaquetado el rechazo incorrecto sube al 10,3 %.
- La reparación de la copia de respuestas previas es parcial: persiste en 48 de 218 peticiones de continuación y fallan 27 de 41 conversaciones encadenadas. La escritura de textos largos es débil (4 de 41 peticiones con al menos el 90 % de los párrafos pedidos).
- En aproximadamente el 14 % de conversaciones reales la longitud de respuesta fue incorrecta, sobre todo demasiado corta en tareas de escritura larga.
- Afirma hechos que no tiene: en una lectura ciega de 280 conversaciones turcas reales, evaluadores automáticos marcaron al menos un hecho incorrecto en una proporción que no se detalla en la información disponible.
- Licencia Apache 2.0, por lo que no hay restricción de uso comercial declarada.
- Longitud de contexto no disponible en la información: conviene verificarla empíricamente antes de estimar capacidades de conversación larga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/ufakzeka-2
- Modelo original: https://huggingface.co/ufakai/ufakzeka-2
- Cuantizados GGUF: https://huggingface.co/ufakai/ufakzeka-2-GGUF
- Modelo base: https://huggingface.co/ufakai/ufakzeka-2-base
- Paper: https://arxiv.org/abs/2612.39131
- Código: https://github.com/ufakai/ufakzeka-2
- Demo en navegador (chat): https://sohbet.ufakzeka.com/en
- Documentación y post de investigación: https://ufakzeka.com/en/ufakzeka-2
- Plataforma que archiva: https://veripazari.com.tr
