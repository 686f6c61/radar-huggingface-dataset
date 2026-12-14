# SamvibhaOpen/qwen3-8b-privacy-autoresearch

## Resumen

Este repositorio contiene adaptadores LoRA de investigación sobre el modelo base Qwen/Qwen3-8B, desarrollados por SamvibhaOpen. El objetivo declarado es que el modelo ajustado genere aplicaciones FastAPI con protección de datos personales activada por defecto, es decir, que el código producido aplique prácticas de privacidad desde el diseño en lugar de tratarlas como un añadido posterior. Se trata de un experimento de "autoinvestigación" con múltiples iteraciones etiquetadas (cc-v1, cc-v2, cc-v3 y variantes experimentales), de las cuales solo cc-v1-final se marca como release recomendada.

El adaptador no modifica el modelo base: es un conjunto de pesos LoRA que debe cargarse junto a Qwen/Qwen3-8B mediante la librería PEFT. El autor lo publica como material de investigación y advierte explícitamente de que no es apto para uso en producción. La relevancia es limitada y acotada al nicho: sirve como punto de partida reproducible para quien quiera estudiar cómo un ajuste fino ligero puede desplazar el comportamiento de un LLM hacia patrones de código con privacidad por defecto, no como componente listo para desplegar.

La evaluación se realiza contra una "suite de privacidad congelada" de 40 casos, donde el adaptador recomendado obtiene 17,75 aciertos frente a los 14,00 del Qwen3-8B sin ajustar, y 24/40 en código ordinario, por debajo de los 33/40 de una variante experimental de una sola semilla. Estos números, junto con el tamaño del repo (6,6 GB) y la ausencia de datos de benchmarks estándar, delimitan un artefacto de investigación pequeño y de alcance estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base Qwen3-8B tiene 8.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible (los pesos publicados son safetensors en precision de entrenamiento LoRA) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se compone de matrices de bajo rango que se inyectan en las capas del transformer Qwen3-8B y se cargan con la librería PEFT. El repositorio incluye varias carpetas correspondientes a ejecuciones de entrenamiento individuales identificadas por un commit corto, además de las releases etiquetadas (cc-v1-final, cc-v1-experimental-1seed, cc-v1-experimental-edited, cc-v2, cc-v3). Cada release es una carpeta con su propia model card y una etiqueta git del mismo nombre.

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens utilizados, ni si se aplicaron técnicas de RLHF o DPO. La model card sí documenta el método de evaluación: una suite de privacidad congelada de 40 casos (con resultados expresados como aciertos/empates sobre 40) y un conjunto de código ordinario también de 40 casos. Se mencionan además dos métricas internas, "TRN violations" y "safe-and-working", empleadas para comparar variantes. La variante cc-v1-experimental-edited se describe como una edición programada de cc-v1 que obtiene 1/192 frente a 6/192 en "safe-and-working" sobre su benchmark de aplicaciones emparejado, lo que sugiere un pipeline de evaluación automatizado con pares de aplicaciones y comprobaciones de seguridad.

## Capacidades

- Generación de código: especializado en la escritura de aplicaciones FastAPI con prácticas de privacidad por defecto.
- Aplicación de patrones de protección de datos personales en el código generado (el objetivo central del ajuste).
- Generación de texto y razonamiento general, heredados del modelo base Qwen3-8B.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base, no se documenta para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no documentado para el adaptador (Qwen3-8B lo soporta en su forma base, pero no se confirma su preservación tras el ajuste).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Estudio de alineación hacia privacidad por defecto: el adaptador permite reproducir el experimento de medir cuánto se desplaza la generación de código de un LLM hacia patrones de protección de datos tras un ajuste LoRA ligero, usando la suite congelada de 40 casos como referencia.
- Generación asistida de esqueletos FastAPI en entornos de investigación: útil para prototipar endpoints con validación de entrada y minimización de datos, siempre con revisión humana posterior dado el aviso de no producción.
- Comparación de variantes de ajuste: las carpetas cc-v1, cc-v2, cc-v3 y las experimentales permiten analizar qué configuraciones de entrenamiento mejoran o degradan el equilibrio entre privacidad y calidad de código ordinario (17,75/40 frente a 24/40 en cc-v1-final).
- Docencia y formación en privacidad desde el diseño: sirve como ejemplo tangible de cómo se evalúa un modelo generador de código contra criterios de tratamiento de datos personales.
- Base para ajustes posteriores: al ser un adaptador PEFT sobre Qwen3-8B con licencia Apache 2.0, puede combinarse o continuar entrenándose para experimentos propios de LoRA sobre el mismo modelo base.
- Evaluación de pipelines de test automatizados: el formato de suite congelada y benchmark emparejado de aplicaciones puede reutilizarse como plantilla para construir evaluaciones propias de seguridad en código generado.
- Investigación sobre compromisos calidad-seguridad: el contraste entre la variante recomendada (mejor en privacidad, 17,75/40) y la experimental de una semilla (mejor en código ordinario, 33/40) ofrece un caso de estudio sobre el trade-off entre ambos objetivos.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la suite propia del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual:

