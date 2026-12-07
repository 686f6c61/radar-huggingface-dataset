# Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ

## Resumen

Inkling-2-Mini 8Q RCO-GPTQ es una cuantización de 8 bits del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Wa1k3r bajo licencia Apache-2.0. El modelo base es un transformer con mezcla de expertos (MoE) y arquitectura "looped": 24 capas en las que las 12 centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa. Cuenta con 128 expertos por capa, de los que se activan 8 por token, y un total de 26.388.288.144 parámetros.

La aportación principal de esta ficha no es el modelo en sí, sino el formato de cuantización: un único archivo GGUF de 18.263.767.520 bytes (unos 18,3 GB) que conserva los expertos en el formato de coma flotante de 4 bits del proveedor (NVFP4), copiados bit a bit del checkpoint original, y cuantiza a 8 bits (Q8_0) las 176 matrices de atención mediante GPTQ con redondeo calibrado. El resto de tensores queda a 8 bits o tal como se publicaron. El archivo incluye además la cabeza de borrador (draft head) del propio modelo, con 54 tensores y 0,64 GB, para decodificación especulativa.

El resultado es que el modelo completo, junto con su caché de contexto, cabe en una única GPU de 24 GB y permite una ventana de contexto de 524.288 tokens. Está pensado para ejecutarse en LexiEngine, un motor de inferencia escrito en Rust que usa Vulkan, y no es un archivo compatible con llama.cpp estándar. Las mediciones publicadas se hicieron en una Radeon RX 7900 XTX con 24 GB, con filas de caché a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas "looped" (12 capas centrales ejecutadas 3 veces con pesos compartidos) |
| Parametros totales | 26.388.288.144 |
| Parametros activos | 8 de 128 expertos por capa (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 524.288 tokens (20 capas con ventana de 1.024 tokens; 4 capas con contexto completo) |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits, copiados del checkpoint); matrices de atención en Q8_0 con GPTQ; resto en Q8_0 o sin cuantizar; caché de contexto a 4 bits u 8 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único de 18.263.767.520 bytes; SHA-256 e2033b2d8b54335f22c1cbe3bbb4cfa5da642c70750443958ef4d65e064b37fa) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas, de las cuales las 12 centrales se reutilizan tres veces con pesos compartidos, lo que implica 48 aplicaciones de capa por token y 48 cachés mantenidas en tiempo de ejecución. Cada capa dispone de 128 expertos y activa 8 por token. La atención es híbrida en cuanto a ventana: 20 capas operan con una ventana local de 1.024 tokens y 4 capas atienden el contexto completo, lo que hace viable un contexto de 524.288 tokens. El proveedor ya distribuye los expertos en un formato de coma flotante de 4 bits (NVFP4).

El proceso de cuantización de esta ficha se realizó con la herramienta Quant Forge de LexiPanel sobre el modelo en precisión completa: calibración con 16 ventanas de 512 tokens registrando las entradas de cada matriz de atención; ajuste GPTQ de las 176 matrices de atención (un ejemplo citado: el error de salida de una matriz de 8 bits pasó de 6,48 con redondeo simple a 0,90 ajustada); búsqueda RCO de la mezcla de formatos bajo un presupuesto de tamaño ("caber con 524k de contexto en 24 GB"), que resultó en 8 bits para todas las matrices; y construcción final del archivo. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos y contexto muy largo: se validó la recuperación de 10 hechos plantados a lo largo de un prompt de 523.264 tokens, con 10 aciertos de 10.
- Decodificación especulativa mediante la cabeza de borrador incluida en el propio archivo, con ganancias medidas de hasta 1,9 veces en generación a 16k de contexto.
- Ejecución local en GPU de consumo de 24 GB con el modelo completo y la caché en la tarjeta.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el repositorio).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo "thinking": no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según la model card.

## Casos de uso

- Análisis de repositorios y documentación extensa: con 524.288 tokens de contexto y recuperación verificada a lo largo de todo el prompt, el modelo puede ingerir bases de código o manuales completos y responder preguntas sobre cualquier sección sin trocear el material.
- Asistentes conversacionales de sesión larga: el contexto de medio millón de tokens permite mantener historiales de conversación muy prolongados sin resumir ni descartar turnos anteriores.
- Procesamiento de expedientes o contratos: ingesta de documentos jurídicos o técnicos completos en una sola pasada para extracción de cláusulas y comparación entre secciones distantes.
- Inferencia local en estaciones de trabajo con GPU de 24 GB: el archivo cabe entero en una RX 7900 XTX (17,62 GB de pesos y 5,02 GB de caché a 524k), lo que permite desplegar un MoE de 26.000 millones de parámetros sin servidores ni memoria del sistema.
- Generación interactiva con baja latencia: la cabeza de borrador integrada eleva la generación de 56,1 a 105,7 tok/s a 16k de contexto, adecuada para aplicaciones de chat o autocompletado en local.
- Investigación sobre cuantización: el archivo sirve como referencia reproducible para estudiar el efecto del ajuste GPTQ frente al redondeo simple y el impacto del tamaño de caché (4 frente a 8 bits) en la divergencia KL.
- Procesamiento por lotes de prompts largos: con velocidades de prefill de 2.417 tok/s a 4k y 787,6 tok/s a 523k, es viable indexar o resumir lotes de documentos largos en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye mediciones de rendimiento y de fidelidad de la cuantización:

