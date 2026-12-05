# netprojects/Qwen-Concept-27B-MLX-bf16

## Resumen

Qwen-Concept-27B-MLX-bf16 es la conversión a formato MLX en precisión bf16 del modelo ConceptCountry/qwen-concept-27b, una variante de Qwen3.8-27B publicada por Concept Country en la que se han modificado nueve proyecciones down del bloque MLP para que el modelo llegue a la respuesta con menos tokens de razonamiento. La conversión la firma NetProjects (Internet Projects Ltd), que no tiene vinculación con Concept Country ni con Alibaba Cloud, y está pensada para ejecutarse en Apple Silicon mediante las librerías mlx-lm (texto) y mlx-vlm (texto e imagen).

El modelo conserva la torre de visión y todos los pesos en bf16 tal y como se publicaron, con 27.356.728.560 parámetros y un repositorio de 54,7 GB. La propuesta técnica es la "programación en espacio de pesos" descrita en el paper de Concept Country: en lugar de reentrenar, se editan directamente un conjunto reducido de tensores del modelo base para acortar el razonamiento sin degradar la calidad de la respuesta final.

Es relevante ahora porque demuestra que una intervención quirúrgica sobre pesos (nueve tensores de 851) puede reducir de forma medible los tokens de pensamiento y, con ello, el tiempo de inferencia y el coste en hardware de consumo, un aspecto crítico para desplegar modelos de razonamiento en equipos locales con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3.8-27B con torre de visión), pesos editados en 9 proyecciones down del MLP |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (esta build); builds hermanas en 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso con capacidad de visión (pipeline image-text-to-text) y modo de razonamiento con etiquetas think. Sobre ese modelo base, Concept Country aplica una edición de pesos en espacio de pesos: modifica exactamente nueve tensores `mlp.down_proj` correspondientes a las capas 32, 34, ..., 48, con un cambio de norma de entre el 0,4 % y el 0,6 % en cada uno. El resto de los 851 tensores del modelo de lenguaje permanece idéntico, según la verificación tensor a tensor incluida en la model card, que además confirma que los 33 ficheros del repositorio upstream coinciden con su `SHA256SUMS`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la edición no es un reentrenamiento sino una intervención directa sobre los pesos publicados. La innovación destacable es precisamente esa metodología de programación en espacio de pesos, que permite acortar el razonamiento sin pasar por un ciclo completo de ajuste fino. La conversión de NetProjects mantiene la torre de visión en bf16 y se ha validado con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) activable o desactivable.
- Razonamiento matemático de nivel alto, con reducción medible de tokens de pensamiento frente al modelo base.
- Comprensión de imágenes y texto (image-text-to-text) mediante mlx-vlm, incluida la descripción de escenas.
- Conversación multiturno en formato conversacional.
- Modo de razonamiento con parámetros de muestreo recomendados por la model card de Qwen3.8: temperatura 1.0, top-p 0.95, top-k 20.
- Servido con API compatible con OpenAI a través de `mlx_lm.server` y `mlx_vlm.server`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático local en Apple Silicon: el modelo resuelve problemas de nivel 5 de MATH-500 con menos tokens de pensamiento que el base (mediana de 673 frente a 1.477 en 4-bit), lo que lo hace adecuado para entornos de investigación que necesitan iterar rápido sin GPU dedicada.
- Asistente de escritorio con imágenes: gracias a la torre de visión en bf16 y a mlx-vlm, se puede usar para describir fotos, capturas o diagramas en aplicaciones nativas de macOS con una sola llamada.
- Servicio de inferencia compatible con OpenAI: `mlx_lm.server` y `mlx_vlm.server` permiten exponer el modelo como endpoint y conectarlo a clientes existentes sin reescribir la integración.
- Prototipado de pipelines de razonamiento con presupuesto de tokens: al reducir el pensamiento medio (1.202 frente a 1.746 tokens en 4-bit), encaja en flujos con límite estricto de contexto o de latencia.
- Evaluación de técnicas de edición de pesos: el repositorio incluye `EDIT_SPEC.json` y la verificación tensor a tensor, lo que lo convierte en un caso de estudio reproducible para investigadores que quieran medir el efecto de la programación en espacio de pesos.
- Análisis de documentos con componente visual: al combinar texto e imagen en un mismo modelo, se puede usar para extraer información de capturas, gráficos o formularios en local.
- Desarrollo y pruebas offline: al ejecutarse en mlx-lm y mlx-vlm sobre memoria unificada, permite trabajar sin conexión y sin depender de APIs externas.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a problemas de matemáticas de nivel 5 de MATH-500 con pensamiento activado y decodificación greedy, sobre un MacBook Pro M5 Max de 128 GB, el 10 de noviembre de 2026. Se comparan ambos modelos en 4-bit con 40 problemas y un límite de 3.072 tokens:

