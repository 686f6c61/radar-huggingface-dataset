# psychometrics-ai/seedling-124m-llama-deep-seed2012-training

## Resumen

`seedling-124m-llama-deep-seed2012-training` es un checkpoint de un modelo de generacion de texto en ingles desarrollado por `psychometrics-ai`, integrado en la suite Seedling. Por el nombre del repositorio, se trata de una variante de 124 millones de parametros con arquitectura tipo Llama (decoder-only transformer) y un seed de entrenamiento concreto (2012), aunque esta informacion no se confirma en la model card.

El propio autor indica que el entrenamiento esta en curso y que la model card se completara cuando finalice, por lo que el repositorio contiene pesos parciales y no una version final. El modelo esta publicado con licencia MIT y es compatible con la libreria `transformers`, con el pipeline `text-generation` y orientado unicamente al idioma ingles.

Su relevancia es limitada fuera del contexto de investigacion experimental: sirve como checkpoint intermedio para seguimiento de entrenamiento, analisis de reproducibilidad por seed o pruebas de pipelines antes de disponer de la version final. No debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con certeza; por el nombre, tipo Llama (decoder-only transformer), sin confirmar en la model card |
| Parametros totales | 124 millones (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` segun la libreria `transformers` (sin detallar en la model card) |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de fases de alineado como RLHF o DPO. El nombre del repositorio sugiere un transformer decoder-only de 124 millones de parametros de la familia Llama, con un seed de entrenamiento identificado como "deep-seed2012", pero ninguno de estos datos esta confirmado en la documentacion oficial.

El autor indica explicitamente que el entrenamiento esta en curso y que la model card se completara al finalizar, por lo que no hay detalles sobre innovaciones tecnicas, decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`).
- Compatibilidad con `transformers` y endpoints, segun las etiquetas del repositorio.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes, vision o audio: no disponibles o no documentadas.
- No se documenta thinking mode ni capacidades multilingues.

## Casos de uso

- Seguimiento de entrenamiento en investigación: el checkpoint permite analizar la evolucion de la perdida, la perplejidad y la calidad de generacion entre pasos intermedios, siendo util para validar que la curva de entrenamiento se comporta segun lo esperado.
- Reproducibilidad por seed: al llevar el seed en el nombre, sirve para comparar experimentos con identica configuracion y distinto seed, algo habitual en estudios de estabilidad de entrenamiento de LLM.
- Pruebas de pipelines de inferencia en `transformers`: con 124 millones de parametros permite validar scripts de carga, generacion y despliegue con bajo coste de recursos.
- Prototipado de sistemas RAG o chat en ingles de baja complejidad: valido para pruebas internas de integracion, aunque no se recomienda para uso real mientras el entrenamiento no finalice.
- Generacion de texto en entornos de investigacion linguistica: util como linea base (baseline) de 124 millones de parametros para comparar con otros modelos pequenos de la suite Seedling.
- Evaluacion de sesgos y comportamientos en checkpoints intermedios: permite estudiar si los usos problematicos aparecen antes o despues de fases concretas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en punto flotante (fp32): aproximadamente 0,5 GB (124 M x 4 bytes) mas overhead de activaciones y KV cache.
- En fp16/bf16: en torno a 0,25-0,3 GB de pesos.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: `transformers` (confirmado); otras como vLLM, llama.cpp u Ollama dependen de la disponibilidad de pesos convertidos, no confirmada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| seedling-124m-llama-deep-seed2012-training | 124 M (segun nombre) | No disponible | MIT | En entrenamiento |
| GPT-2 (base) | 124 M | 1024 tokens | MIT | Completado |
| Llama-3.2-1B | 1,2 B | 128 K tokens | Llama 3.2 Community License | Completado |
| SmolLM-135M | 135 M | 2048 tokens | Apache 2.0 | Completado |

La comparacion con GPT-2 124M y SmolLM-135M se realiza a modo de referencia por tamano; no hay datos disponibles de este checkpoint que permitan comparar rendimiento.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento no ha finalizado, por lo que la calidad de generacion puede ser baja o inestable.
- Sin model card completa: se desconocen la arquitectura exacta, el dataset, la longitud de contexto y las fases de alineado.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no evaluado y probablemente alto en un modelo de este tamano sin informacion de fine-tuning.
- Sesgos: no documentados; al no conocer la composicion del dataset, no se pueden anticipar sesgos.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero la ausencia de documentacion sobre el origen de los datos impide valorar implicaciones sobre derechos de entrenamiento.
- No recomendado para produccion en su estado actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2012-training
- Otros enlaces (paper, blog, repositorio del autor, demo): no disponibles en la informacion proporcionada.
