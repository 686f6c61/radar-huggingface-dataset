# Wa1k3r/Inkling-2-Mini-8Q-RCO-GCQ

## Resumen

Inkling-2-Mini 8Q RCO-GCQ es una cuantización de 8 bits del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Wa1k3r dentro del ecosistema LexiSuite. El archivo GGUF resultante ocupa 18,3 GB (18.263.767.520 bytes) y está diseñado para ejecutar el modelo completo con una ventana de contexto de 524.288 tokens sobre una única GPU de 24 GB, algo que no es posible con una conversión estándar a 8 bits (que daría unos 27,8 GB).

El modelo base es un mixture-of-experts con arquitectura de transformer en bucle (looped transformer): 24 capas, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, lo que equivale a 48 aplicaciones de capa por token. Tiene 128 expertos por capa con 8 activos por token y un total de 26.388.288.144 parámetros. La cuantización conserva los expertos en el formato NVFP4 original del proveedor y aplica Q8_0 con redondeo calibrado (GPTQ) a las matrices de atención, además de empaquetar la draft head del propio modelo para decodificación especulativa.

Su relevancia radica en hacer viable el contexto largo (524k) en hardware de consumo (Radeon RX 7900 XTX de 24 GB) mediante un motor de inferencia específico escrito en Rust (LexiEngine, sobre Vulkan), con decodificación especulativa integrada en el propio archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con transformer en bucle (looped transformer); 24 capas, 12 centrales repetidas 3 veces (48 aplicaciones por token) |
| Parametros totales | 26.388.288.144 |
| Parametros activos | 8 de 128 expertos por capa (no se indica el número exacto de parámetros activos) |
| Longitud de contexto | 524.288 tokens (20 capas con ventana de 1.024 tokens; 4 capas con contexto completo) |
| Tipos de cuantizacion | Expertos en NVFP4 (4-bit float, copiados bit a bit); matrices de atención en Q8_0 con GPTQ; resto en Q8_0 o formato original; draft head empaquetada (54 tensores, 0,64 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (18.263.767.520 bytes; SHA-256 e2033b2d8b54335f22c1cbe3bbb4cfa5da642c70750443958ef4d65e064b37fa) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con arquitectura de transformer en bucle: 24 capas en total, de las que las 12 centrales se aplican tres veces compartiendo pesos, de modo que cada token atraviesa 48 aplicaciones de capa y el runtime mantiene 48 cachés. Cada capa dispone de 128 expertos, con 8 activos por token. Veinte capas operan con una ventana local de 1.024 tokens y cuatro capas atienden al contexto completo, lo que permite escalar hasta 524.288 tokens. El proveedor distribuye los expertos ya en formato NVFP4 (4-bit float).

La cuantización se realizó con LexiPanel Quant Forge: calibración con 16 ventanas de 512 tokens a través del modelo en precisión completa, registro de las entradas de cada matriz de atención y ajuste GPTQ de las 176 matrices de atención. Los expertos se copian sin recodificar, evitando la pérdida que supone decodificar NVFP4 y volver a cuantizar. El archivo incorpora además la draft head del propio modelo para decodificación especulativa. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, tag conversational).
- Razonamiento de contexto largo: ventana de hasta 524.288 tokens con 4 capas de atención global; recuperación verificada de 10 de 10 hechos plantados a lo largo de 523.264 tokens.
- Decodificación especulativa mediante draft head integrada en el archivo (hasta 5,7 tokens por paso a 16k de contexto).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se indica soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: solo inglés según la model card.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar hasta 524.288 tokens en una sola pasada, lo que permite resumir, extraer datos o responder preguntas sobre libros completos, expedientes o bases de código sin trocear el contenido, manteniendo el contexto íntegro en una GPU de 24 GB.
- Recuperación de información en corpus largos: la prueba de recuperación a 523.264 tokens (10 de 10 hechos recuperados entre el 1% y el 99% de la longitud del prompt) lo hace adecuado para búsqueda semántica sobre prompts masivos o auditoría de contratos.
- Asistentes conversacionales locales: con 66 tok/s de generación a 4k de contexto y 105,7 tok/s con draft head a 16k en una RX 7900 XTX, es viable como chatbot local en inglés para uso personal o de desarrollo.
- Evaluación de modelos MoE en hardware de consumo: sirve como banco de pruebas para estudiar el impacto de la cuantización NVFP4+Q8_0 y de la decodificación especulativa en GPUs Radeon con Vulkan.
- Procesamiento por lotes de prompts largos: la velocidad de prompt de 787,6 tok/s a 523k tokens (11 min 4 s) permite ingerir documentos muy largos en pipelines offline de análisis.
- Desarrollo e integración en LexiSuite: el archivo está pensado para ejecutarse en LexiEngine (Rust/Vulkan) y puede integrarse en aplicaciones construidas sobre LexiPanel y LexiSuite Developer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos medidos que sí se proporcionan son de rendimiento y fidelidad de la cuantización, en una Radeon RX 7900 XTX (24 GB), Intel i7-9700, Linux, Vulkan, con filas de caché de 4 bits:

