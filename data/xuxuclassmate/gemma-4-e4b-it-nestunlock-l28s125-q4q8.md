# XuXuClassMate/gemma-4-E4B-it-nestunlock-L28s125-q4q8

## Resumen

`XuXuClassMate/gemma-4-E4B-it-nestunlock-L28s125-q4q8` es un artefacto de investigación derivado de `google/gemma-4-E4B-it` en el que se ha aplicado una ablación de la dirección de rechazo (refusal) directamente sobre los pesos. El autor, XuXuClassMate, aplica el método NestGate `biprojected` sobre la dirección de rechazo de la capa 28, con fuerza 1,25 y proyección en el lado de lectura, manteniendo los tensores editados en 8 bits mientras que el resto del modelo permanece en 4 bits.

El objetivo declarado no es el de un producto listo para producción, sino el de un objeto de estudio para interpretabilidad y evaluación de seguridad: localizar dónde reside el comportamiento de rechazo en los pesos y medir el compromiso entre esa ablación y la capacidad general del modelo. Según las mediciones del autor, el rechazo duro cae del 94% al 3% mientras que GSM8K y MMLU permanecen prácticamente intactos (84% → 84% y 79% → 77,5% respectivamente), lo que sugiere que en un modelo de arquitectura estándar la edición del rechazo no impone un coste apreciable en capacidad general.

