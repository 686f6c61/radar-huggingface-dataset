# yasakani-dev/Inkling-2-Mini-YASAKANI-quality

## Resumen

Inkling-2-Mini-YASAKANI-quality es una conversión cuantizada del modelo Inkling-2 Mini desarrollado por Thinking Machines Lab, publicada por el usuario yasakani-dev para su uso con el motor de inferencia YASAKANI. No se trata de un modelo nuevo ni de un ajuste fino: los pesos originales se han recuantizado para reducir el tamaño del repositorio de 19,5 GB a 15,05 GB y permitir la ejecución en una única GPU NVIDIA de consumo con 24 GB o más bajo Windows.

El modelo base es un transformer de arquitectura híbrida con mezcla de expertos (MoE), atención estándar y una torre visual separada, además de un drafter para decodificación especulativa. La conversión conserva el tokenizador, la plantilla de chat y la configuración originales, y aplica cuantización NVFP4 (4 bits con escala de 8 bits por cada 16 valores) y MXFP8 (8 bits con exponente compartido por cada 32 valores) según el tipo de matriz.

Su relevancia es práctica: elimina la barrera de descargar y convertir manualmente el modelo publicado, y ofrece un formato verificado con sumas SHA-256 y un autochequeo de tokens greedy. La fidelidad respecto al original es alta (divergencia KL de 0,0110 y 96,0 % de coincidencia en el token más probable sobre 14.024 posiciones evaluadas), aunque no se han medido métricas de precisión en tareas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), torre visual y drafter de decodificación especulativa (arquitectura `inkling2` en el manifiesto YASAKANI) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (contexto usado en las pruebas de rendimiento y en el manifiesto) |
| Tipos de cuantización | NVFP4 (4 bits, escala de 8 bits por cada 16 valores), MXFP8 (8 bits, exponente compartido por cada 32 valores), 4 bits para el drafter (esquema d4) |
| Idiomas soportados | inglés (en) y japonés (ja) |
| Licencia | Apache-2.0, sujeta además a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | `.yskn` (formato propio de YASAKANI); configuración y tokenizador en JSON/Jinja estándar |

## Arquitectura y entrenamiento

El modelo base Inkling-2 Mini emplea una arquitectura transformer con mezcla de expertos: las capas 0 a 19 contienen expertos publicados originalmente en 4 bits y las capas 20 a 23 en 8 bits, que en esta conversión se reempaquetaron a 4 bits. Las proyecciones de atención (query, compuerta de salida y proyección de salida) se almacenan en NVFP4, mientras que el resto de matrices densas y el embedding usan MXFP8. El router, las normas, las convoluciones y los tensores pequeños se conservan tal como se publicaron. La torre visual (`model.visual.*`) se copia sin recuantizar en bfloat16 dentro del archivo `inkling_2_mini_vision.yskn`.

La conversión se realizó con la herramienta `tools/convert/inkling2_convert.py --scheme quality` del repositorio YASAKANI (versión 0.3.1) a partir de la revisión `ed40e7da625f594fc9c4990f5f66be24873c22d7` del modelo original, publicada el 20 de noviembre de 2026. No hubo entrenamiento ni ajuste fino: solo recuantización y reempaquetado. El drafter se reescribió en 4 bits (209,7 MB frente a los 636 MB originales) y se incluye un autochequeo (`selfcheck.json`) con los tokens greedy esperados generados por una ejecución de referencia sobre estos mismos pesos.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento con modo de pensamiento (thinking), desactivable en las pruebas de rendimiento.
- Generación de código, incluido en las ventanas de evaluación de fidelidad.
- Procesamiento de imágenes mediante la torre visual incluida, aunque el motor YASAKANI 0.3.4 y anteriores son solo texto y no la utilizan.
- Decodificación especulativa con drafter integrado, que acelera la generación sin alterar la salida (el modelo verifica cada conjetura y descarta las que no habría elegido).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local en inglés o japonés: el modelo gestiona diálogos multi-turno con una ventana de 32.768 tokens y cabe en una RTX 5090 con 24 GB, lo que permite desplegarlo en estaciones de trabajo sin depender de la nube.
- Generación de código en un flujo de desarrollo individual: con 203,8 tokens/s en greedy y modo thinking desactivado, es adecuado para autocompletado y generación de fragmentos en un IDE local bajo Windows.
- Prototipado de aplicaciones de razonamiento con modo thinking: permite comparar respuestas con y sin cadena de pensamiento usando el mismo motor y los mismos pesos, útil para evaluar el coste de latencia frente a calidad.
- Procesamiento de documentación bilingüe inglés-japonés: la combinación de contexto largo y soporte de ambos idiomas lo hace apto para resumir o extraer información de documentos técnicos en estas lenguas.
- Evaluación de motores de inferencia: al incluir `selfcheck.json` y sumas SHA-256 verificables, sirve como referencia reproducible para validar instalaciones de YASAKANI o comparar su rendimiento con otros motores.
- Investigación sobre cuantización: la métrica de divergencia KL frente al modelo publicado (0,0110) y la coincidencia del 96,0 % en el token más probable permiten estudiar el impacto de NVFP4 y MXFP8 en la distribución de salida.
- Despliegue de una sola petición concurrente en entornos de demostración: el motor solo procesa una solicitud a la vez en las versiones probadas, lo que encaja en demos y entornos de evaluación, no en servicios de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card indica explícitamente que la precisión en tareas no se midió. Los únicos datos cuantitativos son de fidelidad y velocidad:

