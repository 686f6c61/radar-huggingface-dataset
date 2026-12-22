# SRABBIT777/SIGMA-RABBIT-ALPHA

## Resumen

SIGMA-RABBIT-ALPHA es una cuantización GGUF del modelo MiniMax-M3.1-Flash, publicada por el usuario SRABBIT777 bajo el ecosistema de "Stealth Models" (Space Bunny Alpha). Según la model card, Space Bunny Alpha fue un modelo en acceso sigiloso detectado el 23 de septiembre de 2026 y posteriormente revelado por MiniMax el 19 de octubre de 2026 como una versión temprana de MiniMax M3.1 Flash. Este repositorio redistribuye los pesos cuantizados en formato GGUF para su ejecución local con llama.cpp y Ollama.

El modelo base es multimodal "any-to-any" con entrada de texto, imagen y vídeo, una ventana de contexto de 1 millón de tokens y soporte de tool calling. Los metadatos del Hub indican 426.186.370.176 parámetros totales (aproximadamente 426 mil millones), lo que sitúa al modelo en la categoría de modelos masivos que requieren hardware de gama alta o configuraciones híbridas GPU+CPU. El repositorio ocupa 140,9 GB e incluye el archivo principal IQ2_XXS en cuatro partes, proyectores multimodales mmproj en varias precisiones y un modelo borrador DSpark para decodificación especulativa.

