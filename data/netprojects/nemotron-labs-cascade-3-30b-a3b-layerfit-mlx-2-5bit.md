# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit es una compilación cuantizada a 2,5 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, preparada por netprojects para su ejecución en Macs con Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) de 30.000 millones de parámetros totales, de los cuales unos 3.000 millones están activos por token, diseñado por NVIDIA para programación agéntica, uso de herramientas y razonamiento. Su ventana de contexto alcanza 1 millón de tokens.

La relevancia de esta variante radica en la técnica LayerFit v3, una receta de cuantización de netprojects que ajusta el rango de redondeo de cada grupo de pesos según la importancia de cada entrada sobre texto de calibración. En el modelo original, cada una de las 23 capas de expertos contiene 128 expertos, por lo que el redondeo se aplica sobre el texto que se enruta realmente a cada experto. El resultado es un artefacto de 13,4 GB que ocupa unos 15,4 GB de memoria pico y que mantiene el 93,7 % de coincidencia de siguiente token en las respuestas propias del modelo (frente al 90,8 % del redondeo simple a 2,5 bits) con una divergencia KL de 0,046 frente a 0,095.

Esta compilación está pensada para equipos con 24 GB de memoria unificada que necesitan margen adicional para contexto, y se distribuye bajo licencia OpenMDW 1.1, orientada a modelos de pesos abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida: mezcla de expertos con capas Mamba y atención, más capa de expertos compartidos |
| Parámetros totales | 30 000 millones (30B); recuento sin verificar según la plataforma |
| Parámetros activos | ~3 000 millones (~3B) por token |
| Longitud de contexto | 1 000 000 de tokens |
| Tipos de cuantización | 2,5 bits con LayerFit v3 (grupos de expertos mixtos: 24 de 46 en 3 bits y 22 en 2 bits; atención, Mamba, expertos compartidos, embeddings y capa de salida en 8 bits; routers y normas en BF16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiqueta `other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors en formato MLX, librería `mlx` / `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base NVIDIA Nemotron-Labs-Cascade-3-30B-A3B emplea la arquitectura Nemotron-H, un diseño híbrido que combina capas de estado espacio-temporal (Mamba) con atención y una mezcla de expertos de 128 expertos por capa distribuida en 23 capas de expertos, además de expertos compartidos. Con 30B parámetros totales y ~3B activos por token, reduce el coste de cómputo por inferencia frente a un denso comparable. La ventana de contexto nativa es de 1 millón de tokens.

Esta compilación no añade entrenamiento: parte de los pesos publicados por NVIDIA y los cuantiza mediante LayerFit v3. La receta busca el rango de redondeo de cada grupo de pesos utilizando la importancia de las entradas sobre texto de calibración mixto que incluye respuestas generadas por el propio modelo, texto general, código y varios idiomas, entre ellos el conjunto de calibración de oMLX (Apache-2.0). Para cada experto se conserva el redondeo que muestra menor error respecto al original sobre texto reservado. La asignación 2/3 bits a los 46 grupos de pesos de expertos se eligió comparando varias particiones sobre conjuntos de práctica independientes. Los routers y las capas de normalización permanecen en BF16, lo que contribuye a preservar el enrutamiento y la estabilidad numérica. La receta completa está publicada en `layerfit-recipe.json` y la herramienta en el repositorio GitHub de LayerFit.

## Capacidades

- Generación de texto general y conversacional, con soporte multirronda.
- Razonamiento de varios pasos y modo de razonamiento (la información del modelo base cita etiquetas think internas).
- Programación agéntica y uso de herramientas: la model card indica que el tool calling funciona en esta compilación, y el modelo base se diseñó para uso de herramientas (tool-calling).
- Mezcla de expertos con enrutamiento por token: 128 expertos por capa, ~3B activos por token.
- Ventana de contexto extensa de 1 000 000 de tokens, apta para documentos y trazas largas.
- Capacidades multilingües según la calibración utilizada, aunque no se publica la lista de idiomas soportados.
- Integración con el ecosistema `mlx-lm` estándar para Apple Silicon.
- Compatibilidad con el ecosistema llama.cpp mediante la compilación GGUF paralela publicada por el mismo autor.

## Casos de uso

- Asistentes de programación agéntica en local: el modelo puede emitir llamadas a herramientas y encadenar pasos de edición y verificación de código; el soporte de tool calling está verificado en esta compilación y la ventana de 1M tokens permite incluir el árbol de repositorio en el contexto.
- Atención al cliente automatizada con conversaciones largas: 1 millón de tokens de contexto permite arrastrar historial, documentos de producto y políticas sin truncar, y el MoE de ~3B activos mantiene latencia contenida en un Mac de 24 GB.
- Análisis de documentos extensos en portátil: con 13,4 GB de pesos y 15,4 GB de pico, se puede cargar el modelo y procesar informes o contratos de cientos de miles de tokens en un equipo con 24 GB de memoria unificada.
- Automatización de flujos de trabajos con herramientas en entornos sin conexión: al ejecutarse completamente en local vía MLX, se evita el envío de datos a APIs externas, lo que encaja en escenarios con requisitos de confidencialidad.
- Prototipado e investigación en Apple Silicon: el pipeline `mlx-lm` estándar permite probar variantes de prompting, razonamiento y tool calling en Mac sin GPUs dedicadas.
- Razonamiento y resolución de problemas matemáticos ligeros: en la prueba GSM8K de 50 preguntas la compilación obtiene 47/50, comparable con la versión de 8 bits (47/50), lo que la hace usable para evaluaciones rápidas de aritmética y razonamiento.
- Asistente de desarrollo de agentes con memoria de trabajo: la combinación de tool calling, razonamiento de varios pasos y contexto largo permite mantener el estado de un agente sobre múltiples llamadas a herramientas dentro de una única conversación.

## Benchmarks y rendimiento

La model card no aporta resultados de benchmarks generales del modelo base (MMLU, HumanEval, etc.). Sí publica una comparativa interna de calidad de cuantización y una prueba reducida de GSM8K:

| Compilación | Tamaño | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit | 33,6 GB | 97,8 % | 95,1 % | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| LayerFit 6-bit | 26,2 GB | 97,8 % | 94,5 % | 0,006 | 0,019 | 47/50 | 28,2 GB |
| LayerFit 4-bit | 18,9 GB | 96,7 % | 92,2 % | 0,012 | 0,040 | 46/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2 % | 88,9 % | 0,026 | 0,083 | 47/50 | 17,2 GB |
| LayerFit 2,5-bit (esta compilación) | 13,4 GB | 93,7 % | 85,8 % | 0,046 | 0,142 | 47/50 | 15,4 GB |
| 2,5-bit simple, mismo tamaño | 13,4 GB | 90,8 % | 82,0 % | 0,095 | 0,218 | 46/50 | 15,4 GB |
| LayerFit TCQ 2,5-bit | 11,4 GB | 94,1 % | 86,8 % | 0,036 | 0,114 | 47/50 | 13,5 GB |
| LayerFit 2-bit | 11,5 GB | no disponible en el fragmento | no disponible en el fragmento | no disponible en el fragmento | no disponible en el fragmento | no disponible en el fragmento | no disponible en el fragmento |

Frente al redondeo simple a 2,5 bits del mismo tamaño, LayerFit v3 reduce la divergencia KL de 0,095 a 0,046 en respuestas propias y de 0,218 a 0,142 en documentos, y mantiene 47/50 en GSM8K frente a 46/50.

## Requisitos de hardware

- Memoria unificada: 24 GB es el requisito recomendado por el autor para esta compilación (la tabla de selección la asigna a equipos de 24 GB con más margen para contexto). La memoria pico medida en las pruebas es de 15,4 GB.
- No cabe en equipos de 16 GB o menos; para esos casos el autor publica variantes de 2 bits (11,5 GB), TCQ 2,5-bit (11,4 GB) y TCQ 1,75-bit (9,1 GB), estas últimas requieren `--trust-remote-code`.
- GPU recomendadas: Apple Silicon exclusivamente para este artefacto MLX (M-series con memoria unificada de 24 GB o más; el autor no detalla chips concretos). Para CUDA no se ofrece esta compilación; como alternativa, el mismo autor publica Nemotron-Labs-Cascade-3-30B-A3B-GGUF para llama.cpp.
- Opciones de despliegue: `mlx-lm` (versión estándar, sin necesidad de `--trust-remote-code`), ecosistema MLX de Apple; la compilación GGUF paralela cubre llama.cpp.
- Latencia y throughput: no se han publicado cifras en la información disponible.

## Comparativa con modelos similares

| Modelo / compilación | Parámetros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base NVIDIA) | 30B totales / ~3B activos | 1M tokens | Referencia sin cuantizar | OpenMDW 1.1 (según esta compilación) | Hugging Face |
| Esta compilación LayerFit MLX 2,5-bit | 30B / ~3B activos | 1M tokens | 93,7 % mismo siguiente token; KL 0,046 en respuestas propias | OpenMDW 1.1 | Hugging Face, 13,4 GB |
| LayerFit MLX 2,5-bit simple | 30B / ~3B activos | 1M tokens | 90,8 % mismo siguiente token; KL 0,095 | OpenMDW 1.1 | Hugging Face, 13,4 GB |
| LayerFit TCQ MLX 2,5-bit | 30B / ~3B activos | 1M tokens | 94,1 % mismo siguiente token; KL 0,036 | OpenMDW 1.1 | Hugging Face, 11,4 GB, requiere `--trust-remote-code` |
| oQ3.5e (masaomi346) | 30B / ~3B activos | 1M tokens | 94,7 % mismo siguiente token; KL 0,032 | no disponible en el fragmento | Hugging Face, 15,2 GB |

