# omko-ai/Inkling-2-Mini-AppleSilicon-MLX

## Resumen

Inkling-2-Mini-AppleSilicon-MLX es una cuantizacion en formato MLX del modelo Inkling-2-Mini (26B parametros, razonamiento multimodal texto-imagen) desarrollado por Thinking Machines Lab, preparada por omko-ai para ejecutarse en Macs con Apple silicon mediante el runtime oMLX. El paquete ofrece dos builds: Omko MLX (11,53 GB, 64 tok/s) para equipos con 24 GB de memoria unificada o mas, y Omko MLX 16GB (9,46 GB, 67 tok/s) para Macs de 16 GB con hasta 24.000 tokens de contexto.

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo de razonamiento de 26B parametros en hardware de consumo Apple, con una perdida de precision controlada: 82,1% de exactitud media en seis benchmarks para el build de 11,5 GB y 77,1% para el de 9,5 GB, frente al 86,9% del modelo original en BF16 y el 65,7% de un build publico comparable de mlx-community (oQ2.5e, 11,54 GB). El repo incluye decodificacion especulativa mediante MTP (multi-token prediction) y expone una API compatible con OpenAI a traves de oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de razonamiento multimodal texto-imagen; el repo emplea formato MLX con MTP) |
| Parametros totales | 26B (segun descripcion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el build de 11,5 GB; hasta 24.000 tokens en el build de 16 GB |
| Tipos de cuantizacion | 2-bit (tag del repo); builds Omko MLX y Omko MLX 16GB; receta Omko Fit v1 |
| Idiomas soportados | no disponible |
| Licencia | OOML (license_name: ooml) |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling-2-Mini en la documentacion proporcionada: se describe como un modelo de razonamiento de 26B parametros con entrada de texto e imagen, pero no se especifica si emplea transformer denso, MoE u otra variante, ni los datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO).

La innovacion tecnica destacable de este paquete es la cuantizacion de 2 bits mediante la receta Omko Fit v1, que reduce el modelo original de 20,16 GB a 11,53 GB (o 9,46 GB en la variante de 16 GB) manteniendo el 82,1% (o 77,1%) de la exactitud del original en una bateria de seis benchmarks. El build de 11,5 GB incluye un borrador MTP para decodificacion especulativa, que se activa automaticamente en oMLX, y reutiliza tensores del build mlx-community/Inkling-2-Mini-oQ2.5e-mtp (Apache-2.0).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activado por defecto en las evaluaciones.
- Entrada multimodal texto-imagen: el pipeline es image-text-to-text y la API acepta contenido `image_url`.
- Razonamiento matematico y cientifico de nivel avanzado (evaluado en GPQA Diamond, MMLU-Pro, AIME 2025 y HMMT).
- Generacion de codigo (evaluado en LiveCodeBench v6).
- Decodificacion especulativa mediante MTP en el build de 11,5 GB para acelerar la inferencia.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`) para integrar agentes y aplicaciones.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.

## Casos de uso

- Asistente de razonamiento local en Mac: ejecutar un modelo de 26B con modo thinking en un Mac mini con M5 Pro (48 GB) a 64 tok/s, sin enviar datos a la nube, para analisis de problemas tecnicos y cientificos.
- Analisis de documentos e imagenes en local: el pipeline image-text-to-text permite pasar capturas, diagramas o fotos via `image_url` y obtener explicaciones razonadas, util en entornos con requisitos de privacidad.
- Resolucion de problemas matematicos y cientificos: los benchmarks GPQA Diamond, AIME 2025 y HMMT indican buen rendimiento en problemas de competicion, adecuado para tutoria o generacion de ejercicios verificados.
- Generacion y revision de codigo asistida: evaluado en LiveCodeBench v6; puede integrarse en un flujo local de desarrollo via la API OpenAI-compatible de oMLX en `http://localhost:8000/v1`.
- Prototipado de agentes en Apple silicon: la API compatible con OpenAI permite conectar frameworks de agentes existentes sin adaptadores, con MTP activado para reducir latencia en respuestas largas.
- Despliegue en Macs de 16 GB: el build de 9,46 GB con hasta 24.000 tokens de contexto permite razonamiento multimodal en equipos de gama base, a 67 tok/s en M5 Pro.
- Evaluacion comparativa de cuantizaciones: el repo publica exactitud y velocidad de cada build frente al original y frente a oQ2.5e, util para decidir el compromiso memoria/precision en produccion.

