# Wa1k3r/Inkling-2-Mini-8Q-RCO-GCQ

## Resumen

Inkling-2-Mini 8Q RCO-GPTQ es una cuantización de 8 bits del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario Wa1k3r y empaquetada en un único fichero GGUF de 18,3 GB. El modelo base es un mixture of experts con arquitectura de transformer en bucle (looped transformer): 24 capas en las que las 12 centrales se ejecutan tres veces con pesos compartidos, 128 expertos por capa con 8 activos por token, y un total de 26.388.288.144 parámetros. La cuantización está diseñada específicamente para ejecutar una ventana de contexto de 524.288 tokens en una única GPU de 24 GB.

La relevancia de esta ficha no está en el modelo base sino en la estrategia de cuantización: en lugar de decodificar y recuantizar los expertos (que ya vienen en formato NVFP4 de 4 bits del proveedor), el fichero copia los expertos bit a bit y aplica Q8_0 con redondeo calibrado GPTQ únicamente a las 176 matrices de atención. Esto reduce el peso a 17,62 GB y deja margen para las cachés de contexto largo. Además, el fichero incluye la cabeza de borrador (draft head) del propio modelo para decodificación especulativa, con 54 tensores y 0,64 GB.

Un aspecto crítico es que el fichero no es compatible con llama.cpp estándar: requiere LexiEngine, un motor de inferencia escrito en Rust sobre Vulkan, y está pensado para GPU AMD Radeon (medido en una RX 7900 XTX). La licencia del modelo base es Apache-2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts con transformer en bucle (looped transformer); 24 capas, las 12 centrales ejecutadas 3 veces con pesos compartidos (48 aplicaciones de capa por token) |
| Parametros totales | 26.388.288.144 |
| Parametros activos | 128 expertos por capa, 8 activos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 524.288 tokens (20 capas con ventana de 1.024 tokens y 4 capas con contexto completo) |
| Tipos de cuantizacion | Expertos en NVFP4 (4-bit float del proveedor, copiados bit a bit); matrices de atención en Q8_0 con GPTQ; resto en Q8_0 o formato original; cachés de 4 bits |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero único de 18.263.767.520 bytes; 17,62 GB de pesos) |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts con una innovación estructural poco habitual: un transformer en bucle. De las 24 capas, las 12 centrales se reutilizan tres veces con los mismos pesos, de modo que cada token atraviesa 48 aplicaciones de capa y el runtime mantiene 48 cachés. Cada capa aloja 128 expertos, de los que se activan 8 por token. La atención es híbrida: 20 capas operan con una ventana local de 1.024 tokens y 4 capas ven el contexto completo, lo que permite sostener ventanas de hasta 524.288 tokens con un coste de caché contenido.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Lo que sí documenta esta ficha es el proceso de cuantización: LexiPanel Quant Forge ejecutó 16 ventanas de calibración de 512 tokens a través del modelo en precisión completa, registró las entradas de cada matriz de atención y ajustó las 176 matrices con GPTQ. Como ejemplo del efecto, una matriz de 8 bits pasó de un error de salida de 6,48 con redondeo simple a 0,90 con ajuste. Los expertos no se tocan, lo que evita la doble cuantización que produciría un fichero de 27,8 GB. La decodificación especulativa se apoya en la draft head empaquetada en el propio fichero.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline declarado de text-generation.
- Razonamiento de múltiples pasos y recuperación de información en contextos muy largos: en la prueba documentada se recuperaron 10 de 10 hechos plantados a lo largo de 523.264 tokens, desde el 1 % hasta el 99 % de la longitud del prompt.
- Decodificación especulativa integrada mediante la draft head del modelo, con hasta 5,7 tokens por paso a 16k de contexto.
- Procesamiento de documentos extensos en una sola pasada gracias a la ventana de 524.288 tokens.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios y documentación técnica completos: con 524.288 tokens de contexto, el modelo puede ingerir un codebase mediano o un conjunto de especificaciones en una sola pasada y responder preguntas cruzadas sin trocear el material, algo que en una GPU de 24 GB no es viable con cuantizaciones estándar.
- Recuperación de información en corpus legales o contractuales: la prueba de 10 de 10 hechos a lo largo de medio millón de tokens respalda su uso para localizar cláusulas concretas en expedientes extensos, donde la posición del dato dentro del documento es impredecible.
- Asistente local de larga conversación: el modelo mantiene 48 cachés de capa con 524.288 posiciones, lo que permite sesiones multi-turno muy prolongadas sin truncar el historial, útil en entornos con requisitos de privacidad donde no se puede enviar el contexto a la nube.
- Inferencia en estación de trabajo con GPU de consumo: al caber entero (pesos, cachés y scratch) en una RX 7900 XTX de 24 GB, es adecuado para prototipado y desarrollo local de aplicaciones de contexto largo sin depender de clústeres.
- Generación de resúmenes de actas, transcripciones o informes de cientos de miles de tokens: el throughput medido de 787,6 tok/s en fase de prompt (11 minutos para 523.264 tokens) hace viable procesar documentos masivos por lotes en una sola máquina.
- Aceleración mediante decodificación especulativa en cargas interactivas: a 16k de contexto la draft head eleva la generación de 56,1 a 105,7 tok/s (1,9 veces), lo que mejora la experiencia en aplicaciones de chat o autocompletado con prompts de tamaño medio.
- Evaluación e investigación de cuantización: el fichero documenta métricas de divergencia (KL y coincidencia de token superior) frente a los pesos publicados, lo que lo convierte en material útil para estudiar el impacto de GPTQ y de las cachés de 4 bits en modelos MoE con bucles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento documentados son mediciones de inferencia y de divergencia de la cuantización:

