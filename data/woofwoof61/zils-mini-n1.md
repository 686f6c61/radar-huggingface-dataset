# woofwoof61/zils-mini-n1

## Resumen

zils-mini-n1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B publicado por el usuario woofwoof61 en Hugging Face. Segun la model card, se trata de un "cuerpo d3-mini" destinado al "mini pool de la subred Zils 127", una descripcion que apunta a un modelo especializado dentro de un ecosistema de subredes (probablemente tipo Bittensor) y no a un modelo de proposito general. El repositorio tiene un tamano de 9,1 GB y contiene pesos en formato safetensors compatibles con la libreria transformers.

El modelo hereda la arquitectura y el tamano de su base: 4.539.265.536 parametros totales (aproximadamente 4,5 mil millones), lo que lo situa en la categoria de modelos densos de gama media. La informacion publicada es muy escasa: la model card apenas ocupa unas lineas y no detalla datos de entrenamiento, contexto, idiomas ni resultados de evaluacion. Esto limita enormemente cualquier evaluacion rigurosa y obliga a marcar la mayoria de especificaciones como "no disponible".

Su relevancia actual es limitada fuera del contexto especifico de la subred Zils: no registra descargas ni likes en el momento de la consulta, y la documentacion no permite verificar capacidades ni calidad. Se incluye esta ficha por completitud del catalogo, pero cualquier uso en produccion exigiria una evaluacion propia y una revision de la licencia y de las atribuciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.539.265.536 (4,5 mil millones, dato real de safetensors) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | transformers |
| Etiquetas del autor | zils, d3-mini, decision-model, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de que el modelo deriva de Qwen/Qwen3.5-4B y que se distribuye con pesos safetensors cargables mediante transformers. Al tratarse de un fine-tune sobre un modelo base de aproximadamente 4,5 mil millones de parametros, es razonable asumir una arquitectura transformer densa, pero el repositorio no confirma configuracion de capas, atencion, tokenizador ni ventana de contexto.

Tampoco se documentan los datos de entrenamiento: no hay numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. La model card solo indica que es un "cuerpo d3-mini para el mini pool de la subred Zils 127", lo que sugiere un entrenamiento orientado a una tarea o rol concreto dentro de esa subred, sin especificar cual. No se describe ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.).

## Capacidades

- Generacion de texto: capacidad heredada del modelo base, no verificada en este fine-tune.
- Razonamiento y matematicas: no documentado; depende de las capacidades de Qwen/Qwen3.5-4B, sin evaluacion publicada para este ajuste.
- Generacion de codigo: no documentado.
- Tool calling / function calling: la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia, pero no se detalla soporte de llamadas a herramientas.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Rol declarado: modelo de decision ("decision-model") dentro del mini pool de la subred Zils 127, segun las etiquetas del autor.

## Casos de uso

- Experimentacion dentro de la subred Zils 127: el modelo esta disenado explicitamente como cuerpo d3-mini para el mini pool de esa subred, por lo que su uso previsto es participar en ella como nodo de inferencia o decision. Es el unico escenario documentado por el autor.
- Evaluacion comparativa de fine-tunes sobre Qwen3.5-4B: al ser un ajuste de un base conocido, puede servir para estudiar como cambia el comportamiento tras el fine-tune, siempre con una evaluacion propia dado que no hay benchmarks.
- Prototipado local de modelos de 4,5B parametros: su tamano permite cargarlo en GPUs de consumo con cuantizacion, aunque el repositorio no incluye versiones GGUF y habria que generarlas.
- Pruebas de integracion con transformers y endpoints compatibles: la etiqueta "endpoints_compatible" permite probar despliegues estandar de Hugging Face sin adaptadores especificos.
- Investigacion sobre modelos de decision en subredes descentralizadas: util para quienes estudian mecanismos de consenso o seleccion de modelos en subredes tipo Bittensor.
- Base para nuevos fine-tunes: al estar bajo Apache-2.0 y derivar de Qwen3.5-4B, puede reutilizarse como punto de partida, revisando antes las atribuciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, y no se dispone de comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 3-4 GB de pesos (habria que generar los pesos cuantizados, ya que el repositorio solo incluye safetensors).
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion; RTX 4090, RTX 3090 o RTX 4080 para uso local en fp16; GPUs con 8 GB o mas para cuantizacion de 4-8 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM segun la cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), vLLM y TGI (previa conversion o carga de safetensors), llama.cpp/Ollama solo si se generan pesos GGUF, que no se distribuyen.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-n1 | 4,5B | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Fine-tune de Qwen3.5-4B para la subred Zils 127 |
| Qwen/Qwen3.5-4B (base) | ~4,5B | no disponible en esta ficha | segun el modelo base | Hugging Face | Modelo de origen; capacidades documentadas por su autor |
| Otros fine-tunes de Qwen3.5-4B | ~4,5B | variable | variable | Hugging Face | Alternativas de la misma familia; requieren evaluacion propia |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no describe datos de entrenamiento, contexto, idiomas ni evaluaciones, lo que impide validar su calidad.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no se pueden identificar sesgos especificos; heredara los del modelo base y los del corpus de fine-tune.
- Riesgo de alucinacion: no evaluado; en modelos de 4,5B sin alineacion documentada el riesgo suele ser apreciable.
- Limitaciones de contexto e idioma: no disponibles; no se puede confirmar la ventana de contexto efectiva ni el soporte multilingue.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones del modelo base Qwen/Qwen3.5-4B y revisar el archivo NOTICE mencionado en la model card.
- Uso previsto acotado: el autor lo presenta como cuerpo para una subred concreta; no hay evidencia de que sea adecuado como modelo generalista.
- Sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni reportes de uso que respalden su fiabilidad.
- Para produccion: se recomienda una evaluacion propia exhaustiva antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woofwoof61/zils-mini-n1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
