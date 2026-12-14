# Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ

## Resumen

Inkling-2-Mini 8Q RCO-GPTQ es una cuantizacion de 8 bits del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario Wa1k3r. El objetivo es hacer viable la inferencia de un modelo de mezcla de expertos con arquitectura de transformer con bucles (looped transformer) en una unica GPU de consumo de 24 GB, manteniendo una ventana de contexto de 524.288 tokens. El archivo resultante ocupa 18,3 GB e incluye la cabeza de borrador (draft head) del propio modelo para decodificacion especulativa.

El modelo base emplea 24 capas, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos (48 aplicaciones de capa por token), con 128 expertos por capa y 8 activos por token. Veinte capas atienden a una ventana local de 1.024 tokens y cuatro capas ven el contexto completo. Los expertos se conservan en el formato de coma flotante de 4 bits del proveedor (NVFP4) sin recuantizar, mientras que las matrices de atencion y el resto de pesos se cuantizan a 8 bits (Q8_0), con ajuste GPTQ en las 176 matrices de atencion.

La relevancia de esta publicacion es practica: demuestra que un modelo de aproximadamente 26.400 millones de parametros totales puede ejecutarse con contexto de medio millon de tokens en hardware de gama alta de consumo, a costa de depender de un motor de inferencia propietario (LexiEngine, escrito en Rust sobre Vulkan) y no del ecosistema estandar de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE) |
| Parametros totales | 26.388.288.144 (segun metadatos del Hub) |
| Parametros activos | 8 expertos de 128 por capa (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 524.288 tokens (20 capas con ventana local de 1.024 tokens; 4 capas con contexto completo) |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits, copiados del checkpoint); matrices de atencion en Q8_0 con GPTQ; resto en Q8_0 o formato original |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (18.263.767.520 bytes; SHA-256 `e2033b2d8b54335f22c1cbe3bbb4cfa5da642c70750443958ef4d65e064b37fa`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles que combina mezcla de expertos: 24 capas, de las cuales las 12 intermedias se aplican tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa y el runtime mantiene 48 caches. Cada capa contiene 128 expertos y activa 8 por token. La atencion es hibrida en cuanto a alcance: 20 capas operan sobre una ventana local de 1.024 tokens y 4 capas atienden al contexto completo, lo que permite alcanzar 524.288 tokens con un coste de cache contenido. El modelo incluye una cabeza de borrador (draft head) propia para decodificacion especulativa, empaquetada en el archivo como 54 tensores que ocupan 0,64 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El proceso de cuantizacion si esta documentado: LexiPanel Quant Forge ejecuto calibracion con 16 ventanas de 512 tokens a traves del modelo en precision completa, registro las entradas de cada matriz de atencion y ajusto las 176 matrices con GPTQ. Un ejemplo citado en la model card: el error de salida de una matriz de 8 bits paso de 6,48 con redondeo simple a 0,90 con ajuste. Los expertos no se decodificaron ni recuantizaron: se copiaron bit a bit desde el checkpoint en NVFP4. Una conversion estandar a 8 bits habria producido un archivo de 27,8 GB, inviable en 24 GB; este esquema da 17,6 GB de pesos.

## Capacidades

- Generacion de texto conversacional en ingles con decodificacion greedy y muestreo.
- Razonamiento de multiples pasos y contexto largo: recuperacion verificada de 10 de 10 hechos plantados a lo largo de un prompt de 523.264 tokens.
- Decodificacion especulativa mediante la cabeza de borrador incluida en el archivo, con salida identica a la decodificacion greedy simple en las pruebas (256 de 256 tokens a 16k; 128 de 128 a 524k).
- Capacidad de mezcla de expertos con 8 expertos activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Analisis de documentos extensos en una sola pasada: con 524.288 tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas sin fragmentacion, y responder preguntas sobre cualquier punto del texto, como demuestra la prueba de recuperacion 10 de 10.
- Resumen y extraccion de informacion en corpus largos: util para pipelines que procesan contratos, informes anuales o documentacion legal de cientos de paginas en una unica inferencia, manteniendo coherencia entre secciones distantes.
- Asistente local en estacion de trabajo con GPU de 24 GB: al caber integramente en una Radeon RX 7900 XTX, permite desplegar un asistente conversacional con contexto largo sin enviar datos a la nube, relevante para entornos con requisitos de privacidad.
- Investigacion sobre decodificacion especulativa: la cabeza de borrador empaquetada y los datos de velocidad publicados (105,7 tok/s a 16k frente a 56,1 tok/s en decodificacion simple) sirven como banco de pruebas reproducible para estudiar el equilibrio entre profundidad de contexto y ganancia especulativa.
- Prototipado de aplicaciones de contexto masivo en hardware de consumo: desarrolladores que necesitan validar ideas sobre atencion de largo alcance sin acceso a clústeres de A100/H100 pueden usar este archivo como sustituto funcional del modelo completo.
- Evaluacion comparativa de tecnicas de cuantizacion: el par de archivos (ajustado con GPTQ frente a redondeo simple) y las metricas de divergencia KL publicadas permiten estudiar el impacto real del ajuste en modelos MoE con expertos en 4 bits.

## Benchmarks y rendimiento

Rendimiento medido en una Radeon RX 7900 XTX (24 GB), Intel i7-9700, Linux, Vulkan, filas de cache en 4 bits, decodificacion greedy, ejecuciones unicas del 22 de noviembre de 2026:

| Longitud del prompt | Velocidad de prompt | Generacion simple | Generacion con draft head |
|---:|---:|---:|---:|
| 4.096 | 2.417 tok/s | 66,3 tok/s | no medido |
| 16.384 | 2.300 tok/s | 64,9 tok/s | 105,7 tok/s (5,7 tokens por paso) |
| 523.264 | 787,6 tok/s (11 min 4 s) | 40,1 tok/s | 39,6 tok/s (3,0 tokens por paso) |

Metricas de fidelidad frente a una ejecucion de referencia con los pesos publicados (1.024 posiciones, dos textos de 512 tokens; menor es mejor):

| Archivo | Caches sin redondear: KL / mismo token top | Caches en 4 bits: KL / mismo token top |
|---|---|---|
| Este archivo (ajustado) | 0,00141 / 99,02% | 0,00549 / 97,56% |
| Redondeo simple | 0,00175 / 99,22% | 0,00499 / 97,56% |

La prueba de aceptacion de la herramienta de cuantizacion sobre una ventana reservada dio KL 0,00214 frente a un limite de 0,02, y mismo token top del 99,02% frente a un minimo del 95%. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,62 GB de pesos + 5,02 GB de caches (524.288 posiciones, 48 slots, filas de 4 bits) + 0,58 GB de scratch = aproximadamente 23,2 GB. Todo el modelo y sus caches residen en la tarjeta; nada se sirve desde memoria del sistema.
- GPU recomendadas: Radeon RX 7900 XTX (24 GB) es el hardware de referencia medido. Cualquier GPU con al menos 24 GB y soporte Vulkan podria ser candidata, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: si, en la RX 7900 XTX de 24 GB. No cabe en tarjetas de 16 GB o menos con el contexto completo.
- Opciones de despliegue: exclusivamente LexiEngine (Vulkan), el motor en Rust de LexiSuite. No es un archivo compatible con llama.cpp estandar; la model card remite a la seccion de compatibilidad para detalles. No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: 66,3 tok/s de generacion a 4k de prompt; 40,1 tok/s a 523k; velocidad de prompt de 2.417 tok/s a 4k y 787,6 tok/s a 523k. Con draft head, 105,7 tok/s a 16k. La version de imagen de LexiSuite `3a376f8` o posterior es necesaria para leer la cabeza de borrador desde el archivo; la imagen `b753bf3` carga y genera (53 tok/s en prompt corto) pero no usa el draft head.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Inkling-2-Mini 8Q RCO-GPTQ (este) | 26,4B totales (MoE) | 524.288 | NVFP4 + Q8_0 + GPTQ | Apache-2.0 | LexiEngine (Vulkan) |
| Inkling-2-Mini (base) | 26,4B totales (MoE) | 524.288 | Precision completa | Apache-2.0 | Motor del proveedor |
| Conversion estandar a 8 bits | 26,4B totales (MoE) | 524.288 | Q8_0 | Apache-2.0 | llama.cpp y similares |
| Otros MoE de ~25-30B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas de otros proveedores no esta disponible en la informacion proporcionada: no se aportan datos de rendimiento en benchmarks academicos que permitan situar el modelo frente a competidores de tamano similar.

## Limitaciones y advertencias

- Dependencia de un motor propietario: el archivo no funciona con llama.cpp estandar ni con las herramientas habituales del ecosistema GGUF; requiere LexiEngine y una version concreta de la imagen ( `3a376f8` o posterior para el draft head).
- Solo ingles: los metadatos declaran unicamente el idioma `en`; no hay evidencia de capacidades multilingues.
- El error dominante a contexto completo no es el archivo de pesos sino las filas de cache en 4 bits: aproximadamente 0,005 de KL frente a 0,002 con filas de 8 bits. Con caches en 4 bits, el ajuste GPTQ de las matrices queda dentro del ruido frente al redondeo simple (0,00549 frente a 0,00499), por lo que la ganancia del ajuste es marginal en el regimen de uso real.
- La cabeza de borrador pierde eficacia en contextos muy profundos: a 523k la ganancia es de 39,6 frente a 37,0 tok/s en la misma ejecucion, muy inferior a la de 16k (1,9 veces).
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de veracidad ni de sesgos en la informacion disponible.
- La licencia Apache-2.0 del archivo y del modelo base permite uso comercial, pero conviene verificar las condiciones de LexiSuite y LexiEngine, que son software separado y podrian tener su propia licencia.
- Las mediciones proceden de ejecuciones unicas en un solo hardware (RX 7900 XTX); no hay datos de reproducibilidad en otras GPU ni de comportamiento bajo carga concurrente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite (motor y herramientas): https://huggingface.co/Wa1k3r/LexiSuite
