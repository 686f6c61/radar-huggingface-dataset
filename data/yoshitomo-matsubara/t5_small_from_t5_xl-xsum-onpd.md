# yoshitomo-matsubara/t5_small_from_t5_xl-xsum-onpd

## Resumen

t5_small_from_t5_xl-xsum-onpd es un modelo T5-small (encoder-decoder, 76,96 millones de parametros) especializado en resumen abstractivo de noticias en ingles sobre el conjunto de datos XSum. Lo desarrolla yoshitomo-matsubara y se distribuye con licencia Apache 2.0. Su interes no radica en la arquitectura, sino en el procedimiento de entrenamiento: es una reproduccion de los experimentos de destilacion on-policy del metodo GKD (Generalized Knowledge Distillation, Agarwal et al., ICLR 2024) implementada con la libreria torchdistill.

El modelo parte del estudiante ya ajustado yoshitomo-matsubara/t5_small-xsum y se destila desde un profesor T5-XL de aproximadamente 3.000 millones de parametros (yoshitomo-matsubara/t5_xl-xsum), congelado y en bf16. La innovacion clave es que el estudiante genera sus propios resumenes durante el entrenamiento y el profesor puntua esas muestras, corrigiendo el desajuste entre entrenamiento e inferencia propio de la destilacion supervisada clasica. La perdida es la divergencia KL directa entre las distribuciones del profesor y del estudiante, sin termino de entropia cruzada.

Es relevante ahora como referencia reproducible y ligera (0,3 GB de repo) para investigadores que quieran comparar estrategias de destilacion (on-policy con KL directa, on-policy con KL inversa y destilacion supervisada) sobre una tarea y un conjunto de datos estandar, con un coste de inferencia minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 v1.1 encoder-decoder (transformer) |
| Parametros totales | 76.961.152 (aproximadamente 77M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | entrenado con entradas de hasta 1.024 tokens y resumenes de hasta 64 tokens; el tokenizer declara model_max_length de 512 |
| Tipos de cuantizacion | no disponible en la model card; pesos en float32 (safetensors) y uso recomendado en bf16 o fp32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, float32) |

## Arquitectura y entrenamiento

La arquitectura es un T5 v1.1 encoder-decoder estandar de 77 millones de parametros, inicializado desde google/t5-small-lm-adapt y posteriormente ajustado de forma supervisada sobre XSum (yoshitomo-matsubara/t5_small-xsum). El profesor es un T5-XL de unos 3.000 millones de parametros, tambien ajustado sobre XSum (yoshitomo-matsubara/t5_xl-xsum), congelado y evaluado en bf16. El entrenamiento de destilacion usa el primer 99% del split train de EdinburghNLP/xsum (204.045 ejemplos en total); el 1% restante se reserva como split de monitorizacion de perplejidad y los splits validation y test se emplean solo para reportar ROUGE, sin solapamiento con el entrenamiento.

El procedimiento es destilacion on-policy con GKD: antes de cada pasada hacia delante, el estudiante muestrea su propio resumen para cada documento (temperatura 1, sin top-k ni top-p, hasta 64 tokens nuevos) y ambos modelos puntuan esa muestra. En cada token muestreado la perdida es la divergencia KL directa KL(profesor || estudiante) entre las distribuciones del siguiente token, con temperatura 1 en el profesor y sin termino de entropia cruzada. El dropout de destilacion se fija a 0,0 (dropout_rate en config.json). Se conserva el ultimo checkpoint (ckpt_selection: last), ya que el articulo de referencia no selecciona checkpoint. El modelo se entreno con el prefijo `summarize: ` en la entrada.

## Capacidades

