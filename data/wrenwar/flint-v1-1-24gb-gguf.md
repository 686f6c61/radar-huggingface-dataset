# wrenwar/flint-v1.1-24gb-gguf

## Resumen

Flint 1.1 GGUF para GPUs de 24 GB es una compilación no oficial en formato GGUF del modelo RecursiveSI/flint-v1.1-nvfp4, publicada por el usuario wrenwar. Se trata de una cuantización de menor tamaño pensada para que el modelo completo quepa en una GPU de 24 GB manteniendo una ventana de contexto de 128k tokens, algo que la build NVFP4 completa (22,9 GB) no permite al necesitar unos 22,4 GiB solo para 32k de contexto.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 39.785.323.896 parámetros totales, entrenado originalmente en NVFP4 mediante destilación con conciencia de cuantización. Solo se re-cuantizaron los expertos enrutados (alrededor del 95% de los pesos, de los cuales solo 6 de 256 se activan por token); el resto de tensores se copian byte a byte desde el modelo original: atención, FFN densa, expertos compartidos, cabeza de salida, embeddings y routers.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un MoE de casi 40B con contexto largo en hardware de consumo o estaciones de trabajo con 24 GB de VRAM, usando llama.cpp con soporte de NVFP4. La licencia es Apache 2.0, igual que la del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 39.785.323.896 |
| Parametros activos | 6 de 256 expertos enrutados por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens soportados por el modelo; 131.072 probados en estos ficheros |
| Tipos de cuantizacion | IQ3_S e IQ4_XS (expertos enrutados), NVFP4 (resto de tensores), BF16 (embeddings y routers), F32 (escalas y normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 39.785.323.896 parámetros totales. La arquitectura emplea 256 expertos enrutados de los cuales solo 6 se activan por token, lo que reduce el coste computacional por inferencia pese al tamaño total. Incluye atención con sinks de atención, FFN densa en las capas 0 y 1, expertos compartidos y una cabeza de salida separada. RecursiveSI entrenó Flint 1.1 directamente en NVFP4 mediante destilación con conciencia de cuantización, de modo que los valores NVFP4 son los pesos que el modelo aprendió, no una cuantización posterior.

Esta build de wrenwar no reentrena ni modifica el modelo: solo re-cuantiza los expertos enrutados de las capas 2 a 48 con una matriz de importancia (imatrix) generada con llama.cpp. La calibración usó 483 fragmentos de 512 tokens (unos 980 KB de texto), combinando el dataset general calibration_datav3 de bartowski con aproximadamente 450 KB de código Python y 250 KB de C++ CUDA de llama.cpp para activar los expertos de código. Todos los expertos enrutados de todas las capas recibieron activaciones excepto 2 de 12.032. El resto de tensores (atención Q/K/V/O, FFN densa, expertos compartidos, cabeza de salida, embeddings, routers, normas y sinks) se copian sin cambios desde el modelo NVFP4 original.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento multi-paso con modo de razonamiento extenso (el modelo puede razonar durante más de 10.000 tokens en algunas tareas).
- Generación y comprensión de código, con expertos calibrados específicamente sobre Python y CUDA C++.
- Capacidades orientadas a agentes y uso de herramientas, según las etiquetas del modelo (agent, code) y los ficheros de configuración incluidos (pi-models.json, opencode.json).
- Soporte de plantilla de chat mediante la opción --jinja de llama.cpp.
- Ventana de contexto larga de hasta 262.144 tokens soportados por el modelo (131.072 probados en esta build).
- No dispone de entrada de imagen: es texto a texto.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un servidor llama.cpp expuesto en localhost y conectarse a editores o herramientas de agente mediante los ficheros de configuración incluidos, aprovechando los expertos calibrados sobre Python y CUDA.
- Agente autónomo multi-paso: gracias a su modo de razonamiento extendido y a la ventana de 128k tokens probada, puede mantener el estado de tareas largas con múltiples llamadas a herramientas en una sola sesión.
- Análisis de repositorios completos: con 131.072 tokens de contexto probados, cabe introducir módulos enteros o varios ficheros de código en una sola pasada para tareas de revisión, refactorización o explicación.
- Atención al cliente o asistentes conversacionales: la ventana larga permite conservar historiales multi-turno extensos y documentación de referencia sin truncar.
- Despliegue en estación de trabajo con una sola GPU de 24 GB: al ocupar unos 21 GiB a 128k de contexto, permite servir el modelo en hardware de gama alta de consumo o profesional sin necesidad de múltiples GPUs.
- Procesamiento por lotes de documentación técnica: la naturaleza MoE con 6 expertos activos por token reduce el coste por token frente a un modelo denso del mismo tamaño, lo que resulta adecuado para tareas de resumen o extracción sobre corpus largos.
- Experimentación e investigación: la disponibilidad de la imatrix y de los scripts de cuantización permite reproducir la build o generar mezclas propias de cuantización para otros presupuestos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de la cuantización respecto al modelo completo:

| Metrica | IQ3_S-IQ4_XS | IQ3_S |
|---|---|---|
| Tamano del fichero | 19,1 GB | 17,8 GB |
| KL medio frente al modelo completo | 0,027 | 0,039 |
| Mismo token top | 94,4% | 93,2% |
| Memoria GPU a 128k de contexto | 21.906 MiB | 20.684 MiB |

En pruebas de tareas, ambas builds se consideran equivalentes entre sí y respecto al modelo completo dentro del ruido de medición.

## Requisitos de hardware

- VRAM estimada: 21.906 MiB para la build IQ3_S-IQ4_XS a 128k de contexto; 20.684 MiB para la build IQ3_S a la misma longitud.
- GPU probadas: Tesla V100-SXM2 de 32 GB (Volta) para las pruebas de tareas y RTX PRO 6000 Blackwell para cuantización y medición de KL.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090 o RTX 3090) usando la build recomendada, siempre que se reserve la memoria suficiente para el contexto deseado.
- Backends: llama.cpp con soporte de Flint y NVFP4. Probado con la imagen ghcr.io/ggml-org/llama.cpp:server-cuda. Los backends CPU, Metal y ROCm no fueron probados.
- Despliegue: llama-server con -ngl all, -fa on, caché KV en f16 (o bf16 en GPUs Ampere o superiores), --jinja y los parámetros de muestreo recomendados (temperatura 1, top-p 0,95, top-k 20, min-p 0). También disponible mediante Docker con --gpus all.
- Presupuesto de salida: se recomienda permitir al menos 32.768 tokens de salida, ya que el modelo puede razonar durante más de 10.000 tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flint-v1.1-24gb-gguf (esta ficha) | 39,8B (MoE) | 262.144 soportados, 131.072 probados | GGUF (IQ3_S/IQ4_XS + NVFP4) | Apache 2.0 | Hugging Face |
| RecursiveSI/flint-v1.1-nvfp4 | 39,8B (MoE) | 262.144 | NVFP4 | Apache 2.0 | Hugging Face |
| wrenwar/flint-v1.1-nvfp4-gguf | 39,8B (MoE) | 262.144 (22,4 GiB a 32k) | GGUF NVFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de otras familias. La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Build no oficial: wrenwar no es el autor del modelo; cualquier problema de calidad debe contrastarse con el modelo fuente de RecursiveSI.
- Solo se probaron backends CUDA con llama.cpp; CPU, Metal y ROCm no están verificados.
- Requiere una versión de llama.cpp con soporte específico de Flint y NVFP4; versiones antiguas no cargarán los tensores NVFP4 correctamente.
- El modelo puede generar razonamientos muy largos (más de 10.000 tokens), lo que incrementa la latencia y el consumo de tokens de salida si no se acota.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo en la información disponible.
- Idiomas soportados no documentados en la model card; conviene validar el comportamiento en castellano antes de usarlo en producción.
- La cuantización IQ3_S/IQ4_XS introduce una desviación medible respecto al modelo completo (KL 0,027 y 94,4% de coincidencia en el token top), aceptable en pruebas de tareas pero no idéntica al original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo fuente para condiciones adicionales.
- No admite entrada de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrenwar/flint-v1.1-24gb-gguf
- Modelo base NVFP4: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Model card del modelo fuente: https://huggingface.co/RecursiveSI/flint-v1.1
- Build NVFP4 GGUF completa: https://huggingface.co/wrenwar/flint-v1.1-nvfp4-gguf
- Dataset de calibración de bartowski: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- Imagen de llama.cpp usada: ghcr.io/ggml-org/llama.cpp:server-cuda
