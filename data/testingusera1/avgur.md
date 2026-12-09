# testingusera1/AVGUR

## Resumen

AVGUR es un modelo de generación de texto afinado para *roleplay* en ruso, publicado por el usuario testingusera1 en Hugging Face. Se construye sobre Qwen/Qwen3.5-2B, un modelo base de la familia Qwen 3.5 con aproximadamente 2.000 millones de parámetros, y se distribuye exclusivamente en formato GGUF, lo que lo orienta a inferencia local mediante llama.cpp y herramientas compatibles.

El modelo resuelve un nicho concreto: conversación por personajes y narrativa interactiva en ruso, una tarea en la que los modelos generalistas pequeños suelen mostrar respuestas planas o derivas de idioma. Al estar cuantizado y ocupar 3,7 GB en el repositorio, está pensado para ejecutarse en hardware de consumo, no en servidores de alta gama.

La relevancia es limitada pero clara para su nicho: es un ejemplo de ajuste ligero sobre un base moderno de 2B, con licencia Apache 2.0 y un único idioma declarado. La model card es extremadamente escueta (solo metadatos YAML) y no aporta detalles sobre datos de entrenamiento, método de ajuste ni evaluación, lo que condiciona la profundidad de esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B); detalles no disponibles |
| Parámetros totales | ~2.000 millones (según el modelo base Qwen3.5-2B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (niveles concretos no especificados); repo de 3,7 GB |
| Idiomas soportados | ruso (declarado); el modelo base es multilingüe pero no se documenta en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna más allá de la heredada del modelo base Qwen/Qwen3.5-2B, un transformer decoder-only de ~2B parámetros. Tampoco se documenta si el ajuste fue un fine-tuning completo, LoRA/QLoRA, DPO o una combinación; la model card solo incluye metadatos YAML con licencia, idioma, modelo base y la etiqueta `roleplay`.

Se desconoce el volumen de datos de entrenamiento, su composición, si hubo etapas de alineación (RLHF/DPO) o técnicas de optimización como decodificación especulativa. La única innovación inferible es la distribución en GGUF, que sugiere un pipeline de conversión orientado a inferencia local con llama.cpp.

## Capacidades

- Generación de texto conversacional orientada a *roleplay* y narrativa por personajes en ruso.
- Mantenimiento de persona y estilo a lo largo de turnos, presumiblemente por el ajuste específico (no verificado con evaluaciones publicadas).
- Generación de diálogo multi-turno dentro de los límites de contexto del modelo base (longitud no documentada).
- Soporte de *tool calling*: no disponible en la información proporcionada.
- Razonamiento multi-paso y uso como agente: no documentado; poco probable que sea un objetivo del ajuste.
- Capacidades multilingües: el autor declara únicamente ruso; el comportamiento en otros idiomas no está evaluado.
- Modo *thinking*, visión o audio: no disponible.

## Casos de uso

- Roleplay conversacional en ruso: el caso principal. El modelo se usaría con llama.cpp u Ollama para sostener sesiones de personaje con un system prompt que defina la persona, aprovechando el ajuste específico frente a un base genérico.
- Prototipado de videojuegos narrativos: integración como motor de diálogo de NPC en un juego indie en ruso, ejecutándose en la máquina del jugador gracias a su tamaño de ~2B y formato GGUF.
- Chatbots de entretenimiento en comunidades rusófonas: despliegue en un servidor modesto con llama.cpp para conversaciones temáticas, con moderación externa añadida.
- Generación de ficción interactiva: asistencia a escritores para explorar diálogos de personajes en ruso, con el modelo como borrador rápido y revisión humana posterior.
- Evaluación comparativa de ajustes de roleplay: uso como referencia en experimentos que comparan fine-tunes pequeños sobre Qwen3.5-2B, midiendo coherencia de personaje y calidad lingüística.
- Inferencia en hardware de consumo sin GPU dedicada: al ser GGUF de 3,7 GB, puede correr en CPU con RAM suficiente, útil para demos offline o entornos sin acelerador.
- Filtrado y generación de diálogo en pipelines de datos sintéticos en ruso: creación de corpus conversacionales de dominio público bajo Apache 2.0, siempre con revisión de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión porque no se especifican los niveles de cuantización. Como referencia orientativa para un modelo de ~2B, las cuantizaciones Q4_K_M suelen ocupar en torno a 1,2-1,5 GB y Q8_0 en torno a 2-2,5 GB; el repo de 3,7 GB probablemente incluye varios ficheros o una cuantización alta.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente para cuantizaciones intermedias de un modelo de este tamaño (RTX 3050, RTX 4060, RTX 3060, etc.). GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU de consumo: sí, con alta probabilidad, en la mayoría de tarjetas con 6 GB o más según la cuantización elegida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF (llama-cpp-python). vLLM y TGI requerirían pesos en safetensors, no incluidos en el repo.
- Latencia y throughput: no disponibles; en CPU dependerá del número de hilos y de la cuantización, y en GPU de consumo será del orden de decenas de tokens por segundo para un 2B cuantizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| AVGUR (testingusera1) | ~2B | no disponible | ru | Apache 2.0 | GGUF | Ajuste de roleplay en ruso |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | multilingüe | no disponible | safetensors, GGUF | Modelo base sin ajuste de rol |
| Alternativas de roleplay en ruso de ~2B | no disponible | no disponible | ru | variable | GGUF | No se dispone de datos verificables en la información proporcionada |

La comparación cuantitativa con alternativas no es posible: no hay benchmarks publicados ni se han identificado en la información disponible modelos comparables con datos verificables.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: sin datos de entrenamiento, evaluación ni hiperparámetros, la reproducibilidad es nula.
- Riesgo de alucinación y de salida de personaje: un ajuste de roleplay sin alineación documentada puede producir respuestas incoherentes o fuera de tono.
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos; los datos de roleplay pueden amplificar estereotipos.
- Idioma limitado al ruso declarado: el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Contexto no documentado: planificar conversaciones largas sin conocer la ventana real es arriesgado; conviene probar el límite empíricamente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B debe verificarse por separado para confirmar compatibilidad.
- Sin garantías de calidad para producción: 188 descargas y 0 likes indican un modelo de nicho sin validación comunitaria.
- El contenido generado en roleplay puede incluir material sensible; se recomienda moderación externa en cualquier despliegue público.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/testingusera1/AVGUR
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.