- Generacion de resumenes abstractivos de noticias en ingles a partir de documentos largos (hasta 1.024 tokens de entrada).
- Generacion de texto condicionada mediante el formato texto-a-texto propio de T5 (prefijo de tarea).
- Decodificacion greedy o por busqueda de hasta 64 tokens nuevos; el modelo esta calibrado para resumenes cortos.
- Procesamiento por lotes con padding a la derecha (el encoder enmascara las posiciones rellenadas y el decoder arranca con su token de inicio).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Resumen automatico de noticias en ingles: el modelo condensa articulos de hasta 1.024 tokens en resumenes de 64 tokens, adecuado para boletines y agregadores de prensa.
- Generacion de titulares y sinopsis: con decodificacion greedy produce salidas cortas y deterministas, utiles para metadatos editoriales.
- Destilacion de modelos mayores en produccion: sirve como ejemplo reproducible de como un T5-XL de 3B se comprime a 77M manteniendo ROUGE competitivo, referencia para pipelines de compresion de modelos.
- Investigacion en destilacion: base para comparar on-policy con KL directa frente a KL inversa y destilacion supervisada sobre el mismo estudiante y profesor.
- Prototipado de bajo coste: con 77M de parametros cabe en CPU y GPU de gama baja, lo que permite iterar rapidamente en entornos sin aceleradores dedicados.
- Clasificacion y extraccion indirecta: el encoder T5 puede reutilizarse para tareas de representacion de texto en ingles, aunque no es su proposito declarado.
- Servicio de resumen en entornos con restricciones de memoria: el tamano del repo (0,3 GB) permite desplegarlo en contenedores pequenos o funciones serverless.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Dataset | Split | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|---|
| XSum | test | 39,83 | 16,78 | 31,99 |
| XSum | validation | 39,90 | 16,91 | 32,04 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 o fp32 para los pesos (77M de parametros); el pico real depende del tamano de lote y de la longitud de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona en A100, H100, RTX 4090 y tambien en GPUs de gama de entrada.
- Cabe en GPU de consumo y en CPU; el modelo es lo bastante pequeno para ejecutarse en portatiles.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference (tag endpoints_compatible), y en general cualquier runtime compatible con safetensors y arquitectura T5.
- Usar bf16 o fp32; T5 desborda en fp16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | ROUGE en XSum | Licencia | Notas |
|---|---|---|---|---|---|
| t5_small_from_t5_xl-xsum-onpd | 77M | 1.024 tokens | ROUGE-1 39,83 (test) | Apache 2.0 | Destilacion on-policy GKD, KL directa |
| t5_small_from_t5_xl-xsum-onpd_reverse_kl | 77M | 1.024 tokens | no disponible | Apache 2.0 | Mismo estudiante y profesor, KL inversa |
| t5_small_from_t5_xl-xsum-offpd | 77M | 1.024 tokens | no disponible | Apache 2.0 | Destilacion supervisada (off-policy) |
| yoshitomo-matsubara/t5_xl-xsum (profesor) | aproximadamente 3B | no disponible | no disponible | Apache 2.0 | Modelo de referencia de mayor capacidad |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; su rendimiento en otros idiomas no esta evaluado y probablemente sea deficiente.
- Especializado en resumen de noticias de XSum; puede degradarse en dominios distintos (documentos tecnicos, legales o conversacionales).
- Riesgo de alucinacion: como todo modelo generativo de resumen, puede introducir hechos no presentes en el documento original.
- El tokenizer declara model_max_length de 512, inferior a los 1.024 tokens de entrada usados en entrenamiento; hay que pasar explicitamente max_length=1024 en la tokenizacion.
- El generation_config.json incluido no fija longitud de salida; sin max_new_tokens, generate se detiene en el valor por defecto de la libreria (20 tokens).
- El dropout de destilacion guardado es 0,0; si se reajusta el modelo, conviene restaurarlo a 0,1.
- Los resultados ROUGE no estan verificados por un tercero (`verified: false`).
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre el rendimiento en produccion.
- No soporta tool calling, agentes ni razonamiento multi-paso; no debe emplearse como modelo conversacional general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/t5_small_from_t5_xl-xsum-onpd
- Modelo base (estudiante ajustado): https://huggingface.co/yoshitomo-matsubara/t5_small-xsum
- Profesor T5-XL: https://huggingface.co/yoshitomo-matsubara/t5_xl-xsum
- Variante con KL inversa: https://huggingface.co/yoshitomo-matsubara/t5_small_from_t5_xl-xsum-onpd_reverse_kl
- Variante de destilacion supervisada: https://huggingface.co/yoshitomo-matsubara/t5_small_from_t5_xl-xsum-offpd
- Modelo original T5-small: https://huggingface.co/google/t5-small-lm-adapt
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Articulo GKD (Agarwal et al., ICLR 2024): https://arxiv.org/abs/2306.13649
- Repositorio torchdistill: https://github.com/yoshitomo-matsubara/torchdistill
