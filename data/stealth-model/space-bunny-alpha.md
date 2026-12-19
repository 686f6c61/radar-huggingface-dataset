# stealth-model/space-bunny-alpha

## Resumen

Space Bunny Alpha es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado bajo el nombre en clave de Stealth Models y distribuido como cuantizaciones GGUF. Se trata de una versión temprana de MiniMax M3.1 Flash, un modelo desarrollado por MiniMax que el autor del repositorio identificó mediante una prueba de conteo de tokens antes de que MiniMax lo hiciera público el 19 de octubre de 2026. El modelo base tiene 426.186.370.176 parámetros totales según los metadatos del Hub y un contexto declarado de 1 millón de tokens.

El modelo resuelve tareas de generación de texto y razonamiento con entrada multimodal (texto, imagen y vídeo), soporte de llamadas a herramientas (tool calls) y ventanas de contexto muy largas. Su relevancia actual radica en que permite ejecutar en hardware propio una versión cuantizada de un modelo de 426.000 millones de parámetros mediante llama.cpp, con decodificación especulativa (DSpark) y cuantizaciones agresivas como IQ2_XXS, algo inusual para un modelo de este tamaño.

El repositorio distribuye los pesos GGUF cuantizados, los proyectores multimodales (mmproj) y el modelo borrador de decodificación especulativa, junto con instrucciones de despliegue para llama-server. La licencia es la MiniMax Community License, que según la model card permite uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); 60 capas de expertos según los parámetros de ejecución de llama.cpp |
| Parametros totales | 426.186.370.176 (426,2 B) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 tokens (1 M) |
| Tipos de cuantizacion | IQ2_XXS (pesos principales); mmproj en F16, Q8_0, Q6_K y Q4_K; borrador DSpark en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MiniMax Community License (uso no comercial) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es de tipo Mixture-of-Experts con aproximadamente 426.000 millones de parámetros totales y 60 capas de expertos, según la opción `--n-cpu-moe 60` de llama.cpp que mantiene todas las capas de expertos en RAM del sistema. La model card no detalla el número de parámetros activos por token ni la arquitectura de atención concreta. Se trata de una versión temprana del modelo MiniMax M3.1 Flash, identificada el 23 de septiembre de 2026 y confirmada por MiniMax el 19 de octubre de 2026.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona únicamente que el modelo soporta razonamiento (etiquetas think), entrada multimodal de texto, imagen y vídeo, y llamadas a herramientas. La innovación operativa destacada es la decodificación especulativa mediante el borrador DSpark, que según el autor acelera la inferencia aproximadamente 1,5 veces en código y matemáticas.

## Capacidades

- Generación de texto conversacional y razonamiento con etiquetas think.
- Entrada multimodal: texto, imagen y vídeo (requiere cargar el proyector mmproj correspondiente).
- Llamadas a herramientas (tool calls).
- Ventana de contexto de 1 millón de tokens para tareas de contexto largo.
- Razonamiento multi-paso y uso en agentes.
- Decodificación especulativa con borrador DSpark para acelerar la inferencia en código y matemáticas.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidad de generación visual creativa: la model card reporta 78,9 en la tarea Selfie de StealthMark, descrita como la más fuerte al convertir un brief en un personaje original.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1 M de tokens, manteniendo el hilo de una conversación extensa o un historial de tickets sin perder información.
- Análisis de documentos extensos: con 1 M de tokens de contexto puede procesar contratos, informes o bases de código completas en una sola pasada y responder preguntas sobre ellos.
- Generación de código en producción: soporta tool calls y decodificación especulativa DSpark, lo que permite integrarlo en pipelines de CI/CD para revisión, generación y corrección de código con mayor throughput.
- Asistentes con acceso a herramientas: el soporte de function calling permite conectar el modelo a APIs, bases de datos o sistemas internos para ejecutar acciones en flujos de agentes.
- Análisis multimodal de imagen y vídeo: cargando el proyector mmproj (F16, Q8_0, Q6_K o Q4_K) el modelo puede describir imágenes, extraer información de vídeo o responder preguntas sobre contenido visual.
- Investigación y evaluación de modelos: el repositorio permite reproducir el caso de estudio de StealthMark y comparar la versión temprana con el lanzamiento final de MiniMax M3.1 Flash.
- Despliegue en hardware propio: con la cuantización IQ2_XXS (135 GB en 4 partes) el modelo puede ejecutarse en máquinas de 192 GB de RAM o en una GPU de 32 GB con 128 GB de RAM del sistema.

