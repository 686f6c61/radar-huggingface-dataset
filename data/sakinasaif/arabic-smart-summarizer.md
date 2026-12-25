# SakinaSaif/Arabic-Smart-Summarizer

## Resumen
Arabic Smart Summarizer es un modelo de generacion de texto especializado en resumen extractivo y abstractivo de articulos en arabe, desarrollado por SakinaSaif como proyecto academico de procesamiento de lenguaje natural. Parte del modelo preentrenado UBC-NLP/AraT5v2-base-1024 y se ha afinado mediante fine-tuning supervisado sobre el subconjunto arabe del corpus XL-Sum.

El modelo resuelve la tarea de tomar un articulo en arabe de hasta 1024 tokens y producir un resumen de hasta 128 tokens. Con 367.508.736 parametros y arquitectura T5 encoder-decoder, es un modelo de tamano medio apto para despliegue en GPU de consumo. Su relevancia radica en cubrir una laguna habitual en herramientas de resumen: el arabe cuenta con menos modelos afinados y evaluados que el ingles o el castellano.

La ficha se elabora a partir de los metadatos y la model card publicados en Hugging Face. El autor reporta mejoras sustanciales de ROUGE tras el fine-tuning, si bien la evaluacion se limita a un subconjunto de 20 y 200 articulos y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder) |
| Parametros totales | 367.508.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de entrada; 128 tokens de salida en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura T5 de AraT5v2-base-1024: un encoder que procesa el articulo de entrada y un decoder que genera el resumen token a token. El autor indica que el entrenamiento se realizo en Google Colab sobre una NVIDIA Tesla T4.

El fine-tuning emplea el subconjunto arabe de XL-Sum (articulos de noticias con resumenes de referencia). Tras la limpieza se conservaron 37.360 articulos de entrenamiento de los 37.519 originales (se descartaron 159), con 4.689 articulos de validacion y 4.689 de test. La limpieza incluyo eliminacion de duplicados articulo-resumen, normalizacion Unicode NFC, descarte de articulos con menos de 30 palabras y de resumenes con menos de 5 palabras o de longitud igual o superior al articulo.

El entrenamiento final se realizo sobre 10.000 articulos de entrenamiento y 500 de validacion, durante 1 epoca, con learning rate 5e-5, batch size 1, acumulacion de gradientes de 8 pasos, optimizador Adafactor, weight decay 0,01, warmup ratio 0,1, semilla 42 y 1250 pasos de entrenamiento (65,32 minutos). Se guardaron checkpoints cada 250 pasos y se selecciono el mejor segun la perdida de validacion. La perdida de validacion descendio de 2,5859 en el paso 250 a 2,4844 en el paso 1250.

## Capacidades
- Generacion de resumenes de articulos en arabe a partir de textos de hasta 1024 tokens.
- Resumenes de hasta 128 tokens, adecuados para titulares o sintesis breve.
- Procesamiento exclusivamente en arabe; no hay soporte multilingue documentado.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento (thinking) ni capacidades de vision o audio.
- Aplicable a articulos de noticias, que es la distribucion del corpus de entrenamiento (XL-Sum).

## Casos de uso
- Resumen de articulos de prensa en arabe: el modelo toma un articulo de hasta 1024 tokens y devuelve una sintesis de hasta 128 tokens, util para boletines o alertas informativas.
- Moderacion y triage de contenido: reducir articulos extensos a un resumen breve permite clasificar y priorizar informacion antes de revision humana.
- Sistemas de lectura rapida en aplicaciones moviles: integrar el modelo en un backend para mostrar un resumen previo al articulo completo en interfaces en arabe.
- Generacion de boletines automaticos: agregar varios articulos resumidos por el modelo en un informe diario para equipos de analisis de medios.
- Indexacion y busqueda semantica: usar el resumen como representacion compacta del articulo para mejorar la recuperacion de informacion en corpus arabes.
- Apoyo a la traduccion: resumir primero el articulo en arabe y traducir despues el resumen, reduciendo el coste frente a traducir el texto completo.
- Prototipado academico de NLP en arabe: servir como punto de partida para investigaciones de resumen en arabe con un checkpoint afinado y evaluado.

