# pearsonkyle/gemma4-e4b-coder

## Resumen

`gemma4-e4b-coder` es un ajuste fino (fine-tune) de `google/gemma-4-E4B-it` desarrollado por el usuario pearsonkyle, orientado a agentes que invocan herramientas a través del Model Context Protocol (MCP). El entrenamiento se realizó sobre tres aplicaciones reales de uso de herramientas —Deck Doctor (construcción de mazos de Magic: The Gathering), Club WoW (guía de mazmorras y botín de World of Warcraft) y Exoplanet Science Lab (ajuste de datos de telescopio)— además de sesiones de programación. La versión v8 se centra en reducir las llamadas repetidas a herramientas que hacía la versión v5 sin degradar el nivel de generación de código.

El modelo parte de la familia Gemma 4 E4B de Google, con aproximadamente 8.000 millones de parámetros según los metadatos del Hub y un repositorio de 32,2 GB que aloja pesos en precisión completa (bf16, 14,9 GiB). Es relevante porque demuestra que un ajuste fino pequeño y específico puede mejorar de forma medible el comportamiento agéntico (menos llamadas duplicadas, mayor tasa de éxito en tareas con herramientas) respecto al modelo base, y porque el autor publica variantes cuantizadas (W4A16 para vLLM y GGUF para llama.cpp) con la misma plantilla de chat.

