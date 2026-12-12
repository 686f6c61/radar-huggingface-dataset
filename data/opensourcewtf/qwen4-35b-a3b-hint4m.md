# OpensourceWTF/Qwen4-35B-A3B-HINT4M

## Resumen

Qwen4-35B-A3B-HINT4M es un pack de cuantización del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen. Lo publica el usuario OpensourceWTF el 11 de diciembre de 2026 y emplea los formatos propietarios HINT4M (4 bits para los expertos enrutados) y HINT8 (8 bits para el tronco), generados con el cuantizador de la librería TurboNAX. El objetivo es reducir el peso del modelo para su despliegue en hardware Apple Silicon de la familia M5, mediante el servidor mlx-serve y el plugin CommunityServe `qwen4_hint8`, que ejecuta los productos int8 en los aceleradores neuronales (NAX) de la GPU.

El modelo base es un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B), lo que lo sitúa en la gama de modelos eficientes para inferencia. El pack ocupa 62,89 GB en disco, de los cuales 40,96 GB corresponden a una tabla n-gram en BF16 integrada en el embedding por capas de la capa 1, que no se ha cuantizado. Sin esa tabla, el pack pesa 21,93 GB.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (tablas de búsqueda de 4 bits con selectores por grupo de 32 pesos) y, por otro, advierte de que el repositorio, en el momento de la publicación, solo contiene la model card y la licencia, ya que la subida de los archivos del pack estaba en curso. No se han publicado resultados de velocidad ni benchmarks de tareas en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, modelo base Qwen4-35B-A3B |
| Parámetros totales | 35.357.720.576 pesos cuantizados lineales (523 tensores); el total del modelo base no se detalla en la información disponible |
| Parámetros activos | aproximadamente 3.000 millones (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | HINT4M (4 bits con tabla de búsqueda y selectores) para expertos enrutados; HINT8 (8 bits con rotación Hadamard) para el tronco; tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos), más `hint4l_report.json` y bloque `hint4l_quant` en `config.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 82 bancos de expertos de 256 expertos cada uno (dos de esos bancos pertenecen a la cabeza MTP, multi-token prediction). El pack cuantizado conserva esa estructura y aplica dos formatos distintos según el tipo de capa. Los expertos enrutados usan HINT4M: cada bloque de 256 pesos se rota con una matriz de Hadamard signada de 256 puntos, se almacena un código de 4 bits por peso, un selector de 4 bits por cada grupo de 32 pesos y una escala f32 por bloque. El selector elige una de las 16 filas de una tabla int8 fija y el código elige uno de los 16 valores de esa fila; las tablas residen en los kernels de TurboNAX, no en el pack. El tronco (capas lineales fuera de los expertos enrutados) usa HINT8: misma rotación, código int8 por peso y una escala f32 por bloque de 256 pesos, con `s = max(a / 127, 1e-20)`.

La selección de códigos la realizó GPTQ a partir de las matrices de Hessian del modelo BF16 sobre texto de RedPajama. El resultado son 4,250 bits por peso en los expertos, 8,125 bits por peso en el tronco y 4,506 bits por peso en el conjunto de pesos lineales cuantizados. La tabla n-gram del embedding por capas de la capa 1 se mantiene en BF16 (128 tensores, 20.480 millones de valores, 40,96 GB) y representa cerca de dos tercios del tamaño del pack. No se detalla en la información disponible el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque la información disponible no detalla tareas concretas.
- Cabeza MTP (multi-token prediction): el pack incluye 2 bancos de expertos y 16 matrices del tronco en la cabeza MTP, lo que sugiere soporte de decodificación especulativa o predicción multi-token.
- Ejecución en Apple Silicon: diseñado para el servidor mlx-serve y el plugin `qwen4_hint8`, con kernels int8 en los aceleradores neuronales (NAX) de la GPU de chips M5.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo Apple Silicon: el pack está pensado para ejecutarse con mlx-serve en chips M5 con GPU y aceleradores NAX, lo que permite servir un MoE de 35.000 millones de parámetros en hardware de sobremesa de Apple sin depender de GPUs NVIDIA.
- Investigación en cuantización: el formato HINT4M (tabla de búsqueda de 4 bits con selectores por grupo de 32 pesos) y el HINT8 con rotación Hadamard son un caso de estudio útil para comparar técnicas de cuantización post-entrenamiento frente a GPTQ, AWQ o GGUF, usando las métricas de KLD publicadas.
- Evaluación de calidad de cuantización: el pack incluye métricas reproducibles (KLD medio 0,042352, misma top-1 en el 91,94 % de posiciones, ratio de perplejidad 1,000186) que permiten validar la fidelidad frente al modelo BF16 antes de integrarlo en producción.
- Servicio de inferencia con contexto largo: si el modelo base soporta ventanas de contexto amplias, el pack puede servir conversaciones multi-turno y resumen de documentos, aunque la longitud de contexto no se detalla en la información disponible.
- Prototipado de asistentes de código: al tratarse de un modelo de la familia Qwen, es plausible su uso en generación y revisión de código, pero no hay datos de benchmarks que lo confirmen en la información disponible.
- Pruebas de integración con mlx-serve y CommunityServe: útil para equipos que desarrollan plugins de inferencia y quieren validar el camino de ejecución int8 en NAX antes de adoptar el formato HINT en otros modelos.
- Docencia y divulgación: sirve para explicar cómo se mide la degradación de una cuantización con divergencia KL y tasa de coincidencia top-1, con un conjunto de evaluación reproducible (Wikitext-2 en 36 ventanas de 8.192 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas publicadas son de fidelidad de cuantización frente al modelo BF16:

| Métrica | HINT4M |
|---|---:|
| KLD media ± error estándar | 0,042352 ± 0,000901 |
| Misma top-1 ± error estándar | 91,94 ± 0,12 % |
| Ratio de perplejidad ± error estándar | 1,000186 ± 0,000724 |
| KLD p99 | 0,4705 |
| KLD máxima | 8,328 |
| Velocidad | no medida |

La medición se realizó sobre el conjunto de test de Wikitext-2 en 36 ventanas de 8.192 tokens, puntuando 294.876 posiciones sobre el vocabulario completo, en un M5 Ultra con 512 GB el 11 de diciembre de 2026. La referencia fue la versión BF16 del modelo en oMLX 0.8.5 y el pack se ejecutó en el plugin `qwen4_hint8` en el commit `0ffd0893` con TurboNAX en `13e349fc`.

## Requisitos de hardware

- VRAM o memoria unificada: el pack ocupa 62,89 GB en disco; en ejecución necesita al menos esa cantidad de memoria unificada, y probablemente más por el estado de activaciones y caché KV.
- GPU recomendadas: Apple M5 Ultra con 512 GB es el hardware usado en las mediciones; los kernels int8 requieren los aceleradores neuronales (NAX) de la GPU de chips M5.
- Cabe en GPU de consumo: no en GPUs NVIDIA de consumo por el formato propietario; en Apple Silicon, requiere chips M5 de gama alta con memoria unificada suficiente.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no medidos según la model card.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros packs de cuantización del mismo modelo ni de modelos comparables en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio, en el momento de la publicación, solo contiene la model card y la licencia; los archivos del pack estaban en proceso de subida, por lo que no es posible descargar los pesos todavía.
- El formato HINT4M y HINT8 es propietario de TurboNAX y solo se ejecuta con el plugin `qwen4_hint8` de mlx-serve en Apple Silicon M5; no es portable a vLLM, llama.cpp ni GPUs NVIDIA.
- La tabla n-gram en BF16 (40,96 GB) no está cuantizada y domina el tamaño del pack, lo que limita el ahorro de memoria frente a otras cuantizaciones de 4 bits.
- La KLD máxima de 8,328 y la KLD p99 de 0,4705 indican que en una pequeña fracción de posiciones la distribución se aleja notablemente del modelo BF16; conviene validar en la tarea concreta antes de producción.
- Las métricas de calidad se midieron con los ajustes del plugin, que incluyen rutas int8 en tiempo de ejecución (indexador de atención, router), por lo que no aíslan el efecto de los pesos cuantizados.
- No hay datos de velocidad, latencia ni throughput, ni benchmarks de tareas, lo que impide estimar el rendimiento real en producción.
- No se detallan los idiomas soportados ni los sesgos conocidos del modelo base en la información disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable el comportamiento del modelo base, pero no hay evaluación específica.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B enlazada en la model card por si impone condiciones adicionales.

## Enlaces

- Repositorio del pack: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Servidor de inferencia mlx-serve: https://github.com/ddalcu/mlx-serve
