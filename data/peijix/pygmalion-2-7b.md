# peijix/pygmalion-2.7b

## Resumen

pygmalion-2.7b (repositorio `peijix/pygmalion-2.7b`) es un reempaquetado del modelo conversacional PygmalionAI/pygmalion-2.7b, un ajuste fino de diálogo de 2023 sobre EleutherAI/gpt-neo-2.7B. El autor original del ajuste es PygmalionAI; el repositorio aquí descrito lo publica el usuario peijix, que se limita a convertir pesos y corregir configuraciones sin reentrenar nada: los tensores son idénticos bit a bit al original.

El modelo está pensado para generación de texto conversacional y roleplay en inglés, con un formato de prompt específico basado en persona de personaje, marcador `<START>` y turnos alternos `You:` / `[CHARACTER]:`. No es un modelo de propósito general moderno: es una pieza histórica del ecosistema de roleplay open source, útil para experimentación, reproducción de resultados y despliegue ligero en hardware modesto.

Su relevancia actual es fundamentalmente práctica: el reempaquetado sustituye el `pytorch_model.bin` (pickle) por `model.safetensors`, reactiva `use_cache`, elimina los `task_specific_params` que forzaban salidas de 50 tokens en pipelines, normaliza los tokens de fin y relleno a `<|endoftext|>` y añade plantilla de chat y `generation_config.json`. Con 2.651.307.520 parámetros y unos 6 GB en fp16, cabe en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer decoder-only denso) |
| Parametros totales | 2.651.307.520 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | fp16 (pesos originales), bf16 en CPU; no se documentan GGUF ni otras cuantizaciones en el repositorio |
| Idiomas soportados | en (inglés) |
| Licencia | creativeml-openrail-m (CreativeML Open RAIL-M) |
| Formato de pesos | safetensors (`model.safetensors`); el original usaba `pytorch_model.bin` |
| Capas | 32 |
| Dimension oculta | 2560 |
| Cabezas de atencion | 20 |
| Tamano del repositorio | 5,3 GB |
| Modelo base | PygmalionAI/pygmalion-2.7b (a su vez sobre EleutherAI/gpt-neo-2.7B) |
| Biblioteca | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clásico de la familia GPT-Neo: 32 capas, dimensión oculta 2560, 20 cabezas de atención y ventana de contexto de 2048 tokens. No incorpora mecanismos de atención lineal, SSM ni mezcla de expertos; es un denso convencional con atención completa y positional embeddings aprendidos, propio de la generación de modelos de 2021-2022.

Según la model card original, los pesos parten del modelo ConvoGPT `uft-2.7b` y se ajustaron durante aproximadamente 48,5 millones de tokens (unas 5.000 pasos) sobre 4 GPU A40 con DeepSpeed. El dataset de ajuste consistía en unos 56 MB de diálogo, con una mezcla de conversaciones reales y parcialmente generadas por máquina. No se documenta en la información disponible un proceso explícito de RLHF o DPO; el ajuste parece ser supervisado sobre datos conversacionales. El reempaquetado de peijix no introduce ningún cambio en los pesos ni en el entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, orientada a personajes con persona definida.
- Roleplay y diálogo in-character siguiendo el formato `[CHARACTER]'s Persona: ... <START> You: ... [CHARACTER]: ...`.
- Continuación de conversaciones con ejemplos few-shot insertados tras `<START>` para fijar el estilo del personaje.
- Plantilla de chat integrada en el tokenizador (`apply_chat_template`) con parámetro `char_name` para nombrar al personaje.
- Parada controlada mediante `stop_strings=["\nYou:"]` para evitar que el modelo escriba el turno del usuario.
- Generación con parámetros de muestreo configurables (temperatura, top_p, repetition_penalty, max_new_tokens).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Roleplay conversacional con personajes: el modelo acepta una persona breve y mantiene el turno del personaje usando el formato `You:` / `[CHARACTER]:`, adecuado para prototipos de chatbots de ficción y demos interactivas.
- Reproducción de experimentos históricos: investigadores que necesiten comparar el estado del arte de roleplay de 2023 con modelos actuales pueden desplegar este checkpoint con pesos idénticos al original y configuración corregida.
- Despliegue ligero en hardware de consumo: con unos 6 GB en fp16 cabe en GPUs como RTX 3060 de 12 GB o RTX 4070, lo que permite montar un servicio de chat local sin infraestructura de datacenter.
- Generación de diálogo sintético para aumento de datos: se puede usar para producir pares de conversación en inglés que sirvan como material de arranque en proyectos de fine-tuning conversacional.
- Pruebas de pipelines de `transformers`: al tener `use_cache` activado, `generation_config.json` y tokens de fin normalizados, sirve como banco de pruebas para validar integraciones de generación con parada por cadena y plantilla de chat.
- Educación y talleres: por su tamaño contenido y su formato de prompt explícito, es un modelo didáctico para explicar ajuste fino conversacional, tokenización y control de generación sin requerir clústeres.
- Experimentos de seguridad y filtrado: al ser un modelo que puede producir contenido explícito, permite probar capas de moderación y filtros de salida en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB en fp16 para inferencia; en CPU con `dtype=torch.bfloat16` y sin `device_map` requiere unos 6 GB de RAM.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 funcionan sin problema. En GPUs de 6-8 GB puede requerir cuidado con el tamaño de lote y `max_new_tokens`.
- Cabe en GPU de consumo: sí, en modelos con al menos 8 GB de VRAM en fp16.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"`; también es compatible con frameworks de inferencia que acepten safetensors y arquitectura GPT-Neo (por ejemplo, Text Generation Inference o vLLM, aunque no se documenta soporte explícito en la información disponible). No se proporcionan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el autor señala únicamente que reactivar `use_cache` acelera notablemente la generación frente al checkpoint original.
- Valores por defecto de generación: temperatura 0,7, top_p 0,9, repetition_penalty 1,1, max_new_tokens 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peijix/pygmalion-2.7b | 2.651.307.520 | 2048 | Roleplay y diálogo en inglés | creativeml-openrail-m | Hugging Face, safetensors |
| PygmalionAI/pygmalion-2.7b | 2.651.307.520 | 2048 | Roleplay y diálogo en inglés | creativeml-openrail-m | Hugging Face, `pytorch_model.bin` |
| PygmalionAI/pygmalion-6b | no disponible en la información | no disponible | Roleplay y diálogo en inglés | no disponible | Hugging Face |
| peijix/pygmalion-1.3b | no disponible en la información | no disponible | Roleplay y diálogo en inglés | no disponible | Hugging Face |
| peijix/pygmalion-350m | no disponible en la información | no disponible | Roleplay y diálogo en inglés | no disponible | Hugging Face |

