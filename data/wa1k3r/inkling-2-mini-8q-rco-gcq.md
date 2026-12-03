# Wa1k3r/Inkling-2-Mini-8Q-RCO-GCQ

## Resumen

Inkling-2-Mini 8Q RCO-GCQ es una cuantización de 8 bits del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario Wa1k3r. Se trata de un archivo GGUF de 18,26 GB diseñado específicamente para ejecutar el modelo completo, con una ventana de contexto de 524.288 tokens, en una única GPU de consumo con 24 GB de VRAM. El modelo base es un mixto de expertos (MoE) con arquitectura de transformer con bucles ("looped transformer"), desarrollado por Thinking Machines.

La relevancia de esta ficha radica en la estrategia de cuantización: en lugar de recodificar los expertos desde cero (lo que produciría un archivo de 27,8 GB que no cabría en 24 GB), el autor preserva los expertos en su formato original de 4 bits (NVFP4) copiados bit a bit, y aplica cuantización de 8 bits (Q8_0) con redondeo calibrado mediante GPTQ únicamente a las matrices de atención y al resto de tensores. Además, el archivo incluye la "draft head" del propio modelo (54 tensores, 0,64 GB) para decodificación especulativa, lo que permite acelerar la generación sin necesidad de un modelo borrador externo.

El archivo no es compatible con llama.cpp estándar: requiere LexiEngine, un motor de inferencia escrito en Rust que utiliza Vulkan, también desarrollado por el mismo autor. Esto lo convierte en una propuesta muy específica para hardware Radeon (probado en RX 7900 XTX) y para usuarios dispuestos a adoptar el ecosistema LexiSuite.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixto de expertos (MoE) con transformer en bucle ("looped transformer") |
| Parámetros totales | 26.388.288.144 (~26,4 mil millones) |
| Parámetros activos | 8 expertos de 128 por capa (dato de la model card; total de parámetros activos no disponible) |
| Longitud de contexto | 524.288 tokens (en 24 GB de VRAM con cachés de 4 bits) |
| Tipos de cuantización | Expertos en NVFP4 (4 bits, copiados del checkpoint); matrices de atención y resto en Q8_0 (8 bits) con GPTQ; cachés KV en 4 bits u 8 bits |
| Idiomas soportados | Inglés (según la model card; no se detallan más idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único de 18.263.767.520 bytes) |

## Arquitectura y entrenamiento

El modelo base es un mixto de expertos con 24 capas, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa y el runtime mantiene 48 cachés. Cada capa contiene 128 expertos, de los que se activan 8 por token. Veinte capas operan con una ventana de atención de 1.024 tokens y cuatro capas ven el contexto completo, lo que permite gestionar contextos muy largos con un coste de caché contenido.

El proceso de cuantización de esta ficha se realizó con la herramienta Quant Forge de LexiPanel en cuatro fases: calibración con 16 ventanas de 512 tokens a través del modelo en precisión completa, ajuste GPTQ de las 176 matrices de atención contra esas entradas, búsqueda RCO del mejor mix de formatos bajo un presupuesto de tamaño (que resultó en 8 bits para todas las matrices) y construcción final del archivo. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos y contexto largo: soporta hasta 524.288 tokens, con recuperación verificada de información plantada a lo largo de todo el contexto (10 de 10 en la prueba de retrieval a 523.264 tokens).
- Decodificación especulativa integrada mediante la draft head del propio modelo, incluida en el archivo GGUF.
- Ejecución local en GPU de consumo con 24 GB de VRAM.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, visión, audio ni otros idiomas distintos del inglés en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 524.288 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código de gran tamaño en una sola pasada, sin necesidad de fragmentación ni recuperación externa.
- Asistente conversacional local con memoria larga: permite mantener conversaciones multi-turno con historial extenso en una única GPU de 24 GB, adecuado para entornos de privacidad donde no se quiere enviar datos a la nube.
- Recuperación de información en corpus largos: la prueba de retrieval a 523.264 tokens (10 de 10) respalda su uso para preguntas sobre documentación técnica, contratos o informes extensos.
- Inferencia en hardware Radeon: es una de las pocas opciones documentadas para ejecutar un MoE de 26,4 mil millones de parámetros con contexto de 524k en una RX 7900 XTX mediante Vulkan.
- Prototipado e investigación en cuantización: el archivo sirve como referencia para estudiar el impacto de GPTQ frente al redondeo simple en matrices de atención, con métricas de divergencia KL publicadas.
- Generación de texto a alta velocidad en local: con la draft head, alcanza 105,7 tok/s a 16k de contexto en la RX 7900 XTX, útil para tareas interactivas de escritura o resumen.
- Evaluación de motores de inferencia alternativos: permite comparar LexiEngine con llama.cpp u otros motores en términos de velocidad y precisión para modelos MoE con bucles.

