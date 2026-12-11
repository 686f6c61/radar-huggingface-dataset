# RobinsonLabs/Qwen3.5-122B-A10B-abliterated-GGUF

## Resumen

RobinsonLabs/Qwen3.5-122B-A10B-abliterated-GGUF es una distribucion en formato GGUF del modelo Qwen3.5-122B-A10B de Alibaba Qwen, sometida a un proceso de "abliteration" (eliminacion o atenuacion de las capas de rechazo aprendidas durante el ajuste por preferencias) y publicada por el colectivo Robinson Labs. El modelo base es un transformer de tipo Mixture of Experts con 124.635.206.144 parametros totales, lo que lo situa en la categoria de modelos densos-equivalentes de gran escala dentro del ecosistema Qwen 3.5.

La relevancia de esta ficha es principalmente documental: la model card original ha sido retirada. Robinson Labs anuncio en septiembre de 2026 la retirada del modelo tras una revision interna, elimino los pesos del repositorio y desaconseja expresamente el uso de cualquier copia descargada previamente. El repositorio conserva un tamano de 976,5 GB, coherente con un conjunto de cuantizaciones GGUF de un modelo de ~122B parametros, pero no debe asumirse que los ficheros sigan siendo accesibles o integros.

Por tanto, cualquier evaluacion tecnica de capacidades, calidad o seguridad debe realizarse sobre el modelo base Qwen/Qwen3.5-122B-A10B, no sobre esta distribucion, cuya integridad y procedencia ya no estan garantizadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (derivada de Qwen3.5-122B-A10B) |
| Parametros totales | 124.635.206.144 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples variantes; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-122B-A10B emplea una arquitectura transformer con mezcla de expertos, segun se deduce de la nomenclatura "A10B" (aproximadamente 10B parametros activos por token) y del recuento total de 124,6B parametros. No se dispone de informacion verificable en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, las fases de RLHF/DPO ni innovaciones concretas de atencion o decodificacion.

El proceso de abliteration aplicado por Robinson Labs consiste en identificar las direcciones de activacion asociadas al rechazo de peticiones y proyectarlas fuera de la matriz de pesos, de modo que el modelo deja de rehusar tareas que el modelo original rechazaria. Esta intervencion se realiza tipicamente sobre los pesos ya entrenados, sin reentrenamiento adicional, y suele degradar ligeramente la coherencia y la calibracion del modelo. No se documentan en la informacion disponible ni la metodologia exacta ni el conjunto de evaluacion usado para validar la abliteration.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredadas del modelo base Qwen3.5.
- Procesamiento de codigo y matematicas, presumiblemente con soporte de modo de razonamiento extendido, aunque no confirmado en la documentacion disponible.
- Reduccion de rechazos: la abliteration elimina total o parcialmente las negativas del modelo ante peticiones que el modelo base rechazaria.
- Soporte de tool calling y function calling: no confirmado para esta distribucion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de como la abliteration altera el comportamiento de rechazo de un LLM de gran escala, permitiendo medir la degradacion de utilidad y el aumento de respuestas daninas en un entorno controlado.
- Analisis de robustez de filtros: evaluar si los sistemas de moderacion externos detectan contenido que el modelo abliterado genera y el original rechazaria.
- Reproduccion de experimentos academicos: comparar las distribuciones de salida entre el modelo base y la variante abliterada sobre un mismo prompt set, siempre que se disponga de copias verificadas de los pesos.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones GGUF permiten ejecutar el modelo en hardware con memoria unificada o multiples GPU, aunque el tamano de ~122B parametros exige infraestructura de gama alta.
- Evaluacion comparativa de cuantizaciones: estudiar la perdida de calidad entre niveles de cuantizacion GGUF en un MoE de gran escala.
- No recomendado para produccion: dada la retirada del modelo y la ausencia de garantias de integridad, no es un candidato adecuado para sistemas en produccion, atencion al cliente ni pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de ~122B parametros requiere aproximadamente 245 GB en FP16, 122 GB en cuantizacion de 8 bits y entre 65 y 75 GB en cuantizaciones de 4 bits, sin contar overhead de contexto y cache KV.
- GPU recomendadas: para cuantizaciones de 4 bits, 2x A100 80GB o 1x H100 80GB puede ser insuficiente segun el contexto; para 8 bits o superiores se requieren 4x A100 80GB o 8x H100.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en configuraciones de 2x RTX 4090; seria necesario un sistema multi-GPU con al menos 4 unidades de 24 GB para cuantizaciones agresivas, con rendimiento muy limitado.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tamano sin conversion a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RobinsonLabs/Qwen3.5-122B-A10B-abliterated-GGUF | 124,6B | no disponible | Apache 2.0 | Retirado (pesos eliminados) |
| Qwen/Qwen3.5-122B-A10B (base) | 124,6B | no disponible | Apache 2.0 | Disponible en Hugging Face |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | Apache 2.0 | Depende del autor |

La comparativa relevante es contra el modelo base, que conserva las capas de rechazo, mantiene la integridad de los pesos y sigue disponible. Cualquier comparacion de rendimiento entre ambos requeriria ejecutar benchmarks sobre copias verificadas, algo que la retirada del repositorio dificulta.

## Limitaciones y advertencias

- Modelo retirado: Robinson Labs elimino los pesos del repositorio en septiembre de 2026 y desaconseja el uso de copias descargadas previamente. No hay garantia de integridad ni de soporte.
- La abliteration degrada la alineacion: el modelo puede generar contenido que el original rechazaria, con mayor riesgo de sesgos, toxicidad y respuestas daninas.
- Riesgo de alucinacion incrementado: la intervencion sobre los pesos puede afectar a la calibracion y la coherencia, especialmente en tareas de razonamiento largo.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero la retirada del modelo y la falta de soporte hacen desaconsejable su uso en produccion.
- Idiomas y contexto no documentados: no es posible planificar el despliegue sin conocer la ventana de contexto real ni la cobertura linguistica.
- Ausencia de benchmarks: no hay datos publicados que permitan comparar su calidad frente al modelo base ni frente a alternativas.
- Trazabilidad: al no existir pesos oficiales, no se puede verificar que las copias en circulacion correspondan a la publicacion original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RobinsonLabs/Qwen3.5-122B-A10B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Organizacion Robinson Labs: https://huggingface.co/RobinsonLabs
