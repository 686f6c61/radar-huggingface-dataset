# stealth-model/ox-alpha

## Resumen

Ox Alpha es el nombre en clave con el que Z.ai lanzó inicialmente su modelo GLM-5.3-Flash, publicado primero como modelo "stealth" sin desarrollador identificado (20 de agosto de 2026) y revelado el 26 de agosto de 2026, cuando Z.ai liberó los pesos oficiales bajo licencia MIT. El repositorio `stealth-model/ox-alpha` de Stealth Models actúa como ficha de identidad y punto de distribución de los ficheros GGUF para llama.cpp (Q5_K_XL e IQ2_XXS), publicados el 28 de octubre de 2026.

Se trata de un modelo multimodal de entrada (texto e imagen), con función de llamada a herramientas (tool calling), ventana de contexto de 1 millón de tokens y orientación fuerte a generación de código y reconstrucción de escenas en código. Según las pruebas de Stealth Models, alcanza aproximadamente 89 tok/s y obtiene 43.8 de puntuación global en StealthMark 1.10.3, con 55.4 en inteligencia visual y hasta 76.6 en la tarea Selfie.

Su relevancia radica en que el modelo original está disponible en abierto bajo MIT en el repositorio de Z.ai, mientras que este repositorio facilita variantes cuantizadas para ejecución local en llama.cpp, incluyendo una versión IQ2_XXS pensada para máquinas de 128 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal de texto e imagen; familia GLM-5.3-Flash de Z.ai) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | Q5_K_XL e IQ2_XXS (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 en este repositorio; los pesos oficiales de Z.ai se publican bajo MIT |
| Formato de pesos | GGUF (para llama.cpp); pesos oficiales en el repositorio zai-org/GLM-5.3-Flash |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de transformer, si emplea mezcla de expertos, número de capas o dimensiones), ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Lo que sí se documenta es que el modelo acepta entradas de texto e imagen, soporta llamadas a herramientas y maneja un contexto de 1 millón de tokens.

El modelo destaca específicamente en la reconstrucción de escenas mediante código: según Stealth Models, en el benchmark Ground Truth supera a la mayoría de los modelos evaluados en StealthMark. Los resultados se publican en la plataforma StealthMark y en el panel comparativo de Stealth Models, que enfrenta a GLM-5.3-Flash con deepseek-v4.1-flash, mimo-v2.6-pro, qwen3.8-flash y minimax-m3.1-flash.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de texto e imagen.
- Generación de código, con buen rendimiento declarado en reconstrucción de escenas en código.
- Llamada a herramientas (tool calling) y uso en flujos agenticos de varios pasos.
- Ventana de contexto de 1 millón de tokens, adecuada para documentos y repositorios extensos.
- Procesamiento de imágenes como entrada (no se documenta salida de imagen).
- Multilingüismo: no disponible en la información del repositorio.
- Rendimiento aproximado de 89 tok/s según las pruebas de Stealth Models.
- No se mencionan modo de razonamiento extendido, audio ni otras capacidades especiales.

## Casos de uso

- Reconstrucción de escenas en código: el modelo destaca (63.8 en Ground Truth) en convertir una descripción o una imagen en código que reproduce la escena; es útil para prototipado de interfaces, visualizaciones y demos interactivas a partir de una referencia visual.
- Asistencia de programación sobre repositorios grandes: con 1 millón de tokens de contexto puede analizar bases de código extensas, resumir módulos y proponer cambios sin dividir manualmente el contexto.
- Agentes de automatización con herramientas: su soporte de tool calling permite orquestar llamadas a APIs, ejecutar comandos y encadenar pasos en pipelines de CI/CD o tareas de oficina automatizadas.
- Análisis de documentos e imágenes combinados: extraer información de capturas, diagramas o documentos escaneados junto con texto de referencia para generar informes o extraer datos estructurados.
- Atención al cliente multimodal: gestionar conversaciones multi-turno largas con adjuntos de imagen, gracias a la ventana de 1M de tokens y al soporte de herramientas para consultar sistemas internos.
- Evaluación de creatividad visual y generación de personajes: los resultados de StealthMark (Selfie 76.6, Beach 76.3) indican buen desempeño en tareas de descripción y generación de escenas creativas a partir de una breve indicación.
- Ejecución local en equipos con memoria limitada: la cuantización IQ2_XXS está pensada para máquinas de 128 GB, lo que permite desplegar el modelo en estaciones de trabajo sin acceso a la nube.

