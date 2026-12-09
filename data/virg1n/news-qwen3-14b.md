# Virg1n/news-qwen3-14b

## Resumen

Virg1n/news-qwen3-14b es un adaptador PEFT (QLoRA) publicado por el usuario Virg1n sobre el modelo base Qwen/Qwen3-14B. Su proposito declarado es clasificar sitios web como noticias o no noticias a partir del dominio y extractos de la pagina de inicio. No se trata de un modelo de proposito general, sino de un ajuste fino orientado a una tarea binaria de clasificacion, distribuido como adaptador LoRA y no como pesos completos.

El repositorio ocupa aproximadamente 0,3 GB, coherente con un adaptador de bajo rango sobre un modelo de 14.000 millones de parametros. La model card es extremadamente escueta: unicamente indica la tarea y que el script de inferencia incluido aplica la calibracion y los umbrales seleccionados durante la validacion. No se documentan datos de entrenamiento, hiperparametros, resultados ni condiciones de uso.

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo de adaptacion eficiente de un LLM moderno a una tarea de clasificacion de dominio mediante QLoRA, y como caso practico de por que un adaptador sin model card detallada ni licencia explicita no deberia desplegarse en produccion sin una evaluacion propia. El modelo se publico el 9 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (QLoRA, LoRA de cuantizacion en 4 bits) sobre transformer decoder-only Qwen3-14B |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-14B con 14.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador; heredada del modelo base Qwen3-14B |
| Tipos de cuantizacion | Entrenamiento en QLoRA (4 bits); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con QLoRA sobre Qwen3-14B, un transformer decoder-only de la familia Qwen3. QLoRA congela los pesos del modelo base cuantizados a 4 bits e introduce matrices de bajo rango entrenables en las capas de atencion y proyeccion, lo que reduce drasticamente los requisitos de memoria del ajuste fino. El repositorio solo contiene los pesos del adaptador (unos 0,3 GB), de modo que la inferencia exige descargar y cargar Qwen3-14B y aplicar el adaptador encima.

La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el rango de LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. El unico detalle tecnico relevante es la mencion a una calibracion y unos umbrales seleccionados sobre el conjunto de validacion, lo que sugiere que el adaptador no se usa con un umbral fijo de 0,5 sino con un punto de corte ajustado para optimizar alguna metrica de clasificacion. El script de inferencia incluido en el repositorio aplica esa calibracion, por lo que cualquier reimplementacion deberia replicarla para obtener resultados comparables.

## Capacidades

- Clasificacion binaria de sitios web en las categorias noticias y no noticias, a partir del dominio y de extractos de la pagina de inicio.
- Aplicacion de calibracion y umbrales preajustados mediante el script de inferencia incluido.
- Ajuste eficiente sobre Qwen3-14B mediante QLoRA, lo que permite reentrenar o adaptar el adaptador con recursos modestos.
- Capacidades generativas y de razonamiento del modelo base Qwen3-14B teoricamente disponibles, aunque el adaptador esta especializado y puede degradar el comportamiento general.
- Soporte de tool calling y function calling: no documentado para el adaptador; disponible en el modelo base segun su model card original.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Modo thinking: no documentado para el adaptador.

## Casos de uso

- Filtrado de fuentes en un agregador de noticias: el adaptador clasifica dominios y paginas de inicio para decidir si un sitio se incorpora al corpus editorial, reduciendo la revision manual de candidatos.
- Curacion de un corpus de entrenamiento: al etiquetar automaticamente sitios como noticias o no noticias, permite construir un dataset de dominios periodisticos para tareas posteriores de extraccion o resumen.
- Moderacion de enlaces en comunidades: integrado en un pipeline previo a la publicacion de enlaces, marca dominios que no son fuentes informativas y ayuda a aplicar politicas de contenido.
- Analisis competitivo de medios: clasificar un listado de dominios permite medir la cuota de medios informativos frente a otro tipo de sitios en un nicho concreto.
- Enriquecimiento de un CRM o base de datos de medios: el adaptador anade una etiqueta booleana de medio informativo a cada dominio, util para segmentar campanas o contactos de prensa.
- Prototipado rapido de clasificadores de dominio: al ser un adaptador QLoRA ligero, sirve como base para experimentar con nuevas categorias o con calibraciones distintas sin reentrenar un modelo completo.
- Evaluacion de la calidad de fuentes en un motor de busqueda interno: priorizar resultados de dominios clasificados como noticias cuando la consulta lo requiera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,3 GB, pero requiere cargar Qwen3-14B. En precision completa (bf16) el modelo base necesita aproximadamente 28 GB de VRAM; en cuantizacion de 8 bits, unos 15 GB; en 4 bits, unos 8-9 GB, a los que se suman el adaptador y el contexto.
- GPU recomendadas: A100 40 GB u 80 GB, H100, L40S o RTX 6000 Ada para inferencia en bf16; RTX 4090 (24 GB) suficiente para 8 bits; RTX 3090 o RTX 4090 con cuantizacion 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion de 4 u 8 bits en GPUs de 16-24 GB; en bf16 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: transformers con peft para cargar el adaptador, vLLM o TGI con soporte de adaptadores LoRA, y llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware, la cuantizacion y la longitud de los extractos de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Virg1n/news-qwen3-14b | Adaptador sobre 14B | No disponible | Clasificacion noticias/no noticias | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-14B | 14B | Segun model card del base | Proposito general | Segun model card del base | Hugging Face |
| Clasificadores de dominio especializados (p. ej. basados en BERT) | 0,1-0,3B | 512 tokens tipicamente | Clasificacion de texto corto | Variable | Amplia |

La comparacion con clasificadores ligeros tipo BERT es relevante: para clasificar dominios y extractos cortos, un modelo de 14B con adaptador ofrece mas capacidad de razonamiento pero un coste de inferencia muy superior. No se dispone de datos de rendimiento del adaptador que permitan justificar esa eleccion.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al depender de Qwen3-14B hereda los sesgos del modelo base y los del dataset de entrenamiento, que no se describe.
- Riesgo de alucinacion: aunque la tarea es de clasificacion, el adaptador se apoya en un modelo generativo; una salida mal formateada o una etiqueta inventada es posible si no se restringe la decodificacion.
- La calibracion y los umbrales solo son validos para la distribucion de datos usada en validacion; su extrapolacion a otros dominios o idiomas no esta garantizada.
- No se especifica la licencia del adaptador, lo que impide determinar si el uso comercial esta permitido. La licencia del modelo base Qwen3-14B debe consultarse por separado.
- El repositorio no incluye informacion sobre idiomas soportados; la clasificacion de sitios en castellano no esta verificada.
- Ausencia total de benchmarks, metricas de validacion y documentacion del dataset: no hay evidencia publica de su calidad.
- Cero descargas y cero interacciones: no existe validacion por parte de la comunidad.
- Para produccion seria necesario fusionar el adaptador con el modelo base o desplegar ambos, lo que incrementa los requisitos de memoria frente a un clasificador dedicado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Virg1n/news-qwen3-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
