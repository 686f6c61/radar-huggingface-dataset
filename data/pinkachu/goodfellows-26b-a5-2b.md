# pinkachu/Goodfellows-26B-A5.2B

## Resumen

Goodfellows-26B-A5.2B es un modelo publicado por el usuario pinkachu en Hugging Face bajo el identificador `pinkachu/Goodfellows-26B-A5.2B`. Por la nomenclatura del nombre (26B totales y 5.2B activos) y la etiqueta `gemma4` asociada al repositorio, se trata de un modelo de arquitectura Mixture of Experts (MoE) derivado de la familia Gemma, con aproximadamente 26 mil millones de parametros totales y unos 5.2 mil millones activos por token. La licencia declarada es Apache 2.0.

La informacion publica disponible es extremadamente limitada. La model card del repositorio se reduce a la declaracion de licencia, sin descripcion tecnica, sin datos de entrenamiento, sin benchmarks y sin indicaciones de uso. El tamano del repositorio figura como 0.0 GB, lo que sugiere que los pesos no estan subidos o que el repositorio se encuentra en un estado inicial o vacio en el momento de la consulta. El modelo registra 0 descargas y 0 likes.

Por tanto, esta ficha se limita a documentar lo que puede inferirse de forma razonable a partir de los metadatos y a marcar explicitamente como "no disponible" todo aquello que el autor no ha publicado. Cualquier evaluacion de calidad, capacidades reales o idoneidad para produccion requeriria acceso a los pesos y a una model card completa, que actualmente no existen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, derivada de Gemma (etiqueta `gemma4`); detalles no disponibles |
| Parametros totales | 26B (segun el nombre del modelo) |
| Parametros activos | 5.2B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio figura con 0.0 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna mas alla de lo que sugiere la etiqueta `gemma4` y el patron de nombres 26B-A5.2B, que es la convencion habitual para indicar parametros totales y parametros activos en modelos MoE. No hay datos sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas, la dimension del modelo ni el mecanismo de atencion empleado.

Tampoco hay informacion sobre el dataset de entrenamiento, el volumen de tokens, la composicion de los datos, ni sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o similares. Se desconoce si el modelo parte de un checkpoint preentrenado de Gemma y ha sido sometido a fine-tuning, o si se ha entrenado desde cero. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.).

## Capacidades

- No hay informacion publicada sobre las capacidades reales del modelo.
- Por la familia a la que apunta la etiqueta `gemma4`, cabe esperar generacion de texto, razonamiento y codigo, pero esto es una inferencia y no un dato confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- No es posible recomendar casos de uso concretos sin acceso a los pesos, a la model card completa o a evaluaciones publicadas.
- Cualquier aplicacion en produccion (atencion al cliente, generacion de codigo, analisis documental, agentes autonomos, RAG, traduccion, resumen) requeriria primero validar el modelo con datos propios.
- El estado actual del repositorio (0.0 GB, 0 descargas, sin documentacion) no permite confirmar que el modelo sea desplegable.
- Se recomienda tratar este identificador como un proyecto en estado inicial o no verificado hasta que el autor publique pesos y documentacion.
- Si finalmente se publican los pesos, el interes principal seria el de un MoE eficiente (5.2B activos sobre 26B totales) para inferencia con coste computacional moderado, pero esto es una hipotesis, no un hecho documentado.
- No se debe planificar ningun caso de uso sobre este modelo sin una evaluacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; como referencia teorica, un modelo de 26B parametros requiere del orden de 52 GB en FP16, 26 GB en INT8 y 13-15 GB en cuantizaciones de 4 bits, pero estos calculos son estimaciones genericas y no estan confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; en teoria, una cuantizacion de 4 bits podria caber en GPUs con 16-24 GB de VRAM, pero no hay datos que lo verifiquen.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Goodfellows-26B-A5.2B | 26B / 5.2B (segun nombre) | no disponible | Apache 2.0 | Sin pesos ni documentacion publicados |
| Gemma 2 27B | 27B densos | 8K | Gemma license | Publico y documentado |
| Mixtral 8x7B | 46.7B / 12.9B | 32K | Apache 2.0 | Publico y documentado |
| Qwen2.5 32B | 32B densos | 128K | Apache 2.0 (segun variante) | Publico y documentado |

La comparativa es orientativa: no existen datos de rendimiento del modelo de pinkachu que permitan una comparacion cuantitativa real con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay descripcion de arquitectura, datos de entrenamiento ni evaluaciones.
- Repositorio con 0.0 GB: no se puede confirmar que los pesos esten disponibles para descarga.
- Sin benchmarks publicados: imposible estimar calidad, sesgos o robustez.
- Sin informacion sobre sesgos conocidos ni sobre riesgos de alucinacion.
- Sin datos sobre cobertura idiomatica ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial segun los terminos de dicha licencia, pero al desconocerse la procedencia exacta de los datos de entrenamiento y del checkpoint base (etiqueta `gemma4`), conviene verificar la compatibilidad de licencias antes de un uso comercial.
- No apto para produccion en su estado actual sin validacion previa por parte del equipo que lo vaya a adoptar.

## Enlaces

- Hugging Face: https://huggingface.co/pinkachu/Goodfellows-26B-A5.2B
- No se han encontrado papers, blogs, repositorios de codigo ni demos asociados en la informacion disponible.
