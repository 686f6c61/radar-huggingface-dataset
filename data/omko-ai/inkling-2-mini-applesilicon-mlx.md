# omko-ai/Inkling-2-Mini-AppleSilicon-MLX

## Resumen

Inkling-2-Mini-AppleSilicon-MLX es un build cuantizado en formato MLX del modelo Inkling-2-Mini de Thinking Machines, un modelo de razonamiento de 26.000 millones de parámetros con entrada de texto e imagen. Lo publica el usuario omko-ai y está empaquetado específicamente para ejecutarse en Macs con Apple silicon mediante el runtime oMLX, con una licencia propia denominada OOML.

El repositorio incluye dos variantes cuantizadas de 2 bits: Omko MLX (11,53 GB de pesos, precisión del 82,1 % en la batería de seis benchmarks del autor) y Omko MLX 16GB (9,46 GB, precisión del 77,1 %), esta última pensada para equipos con 16 GB de memoria unificada y prompts cortos. Frente al modelo original en BF16 (20,16 GB, 86,9 %), el build principal sacrifica alrededor de 4,8 puntos de precisión a cambio de reducir el peso del repositorio casi a la mitad y habilitar decodificación especulativa con borradores MTP.

La relevancia del paquete es práctica: permite ejecutar un modelo de razonamiento multimodal de 26B con una ventana de 65.536 tokens en portátiles y Mac mini de gama alta sin GPU dedicada, exponiendo una API compatible con OpenAI en localhost a través de oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con potencia de razonamiento y borradores MTP para decodificación especulativa (la arquitectura base del modelo original no se detalla en la ficha) |
| Parametros totales | 26B según la model card del build cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | 2 bits (variantes Omko MLX y Omko MLX 16GB) |
| Idiomas soportados | no disponible |
| Licencia | OOML (licencia propia de omko-ai, declarada como "other" en el campo license) |
| Formato de pesos | safetensors en cuantización MLX (también existe un GGUF IQ2_XXS publicado como build separado, no incluido en este repositorio) |
| Tamano de pesos | 11,53 GB (Omko MLX) y 9,46 GB (Omko MLX 16GB) |
| Tabla de estado | inkling2_loop / omlx |
| Entrada | Texto e imagen (pipeline: image-text-to-text) |
| Runtime | oMLX 0.8.5 o superior, macOS 15 o posterior, Apple silicon |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 21,0 GB |

## Arquitectura y entrenamiento

La model card disponible describe el build, no el entrenamiento del modelo original. Se indica que Inkling-2-Mini es un modelo de razonamiento de 26B parámetros, que la base arquitectónica es "inkling2_loop" (no se detalla la composición interna) y que soporta entrada multimodal de texto e imagen con una ventana de 65.536 tokens. El build de MLX activa automáticamente la decodificación especulativa mediante borradores MTP (multi-token prediction), una técnica que permite al modelo proponer varios tokens por paso de verificación y reduce la latencia en inferencia autoregresiva.

No consta en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base se entrenó con RLHF o DPO. La receta de cuantización empleada es "Omko Fit v1", publicada en un Space del autor. La model card advierte que las puntuaciones de precisión de los builds MLX se obtuvieron en GPU a partir de copias BF16 exactas de los pesos, no ejecutando directamente en un Mac, porque la generación de respuestas largas es demasiado lenta en hardware local para ese protocolo.

## Capacidades

- Generación de texto en modo conversacional, incluyendo modo "thinking" (etiquetas think) según la evaluación publicada.
- Razonamiento complejo y matemáticas: la evaluación cubre GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6.
- Generación y razonamiento sobre código, evaluado con LiveCodeBench v6.
- Comprensión de imágenes: la API acepta contenido `image_url` y el pipeline es image-text-to-text.
- Decodificación especulativa con borradores MTP, activada automáticamente en el build Omko MLX.
- Contexto largo de hasta 65.536 tokens.
- API compatible con OpenAI servida en localhost:8000/v1, lo que permite integrarla con clientes y agentes estándar.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento local en portátiles Apple silicon: el build de 11,5 GB permite ejecutar un modelo de razonamiento de 26B en un Mac de 24 GB o más con el runtime oMLX y una ventana de 65.536 tokens, sin servicios en la nube ni envío de datos a terceros.
- Sustituto local de API de chat para desarrollo: oMLX expone un endpoint compatible con OpenAI, de modo que se puede apuntar una aplicación existente (clientes de chat, agentes, SDK de OpenAI) a `http://localhost:8000/v1` y usar el modelo sin cambios en el código de cliente.
- Análisis de documentos con imágenes en local: el modelo acepta texto e imagen, lo que permite flujos de extracción de datos de capturas, diagramas o documentos escaneados en un Mac sin GPU dedicada.
- Preguntas técnicas y de ciencias de nivel avanzado: la batería de evaluación (GPQA Diamond, MMLU-Pro, AIME, HMMT) está orientada a problemas de razonamiento exigente, lo que encaja con asistentes de estudio y resolución de problemas matemáticos o científicos.
- Tareas de código en el entorno local del desarrollador: con LiveCodeBench v6 como referencia de calidad, el modelo se puede usar como asistente de programación conectado a la API de oMLX para autocompletado, generación de funciones y explicación de código sin salir del portátil.
- Evaluación de arquitecturas Apple silicon para investigación: el repositorio documenta de forma reproducible tamaños, precisión y tokens por segundo en un Mac mini con M5 Pro, lo que sirve como referencia para comparar cuantizaciones de 2 bits frente a un build alternativo de mlx-community.

