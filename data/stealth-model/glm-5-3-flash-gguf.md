# stealth-model/GLM-5.3-Flash-GGUF

## Resumen

GLM-5.3-Flash-GGUF es una cuantización en formato GGUF del modelo GLM-5.3-Flash de Z.ai, publicada por Stealth Models (antes seguido bajo el nombre clave "Ox Alpha"). El modelo base es un transformer multimodal de texto e imagen con 320.759 millones de parámetros en los pesos completos, orientado a generación de texto conversacional y razonamiento visual. Stealth Models distribuye dos cuantizaciones: Q5_K_XL (240 GB en 6 partes) e IQ2_XXS (102 GB en 4 partes), junto con proyectores multimodales mmproj en F16, Q8_0, Q6_K y Q4_K para entrada de imagen.

La relevancia de esta ficha es práctica: permite ejecutar un modelo de más de 300.000 millones de parámetros en máquinas locales de 128 a 256 GB de memoria combinada mediante llama.cpp, con soporte de offloading de capas MoE a RAM del sistema (`--n-cpu-moe`). Su punto fuerte declarado por el autor de la cuantización es la inteligencia visual (55,4 en StealthMark) frente a la general (39,1), por encima de la media en tareas de conversión de una descripción breve en un personaje original.

La licencia es MIT, heredada del modelo base de Z.ai, lo que permite uso comercial sin restricciones adicionales conocidas. Los idiomas soportados no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base GLM-5.3-Flash, presumiblemente MoE por el uso de `--n-cpu-moe` en llama.cpp) |
| Parametros totales | 320.759.404.382 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q5_K_XL e IQ2_XXS; proyectores mmproj en F16, Q8_0, Q6_K y Q4_K |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con archivos mmproj separados para imagen |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la información disponible. El tag `imatrix` y el parámetro `--n-cpu-moe` de llama.cpp sugieren una arquitectura de mezcla de expertos (MoE) con cuantización guiada por matriz de importancia. Los metadatos del Hub indican 320.759.404.382 parámetros totales. El modelo base es `zai-org/GLM-5.3-Flash`, de Z.ai, y esta ficha corresponde a la cuantización realizada por Stealth Models.

No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación. El autor de la cuantización sí documenta un pipeline de evaluación propio (StealthMark 1.10.4) con resultados por tarea, que se recogen en la sección de benchmarks. Los proyectores mmproj indican soporte de entrada de imagen, lo que confirma capacitación multimodal en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento visual y procesamiento de imágenes mediante los proyectores mmproj (F16, Q8_0, Q6_K, Q4_K).
- Capacidad destacada, según el autor de la cuantización, para convertir una descripción breve en un personaje original (puntuación 76,6 en la tarea "Selfie" de StealthMark).
- Soporte de modo conversacional con plantilla de chat (`--jinja` en llama.cpp).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente visual local: usar llama-server con `--mmproj mmproj-Q8_0.gguf` para consultas sobre imágenes en un equipo de escritorio con 128 GB de memoria combinada (GPU de 32 GB + 96 GB de RAM), aprovechando la puntuación más alta del modelo en inteligencia visual.
- Generación de personajes y descripciones creativas: el modelo obtiene 76,6 en la tarea Selfie de StealthMark, lo que lo hace adecuado para pipelines de creación de personajes, fichas de rol o descripciones consistentes a partir de un brief.
- Evaluación comparativa de modelos: usar los resultados de StealthMark (43,8 global) como referencia para decidir entre este modelo y alternativas de menor tamaño en tareas visuales y generales.
- Despliegue on-premise con privacidad: la licencia MIT y el formato GGUF permiten ejecutar el modelo en infraestructura propia sin depender de API externas, con cuantización IQ2_XXS en máquinas de 128 GB.
- Chat conversacional con entrada de imagen: integración en una aplicación de escritorio mediante llama.cpp, usando los distintos niveles de cuantización del mmproj para equilibrar calidad y tamaño.
- Servidor de inferencia en clúster: con 256 GB de memoria combinada se puede cargar Q5_K_XL (240 GB en 6 partes) para obtener una calidad cercana al modelo completo en un entorno de servidor local.
- Prototipado de agentes multimodales: aunque el soporte de tool calling no está documentado, el formato GGUF y `--jinja` permiten integrarlo en cadenas de razonamiento con plantillas personalizadas.

## Benchmarks y rendimiento

Resultados publicados por Stealth Models con la evaluación StealthMark 1.10.4:

