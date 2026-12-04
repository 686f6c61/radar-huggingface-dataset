# OussamaAhmia/Arbitre-E2B

## Resumen

Arbitre-E2B es un modelo de decisión genérico desarrollado por Oussama Ahmia (con la colaboración de Pierre-François Marteau y Nicolas Béchet en el artículo asociado). Su función es recibir un estado (cualquier texto), una pregunta y una lista de opciones, y devolver una probabilidad por cada opción en un único forward pass. No es un modelo generativo al uso: se trata de un clasificador de elección múltiple construido sobre Gemma 4 E2B-it.

Técnicamente es un adaptador LoRA sobre el modelo base google/gemma-4-E2B-it cuantizado en 4 bits NF4, al que se añade una cabeza pointer (pointer head) entrenada sobre el dataset inglés OpenJevData-140k. El repositorio contiene únicamente los pesos del adaptador y la cabeza, no los pesos completos del modelo base.

Su relevancia radica en el enfoque: convertir un LLM instruct en un motor de decisión probabilístico reutilizable para tareas de clasificación y elección entre alternativas, con aplicación demostrada en la asignación zero-shot de divisiones CPV a anuncios de contratación pública. La versión especializada en ese dominio es Arbitre-E2B-CPV.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4 E2B-it) con adaptador LoRA y cabeza pointer |
| Parámetros totales | no disponible (depende del modelo base; el repo solo contiene el adaptador) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit NF4 (modelo base); adaptador en safetensors y cabeza en .pth |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter_model.safetensors, adapter_config.json, pointer_head.pth, train_e2b_openjev_full.yaml |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B-it, un transformer decoder, cuantizado en 4 bits NF4 para la inferencia. Sobre él se aplica un adaptador LoRA que modifica únicamente la parte de texto del modelo, y se añade una cabeza pointer que transforma las representaciones internas en una distribución de probabilidad sobre las opciones proporcionadas. La decisión se emite en un solo forward pass, sin generación autoregresiva.

El entrenamiento se realizó sobre shenjunhao/OpenJevData-140k, un dataset en inglés de 140 000 ejemplos. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá del esquema pointer head más LoRA sobre un modelo cuantizado.

## Capacidades

- Clasificación por elección múltiple: devuelve una probabilidad por opción en un único forward pass.
- Decisión genérica sobre texto libre: acepta cualquier estado textual, pregunta y conjunto de opciones.
- Aplicación zero-shot a dominios concretos, como la asignación de divisiones CPV en contratación pública.
- Modelo de decisión probabilístico, apto para integrarse en pipelines de clasificación.
- Soporte multilingüe: no disponible (entrenado y declarado solo para inglés).
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Clasificación de anuncios de contratación pública: asignar divisiones CPV a licitaciones usando el modelo zero-shot o la variante Arbitre-E2B-CPV, aprovechando que la salida es una probabilidad por categoría.
- Enrutamiento de tickets de soporte: dado el texto de una incidencia y una lista de categorías, obtener la probabilidad de cada una para derivar el ticket al equipo adecuado.
- Etiquetado de documentos en pipelines de datos: clasificar grandes volúmenes de texto en categorías predefinidas con una sola pasada por documento, lo que reduce coste frente a la generación autoregresiva.
- Moderación de contenido por categorías: evaluar la probabilidad de que un texto pertenezca a clases de riesgo predefinidas.
- Clasificación de intenciones en asistentes conversacionales: usar la distribución de probabilidad sobre intenciones candidatas para decidir la siguiente acción del sistema.
- Investigación en modelos de decisión: servir de base para experimentos de clasificación multietiqueta y multilingüe, tal como se describe en el artículo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al partir de Gemma 4 E2B-it en 4-bit NF4, el consumo será el del modelo base cuantizado más el adaptador y la cabeza pointer.
- GPU recomendadas: se requiere GPU CUDA según el repositorio de código (github.com/oussamaahmia/EGC2027).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: carga mediante el código del repositorio (load_trained y decide) con la configuración train_e2b_openjev_full.yaml; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arbitre-E2B | Clasificador de decisión (LoRA + pointer head sobre Gemma 4 E2B-it) | no disponible | no disponible | Apache 2.0 | Hugging Face (adaptador) |
| Arbitre-E2B-CPV | Variante especializada en CPV del mismo esquema | no disponible | no disponible | no disponible | Hugging Face |
| Gemma 4 E2B-it | LLM generativo base | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado y declarado únicamente para inglés; su comportamiento en otros idiomas no está garantizado.
- No es un modelo generativo: no produce texto libre, solo probabilidades sobre las opciones dadas.
- El repositorio no incluye los pesos del modelo base; es necesario descargar google/gemma-4-E2B-it y cargar el adaptador y la cabeza pointer con la configuración de entrenamiento.
- Requiere GPU CUDA para su ejecución según la documentación del autor.
- Riesgo de sesgos y alucinación: no documentado en la información disponible, pero aplicable al heredar el modelo base.
- La licencia del adaptador es Apache 2.0, pero OpenJevData-140k es MIT y algunos de los datasets que adapta mantienen sus propias licencias (por ejemplo, LogiQA 2.0 es CC-BY-NC-SA-4.0), lo que puede afectar a usos comerciales derivados de esos datos.
- El artículo asociado está pendiente de publicación (EGC 2027), por lo que la validación académica aún no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OussamaAhmia/Arbitre-E2B
- Variante CPV: https://huggingface.co/oussamaahmia/Arbitre-E2B-CPV
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset: https://huggingface.co/datasets/shenjunhao/OpenJevData-140k
- Código: https://github.com/oussamaahmia/EGC2027
- Artículo (pendiente, EGC 2027): enlace por añadir