| Longitud de prompt | Velocidad de prompt | Generación (sin draft) | Generación con draft head |
|---:|---:|---:|---:|
| 4.096 | 2.417 tok/s | 66,3 tok/s | no disponible |
| 16.384 | 2.300 tok/s | 64,9 tok/s | 105,7 tok/s (5,7 tokens/paso) |
| 523.264 | 787,6 tok/s (11 min 4 s) | 40,1 tok/s | 39,6 tok/s frente a 37,0 sin draft (3,0 tokens/paso) |

| Archivo | Cachés sin redondear: KL / mismo top token | Cachés 4-bit: KL / mismo top token |
|---|---|---|
| Este archivo (GPTQ ajustado) | 0,00141 / 99,02% | 0,00549 / 97,56% |
| Redondeo simple | 0,00175 / 99,22% | 0,00499 / 97,56% |

La prueba de aceptación de la herramienta de cuantización sobre una ventana reservada dio KL 0,00214 (límite 0,02) y mismo top token 99,02% (mínimo 95%).

## Requisitos de hardware

- VRAM: 17,62 GB de pesos + 5,02 GB de cachés a 524.288 posiciones (48 slots, filas de 4 bits) + 0,58 GB de scratch = aproximadamente 23,2 GB; cabe íntegro en una GPU de 24 GB sin usar memoria del sistema.
- GPU recomendada: Radeon RX 7900 XTX (24 GB) es la plataforma medida por el autor; no se han publicado mediciones en otras GPU.
- GPU de consumo: sí, en tarjetas de 24 GB o más (el archivo requiere 18,3 GB solo para pesos más las cachés).
- Despliegue: LexiEngine (Vulkan) mediante LexiSuite Developer (imagen d85535a del 14/12/2026 o posterior, o build 3a376f8 para leer la draft head); no es compatible con llama.cpp estándar.
- Latencia y throughput: según la tabla anterior (66,3 tok/s a 4k sin draft; 105,7 tok/s con draft a 16k; 40,1 tok/s a 523k).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, la conversión estándar a 8 bits del mismo modelo base ocuparía 27,8 GB (no cabe en 24 GB), frente a los 18,3 GB de este archivo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini 8Q RCO-GCQ (este) | 26,39 B | 524.288 | Apache-2.0 | GGUF, LexiEngine |
| Conversión estándar 8-bit de Inkling-2-Mini | 26,39 B | no disponible | Apache-2.0 | 27,8 GB, no cabe en 24 GB |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no se indican otros idiomas.
- No es un archivo GGUF estándar: requiere LexiEngine (Vulkan) y no funciona en llama.cpp al uso; las versiones anteriores a la build 3a376f8 no leen la draft head del archivo.
- La cuantización introduce divergencia frente a los pesos publicados: con cachés de 4 bits el KL es de aproximadamente 0,005 (frente a ~0,002 con filas de 8 bits); la caché de 4 bits es la mayor fuente de error, no el archivo de pesos.
- El ajuste GPTQ de las matrices de atención aporta una mejora pequeña y, con cachés de 4 bits, queda dentro del ruido frente al redondeo simple.
- La draft head pierde eficacia a profundidades grandes: a 524k el rendimiento con draft (39,6 tok/s) es solo ligeramente superior al de decodificación simple (37,0 tok/s) en la misma ejecución.
- El contexto de 524k exige filas de caché de 4 bits; con filas de 8 bits el error baja pero el uso de memoria aumenta y puede no caber en 24 GB.
- Riesgo de alucinación y sesgos: no se dispone de información específica en la documentación proporcionada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Las mediciones son ejecuciones únicas con decodificación greedy en una única configuración de hardware; no se han publicado mediciones en otras plataformas.

## Enlaces

- Hugging Face (este archivo): https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GCQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite: https://huggingface.co/Wa1k3r/LexiSuite
- Imagen LexiSuite Developer AIO: https://huggingface.co/Wa1k3r/Inkling-2-Mini-LexiSuite-AIO-Image
