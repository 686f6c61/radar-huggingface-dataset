# ponzles/Ronin-Coder-35B-A3B

## Resumen

Ronin-Coder-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por el usuario ponzles en Hugging Face, obtenido mediante la fusión de pesos (merge) de 22 modelos y adaptadores derivados de Qwen/Qwen4-35B-A3B. El objetivo declarado es combinar capacidades de programación, razonamiento agéntico y generación de texto en un único checkpoint, con etiquetas que indican también un ajuste de tipo "uncensored" orientado a investigación.

El modelo se distribuye con licencia Apache 2.0 y está etiquetado como text-generation, con idioma declarado inglés (en) y sin datos adicionales de idiomas. El repositorio ocupa 113,7 GB, aunque el autor advierte que el alcance del recuento de parámetros no está verificado; por tanto, no debe inferirse el tamaño real de los pesos ni los requisitos de VRAM a partir de los nombres o del tamaño del repo.

Su relevancia radica en ser un ejemplo de fusión comunitaria (TIES merge y LoRA merge) que aglutina adaptadores de distintos linajes —codex, opencode, pi, dsh— y destilaciones de modelos de programación, lo que permite evaluar de forma rápida si una mezcla de este tipo mantiene coherencia en tareas de código y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | No disponibles (recuento sin verificar; no inferir de 35B del nombre) |
| Parametros activos | No disponibles (etiqueta -A3B sugiere ~3B activos, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos sin cuantizar; los modelos base incluyen variantes GGUF) |
| Idiomas soportados | Ingles (segun etiqueta en); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 113,7 GB; no se detalla la lista de ficheros) |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos. No se dispone de información sobre número de capas, dimensión oculta, número de expertos ni proporción de activación. El modelo no se ha entrenado desde cero: es el resultado de una fusión de pesos de 22 componentes, entre ellos el modelo base Qwen4-35B-A3B, adaptadores LoRA (Kvark-Sparkle-2.1, SatellaCortex, FreeHand, Pi-Hermes-Concise), variantes adaptadas a harness (codex, opencode, pi, dsh, omp), destilaciones de programación (DeepSeek-V4.1-Flash, Fable-5, Kimi-K3) y modelos comunitarios como Chiseled, Cyber-Frost, SelfForge, ThinkingCap, PanDesign-1 y Weight-Space-Programming.

El proceso de fusión emplea, según las etiquetas, técnicas TIES merge y LoRA merge. No se documentan datos de entrenamiento, número de tokens, composición del dataset, ni fases de RLHF/DPO o RLHF posteriores a la fusión. Tampoco se describen innovaciones técnicas propias más allá de la propia metodología de merge. Las etiquetas "agentic", "reasoning" y "uncensored" indican las capacidades que el autor pretende potenciar, pero no hay evidencia cuantitativa publicada en la información disponible.

## Capacidades