| Tarea | Puntuación |
|---|---|
| StealthMark global | 43,8 |
| General Intelligence | 39,1 |
| Visual Intelligence | 55,4 |
| Selfie | 76,6 |
| Beach | 76,3 |
| Ground Truth | 63,8 |
| Raccoon | 55,1 |
| Mona Lisa | 49,5 |
| Foresight | 47,0 |
| Last Hour | 38,0 |
| Stitchlight | 32,0 |
| Newton's Mirror | 27,6 |
| Latch | 3,6 (ronda parcial, 4 de 5 niveles) |

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor ofrece una comparativa por tarea con Qwen3.8-27B en su web, pero los valores de la otra parte no están recogidos en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM para inferencia según cuantización:
  - IQ2_XXS: 102 GB en 4 partes; recomendado como tamaño mínimo para equipos de 128 GB (Mac de 128 GB, DGX Spark, Strix Halo o GPU de 32 GB + 96 GB de RAM).
  - Q5_K_XL: 240 GB en 6 partes; calidad cercana al completo para equipos de 256 GB o más de memoria combinada.
  - Proyectores de imagen: 1,1 GB (F16), 0,62 GB (Q8_0), 0,49 GB (Q6_K) y 0,34 GB (Q4_K).
- GPU recomendadas: no hay lista explícita; el tamaño de las cuantizaciones implica configuración con offloading de capas MoE a RAM del sistema mediante `--n-cpu-moe` (por ejemplo, GPU de 32 GB con 96 GB de RAM).
- Ejecución en GPU de consumo: no cabe en una GPU consumer aislada (ninguna cuantización cabe en 24 GB); requiere memoria del sistema o de servidor.
- Opciones de despliegue: llama.cpp (`llama-server`) y descarga con la CLI de Hugging Face (`hf download`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash (este, GGUF) | 320.759.404.382 | No disponible | StealthMark 43,8; visual 55,4; Selfie 76,6 | MIT | Hugging Face, GGUF para llama.cpp |
| Qwen3.8-27B | No disponible | No disponible | Comparativa por tarea en stealthmodels.com, valores no disponibles | No disponible | No disponible |
| GLM-5.5 (anunciado por Z.ai, no lanzado) | ~3 billones esperados | No disponible | No disponible | No disponible | No disponible (futuro) |

Otras comparativas con modelos de misma categoría no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Diseñado para ejecutarse en equipos de 128 GB o más de memoria combinada; no es desplegable en GPU de consumo de 24 GB sin offloading intensivo a RAM.
- La cuantización IQ2_XXS degrada la calidad respecto a Q5_K_XL; el autor la marca como el tamaño mínimo recomendado, no como calidad equivalente al modelo completo.
- La puntuación en la tarea Latch (3,6, ronda parcial de 4 de 5 niveles) indica debilidad en ese tipo de tareas de razonamiento o coherencia específicas; no se especifica el motivo del resultado parcial.
- Riesgo de alucinación no documentado; como todo modelo generativo, debe validarse en contextos críticos.
- Idiomas soportados no documentados: la calidad en castellano no se puede garantizar sin evaluación adicional.
- Sesgos conocidos no documentados en la información disponible.
- La licencia MIT permite uso comercial y modificación; se recomienda conservar el archivo de licencia del repositorio.
- La etiqueta "stealth-model" y el nombre clave "Ox Alpha" corresponden a un seguimiento previo del modelo antes de su revelación oficial por Z.ai; conviene verificar la versión del modelo base antes de fijar dependencias en producción.
- El autor menciona GLM-5.5 en el futuro (~3 billones de parámetros); no hay garantía de que esta cuantización siga recibiendo actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/stealth-model/GLM-5.3-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Sitio de Stealth Models: https://stealthmodels.com/
- Página Ox Alpha: https://stealthmodels.com/ox-alpha
- Resultados GLM-5.3-Flash: https://stealthmodels.com/benchmarks/models/glm-5.3-flash
- Comparativa con Qwen3.8-27B: https://stealthmodels.com/compare/glm-5.3-flash-vs-qwen3.8-27b
- Benchmark StealthMark: https://stealthmark.ai/
- StealthMark leaderboard (Space): https://huggingface.co/spaces/stealth-model/stealthmark
- Jugar contra GLM-5.3-Flash: https://stealthmark.ai/models/glm-5.3-flash
- Model card Ox Alpha: https://huggingface.co/stealth-model/ox-alpha
- GLM-5.5 (filtraciones): https://stealthmodels.com/glm-5-5
