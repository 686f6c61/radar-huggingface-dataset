# RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon

## Resumen

HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon es una cuantizacion GGUF del modelo Qwen4-35B-A3B Chiseled de WarCollarIndustries, desarrollada por RagingGirlAI para ejecutarse en portatiles con Snapdragon X y 16 GB de RAM. El modelo base es un Qwen4 de arquitectura Mixture of Experts (35B en total, 3B activos), segun el identificador, retocado por WarCollarIndustries para reducir el consumo de tokens y "abliterado" (sin censura). La propuesta de esta ficha es comprimir ese modelo hasta un uso de 11,5 GB de RAM en inferencia, frente a mas de 37 GB del original en 8 bits.

La innovacion principal es el esquema de compresion: un agente de IA genera y evalua builds de forma iterativa (recursive self-improvement, RSI), con 486 builds acumulados y el build `RSI16-486` como version publicada. Parte de la compresion se delega a una tabla de n-gramas de 11,5 GB que se mantiene en SSD y se lee bajo demanda. El repo ocupa 55,7 GB e incluye un motor de inferencia propio (HexaDragon-16GB v2) para Linux sobre ARM64, orientado a la NPU Hexagon de Snapdragon.

Su relevancia es de nicho pero clara: demuestra que un MoE de 35B puede servirse en un portatil ARM64 de gama media-alta con un motor especializado y cuantizacion agresiva, leyendo contexto de hasta 32.768 tokens a 405 tokens/s. La fecha de publicacion (diciembre de 2026) y el estado experimental del motor exigen cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo Qwen4, con Multi-Token Prediction (MTP) y decodificacion especulativa |
| Parametros totales | 55.518.065.792 segun metadatos del Hub; el nombre del modelo indica 35B |
| Parametros activos | 3B (segun el identificador 35B-A3B) |
| Longitud de contexto | 32.768 tokens medidos (prompt maximo evaluado); longitud maxima oficial no disponible |
| Tipos de cuantizacion | GGUF cuantizado de forma mixta por capas ("chiseled"), con tabla de n-gramas en disco; se citan IQ1_M e IQ2_XXS como referencias de la cuantizacion convencional |
| Idiomas soportados | Ingles y chino; evaluacion adicional en aleman |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, acompanado de motor propio HexaDragon-16GB v2 para Linux ARM64 |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B Chiseled, un transformer de tipo Mixture of Experts de Qwen4 con 35B de parametros totales y 3B activos por token, retocado por WarCollarIndustries para consumir menos tokens y publicado en version "abliterated". Incluye mecanismos de Multi-Token Prediction y decodificacion especulativa segun las etiquetas del modelo, lo que explica la velocidad de generacion en un chip de recursos limitados. No hay informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la ficha.

La parte specifica de esta publicacion es el proceso de cuantizacion: un agente de IA construye variantes, mide la distancia KL frente al original en 8 bits y aprende de los resultados, con 486 builds generados hasta el 27 de diciembre de 2026. Cada build aplica una receta distinta de formatos por capa y complementa los pesos con una tabla de n-gramas de 11,5 GB almacenada en SSD, de la que solo se leen las filas necesarias. El build publicado, `RSI16-486`, alcanza una distancia KL de 0,146, una perdida de calidad del 1,7 % en los textos de busqueda y del 2,8 % en 32 textos externos, con un 87 % de coincidencia en el siguiente token frente al original (90,8 % en codigo y 83,0 % en idiomas).

## Capacidades