La relevancia de esta ficha radica en que permite evaluar una cuantización extrema (IQ2_XXS) de un modelo de 426B con contexto de 1M tokens, algo poco habitual en el ecosistema open source, aunque con restricciones importantes de licencia (no comercial) y de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniMax-M3.1-Flash; se infiere transformer con mezcla de expertos por el uso de `--n-cpu-moe`, no confirmado) |
| Parametros totales | 426.186.370.176 (aprox. 426B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (según la model card) |
| Tipos de cuantizacion | IQ2_XXS (pesos principales); mmproj en F16, Q8_0, Q6_K y Q4_K; borrador DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | minimax-community-license (uso no comercial según la model card) |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

No se dispone de detalles oficiales sobre la arquitectura interna del modelo base MiniMax-M3.1-Flash en la información proporcionada. La model card menciona el uso de `--n-cpu-moe 60`, lo que sugiere una arquitectura de mezcla de expertos (MoE) con al menos 60 capas de expertos, pero no se confirma el número total de parámetros activos ni la configuración exacta de atención.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí documenta innovaciones en el despliegue: un modelo borrador DSpark (`dspark-MiniMax-M3.1-Flash-Q8_0.gguf`) para decodificación especulativa que, según el autor, acelera la inferencia aproximadamente 1,5x en código y matemáticas, y proyectores multimodales separados (mmproj) para entrada de imagen y vídeo en cuatro precisiones distintas.

## Capacidades

- Generación de texto conversacional y razonamiento (etiqueta `reasoning` en los tags del repositorio).
- Procesamiento multimodal de entrada: texto, imagen y vídeo (pipeline `any-to-any`, proyectores mmproj).
- Soporte de tool calling / function calling, confirmado en la model card ("Tool calls: Yes").
- Ventana de contexto de 1 millón de tokens, adecuada para documentos extensos y conversaciones largas.
- Decodificación especulativa mediante el borrador DSpark para acelerar tareas de código y matemáticas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes legales o bases de código enteras en una sola pasada sin troceado.
- Asistentes multimodales con vídeo: la entrada de vídeo y los proyectores mmproj permiten resumir grabaciones, extraer información de tutoriales o analizar contenido audiovisual en local.
- Automatización de agentes con tool calling: el soporte de llamadas a funciones facilita integrar el modelo en pipelines de agentes que consultan APIs, bases de datos o servicios externos.
- Generación y revisión de código asistida: la decodificación especulativa DSpark acelera la generación de código, útil en entornos de desarrollo con GPU de 32 GB y RAM abundante.
- Atención al cliente multi-turno: la ventana de 1M tokens permite mantener historiales muy largos sin perder contexto, aunque el despliegue requiere hardware considerable.
- Investigación sobre cuantizaciones extremas: el formato IQ2_XXS de un modelo de 426B sirve como banco de pruebas para estudiar la degradación de calidad en cuantizaciones de 2 bits.
- Procesamiento de imágenes en local: los proyectores mmproj Q4_K (0,49 GB) permiten añadir visión a un despliegue con recursos limitados de VRAM.

## Benchmarks y rendimiento

La model card incluye resultados de StealthMark 1.8.10 para Space Bunny Alpha (versión temprana del modelo base), no para esta cuantización concreta:

| Benchmark | Resultado |
|---|---|
| StealthMark (puntuación global) | 45,5 |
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

La model card también reporta una velocidad de aproximadamente 300 tokens por segundo en las pruebas del autor, sin especificar el hardware empleado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y los resultados de StealthMark corresponden a la versión temprana sin cuantizar, por lo que no reflejan el rendimiento de esta cuantización IQ2_XXS.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo IQ2_XXS ocupa 135 GB en cuatro partes. La model card recomienda máquinas de 192 GB o una GPU de 32 GB con 128 GB de RAM del sistema.
- Configuración híbrida: el flag `--n-cpu-moe 60` mantiene las 60 capas de expertos en RAM del sistema; se debe reducir hasta llenar la GPU. En un Mac de 192 GB se puede omitir.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de 32 GB de VRAM, encajan GPUs como RTX 5090 (32 GB) o profesionales con más memoria (A100 80 GB, H100). No cabe en GPUs consumer de 24 GB o menos sin descarga masiva a RAM.
- Proyectores multimodales: añaden entre 0,49 GB (Q4_K) y 1,7 GB (F16) según la precisión elegida.
- Borrador DSpark: 2,1 GB adicionales para decodificación especulativa.
- Opciones de despliegue: llama.cpp (`llama-server` con `--spec-type draft-dspark`), Ollama (`ollama run hf.co/SRABBIT777/SIGMA-RABBIT-ALPHA:IQ2_XXS`).
- Latencia y throughput: aproximadamente 300 tok/s según la model card, con hardware no especificado; el borrador DSpark aporta unas 1,5x de aceleración en código y matemáticas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SIGMA-RABBIT-ALPHA (esta cuantización) | 426B | 1M tokens | minimax-community-license (no comercial) | GGUF IQ2_XXS | Hugging Face, 3.803 descargas |
| MiniMax-M3.1-Flash (modelo base) | no disponible | 1M tokens | MiniMax Community License (no comercial) | pesos originales y GGUF | Hugging Face oficial |
| Space Bunny Alpha (versión temprana) | no disponible | 1M tokens | no disponible | no disponible | acceso sigiloso finalizado |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores de la misma categoría (modelos multimodales de cientos de miles de millones de parámetros con contexto de 1M tokens), por lo que esa comparación queda como no disponible.

## Limitaciones y advertencias

- Licencia no comercial: la MiniMax Community License restringe el uso comercial; cualquier despliegue en producción requiere revisar los términos del enlace de licencia.
- Cuantización extrema: IQ2_XXS es una cuantización de aproximadamente 2 bits, con degradación de calidad esperable frente a los pesos originales; los benchmarks de la model card corresponden a la versión sin cuantizar.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni tasas de alucinación para esta cuantización.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano.
- Hardware muy exigente: 135 GB de pesos más proyectores y borrador requieren configuraciones de 192 GB o híbridas GPU+RAM que excluyen a la mayoría de equipos consumer.
- Metadatos incompletos: la model card no documenta arquitectura interna, parámetros activos, datos de entrenamiento ni procedencia verificable del repositorio (autor SRABBIT777, no MiniMax); conviene contrastar con el repositorio oficial del modelo base.
- Rendimiento reportado sin contexto de hardware: los 300 tok/s y las cifras de StealthMark no especifican la máquina ni la configuración de prueba.
- La model card incluye afirmaciones de detección de modelo sigiloso ("StealthMark") no verificables de forma independiente en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SRABBIT777/SIGMA-RABBIT-ALPHA
- Modelo base oficial: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Licencia: https://huggingface.co/stealth-model/space-bunny-alpha/blob/main/LICENSE
- Guía del modelo: https://spacebunnyalpha.com/
- Comparativa con la versión final: https://stealthmodels.com/compare/minimax-m3.1-flash-vs-space-bunny-alpha
- Test de tokenizador: https://spacebunnyalpha.com/#tokenizer-comparison
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Sitio de Stealth Models: https://stealthmodels.com/
