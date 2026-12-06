# RicardoEstep/RPBizkit-Gemma4-v1-26B-A4B

## Resumen

RPBizkit-Gemma4-v1-26B-A4B es un modelo experimental de tipo mezcla de expertos (MoE) construido a partir de Gemma 4, con 25.805.936.206 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token. Lo desarrolla el usuario independiente RicardoEstep y se distribuye en Hugging Face bajo la librería transformers en formato safetensors (bfloat16), con un tamaño de repositorio de 51,6 GB. No es un modelo entrenado desde cero: es un merge de seis modelos derivados de Gemma 4 MoE, fusionados mediante el método Karcher Mean con la herramienta HT-Mergekit.

El objetivo declarado es construir una base "limpia y sencilla" orientada a roleplay y conversación sin censura, combinando capacidades de razonamiento narrativo, interacción romántica, naturalidad multilingüe, estilo creativo y contenido erótico. El pipeline registrado es image-text-to-text, por lo que hereda la naturaleza multimodal de la familia Gemma 4. El modelo está etiquetado como not-for-all-audiences y el propio autor lo describe como experimental y de uso bajo responsabilidad del usuario.

Su relevancia práctica es acotada: sirve como referencia de cómo se componen merges MoE multimodales de grano fino con métodos geométricos (media de Karcher sobre la variedad de matrices), y como base para experimentación en inferencia eficiente, ya que solo activa una fracción de los parámetros y puede mantenerse en RAM mientras se ejecuta en GPU de gama media. Existe una versión posterior, RPBizkit-Gemma4-v2-26B-A4B, y una versión cuantizada en GGUF publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Gemma 4), merge por Karcher Mean con HT-Mergekit |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4.000 millones (dato declarado por el autor, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado del autor; el repo principal está en bfloat16 |
| Idiomas soportados | no disponible (la model card menciona soporte multilingüe heredado de WaifuGemma4) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Tokenizer | Heredado de Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2 |
| Metodo de merge | karcher, normalize: true, max_iter: 48, tol: 1e-6 |
| Modelos fusionados | 6 (ver sección de arquitectura) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 51,6 GB |

## Arquitectura y entrenamiento

El modelo no se entrena: se obtiene por fusión de pesos. La arquitectura subyacente es la de Gemma 4 en configuración MoE, un transformer con atención estándar y capas de mezcla de expertos que activan aproximadamente 4.000 millones de parámetros por token sobre un total de 25,8 mil millones. La multimodalidad (image-text-to-text) se hereda de la familia base, de modo que el modelo puede procesar entradas de imagen y texto de forma nativa, aunque la model card no detalla el codificador visual ni la resolución de entrada.

La innovación técnica está en el método de fusión: Karcher Mean aplicado con HT-Mergekit sobre seis modelos derivados de Gemma 4 MoE, con normalización y 48 iteraciones máximas hasta una tolerancia de 1e-6. Los seis modelos aportados y su rol declarado son: Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2 (razonamiento narrativo y tokenizer), llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic (personajes e interacción romántica), hiwaifu-research/WaifuGemma4-26b-a4b-v1 (naturalidad, preferencias humanas y multilingüismo), SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP (base anti-slop y roleplay afinado), ReadyArt/Wicked-Stuff-26B-A4B-Final (contenido erótico) y Cyclone-Labs/Eclipsed-Phoenix-26B-A4B (creatividad y estilo). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, porque el proceso es exclusivamente de merge.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a roleplay y narrativa.
- Razonamiento narrativo y coherencia de personajes, heredado de Pantheon-Reasoning.
- Procesamiento multimodal image-text-to-text: análisis de imágenes junto con texto.
- Soporte multilingüe declarado por el autor, aunque sin lista de idiomas ni evaluación publicada.
- Escritura creativa y estilización, con énfasis en creatividad y estilo heredado de Eclipsed-Phoenix.
- Contenido para adultos y roleplay romántico o erótico, sin censura declarada.
- Posible modo de razonamiento extendido (el autor publica una variante "thinking" en CaliperBench), aunque la model card no detalla etiquetas think ni parámetros de activación.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso.

## Casos de uso

- Roleplay conversacional de larga duración: el modelo mantiene personajes consistentes en diálogos multi-turno gracias a la mezcla de bases especializadas en narrativa e interacción de personajes; adecuado para prototipos de chatbots de ficción interactiva.
- Generación de ficción y narrativa creativa: útil para redactar escenas, diálogos y tramas con estilo marcado, aprovechando el aporte de Eclipsed-Phoenix y Kitchoon en creatividad y anti-slop.
- Asistente multimodal de análisis de imágenes: al ser image-text-to-text, puede describir o comentar imágenes adjuntas en una conversación, por ejemplo para catalogar ilustraciones o generar descripciones narrativas.
- Experimentación en inferencia MoE eficiente: con unos 4.000 millones de parámetros activos, sirve para medir throughput y latencia de despliegues MoE en GPU de gama media frente a modelos densos de tamaño comparable.
- Investigación sobre merges geométricos: como ejemplo reproducible de Karcher Mean con HT-Mergekit, útil para estudiar cómo afecta la fusión de pesos a las capacidades de un modelo base.
- Generación de contenido para adultos en entornos controlados: el modelo está afinado para contenido erótico y sin censura, por lo que encaja en plataformas de ficción para adultos con las salvaguardas legales y de moderación adecuadas.
- Base para fine-tuning posterior: al ser un merge "limpio" con tokenizer estándar de Pantheon, puede servir como punto de partida para ajustes específicos de dominio o de estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a comparativas en CaliperBench (versión normal y versión "thinking"), pero no se incluyen cifras numéricas en la información proporcionada, por lo que no se presentan tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 52 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPU de 80 GB (A100, H100) o múltiples GPU.
- VRAM estimada en cuantización GGUF de 4 bits: aproximadamente 14-16 GB para pesos, más contexto; cabe en RTX 4090 (24 GB) y en GPUs de 16 GB con contexto reducido.
- VRAM estimada en cuantización GGUF de 8 bits: en torno a 28-30 GB, fuera de una RTX 4090 pero viable en A6000 (48 GB) o A100.
- GPU recomendadas: H100 o A100 80 GB para bfloat16; RTX 4090, RTX 4080 o similares para GGUF Q4; el autor destaca que la arquitectura MoE reduce la necesidad de GPU de gama alta.
- Despliegue: transformers para los pesos completos; llama.cpp u Ollama para la versión GGUF publicada por el autor; vLLM o TGI si se confirma soporte de Gemma 4 MoE en esas herramientas (no verificado).
- Latencia y throughput: no disponibles; el autor afirma inferencia "increíblemente rápida" por la activación de solo unos 4.000 millones de parámetros, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RPBizkit-Gemma4-v1-26B-A4B | 25,8 B / ~4 B | no disponible | no disponible | Hugging Face, safetensors + GGUF |
| Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2 | 26 B / ~4 B | no disponible | no disponible | Hugging Face |
| llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic | 26 B / ~4 B | no disponible | no disponible | Hugging Face |
| hiwaifu-research/WaifuGemma4-26b-a4b-v1 | 26 B / ~4 B | no disponible | no disponible | Hugging Face |

Los tres comparables son modelos base del propio merge, de tamaño y arquitectura equivalentes; no se dispone de datos de rendimiento comparativo publicados en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental sin evaluación formal: no hay benchmarks publicados ni validación independiente de calidad.
- Licencia no disponible: no puede confirmarse el uso comercial; además, las licencias de los seis modelos base pueden imponer restricciones adicionales que el merge no aclara.
- Contenido no apto para todo público: etiquetado not-for-all-audiences, con contenido erótico y sin censura; requiere moderación y control de acceso en producción.
- La censura de Gemma 4 persiste en los pesos según el autor; se sugiere un system prompt para sortearla, lo que no garantiza un comportamiento fiable ni consistente.
- Riesgo de alucinación y de deriva de personaje en conversaciones largas, habitual en merges de roleplay sin ajuste supervisado específico.
- Idiomas soportados no documentados: el multilingüismo es una afirmación del autor sin lista ni evaluación.
- Longitud de contexto no especificada, lo que impide planificar despliegues con ventanas largas.
- Sin soporte documentado de tool calling ni comportamiento agéntico: no apto para pipelines de automatización que dependan de function calling.
- Existe una versión v2 del modelo; la v1 puede quedar sin mantenimiento.
- El tamaño del repositorio (51,6 GB) y la ausencia de licencia clara complican su adopción en entornos corporativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v1-26B-A4B
- Versión GGUF: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v1-26B-A4B-GGUF
- Versión v2: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B
- HT-Mergekit: https://github.com/heiervang-technologies/ht-mergekit
- Karcher Mean (Wikipedia): https://en.wikipedia.org/wiki/Karcher_mean
- Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2: https://huggingface.co/Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2
- llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic: https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic
- hiwaifu-research/WaifuGemma4-26b-a4b-v1: https://huggingface.co/hiwaifu-research/WaifuGemma4-26b-a4b-v1
- SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP: https://huggingface.co/SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP
- ReadyArt/Wicked-Stuff-26B-A4B-Final: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- Cyclone-Labs/Eclipsed-Phoenix-26B-A4B: https://huggingface.co/Cyclone-Labs/Eclipsed-Phoenix-26B-A4B
- CaliperBench (comparativa de bases): https://caliperbench.com/compare?m=pantheon-reasoning-26b-a4b-1.1-v2%2Cg4-meromero-26b-a4b-uncensored-heretic%2Cwaifugemma4-26b-a4b-v1%2Ckitchoon-v5.1-clean-26b-a4b-exp%2Cwicked-stuff-26b-a4b-final%2Ceclipsed-phoenix-26b-a4b
- CaliperBench (versión normal): https://caliperbench.com/m/rpbizkit-gemma4-v1-26b-a4b/
- CaliperBench (versión thinking): https://caliperbench.com/m/rpbizkit-gemma4-v1-26b-a4b-thinking/