| Metrica | Resultado |
|---|---|
| Prefill a 4.096 tokens | 2.417 tok/s |
| Prefill a 16.384 tokens | 2.300 tok/s |
| Prefill a 523.264 tokens | 787,6 tok/s (11 min 4 s) |
| Generación a 4.096 tokens (sin draft head) | 66,3 tok/s |
| Generación a 16.384 tokens (sin draft head) | 64,9 tok/s |
| Generación a 16.384 tokens (con draft head) | 105,7 tok/s (5,7 tokens por paso) |
| Generación a 523.264 tokens (sin draft head) | 40,1 tok/s |
| Generación a 523.264 tokens (con draft head) | 39,6 tok/s (3,0 tokens por paso; 37,0 tok/s sin draft en la misma ejecución) |
| Recuperación a 523.264 tokens | 10 de 10 |
| Divergencia KL, caché sin redondear | 0,00141 (99,02% mismo token superior) |
| Divergencia KL, caché a 4 bits | 0,00549 (97,56% mismo token superior) |
| Test de aceptación de Quant Forge (ventana reservada) | KL 0,00214 (límite 0,02); mismo token superior 99,02% (mínimo 95%) |

## Requisitos de hardware

- VRAM para contexto de 524.288 tokens: 17,62 GB de pesos + 5,02 GB de caché (48 ranuras, filas a 4 bits) + 0,58 GB de scratch = aproximadamente 23,2 GB; todo reside en la GPU.
- GPU validadas: Radeon RX 7900 XTX (24 GB) con Vulkan, sobre Intel i7-9700 y Linux.
- Otras GPU de 24 GB (por ejemplo, RTX 4090) no están validadas en la información disponible; el motor es Vulkan y no se documenta soporte CUDA.
- No cabe en GPU de consumo de 16 GB o menos con contexto máximo; con contextos cortos el requisito de caché baja, pero no se publican cifras.
- Motor de despliegue: LexiEngine (Rust, Vulkan). No es un archivo compatible con llama.cpp, Ollama, vLLM ni TGI estándar.
- Versión mínima del motor: imagen de pruebas 3a376f8 o posterior para leer la cabeza de borrador desde el archivo; la imagen b753bf3 carga y genera (53 tok/s en prompt corto) pero no usa el draft head.
- Latencia y throughput: ver tabla de benchmarks (66,3 tok/s a 4k sin draft; 105,7 tok/s a 16k con draft; 40,1 tok/s a 523k).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base frente a alternativas, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros totales | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Inkling-2-Mini 8Q RCO-GPTQ (esta ficha) | 26,4 B (MoE, 8 de 128 expertos activos) | 524.288 tokens | Apache-2.0 | GGUF de 18,3 GB; solo LexiEngine (Vulkan) |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B (MoE) | 524.288 tokens | Apache-2.0 | Pesos del proveedor; expertos en NVFP4 |
| Conversión estándar a 8 bits del mismo modelo | 26,4 B (MoE) | 524.288 tokens (no cabe en 24 GB) | Apache-2.0 | GGUF de 27,8 GB según la model card |
| Otras alternativas de tamaño y tarea comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma en; no hay evidencia de calidad en castellano.
- No es un GGUF estándar: requiere LexiEngine (Vulkan) y no funciona en llama.cpp, Ollama, vLLM ni TGI. La portabilidad del archivo está limitada a ese motor.
- El ajuste GPTQ aporta una mejora pequeña: con caché a 4 bits (la configuración necesaria para 524k en 24 GB) la divergencia KL es 0,00549 frente a 0,00499 del redondeo simple, es decir, el archivo ajustado queda marginalmente por detrás en ese régimen. La fuente principal de error es la caché a 4 bits, no los pesos.
- La cabeza de borrador pierde eficacia en contextos muy profundos: a 523k apenas mejora (39,6 frente a 40,1 tok/s) porque su propia atención sobre el contexto consume parte del ahorro.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgos; la recuperación verificada (10 de 10) no garantiza exactitud en razonamiento o generación abierta.
- La decodificación especulativa se validó con salida idéntica al greedy en las ejecuciones publicadas (256 de 256 tokens a 16k y 128 de 128 a 524k), pero son ejecuciones únicas y no un estudio estadístico.
- Las mediciones provienen de una sola configuración de hardware (RX 7900 XTX, i7-9700, Linux) y de ejecuciones únicas con decodificación greedy; el rendimiento en otros equipos puede diferir.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el modelo base y sobre posibles sesgos heredados recae en el usuario; no se documentan limitaciones específicas del modelo base.
- El repositorio tiene pocas descargas (3.520) y me gusta (3), y fue creado en noviembre de 2026; se trata de una cuantización de terceros, no oficial del proveedor.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite (herramientas del autor): https://huggingface.co/Wa1k3r/LexiSuite