| Metrica | Qwen3.8-27B 4-bit | Qwen Concept 27B 4-bit |
|---|---|---|
| Tokens de pensamiento, media | 1.746 | 1.202 (31 % menos) |
| Tokens de pensamiento, mediana | 1.477 | 673 |
| Termina el pensamiento dentro del límite | 58 % | 83 % |
| Respuesta final correcta | 55 % | 73 % |
| Tiempo total de la ejecución | 19 min | 12 min |

En los primeros 16 problemas con límite de 2.048 tokens, la media de tokens de pensamiento fue de 1.178 para el base 4-bit, 876 para Concept 4-bit, 801 para 6-bit y 909 para 8-bit. Concept Country reporta entre un 27 % y un 54 % menos de tokens de pensamiento en sus propios benchmarks a Q8. La similitud de siguiente token respecto a la build bf16 es del 98,6 % en 6-bit, 99,0 % en 8-bit y 95,3 % en 4-bit, medida sobre 12 prompts con pensamiento activado y desactivado y 96 tokens forzados por prompt.

## Requisitos de hardware

- VRAM estimada para esta build bf16: 54,7 GB de pesos, por lo que se necesita memoria unificada de al menos 64 GB para cargar el modelo con margen para el contexto.
- Builds alternativas: 4-bit (16,1 GB), 6-bit (22,8 GB, recomendada) y 8-bit (29,5 GB), todas disponibles en el mismo autor.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; la model card cita un MacBook Pro M5 Max de 128 GB para las pruebas. No se mencionan GPU NVIDIA (A100, H100, RTX 4090) porque el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; la build 4-bit de 16,1 GB es la más viable en configuraciones de 32 GB o más.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (texto e imagen), `mlx_lm.server` y `mlx_vlm.server` con API compatible con OpenAI; la model card menciona LM Studio entre las etiquetas.
- Latencia y throughput: la model card reporta 12 minutos para 40 problemas de MATH-500 en 4-bit frente a 19 minutos del base, pero no ofrece tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-Concept-27B-MLX-bf16 | 27,36 B | no disponible | Apache-2.0 | Hugging Face (NetProjects) | Build bf16 de referencia, 54,7 GB |
| Qwen-Concept-27B-MLX-6bit | 27,36 B (cuantizado) | no disponible | Apache-2.0 | Hugging Face (NetProjects) | 22,8 GB, 98,6 % de mismo siguiente token, recomendada |
| Qwen-Concept-27B-MLX-4bit | 27,36 B (cuantizado) | no disponible | Apache-2.0 | Hugging Face (NetProjects) | 16,1 GB, 95,3 % de mismo siguiente token |
| Qwen3.8-27B 4-bit (mlx-community) | 27 B aprox. | no disponible | no disponible | Hugging Face (mlx-community) | Modelo base sin editar, usado como referencia en los benchmarks |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a las builds del mismo autor y al modelo base.

## Limitaciones y advertencias

- La edición de pesos está pensada para acortar el razonamiento; en tareas que requieran cadenas de pensamiento muy largas, el recorte podría reducir la profundidad del análisis, aunque los benchmarks publicados muestran mejor precisión final en MATH-500 nivel 5.
- El modelo base Qwen3.8-27B puede heredar sesgos de sus datos de entrenamiento; la model card no detalla evaluaciones de sesgo.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado métricas específicas de fidelidad factual.
- Idiomas soportados no documentados en la información disponible, lo que impide garantizar un rendimiento multilingüe uniforme.
- Longitud de contexto no indicada en la model card de esta conversión; conviene consultar la del modelo base antes de usarlo en tareas de contexto largo.
- La build bf16 requiere 54,7 GB de memoria, lo que la excluye de equipos con menos de 64 GB de memoria unificada; para esos casos existen las builds 4-bit, 6-bit y 8-bit.
- NetProjects no está afiliado a Concept Country ni a Alibaba Cloud; la licencia Apache-2.0 se mantiene, pero la responsabilidad sobre el comportamiento del modelo editado recae en el usuario.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a vLLM, TGI o llama.cpp sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-bf16
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Build 6-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-4bit
- Modelo base sin editar en MLX: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Paper de programación en espacio de pesos: https://concept.country/research/weight-space-programming
- Sitio del publicador: https://netprojects.com