- Generación de texto en inglés (idioma declarado).
- Programación: el nombre y las etiquetas "coding" y las destilaciones de modelos de código sugieren especialización en generación y edición de código, sin métricas publicadas.
- Razonamiento y modo agéntico: etiquetas "reasoning" y "agentic"; se desconoce si emplea etiquetas think internas.
- Integración con harness: los modelos base incluyen adaptadores para codex, opencode, pi, dsh y omp, lo que apunta a compatibilidad con flujos de agentes de programación.
- Sin ajuste percibido de seguridad ("uncensored"): orientado a investigación.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de programación en el IDE: usar el modelo como backend de autocompletado y generación de funciones en un plugin de editor; las destilaciones de programación incluidas en la fusión lo hacen plausible, aunque sin benchmarks publicados el rendimiento debe validarse internamente.
- Agente de código multi-paso: integrado en harnesses tipo opencode o codex, donde la etiqueta "agentic" y los adaptadores de harness del linaje base sugieren compatibilidad con bucles de edición de repositorio.
- Revisión y refactorización de código: procesar ficheros completos y proponer cambios estructurados; requiere validar primero el contexto real disponible, ya que no está documentado.
- Generación de pruebas unitarias: a partir de una función dada, generar casos de prueba; el modelo es utilizable en pipelines de CI para sugerir tests, con revisión humana obligatoria.
- Investigación sobre fusiones de modelos: como caso de estudio de TIES/LoRA merge y análisis de cómo se combinan adaptadores heterogéneos sobre una misma base MoE.
- Evaluación de modelos "uncensored": como referencia en estudios comparativos sobre sesgos y seguridad tras eliminar restricciones, en entorno controlado.
- Despliegue experimental en local para desarrolladores que quieran experimentar con un MoE fusionado antes de adoptar una alternativa oficial; no se recomienda para producción sin validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explícitamente que el recuento de parámetros no está verificado y no debe inferirse del nombre ni del tamaño del repo (113,7 GB, que corresponde a pesos sin cuantizar).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no documentadas para este checkpoint. El linaje base incluye modelos GGUF (AtomicChat, banyohavlusu23), lo que sugiere que puede convertirse a GGUF para llama.cpp/Ollama, pero no hay confirmación oficial.
- Latencia y throughput: no disponibles.
- Como referencia general de un MoE con ~35B totales y ~3B activos, el peso en bf16 rondaría ~70 GB, pero este dato es una cota teórica y no debe usarse para dimensionar hardware sin verificar el checkpoint real.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ronin-Coder-35B-A3B (este) | Merge comunitario de Qwen4-35B-A3B | No verificado | No disponible | Apache 2.0 | Hugging Face (ponzles) |
| Qwen/Qwen4-35B-A3B | Modelo base oficial | ~35B totales / ~3B activos (segun nombre) | No disponible en la informacion | Apache 2.0 (probable) | Hugging Face (Qwen) |
| WarCollarIndustries/Qwen4-35B-A3B-Chiseled | Modelo base de la fusion | No disponible | No disponible | No disponible | Hugging Face |
| AEON-7/AEON4-35B-A3B-LIBERATED-BF16 | Modelo base de la fusion | No disponible | No disponible | No disponible | Hugging Face |

La comparación con alternativas de otros linajes no está disponible con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por el autor; cualquier estimación de tamaño, VRAM o rendimiento a partir del nombre "35B-A3B" es una suposición.
- No hay benchmarks publicados; el rendimiento en código, razonamiento y agentes es desconocido y debe medirse internamente.
- La fusión de 22 modelos y adaptadores puede degradar la coherencia: los merges agresivos suelen mezclar estilos y capacidades, con mayor riesgo de alucinación o respuestas inconsistentes.
- Etiqueta "uncensored": es previsible una menor adherencia a filtros de seguridad; no apto para producción orientada a usuarios finales sin capa adicional de moderación.
- Idioma declarado únicamente inglés; comportamiento en castellano no documentado.
- Longitud de contexto desconocida; no asumir ventanas largas sin verificarlas.
- Licencia Apache 2.0 heredada de la base, pero el linaje incluye modelos cuyas licencias no se detallan; conviene revisar cada componente antes de uso comercial.
- Repositorio de 113,7 GB: alto coste de almacenamiento y descarga; no hay garantía de que contenga cuantizaciones listas para consumir.
- Modelo con 228 descargas y 0 likes: comunidades muy pequeñas implican poco soporte y mantenimiento incierto.
- Publicado el 25 de diciembre de 2026 y actualizado el 26; es un checkpoint muy reciente, sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Ronin-Coder-35B-A3B
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Chiseled: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- AEON4 LIBERATED: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Fable-5-Coder: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Fable-5-Coder
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- SelfForge: https://huggingface.co/joshuaswarren/SelfForge-35B
- Kvark-Sparkle-2.1: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA
- SatellaCortex: https://huggingface.co/EphAsad/SatellaCortex-35B-A3B-v0.1-Adapter
- Adaptadores harness-hub: https://huggingface.co/harness-hub
- FreeHand LoRA: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-FreeHand-LoRA
- Pi-Hermes-Concise LoRA: https://huggingface.co/dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA
- Destilados GGUF (banyohavlusu23): https://huggingface.co/banyohavlusu23
- PanDesign-1: https://huggingface.co/aicodeking2/PanDesign-1
- Weight-Space-Programming: https://huggingface.co/jstarks/Qwen4-35B-A3B-Weight-Space-Programming
- Unlooped-Hermes GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Unlooped-Hermes-GGUF
- Papers referenciados en las tags: arxiv:2511.21437, arxiv:2609.24504, arxiv:2612.24751, arxiv:2607.27240
