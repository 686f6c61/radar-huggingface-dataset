# Slavik2009/duetto-coder-qwen36-reap

## Resumen

Duetto Coder Qwen36 REAP es una versión podada a nivel de expertos del modelo Qwen3.6-35B-A3B, publicada por el usuario Slavik2009 en Hugging Face. Se distribuye en formato GGUF para su uso con llama.cpp y deriva del modelo base Qwen/Qwen3.6-35B-A3B, una arquitectura de mezcla de expertos (MoE) orientada a generación de texto y código. El proceso de poda se ha realizado con la técnica REAP (Router-weighted Expert Activation Pruning), referenciada en el paper arXiv:2510.13999, que elimina expertos redundantes ponderando su activación por el router.

El modelo conserva 26.602.304.128 parámetros en los pesos según los metadatos del Hub, frente a los aproximadamente 35B del modelo original, lo que reduce el tamaño del repositorio a 16,0 GB. Está etiquetado para idiomas inglés y ruso, y se publica bajo licencia Apache 2.0. Su relevancia actual radica en que permite desplegar un MoE de gran tamaño en hardware más modesto mediante cuantización GGUF, manteniendo las capacidades de generación de código del Qwen3 original.

Se trata de un modelo con acceso restringido (gated) en Hugging Face: es necesario aceptar las condiciones del repositorio antes de descargarlo. El número de descargas y likes registrados es muy bajo (2 descargas, 0 likes), lo que indica que se trata de una publicación reciente y poco contrastada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen3.6-35B-A3B, con poda de expertos REAP |
| Parametros totales | 26.602.304.128 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones específicas no disponibles) |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería: gguf) |

## Arquitectura y entrenamiento

El modelo es una variante podada del Qwen3.6-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE). La poda se ha aplicado mediante REAP (Router-weighted Expert Activation Pruning), método descrito en el paper arXiv:2510.13999, que selecciona qué expertos eliminar en función de su contribución ponderada por el router. El resultado es un modelo con 26.602.304.128 parámetros, aproximadamente un 24 % menos que el modelo base de 35B, empaquetado en formato GGUF para inferencia con llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. El tag arxiv:2501.19393 aparece en los metadatos, pero no se especifica su relación con el proceso de entrenamiento o poda en la información disponible.

## Capacidades

- Generación de texto conversacional (tag "conversational").
- Generación de código, según la denominación "coder" del modelo y los tags "code" y "qwen3".
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.6-35B-A3B, aunque no se detallan métricas concretas.
- Soporte multilingüe limitado a inglés y ruso según los metadatos.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistencia a la programación en local: el modelo puede ejecutarse con llama.cpp en equipos con GPU de consumo gracias a su formato GGUF y a la reducción de parámetros, sirviendo como autocompletado o generador de código en entornos sin conexión.
- Generación de código en pipelines de desarrollo: al ser compatible con endpoints, puede integrarse en flujos internos de revisión o generación de fragmentos de código, siempre que se validen las salidas por el riesgo de alucinación.
- Atención al cliente en inglés y ruso: su etiqueta conversacional y el soporte de ambos idiomas permiten desplegar diálogos multi-turno en entornos bilingües, aunque la longitud de contexto no está documentada.
- Prototipado de aplicaciones MoE: investigadores que quieran estudiar el efecto de la poda REAP sobre un MoE pueden comparar este modelo con el Qwen3.6-35B-A3B original usando la misma pila de llama.cpp.
- Despliegue en servidores con VRAM limitada: al reducirse el número de parámetros respecto al original, es posible servir el modelo en GPU con menos memoria, por ejemplo en tareas de generación de texto de baja concurrencia.
- Experimentación educativa con modelos cuantizados: el formato GGUF y la licencia Apache 2.0 facilitan su uso en cursos y laboratorios de inferencia local sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 26,6B parámetros y cuantización GGUF de 4 bits, el peso ocuparía aproximadamente 13-14 GB; en 8 bits, alrededor de 26-27 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de 24 GB (RTX 3090/4090) con cuantizaciones de 4 bits, y en A100/H100 con cuantizaciones mayores.
- Cabe en GPU de consumo: probablemente sí en RTX 3090/4090 con cuantización de 4 bits, aunque no hay confirmación oficial.
- Opciones de despliegue: llama.cpp (formato GGUF nativo) y, por el tag "endpoints_compatible", potencialmente servidores compatibles con la API de endpoints. vLLM, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slavik2009/duetto-coder-qwen36-reap | 26,6B (MoE podado) | no disponible | no disponible | Apache 2.0 | GGUF, acceso restringido |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B (MoE) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Qwen3-Coder (variantes) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros MoE podados con REAP | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los datos del modelo base y de alternativas no se han podido confirmar con la información proporcionada; se indican como no disponibles.

## Limitaciones y advertencias

- Modelo con muy poca validación comunitaria: 2 descargas y 0 likes en el momento de la consulta.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- La poda de expertos puede degradar capacidades respecto al modelo base; no hay benchmarks publicados que lo confirmen.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin métricas de evaluación disponibles.
- Soporte de idiomas limitado a inglés y ruso; el castellano no está listado.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Aunque la licencia es Apache 2.0, las condiciones del acceso restringido del repositorio deben revisarse antes de uso comercial.
- Los parámetros activos no están disponibles, por lo que no se puede estimar con precisión el coste computacional por token.

## Enlaces

- Hugging Face: https://huggingface.co/Slavik2009/duetto-coder-qwen36-reap
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper REAP: https://arxiv.org/abs/2510.13999
- Paper adicional referenciado en tags: https://arxiv.org/abs/2501.19393