La comparación con modelos contemporáneos de mayor tamaño o con arquitecturas más recientes no está disponible en la información proporcionada. El propio autor advierte que, pese a ser claramente mejor que la variante de 350M, sigue siendo un modelo de 2023 con tendencia a repetirse y a salirse del personaje en conversaciones largas.

## Limitaciones y advertencias

- Contenido NSFW: el ajuste original incluyó datos explícitos y el modelo puede generar material para adultos en determinadas situaciones. No es apto para menores.
- Restricciones de licencia: CreativeML Open RAIL-M impone las restricciones de uso del párrafo 5 y el Anexo A; el uso comercial está sujeto a esas condiciones y requiere revisar el texto completo de la licencia.
- Sesgos: al entrenarse sobre datos conversacionales de 2023 sin documentación de mitigación, es probable que reproduzca sesgos de género, culturales y de otro tipo presentes en el corpus; no se detallan análisis de sesgo en la información disponible.
- Alucinación: es un modelo pequeño y antiguo, con tendencia a inventar detalles y a perder coherencia en diálogos largos.
- Deriva de personaje: el autor advierte explícitamente de que se sale del papel en conversaciones extensas y de que se repite.
- Contexto limitado: 2048 tokens, insuficiente para conversaciones muy largas o documentos extensos.
- Idioma: solo inglés; no se garantiza un comportamiento razonable en castellano ni en otros idiomas.
- Formato de prompt rígido: requiere respetar la estructura con `<START>`, `You:` y `[CHARACTER]:`; fuera de ese formato el rendimiento cae.
- Fuga de turno: el modelo puede seguir escribiendo el turno del usuario si no se detiene la generación con `stop_strings=["\nYou:"]`.
- Sin soporte documentado de tool calling, agentes o multimodalidad; no debe plantearse como sustituto de modelos actuales en pipelines de producción que requieran esas capacidades.
- Repositorio con muy poca tracción (121 descargas, 0 likes en el momento de la consulta); no hay garantía de mantenimiento ni de soporte por parte del autor del reempaquetado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peijix/pygmalion-2.7b
- Modelo base original: https://huggingface.co/PygmalionAI/pygmalion-2.7b
- Modelo fundacional: https://huggingface.co/EleutherAI/gpt-neo-2.7B
- Variante 350M del mismo autor: https://huggingface.co/peijix/pygmalion-350m
- Variante 1.3B del mismo autor: https://huggingface.co/peijix/pygmalion-1.3b
- Variante 6B del mismo autor: https://huggingface.co/peijix/pygmalion-6b
- Licencia CreativeML Open RAIL-M (archivo LICENSE del repositorio): https://huggingface.co/peijix/pygmalion-2.7b/blob/main/LICENSE
