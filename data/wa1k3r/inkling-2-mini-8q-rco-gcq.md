# Wa1k3r/Inkling-2-Mini-8Q-RCO-GCQ

## Resumen

Inkling-2-Mini 8Q RCO-GCQ es una cuantización de 8 bits del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Wa1k3r. El modelo base es un mixture of experts con arquitectura de transformer con bucles (looped transformer): 24 capas de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa. Dispone de 128 expertos por capa con 8 activos por token y una longitud de contexto de 524.288 tokens.

La relevancia de esta ficha concreta reside en el empaquetado: el archivo GGUF de 18,26 GB mantiene los expertos en el formato de coma flotante de 4 bits original del proveedor (NVFP4) copiado bit a bit, cuantiza las matrices de atención a 8 bits con redondeo calibrado (GPTQ) y conserva el resto en 8 bits. Esto permite ejecutar el modelo completo, con su contexto máximo de 524.288 tokens, en una única GPU de 24 GB, algo que una conversión estándar a 8 bits (27,8 GB) no permite.

El archivo incluye además la cabeza de borrador (draft head) del propio modelo, 54 tensores y 0,64 GB, que habilita decodificación especulativa sin carpeta de checkpoint separada. Está diseñado para ejecutarse en LexiEngine, un motor de inferencia escrito en Rust sobre Vulkan, y no es un archivo compatible con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts con transformer con bucles (looped transformer); 24 capas, 12 centrales ejecutadas 3 veces con pesos compartidos (48 aplicaciones por token) |
| Parametros totales | 26.388.288.144 (26,4 mil millones) |
| Parametros activos | 8 de 128 expertos por capa (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 524.288 tokens (20 capas con ventana de 1.024 tokens; 4 capas con contexto completo) |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits, copiados del checkpoint original); matrices de atención en Q8_0 con GPTQ; resto en Q8_0; cachés de 4 bits o 8 bits en tiempo de ejecución |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único de 18.263.767.520 bytes; SHA-256 `e2033b2d8b54335f22c1cbe3bbb4cfa5da642c70750443958ef4d65e064b37fa`) |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts con transformer con bucles: 24 capas, de las cuales las 12 centrales se reutilizan tres veces con pesos compartidos, lo que resulta en 48 aplicaciones de capa por token y 48 cachés en tiempo de ejecución. Cada capa contiene 128 expertos, con 8 activos por token. La atención es híbrida: 20 capas operan con una ventana local de 1.024 tokens y 4 capas atienden el contexto completo. El proveedor distribuye los expertos ya en su formato propietario de coma flotante de 4 bits (NVFP4).

El proceso de cuantización de esta ficha, realizado con Quant Forge de LexiPanel, consta de cuatro pasos: calibración con 16 ventanas de 512 tokens a través del modelo en precisión completa registrando las entradas de cada matriz de atención; ajuste GPTQ de las 176 matrices de atención contra esas entradas (ejemplo del autor: el error de salida de una matriz de 8 bits pasa de 6,48 con redondeo simple a 0,90 con ajuste); búsqueda RCO de la mejor combinación de formatos bajo el presupuesto de tamaño "cabe un contexto de 524k en 24 GB", que resulta en 8 bits para todas las matrices; y construcción final del archivo. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de un solo turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento de múltiples pasos sobre contextos muy largos: recuperación verificada de 10 de 10 hechos plantados a lo largo de 523.264 tokens, desde el 1% hasta el 99% de la longitud del prompt.
- Decodificación especulativa mediante la cabeza de borrador integrada en el archivo, con salida idéntica a la decodificación greedy simple en todas las ejecuciones medidas.
- Procesamiento de documentos extensos en una sola pasada: el contexto de 524.288 tokens cubre aproximadamente 400.000 palabras de inglés.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling, function calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 524.288 tokens de contexto, el modelo puede ingerir un árbol de código extenso y responder preguntas que requieran correlacionar archivos distantes; los 787,6 tok/s de procesamiento de prompt medidos a máxima longitud hacen viable la carga inicial en unos 11 minutos.
- Auditoría de contratos y documentación legal: la recuperación verificada a lo largo de todo el contexto permite localizar cláusulas concretas en expedientes de cientos de páginas sin fragmentación ni recuperación externa.
- Asistente local con privacidad estricta: al ejecutarse íntegramente en una GPU de consumo de 24 GB sin memoria del sistema, es adecuado para entornos donde los datos no pueden salir de la máquina.
- Generación interactiva en estación de trabajo: con la cabeza de borrador, la generación a 16.384 tokens de prompt alcanza 105,7 tok/s (5,7 tokens por paso), suficiente para chat fluido sobre documentos medianos en hardware de gama alta de consumo.
- Investigación sobre cuantización: el archivo incluye métricas de divergencia KL y coincidencia de token superior frente a los pesos publicados, lo que lo convierte en un caso de estudio reproducible para evaluar GPTQ frente a redondeo simple en modelos MoE con bucles.
- Procesamiento por lotes de resúmenes largos: los 2.417 tok/s de procesamiento de prompt a 4.096 tokens permiten clasificar o resumir lotes de documentos en una sola tarjeta.
- Desarrollo y pruebas de motores de inferencia: al requerir LexiEngine y exponer una cabeza de borrador empaquetada, sirve como banco de pruebas para validar decodificación especulativa sobre Vulkan.