- Generacion de texto conversacional multilingue en ingles y chino, con evaluacion adicional en aleman.
- Razonamiento (el propio autor senala que es donde la cuantizacion es mas fiel al original) y generacion de codigo, con un 90,8 % de coincidencia en el siguiente token en tareas de codigo.
- Entrada de imagen y texto (pipeline image-text-to-text), aunque el autor no detalla la arquitectura de vision en la informacion disponible.
- Decodificacion especulativa mediante Multi-Token Prediction, con procesamiento de prompts largos (hasta 32.768 tokens medidos).
- Ejecucion local en Linux ARM64 sobre Snapdragon X, con soporte de NPU Hexagon segun las etiquetas del modelo.
- Modelo "abliterated" (sin censura), orientado a usos sin filtros editoriales.
- No se documenta soporte explicito de tool calling, function calling ni comportamiento de agentes multi-paso; no disponible.

## Casos de uso

- Asistente de programacion local en portatiles ARM64: con 11,5 GB de RAM y 45 tokens/s de escritura, el modelo puede atender autocompletado y explicacion de codigo sin conexion, con una coincidencia del 90,8 % en el siguiente token frente al original de 8 bits.
- Analisis de repositorios o documentos largos: el prompt de 32.768 tokens se procesa a 405 tokens/s (unos 81 segundos), lo que permite resumir ficheros o informes extensos en equipos sin GPU dedicada.
- Chat conversacional en ingles y chino en entornos con requisitos de privacidad: al ejecutarse en local sobre Snapdragon X, los datos no salen del dispositivo, con un uso de 11,2 GB de RAM en prompts cortos.
- Prototipado de pipelines multimodales imagen-texto: el pipeline declarado image-text-to-text permite describir o interrogar imagenes, aunque la calidad en vision no esta documentada por el autor.
- Evaluacion de tecnicas de compresion y decodificacion especulativa: el repo incluye 486 builds y metricas de distancia KL, perdida de calidad y coincidencia de token, lo que lo convierte en un banco de pruebas para investigadores.
- Uso domestico en portatiles de 16 GB: cabe junto al sistema operativo con unos 4,5 GB libres, por lo que es viable como asistente siempre disponible en un equipo de gama media.
- Experimentacion con cuantizacion extrema: los datos de referencia de IQ1_M (26,5 % de perdida) e IQ2_XXS (14,0 %) permiten comparar el enfoque chiseled con cuantizaciones GGUF convencionales en el mismo hardware.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). La informacion disponible se limita a metricas de fidelidad frente al original en 8 bits y a mediciones de velocidad:

| Metrica | Valor (RSI16-486) |
|---|---|
| Distancia KL frente al original 8 bits | 0,146 |
| Perdida de calidad en textos de busqueda | 1,7 % |
| Perdida de calidad en 32 textos externos | 2,8 % |
| Coincidencia de siguiente token | 87,0 % |
| Coincidencia de siguiente token en codigo | 90,8 % |
| Coincidencia de siguiente token en idiomas | 83,0 % |

| Prompt (tokens) | Lectura (tokens/s) | Escritura (tokens/s) | RAM (GB) |
|---:|---:|---:|---:|
| 512 | 636 | 47 | 11,2 |
| 8.192 | 666 | 40 | 11,2 |
| 32.768 | 405 | 45 | 11,5 |

Como referencia de cuantizacion convencional, el autor cita perdidas de calidad del 26,5 % para IQ1_M y del 14,0 % para IQ2_XXS, ambos de menor tamano.

## Requisitos de hardware