## Benchmarks y rendimiento

Los resultados publicados por Stealth Models en StealthMark 1.10.3 para Ox Alpha (GLM-5.3-Flash) son los siguientes:

| Benchmark | Puntuación |
|---|---|
| StealthMark global | 43.8 |
| General Intelligence | 39.1 |
| Visual Intelligence | 55.4 |
| Selfie | 76.6 |
| Beach | 76.3 |
| Ground Truth | 63.8 |
| Raccoon | 55.1 |
| Mona Lisa | 49.5 |
| Foresight | 47.0 |
| Last Hour | 38.0 |
| Stitchlight | 32.0 |
| Newton's Mirror | 27.6 |
| Latch | 3.6 (ejecución parcial, 4 de 5 niveles) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no se especifica en la model card; la variante IQ2_XXS está indicada para máquinas con 128 GB de memoria, y Q5_K_XL se recomienda para calidad casi completa sin cifra de memoria publicada.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible (el número de parámetros no se documenta y la recomendación de 128 GB para IQ2_XXS apunta a equipos de gama alta o servidor).
- Opciones de despliegue: llama.cpp mediante ficheros GGUF (Q5_K_XL, IQ2_XXS); pesos oficiales en zai-org/GLM-5.3-Flash para otros runtimes (vLLM, TGI, Ollama u otros no confirmados en la información).
- Latencia y throughput: aproximadamente 89 tok/s según las pruebas de Stealth Models; no se detalla el hardware empleado.

## Comparativa con modelos similares

Stealth Models compara GLM-5.3-Flash con deepseek-v4.1-flash, mimo-v2.6-pro, qwen3.8-flash y minimax-m3.1-flash en su panel de benchmarks. No se dispone de los valores concretos de esos modelos en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ox Alpha (GLM-5.3-Flash) | No disponible | 1M tokens | MIT (oficial); CC-BY-4.0 (este repo) | Pesos oficiales en zai-org/GLM-5.3-Flash y GGUF en stealth-model |
| deepseek-v4.1-flash | No disponible | No disponible | No disponible | Comparado en StealthMark |
| mimo-v2.6-pro | No disponible | No disponible | No disponible | Comparado en StealthMark |
| qwen3.8-flash | No disponible | No disponible | No disponible | Comparado en StealthMark |
| minimax-m3.1-flash | No disponible | No disponible | No disponible | Comparado en StealthMark |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; conviene evaluar sesgos de forma independiente antes de uso en producción.
- Como cualquier modelo generativo, existe riesgo de alucinación, especialmente en tareas de código y razonamiento de varios pasos; los porcentajes bajos en Stitchlight (32.0) y Newton's Mirror (27.6) sugieren debilidad en ciertas tareas de razonamiento lógico.
- La ventana de 1M de tokens es un valor declarado por el autor; no se detalla cómo se comporta la atención en los extremos de esa ventana.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe sin evaluación propia.
- Restricciones de licencia: este repositorio usa CC-BY-4.0 y los pesos oficiales de Z.ai se publican bajo MIT; para uso comercial conviene verificar la licencia exacta del repositorio oficial y de las cuantizaciones.
- El resultado de Latch (3.6) corresponde a una ejecución parcial (4 de 5 niveles), por lo que no es comparable con otros resultados completos.
- El modelo aparece bajo dos identidades (Ox Alpha y GLM-5.3-Flash); el repositorio de Stealth Models es un punto de distribución de GGUF, no la fuente oficial de los pesos base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/ox-alpha
- GGUF de Stealth Models: https://huggingface.co/stealth-model/GLM-5.3-Flash-GGUF
- Pesos oficiales de Z.ai: https://huggingface.co/zai-org/GLM-5.3-Flash
- Guía de Ox Alpha: https://stealthmodels.com/ox-alpha
- Cómo Z.ai reveló Ox Alpha: https://stealthmodels.com/ox-alpha#identity
- Resultados de GLM-5.3-Flash en StealthMark: https://stealthmodels.com/benchmarks/models/glm-5.3-flash
- Comparativa con otros modelos abiertos: https://stealthmodels.com/benchmarks?models=glm-5.3-flash,deepseek-v4.1-flash,mimo-v2.6-pro,qwen3.8-flash,minimax-m3.1-flash
- Benchmark Ground Truth: https://stealthmark.ai/benchmarks/ground-truth
- Jugar contra GLM-5.3-Flash: https://stealthmark.ai/models/glm-5.3-flash
- Leaderboard de StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