La ficha se basa exclusivamente en la información pública del repositorio; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4 E4B; detalles internos no disponibles) |
| Parametros totales | 7.996.156.490 (~8,0 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (precisión completa, 14,9 GiB); W4A16 GPTQ (9,6 GiB); GGUF (3,55 a 5,79 GiB) |
| Idiomas soportados | inglés (en) |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | safetensors (repo principal); GPTQ W4A16; GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `google/gemma-4-E4B-it`, por lo que hereda la arquitectura de la familia Gemma 4 E4B (transformer decoder-only con atención causal estándar; no se publican detalles sobre capas, cabezas o mecanismos de atención alternativos). El ajuste se realizó sobre datos de interacción con herramientas en tres dominios concretos (Deck Doctor, Club WoW y Exoplanet Science Lab) más sesiones de programación. La model card no indica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

La innovación destacable es de comportamiento, no de arquitectura: la v8 reduce la tasa de llamadas idénticas repetidas a herramientas (del 5,8 % al 1,5 % en el chat del sitio Deck Doctor con el modo de razonamiento desactivado, y del 3,5 % al 0,4 % en el benchmark MCP de Exoplanet Science Lab) manteniendo el mismo nivel de código que la v5. El repositorio incluye una plantilla de chat (`chat_template.jinja`) que describe el tipo de cada argumento de herramienta, y los tags mencionan soporte para vLLM, decodificación especulativa y MTP (multi-token prediction). El autor indica que el "drafter" de la v8 está pendiente de publicación.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat propia.
- Invocación de herramientas y function calling, con entrenamiento específico en el protocolo MCP.
- Comportamiento agéntico multi-paso: el modelo encadena llamadas a herramientas y reduce llamadas duplicadas respecto a versiones anteriores.
- Generación de código y sesiones de programación (el ajuste incluye sesiones de coding).
- Modo de razonamiento ("thinking") activable o desactivable; los resultados destacados de la model card corresponden al modo desactivado.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (tag `image-text-to-text`), aunque el ajuste se centra en texto y herramientas.
- Compatible con endpoints y con despliegue en vLLM, llama.cpp (vía GGUF) y transformers.
- Idiomas: solo inglés según los metadatos; no se documenta soporte multilingüe.

## Casos de uso

- Agentes MCP en producción: el modelo está entrenado para llamar herramientas MCP en dominios concretos y reducir llamadas repetidas, lo que abarata el coste por conversación y mejora la latencia en flujos agénticos con muchas iteraciones.
- Asistentes de construcción de mazos (Deck Doctor): puede gestionar consultas sobre cartas, sinergias y composición de mazos invocando herramientas de búsqueda de cartas, con una tasa de éxito del 0,939 en la prueba de llamada única del benchmark Deck Doctor.
- Guías interactivas de videojuegos (Club WoW): atención multi-turno sobre mazmorras y botín, con llamadas a herramientas para consultar datos del juego; adecuado porque el ajuste incluye ese dominio.
- Análisis científico asistido (Exoplanet Science Lab): el modelo invoca herramientas de ajuste de datos de telescopio y obtiene 0,700 en el benchmark MCP del dominio frente a 0,490 del modelo original.
- Asistente de programación en IDE o CI/CD: genera código y puede integrarse en pipelines con function calling para consultar documentación, ejecutar tests o leer ficheros; el nivel de código se mantiene respecto a la v5.
- Chat web con herramientas: el autor lo evalúa en el chat del sitio Deck Doctor, donde la v8 repite llamadas idénticas en solo el 1,5 % de las conversaciones (frente al 5,8 % de la v5).
- Despliegue en entornos con poca VRAM: la variante GGUF (3,55 a 5,79 GiB) permite ejecutarlo en GPU de consumo con llama.cpp, aunque el autor advierte que el GGUF de 4 bits es más débil en uso de herramientas MCP.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (modo de razonamiento desactivado):

| Benchmark | gemma4-e4b-coder v8 | Gemma 4 E4B original | v5 |
|---|---|---|---|
| Deck Doctor MCP, llamada única | 0,939 | 0,663 | 0,830 |
| Exoplanet Science Lab MCP | 0,700 | 0,490 | 0,614 |
| Llamadas idénticas repetidas, chat Deck Doctor | 1,5 % | no disponible | 5,8 % |
| Llamadas idénticas repetidas, Exoplanet Science Lab MCP | 0,4 % | no disponible | 3,5 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que, con el modo de razonamiento activado, el modelo original sigue por delante en algunas pruebas, sin detallar cuáles.

## Requisitos de hardware

- VRAM estimada: ~15 GiB para pesos bf16 en precisión completa (más overhead de KV cache); ~9,6 GiB para la variante GPTQ W4A16; entre 3,55 y 5,79 GiB para las variantes GGUF.
- GPU recomendadas: A100, H100 o L40S para bf16 con vLLM; RTX 4090 (24 GB) para bf16 o W4A16 con margen; GPU de consumo de 8 GB o más para GGUF cuantizado.
- Cabe en GPU de consumo: sí, con la variante GGUF (3,55–5,79 GiB) o W4A16 en tarjetas de 12 GB o más.
- Opciones de despliegue: transformers, vLLM (bf16 o W4A16), llama.cpp (GGUF); los tags mencionan también decodificación especulativa y MTP, aunque el drafter de la v8 está pendiente de publicación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pearsonkyle/gemma4-e4b-coder | ~8,0 mil millones | no disponible | Fine-tune para agentes MCP y código | Gemma | Hugging Face (bf16, W4A16, GGUF) |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base multimodal instruct | Gemma | Hugging Face |
| pearsonkyle/gemma4-e4b-coder v5 | ~8,0 mil millones | no disponible | Versión anterior del fine-tune | Gemma | Hugging Face (según model card) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: los metadatos declaran únicamente `en`; no se documenta rendimiento multilingüe.
- Con el modo de razonamiento activado, el modelo original Gemma 4 E4B sigue siendo superior en algunas pruebas según el autor; los resultados destacados son con razonamiento desactivado.
- La variante GGUF de 4 bits es más débil en uso de herramientas MCP; para agentes conviene bf16 o W4A16.
- Riesgo de alucinación en llamadas a herramientas y argumentos: el ajuste se entrenó en tres dominios concretos y puede generalizar peor fuera de ellos.
- El "drafter" de decodificación especulativa de la v8 no está publicado todavía.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google Gemma, que incluyen obligaciones de atribución y política de uso aceptable; conviene revisarlos antes de producción.
- No se publican datos de sesgos, contexto máximo ni composición del dataset de entrenamiento.
- Es un fine-tune de un modelo base de Google; los riesgos y sesgos heredados del base no se han reevaluado en la model card.

## Enlaces

- Repositorio principal (bf16): https://huggingface.co/pearsonkyle/gemma4-e4b-coder
- Variante GPTQ W4A16 para vLLM: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gptq-w4a16
- Variante GGUF para llama.cpp: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
