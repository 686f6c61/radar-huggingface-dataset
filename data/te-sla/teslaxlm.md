# te-sla/TeslaXLM

## Resumen

TeslaXLM es un modelo de lenguaje enmascarado (masked language model) de 561 millones de parametros, desarrollado por el proyecto TESLA de la Universidad de Belgrado y financiado por el Fondo para la Ciencia de Serbia. Se construye como un ajuste fino de FacebookAI/xlm-roberta-large sobre corpus del serbio y del serbocroata, con el objetivo de mejorar la cobertura de estas lenguas frente al XLM-R original, cuyo preentrenamiento apenas dedica una fraccion minima de tokens a las lenguas eslavas del sur.

El modelo se presenta explicitamente como bilingue a nivel de escritura: soporta con igualdad de trato la entrada en cirilico y en latin, algo relevante en el ecosistema serbio donde ambas grafias conviven. Segun la model card, el entrenamiento se realizo sobre 20.000 millones de palabras procedentes de corpus como ZNANJE, STARS, Vikipedija, SrpELTeC y kisobran.

Su relevancia actual es acotada: no es un modelo generativo ni conversacional, sino un encoder para tareas de comprension (fill-mask, embeddings, clasificacion, NER). Resulta util como base para pipelines de PLN en serbio y croata, y como alternativa afinada a XLM-R para investigacion linguistica en lenguas eslavas del sur.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large, base FacebookAI/xlm-roberta-large) |
| Parametros totales | 560.392.484 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de XLM-RoBERTa large, 512 tokens segun la arquitectura base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | serbio (sr), croata (hr); serbocroata en general; cirilico y latin |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (repo de 9,0 GB) |

## Arquitectura y entrenamiento

TeslaXLM es un encoder transformer de tipo RoBERTa en su variante multilingue large (XLM-RoBERTa large), con 560 millones de parametros y entrenamiento por enmascaramiento de tokens (masked language modeling). No incorpora componentes MoE, SSM ni atencion lineal; se trata de un ajuste fino sobre el checkpoint de FacebookAI, por lo que conserva la tokenizacion SentencePiece de XLM-R y su ventana de 512 tokens.

El autor documenta el uso de 20.000 millones de palabras de corpus serbios y serbocroatas (ZNANJE, STARS, Vikipedija, SrpELTeC, kisobran). No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion porcentual del dataset, la duracion del ajuste ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de enmascaramiento). La model card incluye graficas de evaluacion comparativa de modelos XLM-R para serbio (fill-mask, precision y distancia semantica), pero sin cifras numericas en el texto.

## Capacidades

