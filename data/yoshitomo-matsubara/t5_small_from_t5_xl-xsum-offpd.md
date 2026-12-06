# yoshitomo-matsubara/t5_small_from_t5_xl-xsum-offpd

## Resumen

t5_small_from_t5_xl-xsum-offpd es un modelo de resumen abstractivo en ingles desarrollado por Yoshitomo Matsubara, investigador conocido por la libreria torchdistill. Se trata de un T5-small (arquitectura encoder-decoder de Google, 76,9 millones de parametros) destilado de forma off-policy desde un profesor T5-XL de aproximadamente 3.000 millones de parametros, ambos previamente ajustados sobre el corpus XSum. El objetivo es reproducir el baseline de destilacion supervisada (Supervised KD) del articulo GKD de Agarwal et al. (ICLR 2024) usando exclusivamente la divergencia KL forward sobre las distribuciones del siguiente token en los resumenes de referencia.

El modelo parte del checkpoint ya ajustado yoshitomo-matsubara/t5_small-xsum y aprende a imitar al profesor yoshitomo-matsubara/t5_xl-xsum congelado en bf16, sin termino de entropia cruzada. La relevancia practica es doble: por un lado ofrece un resumen de noticias en ingles con solo 77 millones de parametros y calidad ROUGE cercana a la del profesor, lo que abarata mucho la inferencia; por otro, sirve como referencia reproducible para estudiar tecnicas de destilacion de conocimiento en tareas seq2seq.

El modelo esta pensado exclusivamente para resumen de noticias en ingles con el prefijo `summarize: `, entradas de hasta 1.024 tokens y resumenes de hasta 64 tokens generados de forma greedy. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 v1.1 encoder-decoder (transformer) |
| Parametros totales | 76.961.152 (~77 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada en entrenamiento; `model_max_length` del tokenizer = 512; resumen de hasta 64 tokens nuevos |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con bf16 y fp32, no recomendado fp16 por desbordamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32) |

## Arquitectura y entrenamiento

El modelo es un T5 v1.1 encoder-decoder estandar de 77 millones de parametros, inicializado desde google/t5-small-lm-adapt y posteriormente ajustado de forma supervisada sobre XSum (checkpoint yoshitomo-matsubara/t5_small-xsum). Sobre esa base se aplica destilacion off-policy: el profesor es un T5-XL de unos 3.000 millones de parametros, tambien ajustado sobre XSum y congelado en bf16, y el alumno aprende a igualar sus distribuciones del siguiente token sobre los resumenes de referencia, no sobre generaciones propias.

La perdida es la divergencia KL forward KL(p_teacher || p_student) con temperatura 1 en el profesor y peso 1.0, sin termino de entropia cruzada, replicando el baseline Supervised KD del articulo GKD. El entrenamiento usa el 99% del split `train` de EdinburghNLP/xsum (204.045 ejemplos en total) durante 40.000 pasos de optimizacion, con entradas de hasta 1.024 tokens y resumenes de hasta 64 tokens. El 1% restante se reserva como split de monitorizacion (perplejidad sobre resumenes de referencia) y no se selecciona checkpoint: se conserva el ultimo. La implementacion se apoya en la libreria torchdistill del mismo autor.

## Capacidades

- Generacion de resumenes abstractivos de noticias en ingles a partir de documentos largos (hasta 1.024 tokens de entrada).
- Generacion de texto condicionada por prefijo (`summarize: <documento>`), propia del paradigma text2text de T5.
- Comprension lectora y reescritura extractiva/abstractiva dentro del dominio periodistico.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking ni de etiquetas think.
- No tiene capacidades de vision ni de audio.
- Multilingue: no; unicamente ingles.

## Casos de uso

