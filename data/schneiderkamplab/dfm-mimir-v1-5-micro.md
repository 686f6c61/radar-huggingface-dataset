# schneiderkamplab/DFM-Mimir-v1.5-Micro

## Resumen

DFM-Mimir-v1.5-Micro es un modelo de lenguaje de tipo decoder-only publicado por schneiderkamplab bajo la arquitectura Mimir2ForCausalLM. Con 311.428.096 parametros totales, se posiciona en la categoria de modelos "micro" orientados a generacion de texto y conversacion. El checkpoint final fue entrenado durante tres epochs sobre la mezcla DFM15 danes-ingles, alcanzando el paso de optimizador 1.139.963, y la exportacion de inferencia utiliza pesos promediados por media movil exponencial (EMA).

El modelo emplea un tokenizer de 65.536 entradas y se distribuye en formato safetensors compatible con la libreria transformers, lo que facilita su integracion en pipelines estandar de Hugging Face. Su tamano reducido lo hace candidato a despliegues en hardware modesto, aunque la informacion publica disponible es muy limitada: no se detallan la licencia, los idiomas oficialmente soportados ni resultados de evaluacion.

La relevancia de esta ficha radica en documentar de forma rigurosa lo poco que se sabe y senalar explicitamente los vacios de informacion, de modo que desarrolladores e investigadores puedan decidir con criterio si merece la pena evaluar el modelo en sus propios entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mimir2ForCausalLM (decoder-only, transformers) |
| Parametros totales | 311.428.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible oficialmente; el entrenamiento uso una mezcla danes-ingles (DFM15) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tokenizer | 65.536 entradas |
| Pasos de optimizador | 1.139.963 |
| Epochs de entrenamiento | 3 |
| Pesos de inferencia | media movil exponencial (EMA) |
| Tamano del repo | 13,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only identificada como Mimir2ForCausalLM, implementada sobre la libreria transformers. No se especifican en la informacion disponible detalles sobre el numero de capas, dimensiones ocultas, mecanismos de atencion (por ejemplo, atencion lineal o decodificacion especulativa) ni sobre posibles innovaciones arquitectonicas adicionales.

El entrenamiento se realizo durante tres epochs sobre la mezcla DFM15 danes-ingles, con un total de 1.139.963 pasos de optimizador. La exportacion de inferencia emplea pesos EMA, una tecnica habitual para estabilizar la calidad del modelo final. No se documentan en la informacion proporcionada el volumen total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto autoregresiva en el marco de transformers.
- Orientacion conversacional segun los tags del repositorio (conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad multilingue potencial limitada a danes e ingles por la mezcla de entrenamiento; no confirmada oficialmente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo thinking: no disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: con 311 millones de parametros, el modelo puede ejecutarse en entornos de desarrollo sin GPU dedicada, lo que permite iterar sobre prompts y flujos conversacionales antes de escalar a modelos mayores.
- Experimentacion academica en PLN danes e ingles: la mezcla DFM15 lo hace adecuado como linea base para investigacion sobre modelos pequenos en estos idiomas, siempre que se valide su calidad con evaluaciones propias.
- Generacion de texto en aplicaciones de bajo coste: su tamano permite desplegarlo en CPU o GPU de gama de entrada para tareas de completado de texto no criticas.
- Filtrado y clasificacion de texto mediante generacion condicionada: puede emplearse en pipelines de preprocesado donde se requiera un modelo ligero que genere etiquetas o resumenes breves.
- Educacion y demostraciones: util como ejemplo didactico de un modelo decoder-only con tokenizer de 65.536 entradas y pesos EMA para ilustrar el ciclo completo de entrenamiento y exportacion.
- Evaluacion comparativa de tokenizers y arquitecturas: su configuracion concreta permite estudiar el impacto del vocabulario y del promediado EMA en modelos de escala micro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 311 millones de parametros en fp16, aproximadamente 0,62 GB solo para pesos; en fp32, unos 1,25 GB. El repo ocupa 13,1 GB, lo que sugiere que puede contener multiples ficheros o pesos en mayor precision, por lo que conviene revisar los ficheros antes de desplegar.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para fp16; una RTX 3060, RTX 4060 o superior ofrece margen holgado.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM, TGI o llama.cpp si se generan conversiones, aunque no se publican artefactos para estas herramientas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DFM-Mimir-v1.5-Micro | 311 M | no disponible | no disponible | Hugging Face (transformers) |
| Modelos micro de referencia (p. ej., GPT-2 small, 124 M) | 124 M | 1.024 tokens | MIT | Amplia |
| Modelos pequenos multilingues (p. ej., familia Qwen2.5-0.5B) | 500 M | 32.768 tokens | Apache 2.0 | Amplia |

No se dispone de datos de rendimiento del modelo que permitan una comparacion cuantitativa con alternativas. La comparativa anterior es orientativa por escala y disponibilidad, no por resultados medidos.

## Limitaciones y advertencias

- Informacion publica muy escasa: no se documentan licencia, idiomas oficiales, contexto maximo ni datos de evaluacion.
- Riesgo de alucinacion inherente a modelos generativos de este tamano, agravado por la ausencia de benchmarks publicados.
- Sesgos potenciales derivados de la mezcla DFM15 danes-ingles, no evaluados ni documentados.
- Limitacion idiomatica probable a danes e ingles; el rendimiento en castellano no esta verificado.
- Restricciones de licencia para uso comercial desconocidas: es imprescindible contactar con el autor antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- El tamano del repo (13,1 GB) es desproporcionado para 311 M de parametros, lo que puede indicar pesos duplicados o en alta precision; conviene inspeccionar los ficheros antes de desplegar.
- No se garantiza compatibilidad con herramientas de inferencia distintas de transformers sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/schneiderkamplab/DFM-Mimir-v1.5-Micro
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
