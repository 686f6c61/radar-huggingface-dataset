# Shaxiel/MythoMax-L2-13B-GGUF

## Resumen
MythoMax L2 13B en formato GGUF es una cuantización comunitaria del modelo Gryphe/MythoMax-L2-13b, un modelo de lenguaje de tipo Llama 2 de 13.015.864.320 parámetros (13,02 mil millones) orientado a generación de texto y, muy especialmente, a roleplay y escritura creativa en inglés. La conversión la publica el usuario Shaxiel en Hugging Face, con identificador Shaxiel/MythoMax-L2-13B-GGUF, y el repositorio original cuantizado por TheBloke es TheBloke/MythoMax-L2-13B-GGUF.

El problema que resuelve es el de ejecutar localmente un modelo de 13B en hardware de consumo o servidores modestos, en lugar de requerir una GPU con memoria suficiente para pesos fp16. El formato GGUF, introducido por el equipo de llama.cpp el 21 de agosto de 2023 en sustitución de GGML, aporta mejor tokenización, soporte de tokens especiales y metadatos extensibles, y es compatible con llama.cpp, KoboldCpp, text-generation-webui, LM Studio, Faraday.dev, llama-cpp-python, ctransformers y candle.

Es relevante ahora porque es una conversión recentísima (creada y actualizada el 25 de diciembre de 2026) que no registra descargas ni "likes" en el Hub, por lo que debe considerarse un espejo de disponibilidad incierta frente al repositorio consolidado de TheBloke. No hay información publicada sobre contexto máximo en el material disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (tipo de modelo declarado en la model card: llama, familia Llama 2) |
| Parametros totales | 13.015.864.320 (13,02 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado; el repositorio de referencia de TheBloke ofrece variantes de 2, 3, 4, 5, 6 y 8 bits, pero el conjunto exacto publicado por Shaxiel no esta detallado |
| Idiomas soportados | en (ingles) |
| Licencia | other (con restricciones adicionales de la licencia Meta Llama 2, segun la model card heredada) |
| Formato de pesos | GGUF (GGUFv2) |

## Arquitectura y entrenamiento
La model card disponible no describe el procedimiento de entrenamiento de MythoMax L2 13B: no se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Lo unico que se declara es que el modelo base es Gryphe/MythoMax-L2-13b, de tipo Llama y con pesos originales sin cuantizar de 13.015.864.320 parametros en formato PyTorch (fp16), y que esta version es una conversion a GGUF de esos pesos.

El campo de la model card indica explícitamente que esta cuantización "es compatible con llama.cpp desde el 27 de agosto de 2023", en el commit d0cee0d36d5be95a0d9088b674dbb27354107221, lo que fija el formato en GGUFv2. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, modo de razonamiento ni similares). Las etiquetas del Hub indican la relación base_model:Gryphe/MythoMax-L2-13b y base_model:quantized:Gryphe/MythoMax-L2-13b.

## Capacidades
- Generación de texto en inglés, con enfoque declarado por el autor original en roleplay y escritura creativa de ficción.
- Plantilla de prompt personalizada con marcadores `### Instruction:` y `### Response:`, lo que permite concatenar un mensaje de sistema y una instrucción.
- Sugerencia específica de uso conversacional: la plantilla recomienda formular la instrucción como "Write <CHAR NAME>'s next reply in a chat between <YOUR NAME> and <CHAR NAME>. Write a single reply only." para obtener una única respuesta de personaje.
- No hay evidencia en la información disponible de soporte de tool calling o function calling.
- No hay evidencia de capacidades de visión, audio ni multimodalidad.
- No hay información sobre razonamiento multi-paso, uso como agente ni modo de pensamiento.
- Multilingüe: no; el modelo está etiquetado únicamente como inglés (`en`).

