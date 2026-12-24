# nnumbers/Reflex-9B-B3

## Resumen

Reflex-9B-B3 es un adaptador LoRA (PEFT) publicado por el usuario nnumbers sobre el modelo base Qwen/Qwen3.5-9B, orientado a tareas de clasificación de texto y modelado de decisiones dentro de flujos de agentes y uso de herramientas. El repositorio pesa 0,2 GB, coherente con un adaptador de rango bajo en lugar de pesos completos, y se distribuye en formato safetensors con acceso restringido (gated) en Hugging Face.

El modelo se etiqueta como un "research-checkpoint" del proyecto Reflex, lo que sugiere que forma parte de un esfuerzo experimental de investigación más que de un lanzamiento de producto estable. Su licencia propia (nnumbers-open-model-license) y la ausencia de descargas o valoraciones en el momento de la consulta indican que se trata de un artefacto recién creado (24 de diciembre de 2026) y sin validación pública todavía.

Es relevante porque ejemplifica el patrón actual de especialización barata: reutilizar un modelo base de 9B con contexto amplio mediante un LoRA ligero para una función acotada (decidir acciones o clasificar entradas en agentes), reduciendo el coste de almacenamiento y entrenamiento. No obstante, la falta de benchmarks publicados obliga a evaluarlo antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-9B) con adaptador LoRA / PEFT |
| Parametros totales | Modelo base de 9B (aprox.) más adaptador LoRA; cifra exacta del adaptador no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no confirmada en la información) |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors; no se publican cuantizaciones GGUF) |
| Idiomas soportados | Ingles (en), español (es), portugues (pt) |
| Licencia | nnumbers-open-model-license (etiquetada como "other"; acceso restringido) |
| Formato de pesos | Safetensors (adaptador PEFT / LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre Qwen/Qwen3.5-9B, un transformer de aproximadamente 9 000 millones de parámetros. El repositorio se declara como librería `peft`, con etiquetas `lora`, `reflex`, `decision-model`, `agents` y `tool-use`, además de `text-classification` como pipeline. Esto sugiere que el adaptador se ha entrenado específicamente para producir decisiones o clasificaciones dentro de pipelines de agentes, en lugar de para generación general.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO u otro ajuste por preferencias, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El tamaño del repositorio (0,2 GB) es consistente con un adaptador de bajo rango en precisión estándar, no con los pesos completos del modelo base.

## Capacidades

- Clasificación de texto (pipeline declarado `text-classification`).
- Modelado de decisiones para agentes (`decision-model`), presumiblemente para seleccionar acciones o herramientas.
- Soporte declarado de uso de herramientas (`tool-use`) por etiquetado del autor, aunque sin documentación de API.
- Multilingüe en inglés, español y portugués.
- Capacidades de generación general heredadas del modelo base Qwen/Qwen3.5-9B, no verificadas en este checkpoint.
- No se documentan capacidades de visión, audio, modo "thinking" ni decodificación especulativa.

## Casos de uso

- Enrutamiento de consultas en un asistente: clasificar la entrada del usuario en categorías predefinidas (soporte, facturación, técnico) antes de despacharla a un agente especializado, aprovechando su naturaleza de `text-classification`.
- Planificación de acciones en agentes: seleccionar la siguiente herramienta disponible a partir del estado de la conversación, dado el etiquetado `decision-model` y `tool-use`.
- Filtrado de contenido multilingüe: puntuar o categorizar textos en inglés, español y portugués con un único adaptador sobre un modelo de 9B.
- Triage de tickets de soporte: asignar prioridad o departamento a cada ticket en un flujo automatizado que luego invoque agentes específicos.
- Investigación reproducible sobre adapters LoRA: el tag `research-checkpoint` lo hace útil como línea base en estudios comparativos de adaptadores sobre modelos de 9B.
- Clasificación de intención en pipelines de voz o chat: etiquetar la intención del turno antes de generar una respuesta con un modelo generativo mayor, separando la decisión de la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; al ser un adaptador LoRA sobre un base de 9B, los requisitos vienen determinados por el modelo base Qwen/Qwen3.5-9B (aproximadamente 18 GB en bf16/fp16, alrededor de 9-10 GB en cuantización de 8 bits y 5-6 GB en 4 bits, cifras orientativas habituales para un modelo denso de 9B, no aportadas por el autor).
- GPU recomendadas: no especificadas; un modelo de 9B en fp16 encaja en A100 40/80 GB, H100, L40S o A6000. En consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten inferencia en fp16 justo o en cuantización.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB sin cuantizar y en tarjetas de 12-16 GB con cuantización GGUF o 4/8 bits; no se publican versiones GGUF en el repositorio.
- Opciones de despliegue: vLLM, TGI o llama.cpp (vía conversión del base y fusión del adaptador), y despliegue de PEFT con `transformers`. No se documentan integraciones específicas como Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables del mismo autor ni benchmarks que permitan una comparación cuantitativa. La tabla siguiente recoge únicamente datos estructurales disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reflex-9B-B3 (adaptador sobre Qwen/Qwen3.5-9B) | Base 9B + LoRA | No disponible | No disponible | nnumbers-open-model-license | Gated en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible en la información | No disponible | No disponible en la información | Público en Hugging Face (según referencia del checkpoint) |
| Otros adaptadores LoRA de clasificación sobre Qwen 9B | Variable | Variable | No disponible | Variable | No determinado |

## Limitaciones y advertencias

- Sin benchmarks ni métricas publicadas: no debe asumirse calidad superior a la del modelo base ni a la de clasificadores específicos.
- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar, lo que condiciona la reproducibilidad y los flujos automáticos de descarga.
- Licencia "nnumbers-open-model-license" (etiqueta "other"): es necesario revisar los términos completos antes de uso comercial; no se garantiza permiso comercial explícito.
- Etiquetado como `research-checkpoint`: no se presenta como versión estable ni mantenida.
- Riesgo de alucinación: heredado del modelo base generativo de 9B, sin evaluación específica del adaptador.
- Cobertura idiomática limitada a inglés, español y portugués; otros idiomas no están declarados.
- Se desconoce la longitud de contexto efectiva tras el ajuste LoRA, por lo que no se recomienda asumir ventanas largas sin verificación.
- Ausencia de cuantizaciones GGUF o de formatos listos para llama.cpp/Ollama en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnumbers/Reflex-9B-B3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