| Metrica | Valor |
|---|---|
| Prompt de 4.096 tokens, velocidad de prompt | 2.417 tok/s |
| Prompt de 16.384 tokens, velocidad de prompt | 2.300 tok/s |
| Prompt de 523.264 tokens, velocidad de prompt | 787,6 tok/s (11 min 4 s) |
| Generación, prompt de 4.096, sin draft head | 66,3 tok/s |
| Generación, prompt de 16.384, sin draft head | 64,9 tok/s |
| Generación, prompt de 16.384, con draft head | 105,7 tok/s (5,7 tokens por paso) |
| Generación, prompt de 523.264, sin draft head | 40,1 tok/s |
| Generación, prompt de 523.264, con draft head | 39,6 tok/s (3,0 tokens por paso; 37,0 tok/s en plano en la misma ejecución) |
| Recuperación a 523.264 tokens | 10 de 10 |
| Divergencia KL, cachés sin redondear | 0,00141 (99,02 % mismo token superior) |
| Divergencia KL, cachés de 4 bits | 0,00549 (97,56 % mismo token superior) |
| Test de aceptación de Quant Forge | KL 0,00214 (límite 0,02), mismo token superior 99,02 % (mínimo 95 %) |

Medido en una Radeon RX 7900 XTX (24 GB), Intel i7-9700, Linux y Vulkan, con decodificación greedy y filas de caché de 4 bits.

## Requisitos de hardware

- VRAM estimada: 17,62 GB de pesos + 5,02 GB de cachés a 524.288 posiciones (48 slots) + 0,58 GB de scratch = aproximadamente 23,2 GB, todo residente en la tarjeta.
- GPU recomendada: Radeon RX 7900 XTX (24 GB), la configuración sobre la que se midió. No hay datos de otras GPU en la información disponible.
- Cabe en GPU de consumo de 24 GB; no cabe en tarjetas de 16 GB o menos con el contexto completo.
- Motor de despliegue: LexiEngine (Vulkan, escrito en Rust). No es un fichero compatible con llama.cpp estándar. Requiere la imagen de LexiSuite versión 4431349 (12/10/2026) o posterior; la imagen de pruebas 3a376f8 o superior es necesaria para leer la draft head desde el fichero.
- Throughput: 66,3 tok/s de generación con prompt corto sin draft head y 105,7 tok/s con draft head a 16k; 40,1 tok/s a 524k. Velocidad de prompt de 2.417 tok/s a 4k y 787,6 tok/s a 523k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini 8Q RCO-GPTQ (este) | 26,4 B totales, 8 expertos activos | 524.288 | GGUF 18,3 GB, expertos NVFP4, atención Q8_0 GPTQ | Apache-2.0 | Requiere LexiEngine (Vulkan); draft head incluida |
| Inkling-2-Mini (base) | 26,4 B totales, 8 expertos activos | 524.288 | Pesos publicados en precisión completa / NVFP4 | Apache-2.0 | No cabe en 24 GB sin cuantizar |
| Conversión estándar a 8 bits del mismo base | 26,4 B totales | 524.288 | GGUF 27,8 GB | Apache-2.0 | No cabe en una GPU de 24 GB |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- El fichero no es compatible con llama.cpp ni con motores GGUF estándar: depende de LexiEngine y de la imagen de LexiSuite indicada, lo que limita su portabilidad y lo ata a un stack concreto.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de desplegar en producción.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- Las cachés de 4 bits son la principal fuente de error de la cuantización (KL de aproximadamente 0,005 frente a 0,002 con cachés de 8 bits), por encima del error introducido por el fichero de pesos.
- Con cachés de 4 bits, el fichero ajustado con GPTQ queda dentro del ruido frente a la versión de redondeo simple (KL 0,00549 frente a 0,00499); la mejora del ajuste es pequeña y no se manifiesta en ese régimen.
- La draft head aporta menos a gran profundidad de contexto (3,0 tokens por paso y sin ganancia neta a 524k) porque su propia atención sobre el contexto consume parte del ahorro.
- No hay datos publicados de sesgos, tasa de alucinación ni evaluaciones de seguridad en la información disponible.
- El rendimiento medido corresponde a una única GPU AMD y a ejecuciones únicas con decodificación greedy; no hay datos de latencia en otras arquitecturas ni en despliegues multi-usuario.
- La ventana efectiva depende del reparto híbrido de atención (20 capas locales de 1.024 tokens y 4 globales), por lo que la calidad en tareas que exigen atención densa a todo el contexto puede diferir de la de un modelo con atención completa.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GCQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite (motor y herramientas): https://huggingface.co/Wa1k3r/LexiSuite