No se dispone de datos de benchmarks frente a modelos de arquitectura y tamaño distintos, por lo que la comparativa se limita a compilaciones del mismo modelo base.

## Limitaciones y advertencias

- La cuantización a 2,5 bits penaliza especialmente la fidelidad sobre documentos: 85,8 % de coincidencia de siguiente token y KL de 0,142, frente a 95,1 % y 0,0155 en la versión de 8 bits. Para tareas que exijan máxima fidelidad, el autor recomienda compilaciones de mayor precisión según la memoria del equipo.
- El recuento de parámetros está marcado como no verificado por la plataforma; el tamaño de pesos debe tomarse de la documentación del repo (13,4 GB) y no como inferencia del recuento.
- La licencia OpenMDW 1.1 debe revisarse para uso comercial y redistribución: la model card no detalla restricciones específicas, por lo que conviene consultar el texto de la licencia antes de producción.
- No se publica la lista de idiomas soportados; la calibración incluye varios idiomas, pero no hay garantías documentadas de cobertura multilingüe ni métricas por idioma.
- Ocupa la práctica totalidad de la memoria de un Mac de 16 GB; en equipos de 18 GB o inferiores deben usarse las variantes TCQ o de 2 bits.
- Al ser un modelo orientado a razonamiento y tool calling, puede generar etiquetas de razonamiento internas (etiquetas think) que los pipelines de producción deben filtrar o procesar adecuadamente.
- Riesgo de alucinación en tareas abiertas y largo contexto: no se han publicado evaluaciones de fiabilidad sobre prompts de 1M tokens en esta compilación.
- La cuantización se validó con texto de calibración que incluye el conjunto oMLX; los resultados de calidad pueden diferir en dominios muy alejados de esa mezcla.

## Enlaces

- Hugging Face (esta compilación): https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Compilación GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibración oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Índice de compilaciones para Mac de NetProjects: https://huggingface.co/netprojects
