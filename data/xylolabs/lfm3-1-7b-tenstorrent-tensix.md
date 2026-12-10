# Xylolabs/LFM3-1.7B-Tenstorrent-Tensix

## Resumen

LFM3-1.7B-Tenstorrent-Tensix es una cuantización de precisión reducida del modelo de lenguaje LFM3-1.7B de Liquid AI, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent con arquitectura Tensix. La desarrolla Xylolabs, que aplica GPTQ para redondear las proyecciones de atención, compuerta de atención, convolución y MLP a rejillas de coma flotante por bloques (block floating point, BFP) nativas del hardware Tenstorrent, empaquetando los pesos en teselas (tiles) propias de Tensix. El modelo base resuelve generación de texto multilingüe en un tamaño compacto de 1.700 millones de parámetros.

La relevancia de esta ficha radica en que es un artefacto de despliegue más que un modelo nuevo: permite ejecutar LFM3-1.7B en hardware Tenstorrent (Blackhole) con pesos empaquetados en BFP8 y validación de fidelidad frente a BF16. La versión publicada ocupa 2,083 GB y promedia 9,64 bits por peso contando el embedding en BF16. La decodificación de las teselas empaquetadas reproduce exactamente los valores de la rejilla BF16, y la rejilla decodificada supera la comprobación de capa en Blackhole ttsim con un PCC mínimo de 0,99989.

El modelo hereda del upstream un decoder de 24 capas que alterna convoluciones cortas con compuerta y atención completa con atención de ventana deslizante, junto con 17 idiomas declarados. La licencia es LFM Open License v1.0, arrastrada sin cambios desde el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas con convoluciones cortas con compuerta alternadas con atención completa y atención de ventana deslizante |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (Xylolabs BFP8, 9,64 bits por peso); BFP4 evaluado pero no publicado |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors con teselas nativas Tenstorrent; embedding y pesos de normalización en BF16 |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea un decoder de 24 capas que intercala convoluciones cortas con compuerta (gated short convolutions) con capas de atención completa y de ventana deslizante. Esta combinación busca reducir el coste computacional de la atención en secuencias largas manteniendo capacidad de modelado local. La cuantización de Xylolabs no reentrena el modelo: aplica GPTQ para proyectar las matrices de atención, la compuerta de atención, las convoluciones y las proyecciones MLP sobre rejillas de coma flotante por bloques propias de Tenstorrent, y empaqueta los pesos resultantes en teselas nativas de Tensix. El embedding de tokens (atado) y los pesos de normalización se conservan en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo upstream dentro de la información proporcionada. La model card sí documenta el proceso de validación de la cuantización: la decodificación de las teselas empaquetadas reproduce exactamente los valores de la rejilla BF16, la rejilla decodificada pasa la comprobación de capa en Blackhole ttsim con PCC mínimo de 0,99989, y queda pendiente una comparación greedy de 8 tokens con Transformers sobre Blackhole ttsim.

## Capacidades

