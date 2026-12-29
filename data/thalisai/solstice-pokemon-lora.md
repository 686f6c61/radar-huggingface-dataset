# ThalisAI/solstice-pokemon-lora

## Resumen

Solstice Pokémon LoRA es un adaptador de bajo rango (LoRA) desarrollado por ThalisAI para el modelo de generación de imágenes Solstice 62M, especializado en la síntesis de sprites pixel-art de 32×32 de criaturas tipo Pokémon. El adaptador permite invocar a doce personajes concretos mediante disparadores textuales por nombre —Pikachu, Bulbasaur, Charmander, Squirtle, Eevee, Gengar, Snorlax, Jigglypuff, Mewtwo, Charizard, Psyduck y Magikarp— modificando pose, encuadre y vestimenta a partir del prompt.

El modelo base es un text-to-image de 62 millones de parámetros con estética pixel-art, sobre el que se añade un LoRA de rango 6 con aproximadamente 0,9 millones de parámetros en fp32. La relevancia radica en que permite controlar personajes con nombre propio sin reentrenar el modelo completo, usando un fichero `pokemon.safetensors` de tamaño reducido y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo text-to-image Solstice 62M; arquitectura base no detallada |
| Parámetros totales | Aproximadamente 0,9 millones (rango 6) en el adaptador |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; los pesos del adaptador están en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`pokemon.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 6 que se inyecta sobre el modelo base Solstice 62M pixel-art, versión d62-1224 (1.0), en sus variantes Regular y Turbo. El adaptador añade aproximadamente 0,9 millones de parámetros en precisión fp32, un coste despreciable frente a los 62 millones del modelo base. Según la model card, el entrenamiento se realizó sobre sprites sintéticos, lo que explica la capacidad de generar los doce personajes en poses y encuadres (front, rear, bust, etc.) consistentes.

No se dispone de información sobre el número de tokens, la composición del dataset ni sobre el uso de RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo base (transformer, difusión u otra), por lo que ese dato queda como no disponible.

## Capacidades

- Generación de sprites pixel-art de 32×32 de doce criaturas concretas invocadas por nombre en el prompt.
- Control de pose, encuadre y punto de vista mediante palabras de framing (`portrait`, `bust`, `waist-up`, `full body`).
- Aplicación de vestimenta y accesorios mediante texto (gorras, bufandas, gafas, sombreros, etc.).
- Funcionamiento a fuerza 1.0; en los modelos Turbo el efecto puede ser más intenso y requiere reducir la fuerza.
- Text-to-image con composición de hasta tres personajes por imagen según la documentación de ejemplo.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingües documentadas.

## Casos de uso

- Generación de sprites de juego retro: producción de assets 32×32 de criaturas concretas para prototipos de videojuegos con estética pixel-art, aprovechando los disparadores por nombre.
- Creación de hojas de personaje (character sheets): generación de vistas front, rear y bust del mismo personaje con distintas combinaciones de vestimenta para documentación de un catalogo.
- Diseño de variantes temáticas: aplicación de accesorios mediante prompts (por ejemplo, gafas de sol o bufandas) para campañas estacionales o ediciones especiales.
- Prototipado rápido de avatares: generación de bustos y retratos de criaturas para iconos, tarjetas o perfiles en demos y proyectos de fans.
- Ilustración editorial y merchandising de fans: obtención de sprites en poses concretas para stickers, camisetas o material promocional de proyectos independientes.
- Integración en pipelines de texto-a-imagen: carga del fichero `pokemon.safetensors` sobre Solstice 62M en un pipeline de difusión o generación local para producción por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un adaptador de aproximadamente 0,9 millones de parámetros en fp32 sobre un modelo base de 62 millones, la huella de memoria es reducida y cabe en GPUs consumer.
- GPU recomendadas: no se especifican en la documentación; por el tamaño del modelo, cualquier GPU con suficiente VRAM para el base 62M es adecuada.
- Opciones de despliegue: el formato safetensors del LoRA es compatible con pipelines que carguen el modelo base Solstice 62M; no se documentan opciones específicas como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Pokémon LoRA | LoRA sobre text-to-image 62M | ~0,9 M (rango 6) | No disponible | Apache 2.0 | Hugging Face |
| Solstice 62M pixel-art | Text-to-image base | 62 M | No disponible | No disponible | Hugging Face |
| No disponible | — | — | — | — | — |

No se han identificado en la información proporcionada otros adaptadores LoRA de sprites Pokémon comparables.

## Limitaciones y advertencias

- Solo cubre doce personajes concretos; el prompt con otros nombres no está garantizado por el entrenamiento.
- El LoRA se entrenó sobre sprites sintéticos, lo que puede introducir artefactos o sesgos de estilo frente a sprites canónicos.
- En los modelos Turbo el efecto puede sobrepasar la intensidad deseada; se recomienda reducir la fuerza.
- La arquitectura y los datos de entrenamiento del modelo base no están documentados en la información disponible.
- Licencia Apache 2.0 en el adaptador; el uso comercial está permitido en principio, pero debe verificarse la licencia del modelo base Solstice 62M.
- No se dispone de información sobre idiomas, longitud de contexto ni benchmarks, por lo que la evaluación de calidad debe hacerse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-pokemon-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=pokemon
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Autor (GitHub): https://github.com/thalismind
