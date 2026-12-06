# yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd

## Resumen

t5_base_from_t5_xl-xsum-onpd es un modelo T5-base (arquitectura encoder-decoder, 247,6 millones de parametros) especializado en resumen abstractivo de noticias en ingles sobre el conjunto de datos XSum. Lo desarrolla yoshitomo-matsubara como reproduccion de los experimentos de destilacion de conocimiento del paper GKD (Agarwal et al., ICLR 2024), implementados con la libreria torchdistill. El modelo no se entrena desde cero: parte del estudiante ya ajustado yoshitomo-matsubara/t5_base-xsum y se destila de un profesor T5-XL de aproximadamente 3.000 millones de parametros, congelado y en bf16.

La innovacion principal es la destilacion on-policy: antes de cada paso de entrenamiento, el estudiante genera su propio resumen para cada documento y el profesor puntua esa secuencia generada, de modo que la perdida es la divergencia KL directa entre las distribuciones del siguiente token del profesor y del estudiante. Esto ataca el desajuste entre entrenamiento e inferencia (exposure bias) que sufren los metodos de destilacion supervisada clasicos.

Es relevante para quienes investigan destilacion de modelos, compresion de seq2seq y reproduccion de resultados: permite obtener un resumen de calidad cercana a un modelo mucho mayor con una fraccion del coste computacional, y sirve como referencia para comparar variantes de destilacion (supervisada, on-policy con KL directa y on-policy con KL inversa) sobre la misma base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 v1.1 encoder-decoder (transformer), derivada de google/t5-base-lm-adapt |
| Parametros totales | 247.577.856 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens de entrada y 64 tokens de resumen en entrenamiento; el tokenizer declara model_max_length de 512 |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el autor recomienda bf16 o fp32 para inferencia) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, float32) |

## Arquitectura y entrenamiento

El modelo es un T5 v1.1 encoder-decoder denso de 250 millones de parametros, inicializado desde el estudiante yoshitomo-matsubara/t5_base-xsum, que a su vez procede de google/t5-base-lm-adapt con ajuste supervisado en XSum. El profesor es yoshitomo-matsubara/t5_xl-xsum (T5-XL, unos 3.000 millones de parametros), congelado y en bf16. La destilacion usa GKD on-policy con divergencia KL directa, fraccion de datos del estudiante lambda = 1 y sin termino de entropia cruzada: en cada paso el estudiante muestrea su propio resumen (temperatura 1, sin top-k ni top-p, hasta 64 tokens nuevos) y ambos modelos puntuan esa muestra, calculandose la KL entre las distribuciones del siguiente token del profesor y del estudiante.

Los datos de entrenamiento son el primer 99% del split train de EdinburghNLP/xsum (204.045 ejemplos en total), usando solo los documentos, ya que los resumenes los genera el propio estudiante. El 1% restante del train se reserva como split de monitorizacion (perplejidad sobre resumenes de referencia) y la validacion y el test se emplean para reportar ROUGE. Las longitudes de entrenamiento son de hasta 1.024 tokens de entrada y 64 de resumen, con el formato de entrada "summarize: <document>". Se conserva el ultimo checkpoint (ckpt_selection: last) porque el paper no selecciona checkpoint. El config.json guarda dropout_rate de 0.0, valor que conviene restaurar a 0.1 si se reajusta el modelo.

## Capacidades

- Generacion de resumenes abstractivos de noticias en ingles a partir de documentos de hasta 1.024 tokens.
- Generacion de texto seq2seq condicionada por prefijo de tarea ("summarize: ").
- Decodificacion greedy o por beams; el autor evalua con greedy y max_new_tokens de 64.
- Inferencia por lotes con padding (el encoder enmascara las posiciones rellenadas, sin necesidad de left padding).
- No dispone de tool calling, function calling ni capacidades de agente.
- No soporta vision, audio ni modo de razonamiento explicito.
- Cobertura multilingue limitada al ingles.

## Casos de uso