- Generación de texto multilingüe en 17 idiomas declarados (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Razonamiento y respuesta a preguntas en formato conversacional de un turno (el ejemplo de la model card usa una pregunta directa: "How do tides work?").
- Ejecución sobre aceleradores Tenstorrent Tensix (Blackhole) mediante el runner empaquetado.
- Compatibilidad con Transformers 5.25.0 o superior para cargar LFM3.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal del artefacto es ejecutar LFM3-1.7B en aceleradores Blackhole con pesos empaquetados en BFP8, usando el runner oficial y el comando de desempaquetado incluido en la model card.
- Inferencia de texto en el borde con huella reducida: con 2,083 GB de pesos y 9,64 bits por peso, el modelo cabe en memorias de aceleradores compactos y permite generación de texto local sin depender de GPUs de gran formato.
- Evaluación de fidelidad de cuantización: los datos de KL medio (0,001276) y acuerdo top-1 (97,7%) frente a BF16 permiten usar este checkpoint como referencia para validar pipelines de cuantización BFP en Tensix.
- Asistentes conversacionales multilingües: los 17 idiomas declarados permiten atender consultas en castellano, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco con un único modelo de 1,7B.
- Prototipado de pipelines de generación de texto: la integración con Transformers 5.25.0 permite cargar el modelo en entornos de investigación para pruebas de prompts y evaluación cualitativa antes de pasar a producción.
- Pruebas de regresión de hardware: el runner y el desempaquetado reproducible permiten montar suites de comprobación (por ejemplo, comparaciones greedy de 8 tokens) para verificar que una nueva versión del runtime de Tensix no degrada la salida.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente al modelo BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Metrica | Xylolabs BFP8 | Referencia BF16 | BFP4 (no publicado) |
|---|---|---|---|
| Tamano (GB) | 2,083 | no disponible | no disponible |
| Bits por peso | 9,64 | 16 | no disponible |
| KL medio frente a BF16 | 0,001276 | 0 | 0,0847 |
| Acuerdo top-1 | 97,7% | 100% | no disponible |
| Answer check vs BF16 | 27/33 (FAIL, 1 roto) | 28/33 | 26/33 |
| PCC minimo en Blackhole ttsim | 0,99989 | no aplica | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1 GB para los pesos BFP8 empaquetados, más overhead de activaciones y contexto.
- Acelerador objetivo: Tenstorrent Blackhole con arquitectura Tensix; el artefacto está empaquetado en teselas nativas de ese hardware.
- GPU consumer: no disponible; el checkpoint está pensado para Tensix, no para CUDA. La ejecución en GPU requeriría el modelo upstream en otro formato.
- Opciones de despliegue: tensix-runner (runner oficial del autor) y tensix-bfp-gptq para el desempaquetado; Transformers 5.25.0 o superior para cargar LFM3. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada; la comparación greedy de 8 tokens frente a Transformers sobre Blackhole ttsim está pendiente según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Tenstorrent-Tensix (este) | 1,7B | no disponible | BFP8 (9,64 bits/peso) | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B (upstream) | 1,7B | no disponible | BF16 | LFM Open License v1.0 | Hugging Face |
| Alternativas de 1-2B en BF16 | no disponible | no disponible | BF16 | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento de tareas que permitan comparar este checkpoint con alternativas de la misma categoría. La comparación disponible se limita a la fidelidad frente al propio upstream BF16.

## Limitaciones y advertencias

- El answer check frente a BF16 falla: 27/33 frente a 28/33, con una respuesta rota. La cuantización BFP8 no es funcionalmente idéntica al modelo original.
- BFP4 se evaluó pero no se publicó porque rompía una respuesta que BF16 acertaba (26/33 frente a 28/33) y presentaba un KL medio de 0,0847.
- La comparación greedy de 8 tokens con Transformers sobre Blackhole ttsim está pendiente, por lo que la equivalencia de salida en ese escenario no está confirmada.
- El checkpoint está empaquetado para Tensix; no es directamente cargable en GPUs CUDA ni en runtimes estándar sin desempaquetar a la rejilla BF16 con las herramientas del autor.
- Requiere Transformers 5.25.0 o superior; versiones anteriores no cargan LFM3.
- Licencia LFM Open License v1.0: es necesario revisar los términos para uso comercial, ya que la model card remite a LICENSE y NOTICE sin detallar restricciones.
- No se dispone de información sobre sesgos, riesgo de alucinación específico, longitud de contexto ni comportamiento en producción del modelo upstream en la documentación proporcionada.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Revisión fijada del upstream: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/3dfacd6ea5c92272f0d329561a41baac87204b26
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/16197da3399ba2ed8ff5d816e6e4945eb8fb1c08
- Benchmarks del autor: ./BENCHMARKS.md (referenciado en la model card)
- CSV de precisión por tamano: ./accuracy-by-size.csv (referenciado en la model card)
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Paper referenciado (arXiv): 2612.00514
