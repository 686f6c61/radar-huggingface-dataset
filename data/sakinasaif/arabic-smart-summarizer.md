# SakinaSaif/Arabic-Smart-Summarizer

## Resumen

Arabic Smart Summarizer es un modelo de generacion de texto secuencia-a-secuencia especializado en el resumen extractivo y abstractivo de noticias en arabe. Lo desarrolla SakinaSaif como proyecto academico de procesamiento de lenguaje natural y se construye mediante fine-tuning del modelo base UBC-NLP/AraT5v2-base-1024, un transformer encoder-decoder de arquitectura T5 con 367.508.736 parametros. El modelo se entrena sobre el subconjunto arabe de XL-Sum, un corpus de articulos periodisticos con resumenes de referencia.

El problema que resuelve es la ausencia de herramientas practicas y ligeras para resumir textos arabes largos en entornos con recursos limitados: el fine-tuning se realizo en una unica GPU NVIDIA Tesla T4 de Google Colab, con 10.000 muestras de entrenamiento y 1.250 pasos de optimizacion. La ventana de contexto se fija en 1.024 tokens de entrada y 128 tokens de salida, lo que cubre aproximadamente el 86,50% de los articulos del corpus y el 100% de los resumenes de referencia.

Su relevancia actual es limitada pero concreta: se trata de un checkpoint pequeno (1,5 GB en el Hub, pesos en safetensors), desplegable en una GPU de consumo, orientado exclusivamente al arabe y con metricas ROUGE reportadas de forma transparente. No obstante, las descargas y los "likes" registrados en el Hub son cero, la licencia no esta declarada y la evaluacion final solo cubre 200 articulos, por lo que debe considerarse un modelo experimental y no un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, base AraT5v2-base-1024) |
| Parametros totales | 367.508.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada; 128 tokens de salida en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | arabe (codigo `ar`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |
| Tamano del repositorio | 1,5 GB |
| Pipeline | summarization (text2text-generation) |
| Modelo base | UBC-NLP/AraT5v2-base-1024 |
| Dataset de entrenamiento | csebuetnlp/xlsum (subconjunto arabe) |
| Hardware de entrenamiento | NVIDIA Tesla T4 (Google Colab) |
| Descargas / likes en el Hub | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura T5 de AraT5v2: un encoder que procesa el texto de entrada y un decoder que genera el resumen token a token. El fine-tuning se realizo sobre el subconjunto arabe de XL-Sum, con 37.519 muestras de entrenamiento antes de la limpieza y 37.360 despues (se descartaron 159 muestras, conservando el 99,58%), 4.689 muestras de validacion y 4.689 de test. El preprocesado incluyo eliminacion de duplicados, normalizacion Unicode NFC, retirada de articulos con menos de 30 palabras y de resumenes con menos de 5 palabras o de longitud igual o superior al articulo, y verificacion de que no hubiera solapamiento entre particiones.

El entrenamiento efectivo se hizo en dos fases: una prueba con 1.000 articulos (9,13 minutos) y una fase ampliada con 10.000 articulos y 500 de validacion, 1 epoch, learning rate 5e-5, batch size 1 con 8 pasos de acumulacion de gradiente, optimizador Adafactor, weight decay 0,01, warmup ratio 0,1, semilla 42 y 1.250 pasos totales (65,32 minutos). La perdida de validacion descendio de 2,5859 en el paso 250 a 2,4844 en el paso 1250, checkpoint seleccionado como mejor modelo. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Resumen de texto en arabe: genera resumenes cortos a partir de articulos periodisticos de hasta 1.024 tokens.
- Generacion texto-a-texto generica dentro del dominio periodistico del corpus de entrenamiento.
- Manejo de entradas largas: la ventana de 1.024 tokens cubre el 86,50% de los articulos del corpus analizado.
- Salidas acotadas: el decoder se entrena con un maximo de 128 tokens, adecuado para resumenes de 14 a 127 tokens.
- Capacidad multilingue: no disponible; el modelo esta orientado solo al arabe.
- Tool calling / function calling: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Resumen de noticias en agencias y medios arabes: el modelo puede condensar articulos de hasta 1.024 tokens en resumenes de menos de 128 tokens, con ROUGE-1 de 29,755 en el conjunto de test, lo que lo hace util como primera pasada de triaje editorial.
- Moderacion y clasificacion previa de contenido: generar un resumen corto de cada articulo permite indexar y filtrar grandes volumenes de texto arabe antes de revision humana.
- Sistemas de alertas y boletines: integrar el modelo en un pipeline que resuma noticias entrantes y las envie como boletines breves a subscriptores.
- Investigacion academica en PLN arabe: sirve como linea base reproducible de fine-tuning de AraT5v2 sobre XL-Sum, con hiperparametros y metricas documentados.
- Prototipado en entornos de bajos recursos: al caber en una GPU Tesla T4 y ocupar 1,5 GB en disco, es viable en notebooks gratuitas y en estaciones de trabajo modestas.
- Generacion de resumenes para accesibilidad: producir versiones condensadas de articulos largos para lectores con dificultades de lectura o para interfaces de solo audio.
- Enriquecimiento de datasets: usar el modelo para pre-anotar resumenes que luego se revisan manualmente en la construccion de nuevos corpus.

## Benchmarks y rendimiento

Resultados reportados por el autor. La comparativa interna usa 20 articulos de validacion con los mismos ajustes de generacion; la evaluacion final usa 200 articulos aleatorios del conjunto de test (random state 42), con tokenizer especifico para arabe en ROUGE y `bert-base-multilingual-cased` en BERTScore.

| Modelo / etapa | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---:|---:|---:|
| Modelo base sin fine-tuning | 4,265 | 0,000 | 4,265 |
| Fine-tuning con 1.000 articulos | 19,838 | 7,428 | 16,614 |
| Fine-tuning con 10.000 articulos | 26,439 | 10,694 | 21,384 |

Evaluacion final sobre 200 articulos de test:

| Metrica | Resultado (escala 0-100) |
|---|---:|
| ROUGE-1 | 29,755 |
| ROUGE-2 | 14, x (valor truncado en la model card) |
| ROUGE-L | no disponible (truncado en la model card) |
| BERTScore | no disponible (truncado en la model card) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con otros modelos de resumen en arabe.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB de pesos mas activaciones y cache de atencion; en la practica, entre 2 y 3 GB para entradas de 1.024 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 0,75 GB de pesos, con un total estimado de 1,5 a 2 GB.
- GPU recomendadas: NVIDIA Tesla T4 (la usada en el entrenamiento), cualquier GPU con al menos 4 GB de VRAM; tambien cabe en CPU para inferencia por lotes pequenos.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas; incluso en GPUs de 4 GB en fp16.
- Opciones de despliegue: transformers con PyTorch (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se distribuyen pesos GGUF.
- Latencia y throughput: no disponibles; el autor no reporta tiempos de inferencia, solo tiempos de entrenamiento (9,13 minutos para la prueba con 1.000 muestras y 65,32 minutos para la fase de 10.000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakinaSaif/Arabic-Smart-Summarizer | 367.508.736 | 1.024 entrada / 128 salida | Fine-tuning de AraT5v2 sobre XL-Sum arabe | no disponible | Hugging Face, 0 descargas |
| UBC-NLP/AraT5v2-base-1024 (modelo base) | 367.508.736 | 1.024 | T5 preentrenado en arabe, sin fine-tuning especifico de resumen | no disponible en la informacion proporcionada | Hugging Face |
| mT5-base | ~580 millones | 512-1.024 segun configuracion | T5 multilingue preentrenado | Apache 2.0 (segun la informacion habitual del modelo, no verificada aqui) | Hugging Face |
| AraBART | ~139 millones | 1.024 | BART para arabe | no disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria (encoder-decoder para arabe). No se dispone de datos de rendimiento de los alternativos en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de ROUGE.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Entrenamiento muy limitado: solo 1 epoch sobre 10.000 de las 37.360 muestras disponibles, lo que sugiere margen de mejora y riesgo de infraentrenamiento.
- Evaluacion reducida: la evaluacion final se hizo sobre 200 articulos, con resultados de ROUGE-2, ROUGE-L y BERTScore truncados en la model card; la fiabilidad estadistica es baja.
- Dominio restringido: entrenado exclusivamente con articulos periodisticos de XL-Sum; el rendimiento en otros generos (literario, tecnico, conversacional) no esta evaluado.
- Riesgo de alucinacion: como todo modelo generativo secuencia-a-secuencia, puede introducir contenido no presente en el texto original; no se reportan medidas de fidelidad factual.
- Sesgos: no se documenta analisis de sesgos; el corpus XL-Sum procede de medios de comunicacion y puede heredar sus sesgos editoriales.
- Idioma unico: solo arabe; no se garantiza comportamiento correcto con texto en otros idiomas o con arabe dialectal.
- Longitud de entrada: los articulos de mas de 1.024 tokens (aproximadamente el 13,5% del corpus analizado) se truncan, lo que puede perder informacion relevante.
- Estado experimental: 0 descargas y 0 likes en el Hub, sin mantenimiento documentado; no hay garantia de soporte ni de actualizaciones.
- Repositorio de 1,5 GB para 367 millones de parametros: el tamano sugiere que puede incluir checkpoints intermedios o artefactos adicionales, lo que conviene verificar antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/Arabic-Smart-Summarizer
- Modelo base AraT5v2-base-1024: https://huggingface.co/UBC-NLP/AraT5v2-base-1024
- Dataset XL-Sum: https://huggingface.co/datasets/csebuetnlp/xlsum
