# Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA

## Resumen

Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA es un adaptador PEFT LoRA de rango 16 publicado por el autor Provider el 22 de diciembre de 2026. Se monta sobre el modelo base `llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic`, una variante del Gemma-4 E2B (familia de modelos eficientes de Google) afinada para eliminar rechazos y restricciones. El adaptador está orientado a rol en vivo (roleplay), escritura creativa y funciones de Game Master para juegos de mesa (TTRPG) en entornos como SillyTavern y Open Game Master.

El problema que resuelve es doble: por un lado reduce el denominado "LLM slop" (tics repetitivos, clichés y sermones moralizantes en prosa creativa) mediante un paso de DPO con normalización de longitud; por otro mejora la emisión de llamadas a herramientas estructuradas (acciones de combate, tiradas de habilidad, generación de imágenes) sin filtrar respuestas falsas de herramientas en el texto narrativo. El adaptador ocupa 0,1 GB y solo modifica 205 capas lineales del modelo de lenguaje, dejando intactos los módulos de visión, audio, embeddings y projector.

Su relevancia es acotada pero clara: demuestra un flujo de entrenamiento reproducible (DPO anti-slop + anclas de alineación sobre un modelo multimodal pequeño) y publica toda la constelación Epigon Delphinus con variantes BF16, GGUF y Basalt. El repositorio registra 72 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA (r=16, α=32) montado sobre Gemma-4 E2B multimodal (imagen-texto-a-texto); 205 capas lineales del modelo de lenguaje |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base Gemma-4 E2B no especifica su recuento en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para este LoRA; existe variante GGUF en el repo hermano `Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF` |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT, librería `peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT de rango 16 con alpha 32 aplicado sobre 205 capas lineales del transformer de Gemma-4 E2B. Los módulos de visión, audio, embeddings y projector no se tocan, de modo que el modelo conserva la entrada multimodal heredada del base, aunque el entrenamiento se centra en la generación de texto narrativo y llamadas a herramientas.

El entrenamiento combina tres componentes. Primero, un DPO directo con normalización de longitud anti-slop: 166 pares auditados contra fugas × 2 épocas = 83 pasos, con `beta=0.12`, `nll_w=0.20`, `lr=1.8e-5` y un margen de +10,810. Segundo, un mecanismo de parada enmascarada en etiquetas `tool_response` para evitar que el modelo invente respuestas de herramientas dentro de la prosa. Tercero, anclas de alineación que llevan la tasa de tool calling de 3/5 en el baseline a 5/5. Los datos de entrenamiento provienen de datasets públicos de rol y herramientas (PIPPA, Stheno/Kalo, trazas de SillyTavern y Open Game Master, Toolmaxx) más un dataset privado de rol, narrativa y ética permisiva ("Permissive Superalignment"). No se especifican el número total de tokens ni la composición exacta del dataset.

## Capacidades

- Generación de texto narrativo y escritura creativa en carpetas largas de rol multirrenda.
- Roleplay y juegos de mesa: funciones de Game Master con coherencia de personaje a lo largo de aventuras prolongadas.
- Tool calling y function calling nativo (acciones de combate, tiradas de habilidad, generación de imágenes) con estructura limpia y sin filtrar respuestas falsas de problemas de herramientas.
- Integración con SillyTavern y Open Game Master mediante interfaz de adaptador PEFT estándar.
- Capacidad multimodal heredada del modelo base Gemma-4 E2B (visión y audio disponibles en arquitectura, no entrenados en este adaptador).
- Reducción de rechazos y de discursos moralizantes gracias al DPO y al ajuste sobre un base "uncensored".
- Modo thinking desactivado por recomendación de inferencia; el autor indica usar `enable_thinking=False` / `--reasoning off`.
- Idioma principal no declarado; los datasets sugieren inglés. Multilingüe no disponible.

## Casos de uso

- Mesas de rol virtuales en SillyTavern: el modelo actúa como Game Master de TTRPG manteniendo personaje y dirección dentro de aventuras de varios turnos, emitiendo llamadas a herramientas para tiradas de habilidad y acciones de combate.
- Generación de narrativa interactiva y storywriting: escribe capítulos coherentes con personajes y reglas fijas, evitando clichés y repeticiones gracias al componente anti-slop.
- Fichas y encuentros para Dungeons & Dragons u otros sistemas: produce estadísticas, encuentros y descripciones de escenas estructuradas llamando a herramientas de cálculo de daño o generación de mapas.
- Asistente de juego de mesa híbrido: en Open Game Master, el adaptador emite Structured tool calls para imágenes de PNJ o enemigos sin mezclar el resultado en el texto narrativo.
- Prototipado de agentes de rol con herramientas: dado que mantiene 5/5 de tasa de tool calling, sirve para tests de integración de pipelines con función calling personalizadas en local.
- Generación de contenido creativo para juegos indie: diálogos de PNJ, misiones y lore introducciéndose en una ventana de contexto razonable (aunque el valor exacto no está publicado).
- Base para generar datasets sintéticos de rol y roleplay con reducción de rechazos, para entrenar modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato medido que reporta el autor es la tasa de acierto de tool calling: 5/5 tras el ajuste frente a 3/5 en el modelo base. No hay valores de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,1 GB, pero requiere cargar previamente el modelo base Gemma-4 E2B en BF16 para poder aplicar el adaptador.
- GPU recomendadas: no disponibles. Al montar sobre Gemma-4 E2B (familia de modelos pequeños), se espera que quepa en GPUs consumer; sin embargo, la información disponible no confirma modelos concretos.
- ¿Cabe en GPU consumer? Probablemente sí, dado el tamaño reducido del base, pero no está documentado.
- Opciones de despliegue: `transformers` + `peft` (documentado por el autor), y variantes GGUF del repo hermano (`Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF`) para `llama.cpp`, Ollama u otros runtimes GGUF. No hay referencias a vLLM ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B Epigon-Delphinus Epsilon RPG-GameMaster LoRA (este) | LoRA r=16 sobre E2B; base no especificado | no disponible | Tool calling 5/5; sin benchmarks públicos | Apache 2.0 | Hugging Face: 72 descargas, 1 like |
| Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster (BF16) | Modelo completo Gemma-4 E2B | no disponible | Mismo adaptador, empaquetado | Apache 2.0 | Repo hermano del mismo autor |
| Gemma-4-E4B Uncensored Epigon-Delphinus Delta RPG-GameMaster | Gemma-4 E4B | no disponible | Mismo pipeline, base mayor | Apache 2.0 | Repo hermano del mismo autor |
| llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic (base) | Gemma-4 E2B | no disponible | Base sin adaptador | No especificada en la información | Hugging Face |

No se dispone de datos de benchmarks ni de contextos para establecer una comparación de rendimiento numérica con alternativas externas de la misma categoría.

## Limitaciones y advertencias

- El modelo está explícitamente "uncensored": no aplica filtros de contenido y puede generar material sensible, ofensivo o no apto para todos los públicos en contextos creativos.
- Riesgo de alucinación en tool calls y en datos de mundo del rol; el autor ha entrenado para enmascarar respuestas falsas de herramientas, pero no hay evaluación de tasa de alucinación publicada.
- Vocabulario y alcance limitados a los datasets de entrenamiento (inglés probable), con multilingüe no confirmado y capacidad de contexto no declarada, lo que dificulta planificar integraciones.
- El modelo base y este adaptador son distintos entre sí en nomenclatura (el README cita `Provider/...-LoRA` sin el sufijo `-GameMaster`, mientras que el repo se llama `...-RPG-GameMaster-LoRA`); conviene verificar el identificador exacto antes de cargarlo.
- Requiere desactivar el modo thinking para getting los resultados esperados; si se activa, la calidad del rol puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero los datasets privados y los atribuidos a terceros pueden tener licencias CC-BY-ND-4.0, lo que impone restricciones sobre derivados.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA
- Modelo base en Hugging Face: https://huggingface.co/llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic
- Variante BF16 (repo hermano): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
- Variante GGUF (repo hermano): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master (repositorio): https://github.com/Lebbitheplow/open-game-master
- Open Game Master (web): https://opengamemaster.com
- SillyTavern (web): https://sillytavern.app
- SillyTavern (repositorio): https://github.com/SillyTavern/SillyTavern