- Resumen automatico de noticias en ingles: el modelo recibe el cuerpo completo de un articulo (hasta 1.024 tokens) con el prefijo `summarize: ` y devuelve un resumen de una o dos frases, adecuado para portadas, newsletters o agregadores.
- Generacion de titulares y entradillas: por su entrenamiento sobre XSum, que favorece resumenes muy comprimidos y abstractivos, encaja en la produccion automatica de titulares cortos a partir de textos largos.
- Preprocesado en pipelines de analitica de medios: resumir articulos antes de indexarlos en motores de busqueda o sistemas de monitorizacion de prensa reduce el coste de almacenamiento y acelera el procesamiento posterior.
- Clasificacion y enrutado de noticias: el resumen generado puede usarse como representacion compacta del articulo para alimentar un clasificador de temas o un sistema de recomendacion.
- Destilacion y experimentacion academica: sirve como referencia reproducible del baseline Supervised KD del paper GKD, util para comparar con las variantes on-policy (t5_small_from_t5_xl-xsum-onpd y t5_small_from_t5_xl-xsum-onpd_reverse_kl) del mismo autor.
- Despliegue en entornos con recursos limitados: con 77 millones de parametros y pesos de 0,3 GB, el modelo puede ejecutarse en CPU o en GPUs de gama baja para tareas de resumen por lotes donde no se justifica un modelo grande.
- Generacion de resumenes en tiempo casi real dentro de aplicaciones moviles o edge: su tamano permite inferencia local sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Split | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|---|
| XSum | test | 39,12 | 16,39 | 31,54 |
| XSum | validation | 39,22 | 16,46 | 31,54 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, aproximadamente 0,3 GB de pesos mas activaciones y cache del decodificador; en bf16, en torno a 0,15 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona bien en CPU. Para lotes grandes, cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) sirve, aunque el cuello de botella sera la CPU o el ancho de banda antes que el computo.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650 en adelante), e incluso en CPU.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference segun los tags del repositorio, y exportacion a otros runtimes seq2seq. No se documenta soporte especifico de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera un throughput alto en GPU y moderado en CPU, pero no se aportan cifras oficiales.
- Nota de precision: usar bf16 o fp32; T5 desborda en fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-1 (XSum test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t5_small_from_t5_xl-xsum-offpd | 77 M | 1.024 tokens entrada / 64 salida | 39,12 | Apache 2.0 | Hugging Face |
| yoshitomo-matsubara/t5_small-xsum | 77 M | 512 tokens (tokenizer) | no disponible | Apache 2.0 | Hugging Face |
| yoshitomo-matsubara/t5_small_from_t5_xl-xsum-onpd | 77 M | 1.024 tokens entrada / 64 salida | no disponible | Apache 2.0 | Hugging Face |
| yoshitomo-matsubara/t5_small_from_t5_xl-xsum-onpd_reverse_kl | 77 M | 1.024 tokens entrada / 64 salida | no disponible | Apache 2.0 | Hugging Face |
| yoshitomo-matsubara/t5_xl-xsum (profesor) | ~3.000 M | 1.024 tokens entrada / 64 salida | no disponible | Apache 2.0 | Hugging Face |

Las variantes on-policy y el profesor pertenecen al mismo autor y al mismo experimento GKD; no se dispone de sus cifras ROUGE en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada al modelo destilado off-policy.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas, por lo que su uso en castellano u otras lenguas producira resultados deficientes.
- Dominio restringido a noticias: el entrenamiento se limita a XSum, de modo que el rendimiento en generos como documentacion tecnica, literatura o textos legales no esta garantizado.
- Riesgo de alucinacion: al ser un modelo abstractivo entrenado con XSum, tiende a generar resumenes muy comprimidos que pueden introducir informacion no presente en el documento original.
- Longitud limitada: el resumen se corta a 64 tokens nuevos y la entrada efectiva del tokenizer es de 512 tokens, aunque el entrenamiento use 1.024; documentos mas largos requieren truncado.
- Configuracion de generacion incompleta: el `generation_config.json` incluido no fija longitud, por lo que `generate` se detiene en 20 tokens por defecto si no se pasa `max_new_tokens=64`.
- Preprocesado obligatorio: hay que anteponer `summarize: ` al documento; sin el prefijo el rendimiento cae.
- Ajuste fino posterior: el `config.json` guarda `dropout_rate` a 0.0 por la destilacion; si se reentrena el modelo conviene restaurarlo a 0.1.
- Benchmarks no verificados: los valores ROUGE los declara el autor y no han sido validados de forma independiente.
- Sin soporte de agentes ni tool calling: no es adecuado para tareas interactivas o de razonamiento multi-paso.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset XSum y del modelo base google/t5-small-lm-adapt en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/t5_small_from_t5_xl-xsum-offpd
- Modelo base (alumno ajustado): https://huggingface.co/yoshitomo-matsubara/t5_small-xsum
- Profesor T5-XL ajustado: https://huggingface.co/yoshitomo-matsubara/t5_xl-xsum
- Variante on-policy (forward KL): https://huggingface.co/yoshitomo-matsubara/t5_small_from_t5_xl-xsum-onpd
- Variante on-policy (reverse KL): https://huggingface.co/yoshitomo-matsubara/t5_small_from_t5_xl-xsum-onpd_reverse_kl
- Modelo original T5-small: https://huggingface.co/google/t5-small-lm-adapt
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Paper GKD (Agarwal et al., ICLR 2024): https://arxiv.org/abs/2306.13649
- Repositorio torchdistill: https://github.com/yoshitomo-matsubara/torchdistill
