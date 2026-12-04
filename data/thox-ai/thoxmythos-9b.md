# Thox-ai/ThoxMythos-9B

## Resumen

ThoxMythos-9B es una redistribucion en formato GGUF de un ajuste fino comunitario sin censura sobre Qwen/Qwen3.5-9B, publicado por Thox-ai. El autor declara explicitamente que no ha entrenado los pesos: se limita a redistribuir una build de la comunidad identificada en los ficheros como "Qwythos 9B Claude Mythos 5 1M Uncensored Heretic" (Empero AI), con comportamiento de razonamiento y reduccion del rechazo (abliterated, minimal-refusal). El repositorio incluye dos cuantizaciones, Q4_K_M y Q5_K_M, junto con los Modelfiles de servicio de THOX.

El modelo cuenta con 8.953.803.264 parametros reales (aproximadamente 9B) y se distribuye bajo licencia Apache 2.0, con acceso publico y sin gating. Su relevancia actual es doble: por un lado, ofrece una variante local-first de Qwen3.5-9B lista para ejecutar en hardware de consumo; por otro, sirve como caso de estudio de redistribucion de modelos "uncensored" y de las advertencias de seguridad que acompanan a este tipo de builds.

La model card insiste en que no se trata de un modelo entrenado por THOX ni forma parte del catalogo ThoxOS o MeshStack, y que las configuraciones de servicio publicadas usan una plantilla ChatML simple que no renderiza llamadas a herramientas, por lo que el function calling no esta soportado en dichos servings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de atencion no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9B parametros. Sobre el se aplico un ajuste fino comunitario sin censura con comportamiento de razonamiento, registrado en los GGUFs como "Qwythos 9B Claude Mythos 5 1M Uncensored Heretic" (Empero AI). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; estos datos no estan disponibles.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento, sino en el empaquetado: THOX redistribuye dos builds GGUF (Q4_K_M de 6,22 GB y Q5_K_M de 6,62 GB) con sus Modelfiles de servicio, codigo de filtro de identidad (`identity_filter.py`), tests y registros de smoke tests. Las configuraciones de servicio usan una plantilla ChatML simple que no renderiza tool calls. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comportamiento de razonamiento (reasoning) segun los tags del autor.
- Reduccion del rechazo (abliterated, minimal-refusal): el modelo evita negativas por defecto, lo que exige una capa de seguridad propia.
- Capacidades multilingues limitadas: solo se declara ingles.
- Soporte de tool calling / function calling: no soportado en los servings de THOX (plantilla ChatML sin renderizado de llamadas).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar el comportamiento de builds abliterated frente a sus equivalentes alineados, comparando tasas de rechazo y calidad de respuesta en entornos controlados.
- Evaluacion interna de seguridad: util para construir y validar capas de seguridad propias antes de cualquier despliegue, dado que el modelo no incorpora rechazos por defecto.
- Prototipado local en hardware de consumo: con 6,22 GB en Q4_K_M cabe en equipos con 16 GB de RAM, lo que facilita experimentar con un modelo de 9B sin GPU dedicada.
- Generacion de texto creativo sin restricciones: para proyectos de escritura que requieren explorar temas sensibles, siempre con revision humana posterior.
- Pruebas de pipelines de inferencia GGUF: sirve para validar integraciones con llama.cpp u Ollama antes de mover cargas a modelos en produccion.
- Analisis de redistribuciones comunitarias: caso practico para estudiar como se documentan, licencian y advierten los riesgos en repositorios de modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa 6,22 GB y Q5_K_M 6,62 GB en disco; la model card indica que el host debe tener al menos 16 GB de RAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU consumer con 8-12 GB de VRAM puede alojar la cuantizacion Q4_K_M.
- Cabe en GPU consumer: si, en modelos con al menos 8 GB de VRAM para Q4_K_M; tambien puede ejecutarse en CPU con 16 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (build publicado como Thox-ai/thoxmythos) y descarga via `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxMythos-9B | 9B | no disponible | Apache 2.0 | GGUF | Redistribucion comunitaria uncensored de Qwen3.5-9B |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | safetensors | Modelo base original, alineado |
| Otros fine-tunes uncensored de 9B | no disponible | no disponible | variable | GGUF/safetensors | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo entrenado por THOX: el autor no asume ninguna garantia de calidad sobre los pesos.
- Comportamiento de rechazo reducido: no debe desplegarse ante usuarios finales sin una capa de seguridad propia.
- Solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Function calling no soportado en los servings publicados (plantilla ChatML simple).
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados; los ajustes uncensored pueden amplificar sesgos del modelo base.
- Longitud de contexto no disponible: no planificar cargas con ventanas largas sin verificacion previa.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.
- La model card incluye notas del fundador y de la CAO que son material promocional, no especificaciones tecnicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxMythos-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Build en Ollama: Thox-ai/thoxmythos (referenciado en la model card; URL no disponible)