- VRAM o RAM: 11,5 GB de RAM en el peor caso medido (prompt de 32.768 tokens); 11,2 GB con prompts de 512 o 8.192 tokens. No se usa VRAM dedicada, sino memoria unificada.
- Hardware objetivo: portatiles Snapdragon X con 16 GB de RAM (uso de la NPU Hexagon). No se documenta soporte en GPU NVIDIA, AMD ni Apple Silicon.
- Cabida en GPU de consumo: no aplica segun la informacion disponible; el motor publicado es para Linux ARM64.
- Opciones de despliegue: motor propio HexaDragon-16GB v2 (incluido en la seccion de ficheros del repo, subcarpeta `/engine-(OS)`), con fuente incluida; el autor recomienda tambien el motor ToRc (https://github.com/Rendeverance/ToRc) como alternativa mas amigable. El autor advierte que el motor HexaDragon no es recomendado para producción.
- Rendimiento estimado: lectura de 405 a 666 tokens/s y escritura de 40 a 47 tokens/s segun la longitud del prompt, sobre el hardware de referencia del autor.
- Almacenamiento: 24,0 GB de descarga (frente a 60,9 GB del original en 8 bits), de los cuales 11,5 GB son la tabla de n-gramas que debe permanecer en SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaDragon-16GB (esta ficha) | 35B totales / 3B activos | 32.768 tokens medidos | 2,8 % de perdida de calidad frente al original 8 bits; 405-666 tokens/s lectura, 40-47 escritura en Snapdragon X | Apache-2.0 | GGUF + motor Linux ARM64 |
| Qwen4-35B-A3B Chiseled (GGUF 8 bits) | 35B totales / 3B activos | no disponible | Referencia de 0 % de perdida; requerimiento de mas de 37 GB de RAM | Apache-2.0 segun el modelo base | GGUF |
| Qwen4-35B-A3B Chiseled (original) | 35B totales / 3B activos | no disponible | Referencia de calidad maxima; sin compresion | Apache-2.0 segun el modelo base | Pesos originales |
| Cuantizacion IQ2_XXS del mismo modelo | 35B totales / 3B activos | no disponible | 14,0 % de perdida de calidad, de menor tamano | Apache-2.0 | GGUF |
| Cuantizacion IQ1_M del mismo modelo | 35B totales / 3B activos | no disponible | 26,5 % de perdida de calidad, de menor tamano | Apache-2.0 | GGUF |

El autor menciona versiones de 8 GB y 32 GB en su perfil de Hugging Face, aunque no se detallan sus metricas. No hay comparacion publicada con otros MoE de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- El modelo es "abliterated": se ha retirado la censura del Qwen4 original, por lo que puede generar contenido que los modelos alineados rechazan; no se documentan salvaguardas.
- La perdida de calidad frente al original es del 2,8 % en textos externos, con el peor comportamiento en agentes de codigo; no es equivalente al modelo en 8 bits.
- El motor HexaDragon-16GB v2 no es recomendado para producción por el propio autor, que sugiere ToRc como alternativa.
- Solo hay motor documentado para Linux ARM64 y Snapdragon X; no se ofrecen builds para GPU NVIDIA, AMD o Apple.
- La tabla de n-gramas de 11,5 GB debe residir en SSD; en almacenamiento lento o sin espacio libre el rendimiento caera.
- Los idiomas soportados se limitan a ingles y chino (con aleman en la evaluacion); el castellano no esta validado por el autor.
- El proceso de cuantizacion lo genera un agente automatico, con 486 builds: el build `RSI16-486` puede no ser reproducible ni estable entre versiones.
- La longitud de contexto oficial del modelo base no se indica; los 32.768 tokens son el maximo medido, no necesariamente el limite entrenado.
- No hay datos sobre sesgos, alucinacion ni evaluaciones de seguridad, y no hay info sobre tool calling o agentes, lo que limita su uso en flujos automatizados.
- La licencia Apache-2.0 permite uso comercial, pero las restricciones de la cuantizacion y del motor no se detallan por separado.
- Fecha de publicacion muy reciente (diciembre de 2026) y solo 2 likes: adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Perfil del autor con versiones 8GB, 16GB y 32GB: https://huggingface.co/RagingGirlAI
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Modelo base en GGUF 8 bits: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF
- Motor ToRc (recomendado por el autor): https://github.com/Rendeverance/ToRc
- Builds y recetas: `candidates/RSI16-486.md` y `candidates/all.md` dentro del repositorio del modelo
- Figuras del repositorio: `assets/speed-map-RSI16-486.png`, `assets/tradeoff.png` y `assets/tradeoff-quadrant.png`