- Resumen automatico de noticias en ingles: el modelo condensa articulos de hasta 1.024 tokens en resumenes de hasta 64 tokens, adecuado para boletines y agregadores que necesitan sintesis breve de piezas periodisticas.
- Preprocesado de corpus para busqueda y RAG: generar resumenes cortos de documentos antes de indexarlos reduce el ruido y mejora la recuperacion semantica en pipelines de recuperacion de informacion.
- Generacion de titulares y sumarios en CMS editoriales: integrado como paso posterior a la redaccion, produce un sumario de una o dos frases que el editor puede revisar y corregir.
- Destilacion y compresion en produccion: al ser un estudiante de 250M destilado de un T5-XL de 3B, sirve como sustituto de bajo coste del profesor en entornos con presupuesto de GPU limitado, manteniendo un ROUGE-1 cercano al de modelos mucho mayores.
- Referencia para investigacion en destilacion: permite reproducir y comparar las variantes off-policy y on-policy con KL inversa sobre el mismo estudiante y profesor, util en experimentos academicos de knowledge distillation.
- Moderacion y triage de contenido: resumir informes o articulos largos antes de la revision humana reduce el tiempo de lectura en flujos de revision editorial o compliance.
- Evaluacion de pipelines de resumen: al estar entrenado y evaluado sobre XSum con splits documentados, sirve como baseline reproducible en pruebas de regresion de sistemas de summarization.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Split | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|---|
| XSum | test | 42,61 | 19,28 | 34,56 |
| XSum | validation | 42,58 | 19,25 | 34,63 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, unos 1 GB solo para los pesos (247,6M parametros); en bf16, aproximadamente 0,5 GB. Con activaciones y cache del decoder, un presupuesto de 2-4 GB es suficiente para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para lotes grandes o alto throughput, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4 GB de VRAM en bf16 o fp32.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference (el modelo declara endpoints_compatible), y en general cualquier runtime que soporte safetensors y arquitectura T5. Para llama.cpp u Ollama no se ha publicado soporte en la informacion disponible.
- Precision: usar bf16 o fp32; T5 desborda en fp16.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, es un modelo ligero apto para inferencia en tiempo real en CPU o GPU de gama baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE en XSum | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t5_base_from_t5_xl-xsum-onpd | 247,6M | 1.024 entrada / 64 salida | ROUGE-1 42,61 (test) | Apache 2.0 | Hugging Face |
| yoshitomo-matsubara/t5_base_from_t5_xl-xsum-offpd | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd_reverse_kl | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| yoshitomo-matsubara/t5_base-xsum (estudiante base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Las variantes off-policy (destilacion supervisada) y on-policy con KL inversa comparten estudiante y profesor, por lo que son las alternativas naturales para comparar el efecto del metodo de destilacion; no se han publicado sus cifras en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza calidad en otros idiomas.
- Dominio restringido a noticias de XSum; el rendimiento puede degradarse en otros generos (documentos tecnicos, legales, conversaciones).
- Riesgo de alucinacion: como todo modelo generativo, puede introducir hechos no presentes en el documento fuente; requiere revision humana en usos sensibles.
- Limite de entrada de 1.024 tokens en entrenamiento y model_max_length de 512 en el tokenizer; documentos mas largos deben truncarse y pueden perder informacion.
- El generation_config.json no fija longitud: hay que pasar max_new_tokens explicitamente o generate se detiene en el valor por defecto de 20 tokens.
- No usar fp16: T5 desborda; emplear bf16 o fp32.
- El checkpoint guardado tiene dropout_rate de 0.0; si se reajusta, restaurar a 0.1.
- No se selecciono checkpoint por validacion (se conserva el ultimo), por lo que no hay garantia de que sea el mejor punto de la curva de entrenamiento.
- Sin datos de sesgos especificos publicados; al entrenarse sobre noticias, puede heredar sesgos editoriales del corpus XSum.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd
- Estudiante base: https://huggingface.co/yoshitomo-matsubara/t5_base-xsum
- Profesor T5-XL: https://huggingface.co/yoshitomo-matsubara/t5_xl-xsum
- Variante off-policy (destilacion supervisada): https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-offpd
- Variante on-policy con KL inversa: https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd_reverse_kl
- Modelo original T5 v1.1 base: https://huggingface.co/google/t5-base-lm-adapt
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Paper GKD (Agarwal et al., ICLR 2024): https://arxiv.org/abs/2306.13649
- Repositorio torchdistill: https://github.com/yoshitomo-matsubara/torchdistill
