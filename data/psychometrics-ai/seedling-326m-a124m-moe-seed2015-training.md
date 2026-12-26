# psychometrics-ai/seedling-326m-a124m-moe-seed2015-training

## Resumen

`seedling-326m-a124m-moe-seed2015-training` es un modelo de generación de texto de la serie Seedling, publicado por la organización `psychometrics-ai` en Hugging Face. El nombre indica una arquitectura de mezcla de expertos (MoE) con 326 millones de parámetros totales y 124 millones de parámetros activos, entrenada con la semilla 2015. El repositorio declara la etiqueta `text-generation`, la librería `transformers` y el idioma inglés.

Se trata de un checkpoint de entrenamiento en curso: la model card del autor indica explícitamente que el modelo forma parte de la suite Seedling y que la documentación completa se añadirá cuando finalice el entrenamiento. En el momento de la consulta el repositorio acumula 0 descargas y 0 likes, con un tamaño de 4,0 GB, lo que sugiere pesos en precisión alta (probablemente FP32 o BF16/FP16 con artefactos de entrenamiento incluidos).

Su relevancia actual es limitada pero informativa: permite inspeccionar el diseño de un MoE pequeño con ratio de activación aproximado del 38 % (124M activos sobre 326M totales), un régimen interesante para experimentación en entornos con poca VRAM. No obstante, al no existir benchmarks ni model card técnica publicada, cualquier evaluación de calidad debe considerarse pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) según el nombre del modelo; detalles de capas, número de expertos y mecanismo de enrutamiento no disponibles |
| Parametros totales | 326M (según el nombre del modelo) |
| Parametros activos | 124M (según el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican pesos GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (`language: en`) |
| Licencia | MIT |
| Formato de pesos | Pesos de `transformers` en el repositorio (safetensors presumiblemente; no confirmado en la información disponible) |

## Arquitectura y entrenamiento

El identificador del modelo especifica una arquitectura MoE con 326M parámetros totales y 124M activos, lo que implica que aproximadamente el 38 % de los parámetros participan en cada paso de inferencia. No se dispone de información pública sobre el número de expertos, la estrategia de enrutamiento (top-1, top-k), la dimensionalidad de las capas, el número de capas ni el tipo de atención empleado.

Tampoco hay datos sobre el corpus de entrenamiento: no se indica el número de tokens procesados, la composición del dataset, si hubo fases de ajuste supervisado, RLHF o DPO, ni si se aplicaron técnicas como decodificación especulativa o atención lineal. La model card señala únicamente que el entrenamiento está en progreso y que la documentación se completará al finalizar. El sufijo `seed2015` sugiere una ejecución experimental repetible con semilla fija, probablemente orientada a estudios de escalado o de psicometría de modelos dentro de la suite Seedling.

## Capacidades

- Generación de texto en inglés, según la etiqueta `pipeline_tag: text-generation` y el campo `language: en`.
- Compatibilidad declarada con `transformers` y con la etiqueta `endpoints_compatible`, lo que permite servirlo mediante la infraestructura de endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponibles.

## Casos de uso

- Experimentación en investigación sobre MoE de escala reducida: el modelo permite estudiar el comportamiento de un MoE con 326M parámetros totales y 124M activos en un único dispositivo consumer, útil para reproducir curvas de escalado o comparar estrategias de enrutamiento.
- Evaluación de dinámicas de entrenamiento con semilla fija: el sufijo `seed2015` facilita comparar ejecuciones con distinta semilla para medir varianza de entrenamiento en arquitecturas MoE pequeñas.
- Pruebas de integración con `transformers`: al ser un checkpoint estándar de la librería, sirve para validar pipelines de carga, tokenización y generación antes de invertir en modelos mayores.
- Servicio de generación de texto en inglés de bajo coste para prototipos internos: 124M parámetros activos reducen el coste computacional por token frente a modelos densos de tamaño comparable en total.
- Base para ajuste fino (fine-tuning) en tareas de dominio con presupuesto de GPU limitado: el tamaño del checkpoint (4,0 GB en el repositorio) cabe en GPUs consumer de gama media-alta para adaptación con LoRA.
- Referencia negativa o línea base en estudios psicométricos de modelos: al no estar documentado ni evaluado, puede emplearse como control en comparativas de rendimiento dentro de la suite Seedling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio de 4,0 GB, los pesos en FP32 ocuparían aproximadamente 1,3 GB (326M × 4 bytes) y en BF16/FP16 unos 0,65 GB; el repositorio de 4,0 GB probablemente incluye además estados de entrenamiento u otros artefactos.
- GPU recomendadas: no disponibles en la documentación. Por tamaño de parámetros, cualquier GPU con 8 GB o más de VRAM debería poder cargar los pesos en precisión completa.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, aunque no hay confirmación oficial ni pruebas publicadas.
- Opciones de despliegue: `transformers` (confirmado por `library_name`), endpoints de Hugging Face (etiqueta `endpoints_compatible`). vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| seedling-326m-a124m-moe-seed2015-training | 326M | 124M | No disponible | MIT | Entrenamiento en curso, sin documentación |
| Alternativas MoE pequeñas de código abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para establecer comparativas cuantitativas con modelos de la misma categoría; el autor no publica benchmarks ni referencias a modelos comparables.

## Limitaciones y advertencias

- Checkpoint de entrenamiento en curso: la model card advierte de que el modelo no está finalizado y que la documentación se añadirá al terminar; los pesos actuales pueden ser incompletos o no representativos.
- Ausencia total de benchmarks: no existe ninguna evaluación pública de MMLU, HumanEval, GSM8K ni de calidad de generación, por lo que no se puede avalar su rendimiento.
- Riesgo de alucinación: desconocido, pero esperable en un modelo pequeño de 124M parámetros activos sin fases de alineación documentadas.
- Idioma: los metadatos limitan el modelo al inglés; no hay evidencia de capacidades multilingües.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Sin datos sobre sesgos: no se ha publicado ninguna evaluación de sesgo o toxicidad.
- Licencia MIT: permisiva para uso comercial, pero al tratarse de un checkpoint en entrenamiento conviene verificar la licencia definitiva y los términos del dataset de entrenamiento cuando se publique la model card completa.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2015-training
- Repositorio del autor en Hugging Face: https://huggingface.co/psychometrics-ai
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