## Benchmarks y rendimiento

La model card incluye resultados de StealthMark 1.8.10, una evaluación propia del autor del repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Prueba StealthMark | Resultado |
|---|---|
| Puntuación global (benchmark score) | 45,5 |
| General Intelligence | 35,7 |
| Visual Intelligence | 64,4 |
| Selfie | 78,9 |
| Raccoon | 74,3 |
| Beach | 67,8 |
| Mona Lisa | 49,9 |
| Ground Truth | 42,7 |
| Foresight | 35,8 |
| Latch | 34,4 |
| Newton's Mirror | 24,9 |

El autor reporta además una velocidad de aproximadamente 300 tokens por segundo en sus pruebas.

## Requisitos de hardware

- VRAM/RAM para inferencia: la cuantización IQ2_XXS ocupa 135 GB en 4 partes y está recomendada para máquinas de 192 GB de RAM o para una GPU de 32 GB con 128 GB de RAM del sistema.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo de la model card usa `-ngl all -ngld all` con 32 GB de VRAM y `--n-cpu-moe 60` para mantener los expertos en RAM. En un Mac con 192 GB se puede omitir ese flag.
- Cabe en GPU de consumo: no en su totalidad; requiere descarga de expertos a RAM del sistema. Una GPU de 32 GB (por ejemplo, RTX 5090) con 128 GB de RAM es el mínimo recomendado por el autor.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--mmproj` para multimodal y `--spec-type draft-dspark` para decodificación especulativa.
- Latencia y throughput: aproximadamente 300 tokens por segundo en las pruebas del autor; el borrador DSpark aporta unas 1,5 veces más velocidad en código y matemáticas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de especificaciones completas de modelos comparables en la información proporcionada. La única comparación disponible es con el lanzamiento final de MiniMax M3.1 Flash, que el autor enlaza en su web, pero sin resultados numéricos en la model card.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Space Bunny Alpha | 426,2 B (MoE) | 1 M tokens | MiniMax Community License | GGUF en este repo |
| MiniMax M3.1 Flash (final) | No disponible | 1 M tokens | MiniMax Community License | Hugging Face (MiniMaxAI) |

## Limitaciones y advertencias

- Es una versión temprana del modelo: puede presentar diferencias de calidad frente al lanzamiento final de MiniMax M3.1 Flash.
- La licencia MiniMax Community License permite uso no comercial según la model card; cualquier uso comercial requiere revisar el texto completo de la licencia.
- No se especifican los idiomas soportados ni el rendimiento por idioma.
- No hay datos sobre sesgos conocidos, tasa de alucinación ni evaluación en benchmarks estándar.
- Los resultados de StealthMark son una evaluación propia del autor del repositorio y no son comparables con benchmarks académicos.
- La cuantización IQ2_XXS es muy agresiva y puede degradar la calidad respecto a los pesos originales; el autor la presenta como el tamaño mínimo recomendado.
- El despliegue requiere hardware de gran capacidad (192 GB de RAM o 32 GB de VRAM con 128 GB de RAM) y configuración manual de llama.cpp.
- La model card no detalla el número de parámetros activos ni la arquitectura exacta, lo que dificulta estimar costes de inferencia con precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/space-bunny-alpha
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Licencia: https://huggingface.co/stealth-model/space-bunny-alpha/blob/main/LICENSE
- Guía del modelo: https://spacebunnyalpha.com/
- Comparativa con el lanzamiento final: https://stealthmodels.com/compare/minimax-m3.1-flash-vs-space-bunny-alpha
- Prueba de conteo de tokens: https://spacebunnyalpha.com/#tokenizer-comparison
- Jugar contra el modelo: https://stealthmark.ai/models/space-bunny-alpha
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Stealth Models: https://stealthmodels.com/