## Benchmarks y rendimiento

La model card publica una tabla comparativa de precisión promedio en seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6), sobre 358 preguntas idénticas y con ajustes comunes (thinking activado, temperatura 1.0, top-p 1.0, una semilla, hasta 61.440 tokens de salida):

| Build | Tamano (GB) | Precision |
|---|---|---|
| Omko MLX 16GB | 9,46 | 77,1 % |
| Omko MLX | 11,53 | 82,1 % |
| mlx-community oQ2.5e | 11,54 | 65,7 % |
| Modelo original | 20,16 | 86,9 % |

No se desglosan resultados individuales por benchmark en la información proporcionada. Los datos de velocidad indican 64 tokens por segundo para Omko MLX y 67 tokens por segundo para Omko MLX 16GB, medidos en un Mac mini con Apple M5 Pro (48 GB) ejecutando oMLX; el build IQ2_XXS en GGUF alcanza 39,6 tokens por segundo en llama.cpp.

## Requisitos de hardware

- Memoria unificada: Omko MLX requiere aproximadamente 11,5 GB en memoria y está indicado para Macs con 24 GB o más; Omko MLX 16GB ocupa unos 9,5 GB y está pensado para equipos de 16 GB, únicamente con prompts cortos.
- Advertencia del autor: con la memoria limitada a un entorno equivalente a 16 GB, el build de 16 GB falló en casi todos los prompts de 1.400 tokens o más.
- Procesadores recomendados: Apple silicon (mediciones publicadas en un Mac mini con Apple M5 Pro, 48 GB, macOS 27.0). No se detallan requisitos mínimos de generación de chip.
- GPU dedicadas: no aplica al runtime principal, pero el autor indica que las puntuaciones se obtuvieron en GPU desde copias BF16 en lugar de en Mac; no se recomienda ninguna GPU concreta para ejecutar los pesos MLX.
- Opciones de despliegue: oMLX 0.8.5 o superior (aplicación de macOS con API compatible con OpenAI) y el binario `omlx-cli serve --port 8000` sin la aplicación; el build GGUF IQ2_XXS citado como referencia se ejecuta en llama.cpp.
- Latencia y rendimiento: 64 tokens/s (Omko MLX) y 67 tokens/s (Omko MLX 16GB) en M5 Pro; 39,6 tokens/s para el build GGUF IQ2_XXS en llama.cpp.
- Sistema operativo: macOS 15 o posterior; el repositorio distribuye DMG específicos para macOS 15 Sequoia y para macOS 26/27.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (media 6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko MLX (este repo) | 26B | 65.536 | 82,1 % | OOML | MLX, oMLX en Apple silicon |
| Omko MLX 16GB (este repo) | 26B | 65.536 (no recomendado con prompts largos en 16 GB) | 77,1 % | OOML | MLX, oMLX en Apple silicon |
| mlx-community oQ2.5e | 26B (mismo base) | no disponible | 65,7 % | no disponible | MLX |
| thinkingmachines/Inkling-2-Mini (original) | 26B | 65.536 | 86,9 % | no disponible | Pesos originales, 20,16 GB |
| omko-ai/Inkling-2-Mini-PTL-OV | 26B (mismo base) | no disponible | no disponible | OOML | Intel Panther Lake (Arc B390) |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva de 2 bits: el build principal pierde 4,8 puntos porcentuales de precisión frente al modelo original (82,1 % frente a 86,9 %) y el build de 16 GB, 9,8 puntos.
- El build de 16 GB falló en casi todos los prompts de 1.400 tokens o más cuando la memoria se limita a 16 GB, según la propia model card; debe usarse solo con prompts cortos en esos equipos.
- Alucinaciones y sesgos: la información proporcionada no documenta análisis de sesgos ni tasas de alucinación.
- Idiomas: la model card no declara la lista de idiomas soportados, por lo que no hay garantía de calidad fuera de los idiomas de entrenamiento del modelo base.
- Licencia OOML: es una licencia propia del autor, no una licencia estándar abierta (Apache 2.0, MIT, etc.). Antes de usar el modelo en producción o comercialmente, hay que revisar el archivo `LICENSE` del repositorio, porque las restricciones concretas no se detallan en la información disponible.
- Dependencia de runtime: el paquete está ligado a oMLX 0.8.5 o superior y a macOS 15+ sobre Apple silicon; el autor recomienda evitar las versiones candidate (rc).
- Métricas obtenidas fuera del hardware objetivo: la precisión se midió en GPU con copias BF16 de los pesos, no en un Mac, por lo que el rendimiento real en Apple silicon puede diferir.
- Se recomienda muestreo con temperatura 1.0 y top-p 1.0, sin top-k ni min-p; desviarse de esa configuración puede degradar la calidad.
- Las respuestas largas consumen muchos tokens: el protocolo de evaluación permitió hasta 61.440 tokens de salida, y las respuestas truncadas se contabilizaron como incorrectas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-AppleSilicon-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build para Intel Panther Lake: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Runtime oMLX: https://github.com/jundot/omlx
- Descarga oMLX 0.8.5 para macOS 26/27: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos26-27.dmg
- Descarga oMLX 0.8.5 para macOS 15 Sequoia: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos15-sequoia.dmg
- Receta de cuantización Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Guía de instalación de uv: https://docs.astral.sh/uv/
