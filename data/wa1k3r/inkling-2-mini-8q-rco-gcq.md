# Wa1k3r/Inkling-2-Mini-8Q-RCO-GCQ

## Resumen

Inkling-2-Mini 8Q RCO-GCQ es una cuantización de 8 bits del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Wa1k3r. El modelo original es un mixto de expertos (MoE) con arquitectura de transformer en bucle: 24 capas, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa. Dispone de 128 expertos por capa con 8 activos por token, y combina 20 capas con ventana de atención local de 1.024 tokens con 4 capas de atención global sobre todo el contexto.

La relevancia de esta ficha concreta reside en el empaquetado: el autor conserva los expertos en el formato de 4 bits en coma flotante (NVFP4) del checkpoint original, cuantiza las matrices de atención a 8 bits con GPTQ y deja el resto en Q8_0, logrando un archivo de 18,3 GB que, junto con una caché de 4 bits, permite ejecutar los 524.288 tokens de contexto completos en una única GPU de 24 GB. Además, incluye el cabezal de borrador (draft head) del propio modelo dentro del archivo, habilitando decodificación especulativa sin checkpoint separado.

El archivo está diseñado para LexiEngine, un motor de inferencia en Rust sobre Vulkan, y no es compatible con llama.cpp estándar. Se distribuye bajo licencia Apache-2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) sobre transformer en bucle (looped transformer) |
| Parametros totales | 26.388.288.144 (26,4 mil millones) |
| Parametros activos | 8 expertos de 128 por capa (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 524.288 tokens (contexto completo en 24 GB con caché de 4 bits) |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits float, copiados del checkpoint); matrices de atención en Q8_0 con GPTQ; resto en Q8_0 |
| Idiomas soportados | Inglés (según la model card del autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único de 18.263.767.520 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer en bucle con 24 capas, de las cuales las 12 centrales se reutilizan tres veces con pesos compartidos, resultando en 48 aplicaciones de capa por token y 48 cachés en tiempo de ejecución. Cada capa contiene 128 expertos y activa 8 por token. La atención es híbrida: 20 capas operan con ventana local de 1.024 tokens y 4 capas atienden al contexto completo. El checkpoint original ya distribuye los expertos en formato NVFP4 de 4 bits.

El proceso de cuantización de esta ficha, realizado con la herramienta Quant Forge de LexiPanel, consta de una fase de calibración con 16 ventanas de 512 tokens a través del modelo en precisión completa, registrando las entradas de cada matriz de atención, seguida del ajuste GPTQ de las 176 matrices de atención. Como ejemplo citado en la model card, una matriz de 8 bits pasó de un error de salida de 6,48 con redondeo simple a 0,90 tras el ajuste. Los expertos se copiaron bit a bit sin recuantizar, lo que evita el archivo de 27,8 GB que produciría una conversión estándar a 8 bits. El archivo incluye además el cabezal de borrador del propio modelo (54 tensores, 0,64 GB) para decodificación especulativa. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos y contexto largo: la model card reporta recuperación de 10 de 10 hechos plantados a lo largo de un contexto de 523.264 tokens, desde el 1 % hasta el 99 % de su longitud.
- Decodificación especulativa mediante el cabezal de borrador integrado, con salida idéntica a la decodificación greedy simple en todas las pruebas (256 de 256 tokens a 16k, 128 de 128 a 524k).
- Procesamiento de prompts largos con velocidades de prefill medidas de 2.417 tok/s a 4.096 tokens y 787,6 tok/s a 523.264 tokens.
- Capacidad de ejecución local en GPU de consumo con el contexto completo en VRAM.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Análisis de documentos extensos en local: el modelo puede ingerir hasta 524.288 tokens en una sola pasada, lo que permite procesar libros completos, expedientes o bases de código de gran tamaño en una GPU de 24 GB sin fragmentar el contexto.
- Recuperación de información sobre corpus largos: los resultados de recuperación a 523k tokens (10 de 10) lo hacen adecuado para preguntas y respuestas sobre archivos que no caben en modelos de contexto estándar.
- Asistentes conversacionales de larga duración: la ventana de medio millón de tokens permite mantener historiales de conversación muy extensos sin truncamiento ni resumen intermedio.
- Inferencia local en estaciones de trabajo con GPU AMD: el motor LexiEngine sobre Vulkan y las pruebas en Radeon RX 7900 XTX lo orientan a entornos con hardware AMD, donde otras pilas de inferencia tienen menor soporte.
- Prototipado e investigación sobre arquitecturas en bucle y MoE: el archivo permite estudiar el comportamiento de un transformer en bucle con 48 cachés en hardware de consumo.
- Generación de texto por lotes con contexto moderado: a 16.384 tokens de prompt alcanza 105,7 tok/s con el cabezal de borrador (5,7 tokens por paso), adecuado para tareas de generación encadenada donde el coste por token importa.
- Evaluación de técnicas de cuantización: la model card publica métricas de divergencia KL y coincidencia de token superior, lo que permite reproducir y comparar estrategias de cuantización sobre el mismo modelo.

## Benchmarks y rendimiento

Rendimiento medido en una Radeon RX 7900 XTX (24 GB), Intel i7-9700, Linux, Vulkan, caché de 4 bits, decodificación greedy:

| Longitud de prompt | Velocidad de prompt | Generación simple | Generación con cabezal de borrador |
|---:|---:|---:|---:|
| 4.096 | 2.417 tok/s | 66,3 tok/s | no disponible |
| 16.384 | 2.300 tok/s | 64,9 tok/s | 105,7 tok/s (5,7 tokens por paso) |
| 523.264 | 787,6 tok/s (11 min 4 s) | 40,1 tok/s | 39,6 tok/s frente a 37,0 simple en la misma ejecución (3,0 tokens por paso) |

Divergencia respecto a una ejecución de referencia con los pesos publicados, 1.024 posiciones (dos textos de 512 tokens); menor es mejor:

| Archivo | Cachés sin redondear: KL / mismo token superior | Cachés de 4 bits: KL / mismo token superior |
|---|---|---|
| Este archivo (ajustado con GPTQ) | 0,00141 / 99,02 % | 0,00549 / 97,56 % |
| Redondeo simple | 0,00175 / 99,22 % | 0,00499 / 97,56 % |

La prueba de aceptación de la herramienta de cuantización sobre una ventana reservada reportó KL de 0,00214 frente a un límite de 0,02, y coincidencia de token superior del 99,02 % frente a un mínimo del 95 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,62 GB de pesos, 5,02 GB de cachés para 524.288 posiciones con 48 ranuras y 0,58 GB de memoria de trabajo, total aproximado de 23,2 GB. Todo el modelo y sus cachés residen en la tarjeta; nada se sirve desde memoria del sistema.
- GPU recomendada según las mediciones: Radeon RX 7900 XTX (24 GB). Cualquier GPU con al menos 24 GB de VRAM debería poder alojar el archivo completo con contexto máximo, aunque solo se han publicado mediciones en la RX 7900 XTX.
- Cabe en GPU de consumo de 24 GB (RX 7900 XTX, RTX 4090) siempre que se use caché de 4 bits para el contexto completo. Con contextos menores el margen de VRAM aumenta.
- Opciones de despliegue: exclusivamente LexiEngine (Vulkan) a través de LexiSuite. No es un archivo compatible con llama.cpp estándar; la model card remite a la sección de compatibilidad para más detalles.
- Latencia y throughput: 2.417 tok/s de prefill a 4k, 787,6 tok/s a 523k (11 min 4 s para procesar el prompt completo), y generación de 40,1 a 66,3 tok/s según profundidad, con hasta 105,7 tok/s a 16k usando el cabezal de borrador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato y despliegue |
|---|---|---|---|---|
| Inkling-2-Mini 8Q RCO-GCQ (esta ficha) | 26,4 mil millones (MoE, 8 de 128 activos) | 524.288 | Apache-2.0 | GGUF, solo LexiEngine |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 mil millones (MoE, 8 de 128 activos) | no disponible en la información proporcionada | Apache-2.0 | Pesos originales en NVFP4 |
| Conversión estándar a 8 bits del mismo modelo | 26,4 mil millones | limitado por VRAM (archivo de 27,8 GB) | Apache-2.0 | GGUF, no cabe en 24 GB |

No se dispone de datos de benchmarks comparativos frente a otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- El archivo solo funciona con LexiEngine (Vulkan) a través de LexiSuite; no es un GGUF estándar de llama.cpp. La imagen de LexiSuite debe ser la versión 4431349 (12/10/2026) o superior; la imagen anterior b753bf3 carga el archivo pero no lee el cabezal de borrador.
- El idioma documentado es únicamente inglés; no se dispone de información sobre el rendimiento en otros idiomas.
- Con caché de 4 bits, que es la configuración necesaria para el contexto máximo en 24 GB, la divergencia KL (aproximadamente 0,005) es mayor que con caché de 8 bits (aproximadamente 0,002). El propio autor señala que la caché de 4 bits, y no el archivo de pesos, es la principal fuente de error.
- En la comparación con caché de 4 bits, el archivo ajustado con GPTQ queda marginalmente por detrás del redondeo simple (KL 0,00549 frente a 0,00499); la mejora del ajuste es real pero pequeña.
- El cabezal de borrador aporta menos beneficio a gran profundidad de contexto: a 524k la generación con borrador (39,6 tok/s) es prácticamente igual o ligeramente inferior a la simple (37,0 tok/s en la misma ejecución), porque su propia atención sobre el contexto consume parte del ahorro.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base en la información disponible.
- El prefill de un contexto completo de 524k tarda aproximadamente 11 minutos en el hardware medido, lo que limita su uso en escenarios interactivos con prompts muy largos.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones de uso del modelo base deben verificarse en su propia model card.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GCQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite (motor de inferencia y herramienta de cuantización): https://huggingface.co/Wa1k3r/LexiSuite