## Benchmarks y rendimiento

Rendimiento medido en una Radeon RX 7900 XTX (24 GB), Intel i7-9700, Linux, Vulkan, cachés de 4 bits, decodificación greedy:

| Longitud de prompt | Velocidad de prompt | Generación simple | Generación con draft head |
|---:|---:|---:|---:|
| 4.096 | 2.417 tok/s | 66,3 tok/s | no disponible |
| 16.384 | 2.300 tok/s | 64,9 tok/s | 105,7 tok/s (5,7 tokens por paso) |
| 523.264 | 787,6 tok/s (11 min 4 s) | 40,1 tok/s | 39,6 tok/s (3,0 tokens por paso) |

Precisión (divergencia frente a una ejecución de referencia de los pesos publicados, 1.024 posiciones):

| Archivo | Cachés sin redondear: KL / mismo token superior | Cachés de 4 bits: KL / mismo token superior |
|---|---|---|
| Este archivo (ajustado con GPTQ) | 0,00141 / 99,02% | 0,00549 / 97,56% |
| Redondeo simple | 0,00175 / 99,22% | 0,00499 / 97,56% |

Prueba de aceptación de la herramienta de cuantización en ventana reservada: KL 0,00214 frente a un límite de 0,02; mismo token superior 99,02% frente a un mínimo de 95%.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,62 GB de pesos + 5,02 GB de cachés (524.288 posiciones, 48 ranuras) + 0,58 GB de scratch = aproximadamente 23,2 GB en total.
- GPU probada: Radeon RX 7900 XTX (24 GB) con Vulkan.
- No cabe en GPUs de consumo con menos de 24 GB de VRAM si se quiere el contexto completo; para contextos menores podría reducirse el uso de caché, pero no se documentan medidas para otras configuraciones.
- Motor de despliegue: LexiEngine (Rust, Vulkan). No es compatible con llama.cpp estándar. Se requiere la imagen de pruebas `3a376f8` o posterior para aprovechar la draft head; la imagen `b753bf3` carga el archivo pero no lee la draft head.
- Latencia y throughput: ver tabla de benchmarks (66,3 tok/s a 4k, 40,1 tok/s a 523k en generación simple; 105,7 tok/s a 16k con draft head).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini 8Q RCO-GCQ (esta ficha) | 26,4 mil millones (MoE, 8 de 128 expertos activos) | 524.288 | Apache-2.0 | GGUF / LexiEngine (Vulkan) | Cuantización específica para 24 GB; draft head incluida |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 mil millones | no disponible | Apache-2.0 | safetensors | Pesos completos; requiere más VRAM o cuantización propia |
| Conversión estándar a 8 bits del mismo modelo | 26,4 mil millones | no disponible | Apache-2.0 | GGUF | 27,8 GB; no cabe en 24 GB con contexto largo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El archivo no es compatible con llama.cpp estándar; requiere LexiEngine, lo que limita su portabilidad y obliga a adoptar el ecosistema LexiSuite.
- Solo se documenta soporte de inglés; no hay información sobre otros idiomas.
- La cuantización introduce divergencia: con cachés de 4 bits, el KL es de aproximadamente 0,005 y el acierto del token superior del 97,56%, lo que puede afectar a tareas sensibles a la precisión.
- Con cachés de 4 bits, el archivo con redondeo simple obtiene métricas ligeramente mejores que este archivo ajustado con GPTQ (KL 0,00499 frente a 0,00549); la ventaja del ajuste es marginal en ese régimen.
- La draft head pierde eficacia a gran profundidad de contexto: a 523k tokens la ganancia es mínima (39,6 frente a 37,0 tok/s en la misma ejecución).
- El rendimiento medido corresponde a una única GPU y configuración (RX 7900 XTX, i7-9700, Vulkan); no se garantiza en otro hardware.
- No se documentan sesgos conocidos ni tasas de alucinación; se recomienda validación en producción.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de las herramientas asociadas.

## Enlaces

- [Hugging Face: Wa1k3r/Inkling-2-Mini-8Q-RCO-GCQ](https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GCQ)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [LexiSuite](https://huggingface.co/Wa1k3r/LexiSuite)
