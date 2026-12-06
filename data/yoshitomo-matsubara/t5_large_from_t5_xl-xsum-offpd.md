# yoshitomo-matsubara/t5_large_from_t5_xl-xsum-offpd

## Resumen

t5_large_from_t5_xl-xsum-offpd es un modelo T5-large (arquitectura encoder-decoder, aproximadamente 783 millones de parametros) especializado en resumen abstractivo de noticias en ingles sobre el conjunto de datos XSum. Lo desarrolla yoshitomo-matsubara como parte de una reproduccion de los experimentos de destilacion de conocimiento del articulo GKD (Agarwal et al., ICLR 2024), usando la libreria torchdistill. El modelo no se entrena directamente sobre las etiquetas doradas, sino que se destila de forma off-policy desde un profesor T5-XL de aproximadamente 3.000 millones de parametros ya ajustado en XSum.

La relevancia de este checkpoint es metodologica: sirve como linea base de "Supervised KD" (fraccion de datos del estudiante lambda = 0, divergencia KL forward) frente a las variantes on-policy del mismo estudio (onpd y onpd_reverse_kl). Permite a investigadores comparar el efecto de la estrategia de destilacion manteniendo constante el estudiante, el profesor y los datos.

El modelo parte del estudiante ya ajustado yoshitomo-matsubara/t5_large-xsum y produce resumenes de una sola frase de hasta 64 tokens a partir de documentos de hasta 1.024 tokens. Su licencia Apache 2.0 y su tamano contenido lo hacen desplegable en hardware modesto, aunque su utilidad practica esta acotada al dominio de noticias en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 v1.1 encoder-decoder (base: google/t5-large-lm-adapt) |
| Parametros totales | 783.150.080 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | Entrada hasta 1.024 tokens en entrenamiento; `model_max_length` del tokenizer fijado en 512; salida de hasta 64 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con bf16 y fp32, no recomendado fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, float32) |

## Arquitectura y entrenamiento

El modelo es un T5 v1.1 encoder-decoder denso de 783 millones de parametros, inicializado desde el estudiante yoshitomo-matsubara/t5_large-xsum (ya ajustado de forma supervisada en XSum) y destilado desde un profesor T5-XL de aproximadamente 3.000 millones de parametros (yoshitomo-matsubara/t5_xl-xsum), congelado y en bf16. La destilacion es off-policy con divergencia KL forward (KL(p_teacher || p_student)) sobre los resumenes de referencia, temperatura del profesor 1, peso 1.0 y sin termino de entropia cruzada, siguiendo la linea base "Supervised KD" del articulo GKD. Se ejecutaron 40.000 pasos de optimizacion.

Los datos de entrenamiento son el split `train[:99%]` de EdinburghNLP/xsum (204.045 ejemplos en total), reservando el 1% restante como split de monitorizacion (perplejidad sobre resumenes de referencia). La validacion y el test se reportan sobre los splits oficiales, sin solapamiento con el entrenamiento en ninguna etapa. Las entradas se formatean como `summarize: <documento>` con hasta 1.024 tokens y los resumenes hasta 64 tokens. El `config.json` guarda `dropout_rate` a 0.0 (propio de la destilacion); para un reajuste posterior conviene restaurarlo a 0.1. No se fijo una revision del dataset durante el entrenamiento.

## Capacidades

- Resumen abstractivo de noticias en ingles: genera resumenes de una frase a partir de documentos largos, con el prefijo `summarize: `.
- Generacion text2text condicionada: pipeline `summarization` y `text2text-generation` en transformers.
- Manejo de documentos de hasta 1.024 tokens de entrada (superior al `model_max_length` de 512 del tokenizer, que hay que sobrescribir explicitamente).
- Generacion greedy determinista recomendada (`do_sample=False`, `num_beams=1`, `max_new_tokens=64`).
- Soporte de inferencia en bf16 o fp32 (T5 desborda en fp16).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito; es un modelo seq2seq puro de resumen.

## Casos de uso

