# WhirlwindAI/MetaNova1.5-10M

## Resumen

MetaNova1.5-10M es un modelo de lenguaje de muy pequeno tamano (9.468.832 parametros segun los metadatos del Hub) publicado por WhirlwindAI bajo licencia Apache 2.0. Se distribuye en formato safetensors con codigo personalizado (`custom_code`), lo que implica que su carga requiere confiar en la implementacion remota del autor o disponer del codigo de modelado correspondiente. La model card publicada no incluye descripcion tecnica, datos de entrenamiento ni resultados de evaluacion.

Por su escala (del orden de 10 millones de parametros), el modelo se situa en la categoria de modelos experimentales o de juguete, muy por debajo de los LLM de produccion actuales. No hay informacion publicada sobre arquitectura, ventana de contexto, tokenizador, idiomas soportados ni proceso de entrenamiento, por lo que cualquier evaluacion de capacidades debe realizarse empiricamente tras descargar los pesos.

Su relevancia es limitada fuera de contextos de investigacion sobre modelos ultrapequenos, pruebas de pipelines de inferencia o experimentos educativos. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, aunque la ausencia de documentacion tecnica supone un riesgo relevante para cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `metanova1_5_10m`, requiere `custom_code`) |
| Parametros totales | 9.468.832 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La etiqueta de arquitectura `metanova1_5_10m` y la presencia de `custom_code` indican que el modelo utiliza una implementacion de modelado propia del autor, no una clase estandar de Transformers. No hay datos sobre tipo de bloque (transformer, SSM, hibrido u otro), atencion, tokenizador ni configuracion de capas.

Tampoco se dispone de informacion sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) o cualquier innovacion tecnica destacable. El repositorio ocupa 0.0 GB segun el Hub, coherente con un modelo de ~9,5 M de parametros en precision de 16 o 32 bits (entre ~19 MB y ~38 MB de pesos, mas ficheros de configuracion).

## Capacidades

- Generacion de texto: no disponible; no hay documentacion que confirme capacidades de generacion coherente.
- Razonamiento, codigo y matematicas: no disponible.
- Vision o audio: no disponible; no hay indicios de modalidades adicionales.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Experimentacion educativa sobre modelos ultrapequenos: el modelo puede servir para ilustrar el ciclo completo de carga de un checkpoint safetensors con codigo personalizado, inspeccion de pesos y ejecucion de inferencia en un entorno de laboratorio.
- Pruebas de pipelines de despliegue: util para validar integraciones con servidores de inferencia (por ejemplo, carga de `custom_code` en entornos aislados) antes de pasar a modelos de mayor tamano.
- Investigacion sobre escalado y capacidad: como punto de referencia de ~10 M de parametros para estudiar el comportamiento de modelos por debajo del regimen de "emergencia" de capacidades.
- Generacion de texto de dominio muy restringido: si el autor hubiera especializado el modelo en una tarea concreta (no documentada), podria emplearse en completado de plantillas o clasificacion simple, siempre que se valide empiricamente.
- Benchmarking de cuantizacion y rendimiento en CPU: por su tamano, permite medir latencia y throughput en hardware muy modesto (Raspberry Pi, moviles, CPUs sin GPU) y comparar tecnicas de cuantizacion.
- Filtrado o scoring ligero en pipelines: potencial uso como modelo auxiliar de bajo coste para tareas de puntuacion o enrutamiento, sujeto a validacion previa de su calidad real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por el numero de parametros (9.468.832), en FP32 los pesos ocupan aproximadamente 38 MB; en FP16/BF16, unos 19 MB; en cuantizacion de 8 bits, unos 9,5 MB; en 4 bits, unos 5 MB. A esto hay que sumar el overhead de activaciones y del runtime, no cuantificado.
- GPU recomendadas: no hay requisitos publicados. Cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) o incluso una GPU integrada es mas que suficiente en terminos de memoria; el cuello de botella sera el runtime, no la VRAM.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con unos pocos cientos de MB libres, y tambien en CPU.
- Opciones de despliegue: no documentadas. Al requerir `custom_code`, no es directamente compatible con llama.cpp, Ollama o vLLM sin adaptacion; la via natural es `transformers` con `trust_remote_code=True` en un entorno aislado.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No hay datos publicados de rendimiento para MetaNova1.5-10M, por lo que la comparativa se limita a caracteristicas estructurales frente a otros modelos ultrapequenos de la misma escala aproximada.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MetaNova1.5-10M (WhirlwindAI) | 9,47 M | no disponible | Apache 2.0 | safetensors + custom_code | Sin documentacion tecnica |
| SmolLM2-135M (HuggingFace) | 135 M | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Modelo pequeno ampliamente documentado y evaluado |
| Qwen2.5-0.5B (Alibaba) | ~494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Referencia de la gama sub-1B con soporte multilingue |
| TinyStories-33M (Eldan y Li) | ~33 M | no disponible | no disponible | safetensors | Modelo experimental para texto narrativo simple |

La comparativa cuantitativa de calidad no es posible sin benchmarks publicados; los modelos de referencia de la tabla tienen evaluaciones y documentacion que MetaNova1.5-10M no ofrece.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe arquitectura, datos de entrenamiento, tokenizador ni evaluaciones, lo que impide estimar su calidad o su comportamiento.
- Riesgo elevado de alucinacion y de generacion incoherente: con ~9,5 M de parametros, es esperable un rendimiento muy limitado en generacion de texto abierto, aunque no se ha medido.
- Contexto e idiomas desconocidos: no hay informacion sobre la ventana de contexto ni sobre los idiomas cubiertos.
- Dependencia de `custom_code`: la carga requiere ejecutar codigo remoto del autor (`trust_remote_code=True`), lo que implica un riesgo de seguridad que debe mitigarse en entornos aislados y con revision previa del codigo.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de cambios; no se identifican restricciones adicionales en la informacion disponible.
- Sin garantias de produccion: no se recomienda su uso en aplicaciones reales sin una evaluacion empirica exhaustiva previa.
- Repositorio con pocas senales de actividad: 209 descargas y 2 likes en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/WhirlwindAI/MetaNova1.5-10M
- No se han encontrado en la informacion disponible otros enlaces (paper, blog, repositorio de codigo o demo).
