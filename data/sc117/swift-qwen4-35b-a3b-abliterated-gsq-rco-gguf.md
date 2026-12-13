# SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una cuantización en formato GGUF publicada por el usuario SC117 en Hugging Face. Por el nombre se deduce que deriva de un modelo Qwen de cuarta generación con arquitectura Mixture of Experts (MoE) de 35B parámetros totales y 3B parámetros activos, sometido a un proceso de "abliteration" (eliminación o atenuación de los mecanismos de rechazo del modelo) y posteriormente cuantizado con un esquema identificado como GSQ-RCO.

La ficha se basa exclusivamente en los metadatos disponibles del repositorio. No se ha publicado información sobre la arquitectura exacta, el proceso de entrenamiento, los datos utilizados ni los resultados de evaluación. El repositorio no registra descargas y cuenta con 4 likes en el momento de la consulta.

Se trata, por tanto, de una publicación de la comunidad sin model card sustantiva, sin licencia declarada y sin idiomas especificados, lo que limita considerablemente cualquier evaluación rigurosa. Cualquier uso en producción debería ir precedido de una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre: 35B totales, 3B activos); no confirmada en la model card |
| Parametros totales | 35B (inferido del nombre) |
| Parametros activos | 3B (inferido del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con esquema GSQ-RCO (sin detalle de bits por tensor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de lo que sugiere el nombre del repositorio: un modelo base Qwen de cuarta generación con configuración MoE de 35B parámetros totales y 3B activos. No se especifica el número de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composición del dataset de entrenamiento.

El sufijo "abliterated" indica que se ha aplicado una técnica de abliteration, habitualmente consistente en identificar y neutralizar direcciones en el espacio de activaciones asociadas a comportamientos de rechazo, con el objetivo de reducir las negativas del modelo ante ciertas peticiones. El proceso exacto, su alcance y el impacto sobre capacidades no están documentados. El sufijo "GSQ-RCO" corresponde a un esquema de cuantización no descrito en la información disponible, y no se detalla si hubo fases de RLHF, DPO o ajuste fino adicional.

## Capacidades

- Generación de texto y razonamiento: capacidades esperables de un modelo Qwen de 35B, aunque no verificadas en este repositorio.
- Código y matemáticas: presumibles por la familia de origen, sin datos de evaluación publicados.
- Tool calling / function calling: no confirmado; depende del modelo base y de si la cuantización preserva las plantillas de chat.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Comportamiento "abliterated": se espera una reducción de rechazos ante peticiones que el modelo base rechazaría, sin documentación sobre el alcance real.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación en investigación sobre alineación y abliteration: el modelo permite estudiar cómo varía la tasa de rechazo y la calidad de respuesta tras neutralizar direcciones de rechazo, comparándolo con el modelo base.
- Evaluación de esquemas de cuantización GGUF: útil para medir la degradación de un modelo MoE de 35B al aplicar el esquema GSQ-RCO, comparando perplejidad y calidad frente a otras cuantizaciones.
- Despliegue local en hardware de gama alta: al ser MoE con 3B activos, la inferencia puede ser relativamente rápida en CPU/GPU con suficiente memoria para los 35B totales, adecuado para prototipos en estaciones de trabajo.
- Generación de texto creativo sin restricciones de contenido: escenarios donde se requiere menor tasa de negativas, siempre con revisión humana y cumplimiento normativo.
- Investigación sobre seguridad de modelos: análisis de qué salvaguardas se pierden con la abliteration y cómo afecta a la fiabilidad en dominios sensibles.
- Pruebas de pipelines de inferencia (llama.cpp, Ollama, vLLM con soporte GGUF): validación de compatibilidad y rendimiento de un MoE cuantizado en distintos motores.
- Fine-tuning posterior sobre el modelo cuantizado: no recomendable en GGUF; requeriría los pesos originales, no disponibles en este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para 35B parámetros en GGUF, aproximadamente 20-24 GB en cuantización de 4 bits, 14-18 GB en 3 bits y 10-12 GB en 2 bits (estimaciones orientativas; el esquema GSQ-RCO no detalla bits por tensor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para cuantizaciones de 4 bits o inferiores.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones de 4 bits o menos; en GPUs de 16 GB solo con cuantizaciones muy agresivas y posible offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y motores con soporte GGUF; vLLM requiere pesos en safetensors, no incluidos aquí.
- Latencia y throughput: no disponibles; al tener solo 3B parámetros activos, el throughput debería ser superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF en HF |
| Qwen3-30B-A3B (referencia de familia) | 30B totales / 3B activos | 128K (según versión) | Apache 2.0 (según versión) | Pesos oficiales en HF |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | Pesos oficiales y GGUF |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 32K | MIT (según versión) | Pesos oficiales en HF |

La comparación con Qwen3-30B-A3B es la más pertinente por familia y configuración MoE, pero los datos de licencia y contexto del modelo aquí descrito no están confirmados. No hay información que permita comparar rendimiento.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre arquitectura, entrenamiento, evaluación ni uso previsto.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución; verificar con el autor antes de cualquier despliegue.
- La abliteration elimina o atenúa salvaguardas: aumenta el riesgo de generar contenido dañino, ilegal o sesgado sin filtros.
- Riesgo de alucinación: no cuantificado; sin benchmarks no hay evidencia de fiabilidad.
- Idiomas y contexto desconocidos: no se puede asumir soporte multilingüe ni ventanas largas.
- Esquema de cuantización GSQ-RCO no documentado: posible degradación de calidad no medida.
- Repositorio sin descargas ni validación de la comunidad: fiabilidad del artefacto no verificada.
- Sin pesos originales en safetensors: no apto para fine-tuning directo.
- Fecha de creación futura en los metadatos (2026-12-13): posible inconsistencia del repositorio que conviene contrastar.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