## Casos de uso
- Escritura interactiva y roleplay local: el modelo está diseñado para responder como un personaje concreto dentro de un diálogo de dos interlocutores; la plantilla de prompt incluida genera una única réplica de personaje por turno, adecuada para narrativa interactiva.
- Simulador de personajes para prototipado de videojuegos: permite crear NPC conversacionales en inglés sobre hardware de consumo sin depender de una API externa, usando KoboldCpp o Faraday.dev como cliente.
- Generación de ficción asistida: ayuda a continuar escenas, mantener la voz de un personaje y producir diálogos dentro de un contexto de historia, gracias a su ajuste específico a narrativa creativa.
- Evaluación comparativa de cuantizaciones: al disponer de variantes GGUF de 2 a 8 bits en el repositorio de referencia de TheBloke, permite medir el impacto de la cuantización en perplejidad y calidad de la prosa ejecutando el modelo en CPU y GPU con llama.cpp.
- Despliegue de un asistente de chat interno en entornos sin salida a Internet: se sirve mediante llama-cpp-python o ctransformers, que exponen servidores compatibles con la API de OpenAI y permiten integrarlo con LangChain.
- Estudio de ecosistemas de cuantización: sirve como ejemplo práctico de migración de pesos PyTorch a GGUFv2 y de verificación de compatibilidad de metadatos y tokenización frente a GGML.
- Aplicaciones educativas de redes neuronales locales: permite ilustrar la carga de un modelo de 13B en VRAM limitada usando mmap de llama.cpp y cuantizaciones de 4 y 5 bits.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible como dato oficial. Como referencia de cálculo directo, 13,02 mil millones de parámetros implican aproximadamente 26 GB en fp16; en GGUF de 4 bits el peso se reduce a unos 7-8 GB, y en 2 bits a unos 4 GB o menos. Los rangos concretos no están verificados en la documentación.
- GPU recomendadas: no indicadas por el autor. Por volumen de pesos, un modelo de este tamaño encaja típicamente en GPUs de 24 GB (RTX 3090, RTX 4090, A6000) con cuantizaciones de 4 a 6 bits, y en A100 u H100 con cuantizaciones superiores o fp16. Los clientes listados incluyen soporte de aceleración por GPU en text-generation-webui, KoboldCpp, LM Studio, Faraday.dev, llama-cpp-python y ctransformers.
- Consumer GPU: no hay confirmación explícita en el material; la disponibilidad de cuantizaciones de 2 a 8 bits apunta a que las variantes bajas están pensadas para GPU de consumo y ejecución en CPU.
- Opciones de despliegue: llama.cpp (CLI y servidor), text-generation-webui, KoboldCpp, LM Studio, LoLLMS Web UI, Faraday.dev, ctransformers, llama-cpp-python y candle. Compatible con GGUFv2 desde el commit d0cee0d36d5be95a0d9088b674dbb27354107221 de llama.cpp. También existe el repositorio GPTQ y AWQ de TheBloke para inferencia en GPU.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio en el Hub: 98,7 GB (incluye el conjunto completo de archivos cuantizados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shaxiel/MythoMax-L2-13B-GGUF | 13,02 B | no disponible | other | 0 descargas, 0 likes | Espejo reciente de una cuantización |
| TheBloke/MythoMax-L2-13B-GGUF | 13,02 B | no disponible | other | Repositorio de referencia citado en la model card | Variantes de 2, 3, 4, 5, 6 y 8 bits |
| Gryphe/MythoMax-L2-13b | 13,02 B | no disponible | other | Repositorio original | Pesos fp16 en PyTorch, sin cuantizar |
| TheBloke/MythoMax-L2-13B-GPTQ | 13,02 B | no disponible | other | Repositorio citado | Cuantización GPTQ para GPU |
| TheBloke/MythoMax-L2-13B-AWQ | 13,02 B | no disponible | other | Repositorio citado | Cuantización AWQ para GPU |

## Limitaciones y advertencias
- Solo idioma inglés: el modelo está etiquetado únicamente con `en`; su uso en castellano no está respaldado por la documentación.
- Contexto no documentado: no hay información sobre la longitud máxima de contexto, lo que impide garantizar conversaciones largas sin truncamiento.
- Licencia dual y ambigua: la model card heredada indica licencia `other` del autor original y, además, la sujeción a los términos de la licencia Meta Llama 2, con la propia advertencia de que no existe una posición oficial de Hugging Face sobre cómo se combinan ambas. Debe consultarse el repositorio original antes de cualquier uso comercial.
- Alucinaciones y sesgos: no hay datos publicados sobre evaluación de sesgos ni tasas de alucinación; el modelo es una cuantización de un modelo de 13B de 2023-2024, sin evaluaciones verificables en esta información.
- Repositorio de escasa trazabilidad: la conversión tiene 0 descargas y 0 likes, y la model card está copiada del repositorio de TheBloke, cuyos datos de autor aparecen como `quantized_by: TheBloke`; el autor de esta conversión concreta no detalla el conjunto de archivos ni los checksums.
- Campo `inference: false` en la model card original y pipeline no disponible: no hay metadatos que confirmen validación de la carga en cliente concreto.
- Tamaño anómalo del repositorio: 98,7 GB para variantes cuantizadas de un modelo de 13B es coherente con múltiples archivos GGUF y artefactos de gran tamaño, pero conviene verificar disco antes de descargar.
- No apto para tareas de tool calling, agentes o razonamiento matemático avanzado, al no haber evidencia de esas capacidades en la documentación.

## Enlaces
- Repositorio GGUF de Shaxiel: https://huggingface.co/Shaxiel/MythoMax-L2-13B-GGUF
- Modelo original: https://huggingface.co/Gryphe/MythoMax-L2-13b
- Cuantización GGUF de referencia: https://huggingface.co/TheBloke/MythoMax-L2-13B-GGUF
- Cuantización GPTQ: https://huggingface.co/TheBloke/MythoMax-L2-13B-GPTQ
- Cuantización AWQ: https://huggingface.co/TheBloke/MythoMax-L2-13B-AWQ
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Commit de compatibilidad GGUFv2: https://github.com/ggerganov/llama.cpp/commit/d0cee0d36d5be95a0d9088b674dbb27354107221
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- KoboldCpp: https://github.com/LostRuins/koboldcpp
- LM Studio: https://lmstudio.ai/
- LoLLMS Web UI: https://github.com/ParisNeo/lollms-webui
- Faraday.dev: https://faraday.dev/
- ctransformers: https://github.com/marella/ctransformers
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- candle: https://github.com/huggingface/candle