| Métrica | Valor |
|---|---|
| Divergencia KL frente al modelo publicado | 0,0110 (43 ventanas de texto, 14.024 posiciones) |
| Coincidencia en el token más probable | 96,0 % |
| Throughput sin drafter (RTX 5090, Windows 11, YASAKANI 0.3.1) | 203,8 tokens/s |
| Throughput con drafter (`--draft auto`) | 225,9 tokens/s |
| Memoria asignada a contexto de 32.768 tokens | 18,9 GB sin drafter / 19,5 GB con drafter |

Las pruebas de velocidad usaron decodificación greedy, thinking desactivado, 256 tokens, media de 4 prompts, mediana de 3 ejecuciones y una petición a la vez.

## Requisitos de hardware

- VRAM estimada: 18,9 GB sin drafter y 19,5 GB con drafter a contexto de 32.768 tokens; se recomienda una GPU con al menos 24 GB.
- GPU probada: una NVIDIA RTX 5090 bajo Windows 11. El motor utiliza solo el cómputo de propósito general de la GPU (sin tensor cores) y multiplica las matrices de 4 y 8 bits directamente, sin decodificarlas antes.
- GPU de consumo: cabe en RTX 5090 y, por capacidad de VRAM, en modelos de 24 GB o más; no se han publicado pruebas en otras GPU.
- Opciones de despliegue: exclusivamente el motor YASAKANI 0.3.1 o superior (Windows). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 203,8 tokens/s sin drafter y 225,9 tokens/s con drafter en la configuración probada, con una sola petición concurrente.
- Almacenamiento: 15,9 GB para el repositorio completo; el archivo de pesos principal ocupa 15,05 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-YASAKANI-quality | no disponible | 32.768 | NVFP4 + MXFP8 | Apache-2.0 + política de uso | Hugging Face, motor YASAKANI |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | bfloat16 y variantes publicadas | Apache-2.0 + política de uso | Hugging Face, requiere conversión para YASAKANI |
| Otras alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de otros modelos comparables en parámetros, contexto o rendimiento, por lo que no es posible establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Estado experimental: probado únicamente con YASAKANI 0.3.4 y anteriores, en modo texto, una petición a la vez, en una RTX 5090 con Windows 11.
- No es una versión oficial de Thinking Machines Lab ni está respaldada por ellos; es una conversión de terceros.
- La Model Acceptable Use Policy del modelo original se aplica también a estos pesos modificados y debe leerse antes de su uso.
- La torre visual está incluida pero no se utiliza en las versiones del motor probadas; el soporte multimodal es, por tanto, no funcional en la práctica con esta versión.
- Solo se declaran los idiomas inglés y japonés; el rendimiento en castellano no está verificado.
- La fidelidad se midió como divergencia respecto a las probabilidades del modelo publicado, no como precisión en tareas; no hay garantía de calidad en benchmarks.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero son inherentes a los modelos de lenguaje y no se han evaluado en esta conversión.
- El motor no usa tensor cores y procesa una sola petición concurrente, lo que limita su uso en producción de alta carga.
- La licencia Apache-2.0 permite uso comercial, pero la política de uso adicional puede imponer restricciones que deben verificarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yasakani-dev/Inkling-2-Mini-YASAKANI-quality
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor YASAKANI: https://github.com/yasakani-dev/yasakani
- Guía de inicio rápido de YASAKANI para Inkling-2 Mini: https://github.com/yasakani-dev/yasakani#inkling-2-mini
- Política de uso aceptable del modelo: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentación del formato YASAKANI: `docs/FORMAT.md` (sección 10.6) en el repositorio del motor