- Resumen automatico de noticias en ingles: el modelo recibe un articulo completo (hasta 1.024 tokens) y devuelve una sintesis de una frase, adecuado para generar titulares o entradillas en agregadores de prensa.
- Generacion de resumenes para boletines internos: a partir de comunicados o notas de prensa en ingles, produce una linea de sintesis para correos y newsletters.
- Preprocesado en pipelines de recuperacion de informacion: condensar documentos antes de indexarlos o de pasarlos a un modelo mayor, reduciendo coste de contexto.
- Linea base de investigacion en destilacion: referencia para comparar tecnicas de KD (off-policy vs on-policy, KL forward vs reverse) manteniendo estudiante y profesor constantes.
- Evaluacion de tecnicas de compresion: sirve para estudiar cuanto rendimiento ROUGE se conserva al reducir de un profesor de ~3B a un estudiante de ~800M.
- Prototipado rapido y docencia: por su tamano y licencia Apache 2.0, es util para demostrar pipelines de resumen con transformers en entornos con GPU consumer.
- Generacion de resumenes en lote: con `padding=True` y procesamiento por batches, permite resumir grandes volumenes de articulos en ingles con latencia moderada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Split | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|---|
| XSum | test | 44.14 | 20.78 | 36.11 |
| XSum | validation | 43.94 | 20.62 | 35.99 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (MMLU, HumanEval, GSM8K, etc.), que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32 los pesos ocupan aproximadamente 3,1 GB; en bf16, alrededor de 1,6 GB. Sumando activaciones y cache del decoder, un presupuesto de 4-6 GB es suficiente para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para inferencia comoda (RTX 3060, RTX 4060, RTX 4090, A100, H100). En A100/H100 se puede aumentar el tamano de lote.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en bf16, y en 8 GB o mas en fp32.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), Text Generation Inference (el modelo esta marcado como `endpoints_compatible` y `text-generation-inference`), y conversion a GGUF/llama.cpp u Ollama si se generan esos formatos (no publicados en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un encoder-decoder de 783M con salidas de 64 tokens, la generacion es acotada, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto entrada | ROUGE en XSum | Licencia | Notas |
|---|---|---|---|---|---|
| t5_large_from_t5_xl-xsum-offpd (este) | ~783M | 1.024 tokens | R-1 44.14 / R-2 20.78 / R-L 36.11 (test) | Apache 2.0 | KD off-policy, KL forward |
| t5_large_from_t5_xl-xsum-onpd | ~783M | 1.024 tokens | no disponible en la informacion | Apache 2.0 | KD on-policy, KL forward |
| t5_large_from_t5_xl-xsum-onpd_reverse_kl | ~783M | 1.024 tokens | no disponible en la informacion | Apache 2.0 | KD on-policy, KL reverse |
| yoshitomo-matsubara/t5_large-xsum (estudiante base) | ~783M | 1.024 tokens | no disponible en la informacion | Apache 2.0 | Ajuste supervisado directo |
| yoshitomo-matsubara/t5_xl-xsum (profesor) | ~3B | 1.024 tokens | no disponible en la informacion | Apache 2.0 | Profesor T5-XL |

No se dispone de cifras ROUGE de las variantes on-policy ni del profesor en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada a este checkpoint.

## Limitaciones y advertencias

- Dominio restringido: entrenado solo en XSum (noticias en ingles); el rendimiento fuera de ese genero o idioma no esta garantizado.
- Solo ingles: no soporta resumen multilingue.
- Longitud de salida fija: pensado para resumenes de una sola frase de hasta 64 tokens; documentos largos o resumenes extensos requieren otro modelo.
- Desajuste de longitudes: el tokenizer tiene `model_max_length` 512, inferior a los 1.024 tokens de entrenamiento; hay que sobrescribirlo explicitamente o se truncara la entrada.
- `generation_config.json` no fija longitud: sin `max_new_tokens` explicito, `generate` se detiene en el valor por defecto de 20 tokens.
- Precaucion con fp16: T5 desborda en fp16; usar bf16 o fp32.
- Riesgo de alucinacion: como todo modelo abstractivo, puede introducir datos no presentes en el documento original; requiere revision en produccion.
- Sesgos: no se documentan analisis de sesgo; al entrenarse en noticias, puede heredar sesgos del corpus XSum (BBC).
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset XSum (uso no comercial en su origen) antes de explotarlo comercialmente.
- Checkpoint final: se conserva el ultimo checkpoint (`ckpt_selection: 'last'`), sin seleccion por validacion, lo que puede no ser el optimo.
- Sin verificacion externa: los ROUGE son declarados por el autor y no estan verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/t5_large_from_t5_xl-xsum-offpd
- Estudiante base: https://huggingface.co/yoshitomo-matsubara/t5_large-xsum
- Profesor: https://huggingface.co/yoshitomo-matsubara/t5_xl-xsum
- Variante on-policy (KL forward): https://huggingface.co/yoshitomo-matsubara/t5_large_from_t5_xl-xsum-onpd
- Variante on-policy (KL reverse): https://huggingface.co/yoshitomo-matsubara/t5_large_from_t5_xl-xsum-onpd_reverse_kl
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Libreria torchdistill: https://github.com/yoshitomo-matsubara/torchdistill
- Articulo GKD (Agarwal et al., ICLR 2024): https://arxiv.org/abs/2306.13649
- Modelo base de arquitectura: https://huggingface.co/google/t5-large-lm-adapt
