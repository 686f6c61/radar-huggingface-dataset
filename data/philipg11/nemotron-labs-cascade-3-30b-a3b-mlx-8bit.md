# philipg11/Nemotron-Labs-Cascade-3-30B-A3B-mlx-8Bit

## Resumen
`philipg11/Nemotron-Labs-Cascade-3-30B-A3B-mlx-8Bit` es una conversión a formato MLX en cuantización de 8 bits del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, un transformer de mezcla de expertos (MoE) desarrollado por NVIDIA Labs. El modelo base está orientado a generación de texto con capacidades de razonamiento, codificación agéntica y uso de herramientas (tool use), según las etiquetas declaradas en la model card. Esta variante concreta no es un entrenamiento nuevo, sino un artefacto derivado generado automáticamente con `mlx-lm` 0.31.2 para su ejecución en el stack MLX de Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de la familia Nemotron Labs en hardware Apple (chips M-series) mediante MLX, con pesos ya cuantizados a 8 bits. El repositorio ocupa 33,6 GB y declara el pipeline `text-generation`. La información pública disponible es muy limitada: la model card solo documenta el proceso de conversión y un ejemplo de uso con `mlx_lm`, sin datos de entrenamiento, benchmarks ni composición del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); arquitectura `nemotron_h` declarada en los tags |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado en la información disponible) |
| Parametros activos | A3B, aproximadamente 3B activos (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (formato MLX); no se detallan otros esquemas |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | MLX (safetensors); repo de 33,6 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) de la familia Nemotron Labs Cascade 3, con nomenclatura `30B-A3B`, lo que sugiere 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El tag `nemotron_h` apunta a una implementación de arquitectura personalizada dentro de la librería `transformers` (requiere `custom_code`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento.

Esta variante concreta fue convertida desde el checkpoint original de NVIDIA mediante `mlx-lm` versión 0.31.2 y cuantizada a 8 bits. No se documentan innovaciones técnicas adicionales en la conversión más allá de la propia cuantización MLX. La model card no incluye detalles sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento (tag `reasoning`), presumiblemente con modo de pensamiento mediante etiquetas think, aunque la model card no lo detalla.
- Codificación agéntica (tag `agentic-coding`).
- Uso de herramientas y function calling (tag `tool-use`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso
- Asistente de programación en local sobre Mac: el modelo puede ejecutarse con `mlx_lm` en Apple Silicon y usarse para autocompletado, explicación de código y refactorización, aprovechando la cuantización de 8 bits para reducir huella de memoria.
- Agente de codificación con uso de herramientas: los tags `agentic-coding` y `tool-use` indican soporte para flujos multi-paso donde el modelo invoca funciones o APIs; sería adecuado en pipelines de desarrollo asistido que requieran ejecución local por privacidad.
- Razonamiento multi-paso en entornos sin GPU NVIDIA: al estar en formato MLX, permite desplegar un MoE de 30B en equipos Apple con memoria unificada, algo inviable con alternativas de mayor huella.
- Prototipado de aplicaciones conversacionales: el pipeline `text-generation` y el ejemplo con `apply_chat_template` facilitan integrar el modelo en chatbots de desarrollo.
- Evaluación comparativa de cuantizaciones: este artefacto sirve para medir la degradación de calidad de la cuantización 8-bit MLX frente al checkpoint original de NVIDIA en tareas de razonamiento y código.
- Investigación en eficiencia de inferencia: el ratio 30B/3B activos permite estudiar el equilibrio entre calidad y coste computacional en hardware de consumo Apple.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio ocupa 33,6 GB en disco; la inferencia en 8 bits requiere aproximadamente esa cifra de memoria unificada más overhead de contexto y KV cache, por lo que se recomienda al menos 48-64 GB en Apple Silicon.
- GPU recomendadas: chips Apple M-series con memoria unificada amplia (M2/M3/M4 Max o Ultra); no aplica a GPU NVIDIA porque el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple con 48 GB o más de memoria unificada; no en GPUs NVIDIA de consumo con el formato MLX.
- Opciones de despliegue: `mlx-lm` (documentado en la model card); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| philipg11/Nemotron-Labs-Cascade-3-30B-A3B-mlx-8Bit | 30B (3B activos) | no disponible | openmdw-1.1 | MLX 8-bit | Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B (3B activos) | no disponible | openmdw-1.1 | safetensors original | Hugging Face |
| Otros MoE de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el checkpoint original de NVIDIA: misma arquitectura y licencia, pero sin cuantización MLX. No se dispone de datos de rendimiento para comparar con terceros.

## Limitaciones y advertencias
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinación: no evaluado en la información disponible.
- Cuantización 8-bit: puede degradar la calidad frente al checkpoint original en tareas sensibles como matemáticas o razonamiento profundo; no hay métricas publicadas.
- Licencia openmdw-1.1: es necesario revisar los términos en https://openmdw.ai/license/1-1/ antes de uso comercial, ya que la etiqueta es `license: other`.
- Requiere `custom_code` y la arquitectura `nemotron_h`, por lo que puede necesitar versiones recientes de `transformers` o `mlx-lm`.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de validación comunitaria del artefacto.
- El tamaño de parámetros (30B-A3B) proviene del nombre del modelo y no está verificado en la información disponible.
- Restricción de plataforma: al ser MLX, no es directamente portable a GPUs NVIDIA sin reconversión.

## Enlaces
- Hugging Face (este artefacto): https://huggingface.co/philipg11/Nemotron-Labs-Cascade-3-30B-A3B-mlx-8Bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