## Benchmarks y rendimiento
El autor reporta resultados de ROUGE medidos sobre el mismo conjunto de 20 articulos de validacion, con los mismos ajustes de generacion:

| Modelo | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---:|---:|---:|
| Modelo base sin fine-tuning | 4,265 | 0,000 | 4,265 |
| Fine-tuning sobre 1.000 articulos | 19,838 | 7,428 | 16,614 |
| Fine-tuning sobre 10.000 articulos | 26,439 | 10,694 | 21,384 |

La model card menciona una evaluacion final sobre 200 articulos de test (random state 42) con ROUGE-1 y otras metricas, pero el texto disponible esta truncado y no se incluyen los valores numericos de esa evaluacion final, ni resultados de BERTScore pese a que la etiqueta los cita. No hay datos de benchmarks comparativos frente a otros modelos.

## Requisitos de hardware
- En fp32 los 367,5 millones de parametros ocupan aproximadamente 1,5 GB de pesos, lo que exige al menos ~2-3 GB de VRAM adicionales para activaciones y estados.
- En fp16/bf16 el modelo ronda los 0,74 GB de pesos y cabria en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 con holgura.
- El autor entrenó sobre una NVIDIA Tesla T4, por lo que la inferencia es viable en hablar de GPU de 16 GB o menos.
- Despliegue mediante la libreria transformers (python), con compatibilidad declarada con text-generation-inference y endpoints. No se documenta formato GGUF ni soporte para llama.cpp u Ollama.
- Latencia y throughput no disponibles; el modelo es encoder-decoder (no autoregresivo unidireccional) y no requiere tanto caching como un decoder-only.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arabe | Licencia | Notas |
|---|---:|---:|---|---|---|
| SakinaSaif/Arabic-Smart-Summarizer | 367,5 M | 1024 entrada / 128 salida | Si (solo) | no disponible | Afinado sobre XL-Sum arabe; ROUGE-1 26,439 en 20 articulos |
| UBC-NLP/AraT5v2-base-1024 | ~367,5 M | 1024 | Si | no disponible | Modelo base sin fine-tuning para resumen; ROUGE-1 4,265 en la misma muestra |
| SakinaSaif/Arabic-Smart-Summarizer (checkpoint 1.000 articulos) | 367,5 M | 1024 | Si | no disponible | ROUGE-1 19,838, ROUGE-L 16,614 |
| Otros modelos de resumen en arabe | no disponible | no disponible | no disponible | no disponible | no se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- Licencia no declarada: no puede asumirse uso comercial. Debe verificarse con el autor antes de cualquier despliegue productivo.
- El fine-tuning final emplea solo 10.000 articulos de los 37.360 disponibles y 1 epoca, por lo que el modelo probablemente no ha explotado todo el corpus.
- Evaluacion con muestras pequenas (20 articulos para la comparativa intermedia; 200 para el test final) y sin resultados completos publicados; la varianza de ROUGE en muestras tan pequenas es alta.
- Riesgo de alucinacion y de resumenes incompletos o con repeticiones, como el propio autor observo en el modelo base.
- Entrenado exclusivamente con noticias en arabe: el rendimiento en otros generos (tecnico, legal, conversacional) no esta documentado.
- Ventana de entrada limitada a 1024 tokens: articulos mas largos deben truncarse o dividirse, con perdida de informacion.
- Resumen limitado a 128 tokens: no apto para sintesis extensas.
- Sin garantias sobre sesgos en contenido arabigo ni sobre dialectos no estandar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/Arabic-Smart-Summarizer
- Space de demostracion: https://huggingface.co/spaces/SakinaSaif/Arabic-Smart-Summarizer
- Dataset XL-Sum: https://huggingface.co/datasets/csebuetnlp/xlsum
- Modelo base AraT5v2-base-1024: https://huggingface.co/UBC-NLP/AraT5v2-base-1024