## Benchmarks y rendimiento

La exactitud se calcula como media de seis benchmarks: GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6, sobre 358 preguntas con thinking activado, temperature 1.0, top-p 1.0, una semilla y hasta 61.440 tokens de salida. Las respuestas truncadas cuentan como incorrectas. Los builds MLX se puntuaron en GPU a partir de copias exactas en BF16 de sus pesos.

| Build | Tamano (GB) | Exactitud media | Velocidad |
|---|---|---|---|
| Omko MLX 16GB | 9,46 | 77,1% | 67 tok/s |
| Omko MLX | 11,53 | 82,1% | 64 tok/s |
| mlx-community oQ2.5e | 11,54 | 65,7% | no disponible |
| Modelo original (BF16) | 20,16 | 86,9% | no disponible |

Velocidades medidas en un Mac mini con Apple M5 Pro (48 GB) en oMLX. El build Omko IQ2_XXS GGUF genera 39,6 tokens por segundo en llama.cpp. No se publican resultados por benchmark individual.

## Requisitos de hardware

- Memoria: 11,53 GB de pesos para Omko MLX (recomendado en Macs con 24 GB o mas); 9,46 GB para Omko MLX 16GB (Macs de 16 GB, contexto maximo de 24.000 tokens).
- Hardware: exclusivamente Macs con Apple silicon y macOS 15 o posterior para el formato MLX; el build de 16 GB se verifico en un Mac de 48 GB con la memoria de oMLX limitada a 16 GB.
- Velocidad medida: 64 tok/s (Omko MLX) y 67 tok/s (Omko MLX 16GB) en Mac mini con M5 Pro (48 GB) y macOS 27.0.
- Runtime: oMLX 0.8.4 o superior; servidor via app o `omlx-cli serve --port 8000` con API compatible con OpenAI.
- Alternativas fuera de Apple silicon: builds GGUF del mismo autor (IQ2_XXS 10,1 GB, Q2_K 9,1 GB, Q3_K_M 14,5 GB) para llama.cpp en otras GPU, CPU y Macs; build para GPU Arc B390 de Intel Panther Lake (Linux) y build QNN para NPU Hexagon de Snapdragon 8 Elite Gen 5.
- No cabe en GPU consumer NVIDIA mediante este formato: requiere MLX/Apple silicon; para esas plataformas debe usarse el build GGUF.

## Comparativa con modelos similares

| Build | Tamano (GB) | Exactitud media | Runtime | Notas |
|---|---|---|---|---|
| Omko MLX (este repo) | 11,53 | 82,1% | oMLX (Apple silicon) | Incluye borrador MTP, 64 tok/s |
| Omko MLX 16GB (este repo) | 9,46 | 77,1% | oMLX (Apple silicon) | Contexto hasta 24k, 67 tok/s |
| mlx-community oQ2.5e | 11,54 | 65,7% | MLX | Apache-2.0, sin datos de velocidad |
| Inkling-2-Mini original | 20,16 | 86,9% | BF16 | Referencia de maxima precision |

No se dispone de comparativas con modelos de otros fabricantes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la precision: 82,1% frente al 86,9% del original (4,8 puntos) y 77,1% en el build de 16 GB (9,8 puntos).
- El build de 16 GB limita el contexto a 24.000 tokens; el contexto maximo del build de 11,5 GB no se especifica.
- Licencia OOML (license_name: ooml): deben revisarse las condiciones del archivo LICENSE antes de cualquier uso comercial; no es una licencia permisiva estandar.
- Exclusivo de Apple silicon con macOS 15 o posterior y oMLX 0.8.4 o superior; no funciona en Linux, Windows ni GPU NVIDIA en este formato.
- El build Omko MLX reutiliza tensores de mlx-community/Inkling-2-Mini-oQ2.5e-mtp bajo Apache-2.0, por lo que pueden aplicarse condiciones combinadas.
- Las puntuaciones de exactitud se obtuvieron en GPU desde copias BF16 de los pesos, no ejecutando el modelo cuantizado en un Mac, por lo que la calidad real en dispositivo puede diferir.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni tool calling; deben validarse en el caso de uso concreto antes de produccion.

## Enlaces

- Repo Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-AppleSilicon-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Build para Intel Panther Lake: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Build para Snapdragon QNN: https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
- Runtime oMLX: https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases
- Build mlx-community oQ2.5e: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ2.5e-mtp
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