- Relleno de mascaras (fill-mask) en serbio y croata, en cirilico y latin.
- Generacion de embeddings contextuales de tokens y frases (hidden states), utiles para similitud semantica y busqueda vectorial.
- Clasificacion de texto y analisis de sentimiento mediante fine-tuning supervisado.
- Reconocimiento de entidades nombradas (NER) y etiquetado de secuencias.
- Similitud semantica entre palabras y frases (ejemplo de distancia coseno documentado en la model card).
- No soporta generacion de texto libre, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo causal.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Busqueda semantica en corpus serbios y croatas: generar embeddings de documentos y consultas para motores de recuperacion vectorial, aprovechando el ajuste especifico al dominio linguistico frente a XLM-R generico.
- Clasificacion de noticias y moderacion de contenido: fine-tuning sobre titulares o comentarios en serbio/croata para deteccion de temas, toxicidad o spam, con soporte indistinto de cirilico y latin.
- Extraccion de entidades en documentos administrativos o historicos: NER sobre textos del corpus SrpELTeC o prensa, utiles en proyectos de humanidades digitales.
- Normalizacion y desambiguacion de grafias: uso de las representaciones del modelo para mapear variantes cirilicas y latinas de un mismo termino en pipelines de limpieza de datos.
- Analisis de similitud y deduplicacion de corpus: calculo de distancias coseno entre embeddings para detectar duplicados o parafrasis en grandes colecciones textuales serbias.
- Punto de partida para ajuste fino en tareas de PLN de bajos recursos: al estar afinado sobre corpus locales, reduce el coste de adaptacion frente a partir de XLM-R original en tareas como etiquetado morfosintactico o analisis de sentimiento.
- Investigacion linguistica comparada: analisis de representaciones internas para estudiar el comportamiento del serbio y el croata en modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye imagenes de evaluacion comparativa de modelos XLM-R para serbio (fill-mask, precision y distancia semantica), pero sin cifras textuales que puedan reproducirse en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo de pesos (560 M de parametros x 4 bytes), mas activaciones y overhead; en la practica, 4-6 GB en GPU.
- VRAM estimada en fp16/bf16: aproximadamente 1,1 GB de pesos; 2-3 GB con overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo cabe holgadamente en GPUs de consumo.
- Despliegue: compatible con transformers (AutoModelForMaskedLM), pipeline de fill-mask, y con servidores de inferencia como TGI o vLLM para embeddings y clasificacion. No se documentan variantes GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, es adecuado para inferencia en tiempo real en CPU para lotes pequenos y en GPU para alto throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TeslaXLM | 560 M | no disponible (heredado de XLM-R large, 512) | sr, hr | CC BY-SA 4.0 | Ajuste fino de XLM-R large sobre 20.000 M de palabras serbias/croatas |
| FacebookAI/xlm-roberta-large | 560 M | 512 | 100 idiomas | MIT | Modelo base; cobertura multilingue amplia pero proporcion minima de serbio/croata |
| BERTic (BERT croata) | ~110 M (base) | 512 | hr, sr, bs, cnr | no disponible en esta ficha | Alternativa regional para serbocroata, de menor tamano |
| EMBEDDIA / ReLDI modelos sr | variable | 512 | sr | variable | Modelos academicos para serbio; comparacion no disponible en detalle |

No se dispone de datos de rendimiento comparativo numerico en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Es un modelo de enmascaramiento: no genera texto libre ni mantiene conversaciones; no debe emplearse como sustituto de un LLM causal.
- Ventana de contexto limitada a 512 tokens (heredada de XLM-R large), insuficiente para documentos largos sin troceado.
- Sesgos potenciales derivados de los corpus de entrenamiento (prensa, Wikipedia, corpus literarios); no se documenta analisis de sesgo en la model card.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera), pero si de predicciones erroneas en fill-mask y clasificacion fuera de dominio.
- Cobertura linguistica restringida a serbio y croata; el rendimiento en otras lenguas eslavas del sur no esta documentado.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obligacion de compartir obras derivadas bajo la misma licencia; revisar implicaciones para productos propietarios.
- El modelo tiene muy poca traccion (23 descargas, 0 likes) y no se documentan validaciones externas; conviene evaluarlo en el dominio concreto antes de produccion.
- No se documentan variantes cuantizadas ni soporte oficial en frameworks de despliegue; la integracion debe hacerse via transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/te-sla/TeslaXLM
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Autor (Mihailo Skoric): https://huggingface.co/procesaur
- Editor (Sasa Petalinkar): https://huggingface.co/tanor
- Proyecto TESLA (computacion): https://tesla.rgf.bg.ac.rs
- Fondo para la Ciencia de Serbia: https://fondzanauku.gov.rs/
- Articulo citado (JuDig 2025, DOI): http://doi.fil.bg.ac.rs/volume.php?pt=eb_ser&issue=judig-2025-1&i=19
- PDF del articulo: http://doi.fil.bg.ac.rs/pdf/eb_ser/judig/2025-1/judig-2025-1-ch19.pdf
- Dataset ZNANJE: https://huggingface.co/datasets/procesaur/ZNANJE
- Dataset STARS: https://huggingface.co/datasets/procesaur/STARS
- Dataset Vikipedija: https://huggingface.co/datasets/procesaur/Vikipedija
- Dataset SrpELTeC: https://huggingface.co/datasets/jerteh/SrpELTeC
- Dataset kisobran: https://huggingface.co/datasets/procesaur/kisobran