## Benchmarks y rendimiento

Medido en una Radeon RX 7900 XTX (24 GB), Intel i7-9700, Linux, Vulkan, con filas de caché de 4 bits, ejecuciones únicas y decodificación greedy (22 de noviembre de 2026, imagen de pruebas `3a376f8`):

| Longitud de prompt | Velocidad de prompt | Generación simple | Generación con cabeza de borrador |
|---:|---:|---:|---:|
| 4.096 | 2.417 tok/s | 66,3 tok/s | no medido |
| 16.384 | 2.300 tok/s | 64,9 tok/s | 105,7 tok/s (5,7 tokens por paso) |
| 523.264 | 787,6 tok/s (11 min 4 s) | 40,1 tok/s | 39,6 tok/s (3,0 tokens por paso; 37,0 tok/s simple en la misma ejecución) |

Divergencia frente a una ejecución de referencia de los pesos publicados, 1.024 posiciones (dos textos de 512 tokens); menor es mejor:

| Archivo | Cachés sin redondear: KL / mismo token superior | Cachés de 4 bits: KL / mismo token superior |
|---|---|---|
| Este archivo (ajustado) | 0,00141 / 99,02% | 0,00549 / 97,56% |
| Redondeo simple | 0,00175 / 99,22% | 0,00499 / 97,56% |

Prueba de aceptación de la herramienta de cuantización sobre ventana reservada: KL 0,00214 frente a un límite de 0,02; mismo token superior 99,02% frente a un mínimo de 95%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM con contexto máximo: 17,62 GB de pesos + 5,02 GB de cachés (524.288 posiciones, 48 ranuras) + 0,58 GB de scratch = 23,22 GB; el modelo y las cachés caben íntegramente en una tarjeta de 24 GB.
- GPU verificada: Radeon RX 7900 XTX (24 GB) mediante Vulkan. Otras GPU no están documentadas en la información disponible.
- GPU de consumo: sí cabe en tarjetas de 24 GB; con contextos menores el margen aumenta, pero no se publican cifras para otras longitudes.
- Motor de despliegue: exclusivamente LexiEngine (Vulkan, escrito en Rust). No es un archivo compatible con llama.cpp estándar; la model card remite a una sección de compatibilidad no incluida en la información proporcionada. No hay datos sobre vLLM, TGI, Ollama u otros.
- Throughput medido: 2.417 tok/s de prompt a 4.096 tokens; 66,3 tok/s de generación simple; hasta 105,7 tok/s con la cabeza de borrador a 16.384 tokens de prompt.
- Versión mínima del motor: imagen de pruebas `3a376f8` o posterior para leer la cabeza de borrador desde el archivo; la imagen `b753bf3` carga el archivo pero no lee la cabeza de borrador (53 tok/s en prompt corto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini 8Q RCO-GCQ (esta ficha) | 26,4 mil millones totales, 8 de 128 expertos activos | 524.288 tokens | GGUF híbrido NVFP4/Q8_0, 18,26 GB | Apache-2.0 | Hugging Face; requiere LexiEngine |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 mil millones totales | 524.288 tokens | Pesos completos; conversión estándar a 8 bits de 27,8 GB | Apache-2.0 | Hugging Face; no cabe en 24 GB a 8 bits |
| Conversión estándar a 8 bits del mismo base | 26,4 mil millones totales | 524.288 tokens | 27,8 GB | Apache-2.0 | No cabe en una tarjeta de 24 GB |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El archivo solo funciona en LexiEngine (Vulkan); no es un GGUF estándar de llama.cpp, lo que limita su portabilidad a otros ecosistemas de inferencia.
- El idioma soportado es únicamente el inglés según la model card; el rendimiento en castellano no está documentado.
- Con cachés de 4 bits, necesarias para el contexto de 524k en 24 GB, el error de cuantización de las cachés (KL ≈ 0,005) supera al del archivo de pesos (KL ≈ 0,002 con cachés de 8 bits); el ajuste GPTQ apenas aporta ventaja frente al redondeo simple en ese régimen.
- La cabeza de borrador pierde eficacia a gran profundidad de contexto: a 523.264 tokens la ganancia es marginal (39,6 frente a 37,0 tok/s en la misma ejecución) porque su propia atención sobre el contexto consume parte del ahorro.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; deben evaluarse empíricamente antes de un despliegue en producción.
- Las mediciones proceden de ejecuciones únicas y greedy en un único hardware (RX 7900 XTX, i7-9700); no hay datos de latencia en otras GPU ni de rendimiento bajo carga concurrente.
- Licencia Apache-2.0, que permite uso comercial; deben respetarse las condiciones de la licencia del modelo base, también Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GCQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite: https://huggingface.co/Wa1k3r/LexiSuite