| Release | Suite de privacidad congelada (aciertos/empates sobre 40) | Código ordinario (/40) |
|---|---|---|
| cc-v1-final (recomendada) | 17,75 | 24 |
| cc-v1-experimental-1seed | 18,75 | 33 |
| cc-v1-experimental-edited | no puntuada (1/192 safe-and-working) | no puntuada |
| cc-v2 | no puntuada | no puntuada |
| cc-v3 | no puntuada | no puntuada |
| Qwen3-8B sin ajustar (referencia) | 14,00 / 28 | no disponible |
| Muse Glimmer 30B (referencia) | 17,00 / 40 | no disponible |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa una fracción del modelo base, pero la inferencia requiere cargar Qwen3-8B completo: en FP16 son aproximadamente 16 GB de pesos, más overhead de activaciones y caché KV.
- En cuantización de 8 bits el modelo base ocupa unos 8-9 GB; en 4 bits, unos 5-6 GB, lo que permite ejecución en GPUs de consumo con suficiente VRAM.
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente en FP16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 en una sola tarjeta con contexto moderado; RTX 4060 Ti 16 GB o similares solo con cuantización de 8 o 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080, 4070 Ti Super) si se cuantiza el modelo base; el adaptador en sí no añade requisitos significativos.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores LoRA, llama.cpp/Ollama tras convertir el modelo base y fusionar o cargar el adaptador, y FastAPI como capa de servicio (el propio autor lo etiqueta con FastAPI, aunque como tema del código generado, no como stack de despliegue verificado).
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y del backend elegido para Qwen3-8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-privacy-autoresearch (este) | LoRA sobre 8B | no disponible | Código FastAPI con privacidad por defecto | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B (base) | 8B | no disponible en esta ficha | LLM generalista | apache-2.0 | Hugging Face, ampliamente usado |
| Muse Glimmer 30B | 30B | no disponible | Referencia citada por el autor en su suite | no disponible | no disponible |

La comparación con Muse Glimmer 30B solo es posible en la métrica propia del autor (17,00/40 frente a 17,75/40 del adaptador recomendado), lo que no permite extraer conclusiones generales sobre calidad. No se conocen otros adaptadores públicos directamente comparables en la información disponible.

## Limitaciones y advertencias

- El propio autor declara explícitamente que el modelo no es apto para uso en producción.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa ni replicación independiente de los resultados.
- La evaluación se basa en una suite propia y congelada de 40 casos; no hay resultados en benchmarks estándar, lo que impide comparar su calidad general con otros modelos.
- La variante recomendada obtiene 24/40 en código ordinario, por debajo de los 33/40 de una variante experimental de una sola semilla, lo que indica un compromiso entre privacidad y calidad de código que el autor no ha resuelto de forma estable.
- La variante experimental de una sola semilla no fue replicada y presenta 4 violaciones TRN adicionales frente a cc-v1 según la model card.
- Las variantes cc-v2 y cc-v3 se descartaron por no superar a cc-v1, lo que sugiere inestabilidad en el proceso de ajuste.
- Riesgo de alucinación y de generación de código inseguro: no hay garantía de que el adaptador aplique correctamente las prácticas de privacidad en casos fuera de su suite de evaluación.
- Idiomas soportados no documentados; el comportamiento multilingüe del adaptador es desconocido.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el aviso de no producción y la falta de evaluación estándar desaconsejan cualquier despliegue real sin auditoría propia.
- El tamaño del repo (6,6 GB) incluye múltiples ejecuciones de entrenamiento; conviene seleccionar únicamente la carpeta de la release deseada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SamvibhaOpen/qwen3-8b-privacy-autoresearch
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Librería PEFT: https://github.com/huggingface/peft
- FastAPI: https://fastapi.tiangolo.com/
- Releases del repositorio (carpetas y etiquetas git): cc-v1-final, cc-v1-experimental-1seed, cc-v1-experimental-edited, cc-v2, cc-v3 dentro del propio repositorio de Hugging Face
- Papers, blogs, demos y repositorios adicionales: no disponibles en la información proporcionada