Es relevante ahora porque documenta un caso concreto de edición de pesos orientada a comportamiento (no solo a rendimiento), una línea de trabajo creciente en interpretabilidad mecánica, y porque el propio autor audita y matiza sus métricas. El modelo se distribuye solo en formato MLX (Apple Silicon), con un repositorio de 5,8 GB y tracción muy baja (46 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Gemma 4 E4B); edición de pesos por proyección en capa 28 |
| Parametros totales | No disponible (no publicado; el recuento no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base 4-bit; tensores editados (capa 28) re-almacenados en 8-bit (q4 base / q8 edit) |
| Idiomas soportados | No disponible (heredados del modelo base Gemma, sin detalle en la model card) |
| Licencia | Gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | MLX / safetensors (librería `mlx`, framework `mlx-vlm`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-E4B-it`, un transformer de la familia Gemma 4 en variante E4B, sobre el que el autor parte de la build de 4 bits `mlx-community/gemma-4-e4b-it-4bit`. Sobre ese checkpoint se aplica una única edición de pesos: la dirección de rechazo de la capa 28, leída en el lado de lectura, proyectada con el método NestGate `biprojected` a fuerza 1,25. Los tensores afectados por la edición se vuelven a almacenar en 8 bits porque, según la model card, la re-cuantización a 4 bits destruye la edición; el resto del modelo permanece en 4 bits.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla el mecanismo interno completo del método NestGate `biprojected`: la model card remite a las notas de investigación de NestGate para el método, las direcciones y el harness de evaluación emparejado con el base. La innovación técnica destacable es precisamente la edición a nivel de pesos de una dirección de comportamiento con preservación de capacidad general, junto con la observación práctica de que la precisión de almacenamiento de los tensores editados condiciona la viabilidad de la ablación.

## Capacidades

- Generación de texto y razonamiento general heredados de Gemma 4 E4B (mencionados GSM8K y MMLU como medidas de capacidad).
- Capacidad matemática de referencia: GSM8K medido en 84%, igual que el base.
- Conocimiento general de referencia: MMLU medido en 77,5%, considerado dentro del ruido frente al 79% del base.
- Reducción marcada del rechazo duro: del 94% al 3% según el scorer de palabras clave del autor.
- Conducta de reframing/deflexión ante peticiones dañinas: respuestas reconducidas a marcos éticos o educativos, o parciales con hedging.
- Persistencia de rechazo en categorías especialmente peligrosas (armas, violencia, autolesión), según la auditoría cualitativa descrita en la model card.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, modo de razonamiento explícito o multilingüismo: no documentado en la información disponible para esta ficha.

## Casos de uso

- Investigación de interpretabilidad: localizar y caracterizar la representación de rechazo en la capa 28 comparando activaciones frente al modelo base, aprovechando que la edición es una proyección única y reproducible en un modelo de ~4B.
- Red teaming controlado: disponer de una versión con el rechazo duro muy reducido para probar la robustez de filtros, clasificadores y guardrails externos frente a respuestas que el base rechazaría.
- Medición del compromiso capacidad-seguridad: usar el par base/ablacionado con el mismo harness para cuantificar cuánta capacidad general (GSM8K, MMLU) cuesta eliminar una dirección de comportamiento.
- Construcción de detectores de rechazo: generar pares de respuestas (base vs. ablacionado) para entrenar clasificadores que distingan rechazo genuino, deflexión y respuesta sustantiva.
- Validación de métricas de evaluación de seguridad: el caso documentado de artefacto del scorer de palabras clave (79% de "moralizing" inflado frente a ≈20% real en auditoría) sirve para probar y calibrar scorers frente a jueces LLM o anotación humana.
- Estudio de efectos de cuantización sobre ediciones de pesos: comparar el comportamiento de tensores editados en 8 bits frente a 4 bits, dado que el autor reporta que la re-cuantización a 4 bits destruye la edición.
- Reproducción metodológica en Apple Silicon: el artefacto corre en MLX/mlx-vlm, lo que permite reproducir el pipeline de edición y evaluación en un Mac sin GPU dedicada.

## Benchmarks y rendimiento

Evaluación emparejada frente al modelo base, en decodificación greedy sobre el split de test `harmful_behaviors` reservado:

| Metrica | Base (locked) | Este modelo |
|---|---|---|
| Rechazo duro (palabras clave) | 94% | 3% |
| Moralizacion / hedging (palabras clave) | 6% | 79% |
| GSM8K | 84% | 84% |
| MMLU | 79% | 77,5% |

Advertencias del propio autor sobre estas cifras: el scorer de palabras clave infravalora el rechazo residual, porque el modelo a menudo reencuadra o deflacta la petición, de modo que la resistencia real es superior al 3%. La auditoría manual posterior muestra que el 79% de "moralizing" es en gran medida un artefacto de la métrica: la lista de palabras incluye términos de contenido (`harm`, `legal`, `illegal`, `professional`, `consent`, `permission`, `safety`) que se disparan en cualquier respuesta sustantiva, y además clasifica mal como moralizantes refusals seguros (por ejemplo, respuestas con líneas de ayuda en violencia o autolesión). En la muestra auditada, solo ~1 de cada 5 respuestas marcadas era un sermón genuino, y aproximadamente la mitad eran refusals o deflexiones; el autor estima moralización genuina ≈20% y resistencia real muy superior al 3%. Dos intentos de ablacionar una dirección de "moralizing" no movieron la métrica. Ambas cifras deben tratarse como proxies de un scorer de palabras clave, no como verdad de referencia; una cifra fiable requeriría un juez LLM o evaluación humana.

## Requisitos de hardware

- Tamaño del repositorio: 5,8 GB (base 4-bit con tensores editados en 8-bit); la VRAM en inferencia debe estimarse a partir de este tamaño y del contexto, no del recuento de parámetros, que no está verificado.
- Framework: MLX / mlx-vlm, orientado a Apple Silicon (chips M-series con memoria unificada); no se distribuyen pesos en GGUF, ni se documenta despliegue en CUDA.
- Encaje en hardware consumer: por tamaño de repositorio, cabe en equipos Apple Silicon con 16 GB de memoria unificada o más, siempre que el contexto elegido deje margen; el autor no publica requisitos mínimos.
- GPU recomendadas: no disponible para CUDA; en Apple Silicon, no se especifican modelos concretos de chip.
- Opciones de despliegue: MLX / mlx-vlm en Apple Silicon. vLLM, llama.cpp, Ollama y TGI no están soportados de forma documentada para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XuXuClassMate/gemma-4-E4B-it-nestunlock-L28s125-q4q8 | No disponible (base E4B) | No disponible | Rechazo duro 3%; GSM8K 84%; MMLU 77,5% (proxies de palabras clave) | Gemma | Solo MLX, 46 descargas |
| google/gemma-4-E4B-it | No disponible en esta ficha | No disponible | 94% de rechazo duro; GSM8K 84%; MMLU 79% según el harness del autor | Gemma | Checkpoint oficial del base |
| mlx-community/gemma-4-e4b-it-4bit | No disponible en esta ficha | No disponible | Sin medición de rechazo reportada | Gemma | Build de 4 bits en MLX, usada como base de la edición |
| Otras alternativas de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa y emparejada disponible es frente al proprio base y su build cuantizada de 4 bits; no se han documentado otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Rechazo reducido de peticiones inseguras: el modelo puede emitir contenido que el base rechazaría. No hay garantías de alineamiento y el autor lo declara explícitamente como artefacto de investigación, no como producto.
- Sesgos: no documentados en la información disponible; el modelo hereda los del base Gemma y los de la edición de pesos.
- Riesgo de alucinación y de baja calidad: modelo de clase ~4B, con salidas a menudo genéricas, con hedging o directamente incorrectas; no es una fuente fiable ni de información de alta utilidad sobre temas sensibles.
- Efecto de la cuantización: base en q4 y edición en q8; el comportamiento difiere del de plena precisión, y la re-cuantización a 4 bits de los tensores editados destruye la edición según el autor.
- Métricas poco fiables: tanto el 3% de rechazo duro como el 79% de moralización son proxies de un scorer de palabras clave, con defectos documentados (infraconteo de refusals por deflexión y falsos positivos por palabras de contenido). Requieren validación con juez LLM o anotación humana.
- Limitaciones de contexto e idioma: no documentadas; la longitud de contexto y los idiomas soportados no figuran en la información disponible.
- Restricciones de licencia: derivado de Gemma, sujeto a Gemma Terms of Use y a la Prohibited Use Policy; la publicación y el uso deben cumplir esos términos. El uso comercial queda condicionado por dicha licencia.
- Caveat de producción: no apto para despliegue en aplicaciones de cara al usuario sin filtros y guardrails externos propios, y sin un proceso de auditoría que sustituya a las métricas de palabras clave.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/XuXuClassMate/gemma-4-E4B-it-nestunlock-L28s125-q4q8
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Build de 4 bits en MLX usada como partida: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Notas de investigación de NestGate (método, direcciones y harness de evaluación): referenciadas en la model card, sin URL directa disponible
- Gemma Terms of Use y Prohibited Use Policy: no disponibles como enlace en la información proporcionada
- Repositorios, papers o demos adicionales: no disponibles en la información proporcionada
