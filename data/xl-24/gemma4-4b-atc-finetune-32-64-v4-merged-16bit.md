# xl-24/gemma4-4b-atc-finetune-32-64-v4-merged-16bit

## Resumen

`xl-24/gemma4-4b-atc-finetune-32-64-v4-merged-16bit` es un ajuste fino (finetune) del modelo multimodal Gemma 4 E4B instructivo de Google, publicado por el usuario xl-24. Se trata de un modelo de tipo image-text-to-text, es decir, acepta entradas que combinan imagen y texto y genera texto como salida. El modelo base utilizado es la variante cuantizada en 4 bits de Unsloth (`unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`), sobre la que se aplicó un entrenamiento supervisado y posteriormente se fusionaron los pesos en precisión de 16 bits (de ahí el sufijo `merged-16bit`).

El nombre del repositorio sugiere un ajuste orientado a una tarea concreta (el sufijo `atc` podría corresponder a un dominio específico, no documentado en la model card) con configuraciones de entrenamiento 32/64 y versión v4. El modelo cuenta con aproximadamente 8.000 millones de parámetros totales (7.996.156.490 según los safetensors) y un tamaño de repositorio de 16 GB, coherente con pesos en 16 bits.

La relevancia de esta ficha es limitada: se trata de un modelo de nicho con muy poca tracción (22 descargas, 0 likes) y una model card mínima que no documenta el dataset, el proceso de entrenamiento ni los resultados. Resulta útil como ejemplo de flujo de trabajo Unsloth + TRL sobre Gemma 4, pero no como modelo de referencia para producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Gemma 4 E4B; detalles exactos no disponibles |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo publicado está en 16 bits (merged); el base era bnb-4bit; no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de Gemma 4 E4B, la familia de modelos abiertos de Google con capacidades multimodales (entrada de imagen y texto). La arquitectura concreta (número de capas, atención, posibles componentes MoE o híbridos) no se detalla en la información proporcionada; solo se confirma que es un transformer multimodal compatible con `transformers` y `text-generation-inference`.

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card, lo que sugiere un ajuste supervisado (SFT) con posible uso de LoRA/QLoRA sobre el modelo base cuantizado en 4 bits, seguido de una fusión de pesos a 16 bits. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio flujo de Unsloth.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), heredado de Gemma 4 E4B.
- Capacidad de razonamiento y respuesta a instrucciones propia del modelo base instructivo.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según los tags del modelo.
- Capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo puede recibir una imagen junto con una pregunta en inglés y devolver una descripción o respuesta, útil para demos rápidas de pipelines image-text-to-text.
- Experimentación con flujos Unsloth + TRL: sirve como ejemplo reproducible de cómo ajustar y fusionar un modelo Gemma 4 E4B para quienes investigan técnicas de entrenamiento eficiente.
- Clasificación o extracción de información a partir de imágenes en inglés: por ejemplo, lectura de capturas o documentos visuales con salida textual, siempre que se valide la calidad en el dominio concreto.
- Generación de descripciones de producto o contenido visual: para catálogos en inglés donde se necesite texto a partir de imágenes.
- Base para nuevos ajustes finos: al estar en 16 bits y con licencia Apache 2.0, puede reutilizarse como punto de partida para tareas específicas.
- Evaluación comparativa de finetunes: útil en investigación para contrastar el efecto del ajuste sobre el modelo base en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa de 18-24 GB según longitud de contexto y batch).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para 16 bits con margen limitado.
- Cabe en GPU de consumo: sí en RTX 4090 (24 GB) en 16 bits con contexto y batch moderados; en GPUs de 16 GB requeriría cuantización adicional no incluida en el repo.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI); compatible con endpoints según tags; vLLM, llama.cpp u Ollama no confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xl-24/gemma4-4b-atc-finetune-32-64-v4-merged-16bit | ~8B | no disponible | apache-2.0 | Hugging Face (22 descargas) |
| unsloth/gemma-4-E4B-it-unsloth-bnb-4bit (base) | ~8B | no disponible | apache-2.0 (según base) | Hugging Face |
| Gemma 4 E4B instructivo (original) | ~8B | no disponible | apache-2.0 (según familia) | Hugging Face / Google |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Model card mínima: no documenta dataset, hiperparámetros, evaluación ni dominio objetivo, lo que impide validar su calidad.
- Solo inglés: los tags limitan el idioma a `en`; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinación: inherente a los modelos generativos; sin evaluación publicada no puede cuantificarse.
- Sesgos: no documentados; hereda los posibles sesgos del modelo base y del dataset de ajuste no especificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Google (Gemma) por si imponen restricciones adicionales.
- Tracción muy baja (22 descargas, 0 likes): sin validación comunitaria; no recomendable para producción sin pruebas propias.
- El sufijo `atc` y las versiones 32/64/v4 no están explicados; el propósito real del finetune es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/xl-24/gemma4-4b-atc-finetune-32-64-v4-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
