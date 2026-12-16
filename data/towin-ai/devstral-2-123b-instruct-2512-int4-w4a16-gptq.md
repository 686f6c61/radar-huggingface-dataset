# TOWIN-AI/Devstral-2-123B-Instruct-2512-INT4-W4A16-GPTQ

## Resumen

Devstral 2 123B Instruct 2512 INT4 W4A16 GPTQ es una version cuantizada a 4 bits del modelo Devstral 2 123B Instruct 2512, un modelo de generacion de texto de tipo instructivo orientado a tareas de codigo y agentes, derivado de la familia Devstral de Mistral AI. La cuantizacion la ha realizado TOWIN-AI (Enmanuel Torras Mata, CEO de TOWINIA) mediante un proceso en tres etapas: decuantizacion del modelo base en formato F8_E4M3 a BF16, pruebas de configuracion en BF16 y cuantizacion final a INT4 W4A16 con GPTQ.

El modelo resuelve el problema de desplegar un modelo de 123.000 millones de parametros en entornos con memoria limitada, reduciendo el peso a 4 bits por parametro con activaciones en 16 bits (W4A16), lo que permite cargarlo en GPUs de consumo o en infraestructura con menos VRAM que la requerida por el modelo original en BF16 o F8_E4M3. La arquitectura subyacente corresponde a la familia Ministral 3 (segun los tags del repositorio), con licencia Apache 2.0 y soporte declarado de espanol e ingles.

El repositorio tiene un tamano de 69,3 GB y esta pensado para uso local o en entornos compatibles con transformers y GPTQ; el autor indica explicitamente que no ha sido desplegado en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Ministral 3, segun tags del repositorio) |
| Parametros totales | 123B (segun nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A16 GPTQ (grupo de 128, desc_act=False) |
| Idiomas soportados | espanol, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados GPTQ) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Devstral 2 123B Instruct 2512, que a su vez deriva de la familia Ministral 3 de Mistral AI (segun los tags `ministral3` y `devstral` del repositorio). La arquitectura subyacente es de tipo transformer, orientada a generacion de texto instructiva y a tareas de codigo y agentes. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion realizado por TOWINIA consta de tres etapas documentadas: decuantizacion del modelo base en F8_E4M3 a BF16, pruebas de configuracion en BF16 y cuantizacion final a INT4 W4A16 mediante GPTQ con cuantizacion por grupos de tamano 128 y `desc_act` desactivado. Esta configuracion (W4A16) cuantiza los pesos a 4 bits manteniendo las activaciones en 16 bits, lo que reduce el tamano del modelo aproximadamente a una cuarta parte respecto a BF16 a costa de una perdida de precision que el autor documenta en el informe de cuantizacion y en los resultados de benchmark incluidos en el repositorio.

## Capacidades

- Generacion de texto instructiva en espanol e ingles.
- Orientado a tareas de codigo y agentes (segun la denominacion Devstral y los tags `devstral`, `instruct`).
- Soporte de conversaciones multi-turno (pipeline `text-generation`).
- Capacidades multilingues limitadas a espanol e ingles segun la model card.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente de programacion local: el modelo puede utilizarse para autocompletar, explicar y refactorizar codigo en entornos de desarrollo integrados (IDE) que consuman un endpoint compatible con transformers, aprovechando su orientacion a codigo y su cuantizacion INT4 para reducir la VRAM necesaria.
- Generacion de codigo en pipelines de integracion continua: puede integrarse como servicio de generacion de parches o revision de codigo en flujos automatizados, siempre que se valide la salida antes de aplicarla.
- Atencion al cliente en espanol e ingles: el modelo puede gestionar conversaciones multi-turno en ambos idiomas, aunque no se dispone de datos sobre la longitud de contexto soportada para confirmar la ventana disponible.
- Traduccion y redaccion tecnica es-en/en-es: al declarar soporte de espanol e ingles, es adecuado para tareas de traduccion y redaccion de documentacion tecnica en esos dos idiomas.
- Prototipado de agentes de codigo: su orientacion a agentes (Devstral) permite experimentar con flujos de razonamiento multi-paso y edicion de repositorios en entornos de investigacion.
- Despliegue en estaciones de trabajo con GPU de consumo: al estar cuantizado a INT4 W4A16, permite ejecutar un modelo de 123B en hardware con menos memoria que el modelo original, ideal para pruebas locales y desarrollo sin infraestructura de datacenter.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye informe de cuantizacion, resultados de benchmark y notas de evaluacion, lo que lo convierte en material de referencia para estudiar el impacto de GPTQ W4A16 en modelos de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a dos enlaces externos (`quantization_report.md` y `benchmark_results.md` alojados en chat.towinia.es) que no se han podido consultar en la informacion proporcionada, por lo que no se reproducen cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 69,3 GB, lo que da una referencia del espacio en disco necesario; el autor advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; la cuantizacion INT4 W4A16 reduce la huella respecto a BF16, pero no se dispone de datos verificados de VRAM minima.
- Opciones de despliegue: transformers >= 4.40.0 con accelerate >= 0.27.0 y gptqmodel o auto-gptq; optimum opcional. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Devstral 2 123B Instruct 2512 INT4 W4A16 GPTQ (este) | 123B (sin verificar) | no disponible | INT4 W4A16 GPTQ | Apache 2.0 | Hugging Face (TOWIN-AI) |
| Devstral 2 123B Instruct 2512 (F8_E4M3) | 123B | no disponible | F8_E4M3 | Apache 2.0 (segun model card) | Modelo base referenciado |
| Devstral 2 123B Instruct 2512 (BF16) | 123B | no disponible | BF16 | Apache 2.0 (segun model card) | Conversion intermedia referenciada |

No se dispone en la informacion proporcionada de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion INT4 W4A16 introduce perdida de precision respecto al modelo en BF16 o F8_E4M3; el impacto debe consultarse en el informe de cuantizacion y los benchmarks del repositorio, no disponibles en la informacion proporcionada.
- El autor indica que el modelo no ha sido desplegado en infraestructura propia y se proporciona para uso local o en entornos compatibles, sin garantia de validacion en produccion.
- El recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- Soporte linguistico limitado a espanol e ingles segun la model card.
- No se documentan mecanismos de mitigacion de sesgos ni de alucinacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje instructivos; se recomienda validacion humana en usos criticos.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Devstral 2 123B Instruct 2512 de Mistral AI.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion proporcionada, pese a la orientacion Devstral del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/TOWIN-AI/Devstral-2-123B-Instruct-2512-INT4-W4A16-GPTQ
- Informe de cuantizacion: https://chat.towinia.es/quantization_report.md
- Benchmark: https://chat.towinia.es/benchmark_results.md
- Licencia: https://chat.towinia.es/LICENSE
- TOWINIA: https://towinia.es
