# ronke21/HEntailment-DictaLM-3.0-1.7B-Instruct-lora-hentailment

## Resumen

HEntailment-DictaLM-3.0-1.7B-Instruct-lora-hentailment es un adaptador LoRA publicado por ronke21 (Ron Keinan) sobre el modelo base dicta-il/DictaLM-3.0-1.7B-Instruct, afinado para inferencia de lenguaje natural (NLI) en hebreo. El adaptador convierte un modelo generativo conversacional de 1.700 millones de parametros en un clasificador de tres clases (implicacion, contradiccion y neutralidad) que responde con una unica palabra hebrea. Se trata, por tanto, de un artefacto de investigacion orientado a una tarea concreta y no de un modelo de proposito general.

El trabajo se enmarca en el articulo "Lost in Translation, Found in Other Benchmarks: Cross-Task Transfer for Natural Language Inference" (Keinan y Tsarfaty, EACL 2027), que estudia la transferencia entre tareas para NLI en hebreo y la fiabilidad de los benchmarks traducidos. El adaptador se entrena sobre el conjunto HEntailment, que agrega cinco fuentes de datos y 15.000 filas balanceadas por clase. Su relevancia actual radica en que demuestra que un modelo generativo pequeno, mediante un ajuste LoRA de coste reducido, alcanza resultados de macro-F1 cercanos a 0,98 en varios conjuntos de prueba en hebreo nativo.

La arquitectura subyacente es la del modelo base, un transformer decoder-only de 1.700 millones de parametros con instrucciones, sobre el que se aplica un adaptador de rango bajo (r=16) que ocupa apenas 0,1 GB. El contexto maximo, los tipos de cuantizacion y los detalles del preentrenamiento del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base DictaLM-3.0-1.7B-Instruct) con adaptador LoRA (r=16, alpha=32, dropout=0.05) |
| Parametros totales | 1.700 millones (modelo base); el adaptador LoRA anade un subconjunto reducido de pesos entrenables (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 (el adaptador); se aplica tambien la licencia del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base debe cargarse por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DictaLM-3.0-1.7B-Instruct, un modelo generativo decoder-only de 1.700 millones de parametros especializado en hebreo. El ajuste utiliza LoRA con rango 16, alpha 32 y dropout 0,05, con tasa de aprendizaje 1e-4, hasta 3 epocas, optimizador paged AdamW de 8 bits y semilla 42, seleccionando el mejor checkpoint por perdida de validacion. El entrenamiento emplea el conjunto HEntailment, que agrega cinco fuentes y suma 15.000 filas balanceadas por clase.

La innovacion principal no reside en la arquitectura sino en el enfoque de evaluacion y en el formato de salida: el modelo genera hasta 8 tokens nuevos en modo greedy y la respuesta se normaliza a una de las tres etiquetas hebreas (היסק para implicacion, סתירה para contradiccion y ניטרלי para neutralidad). El articulo asociado analiza la transferencia entre tareas y cuestiona la validez de los benchmarks de NLI traducidos al hebreo, lo que explica el contraste de rendimiento entre los conjuntos nativos y los traducidos. No se documentan en la informacion disponible detalles sobre el dataset de preentrenamiento del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Clasificacion de inferencia de lenguaje natural (NLI) en hebreo con tres etiquetas: implicacion, contradiccion y neutralidad.
- Generacion de texto breve y controlada: la salida se limita a una palabra de etiqueta tras la normalizacion.
- Razonamiento sobre pares de frases (premisa e hipotesis) en hebreo.
- Evaluacion determinista mediante decodificacion greedy (do_sample=False), lo que favorece la reproducibilidad.
- Capacidad conversacional heredada del modelo base Instruct, aunque el adaptador esta especializado en la tarea NLI.
- Soporte de tool calling y function calling: no documentado para el adaptador.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso

- Deteccion de contradicciones en documentacion legal o contractual en hebreo: el modelo compara pares de clausulas y senala si una implica, contradice o es neutral respecto a la otra, con un macro-F1 de 0,946 en HeSum.
- Verificacion de hechos sobre resumenes: dado un resumen y una frase de apoyo, el adaptador determina si el resumen se deduce del texto fuente, aprovechando su rendimiento en HebSummaries (0,938).
- Filtrado de pares de preguntas y respuestas: en pipelines de control de calidad de bases de conocimiento, el modelo valida si una respuesta se sigue logicamente de la pregunta y el contexto (QASem, 0,945).
- Deteccion de parafrasis en motores de busqueda o deduplicacion: con un macro-F1 de 0,975 en Hebrew-Paraphrase, sirve para agrupar documentos casi identicos en hebreo.
- Enriquecimiento de datasets de entrenamiento: se puede usar como etiquetador automatico para generar pares NLI a escala antes de una revision humana, dado su bajo coste computacional (1.700 millones de parametros).
- Investigacion en PLN semitico: como referencia reproducible (semilla 42, hiperparametros documentados) para estudiar la transferencia entre tareas y la fiabilidad de benchmarks traducidos.
- Moderacion de contenido basada en implicacion: comprobar si una afirmacion de un usuario se deduce de una politica publicada, con umbrales de confianza ajustables.

## Benchmarks y rendimiento

Resultados de macro-F1 en el conjunto de prueba, comparando el modelo (semilla 42) con la media y desviacion tipica del articulo sobre las semillas 42, 43 y 44:

| Conjunto de prueba | Este modelo (semilla 42) | Articulo: media ± DE |
|---|---:|---:|
| HeQ | 0,980 | 0,978 ± 0,003 |
| QASem | 0,945 | 0,946 ± 0,001 |
| HeSum | 0,946 | 0,943 ± 0,003 |
| HebSummaries | 0,938 | 0,937 ± 0,001 |
| Hebrew-Paraphrase | 0,975 | 0,975 ± 0,001 |
| HebNLI (traducido) | 0,619 | 0,630 ± 0,014 |
| LCHAIM (traducido) | 0,383 | 0,396 ± 0,011 |

Los cinco primeros conjuntos son pruebas de HEntailment en hebreo nativo; HebNLI y LCHAIM son benchmarks traducidos y muestran una caida notable del rendimiento, coherente con la tesis del articulo sobre la transferencia entre tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 requiere aproximadamente 3,4 GB solo para los pesos, mas memoria para el contexto y el adaptador; en cuantizacion de 8 bits rondaria los 1,7-2 GB y en 4 bits cerca de 1 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o L40S para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); tecnicamente compatible con vLLM o TGI si se fusiona el adaptador en el modelo base, aunque no esta documentado por el autor.
- Latencia y throughput estimados: no disponibles. La generacion se limita a 8 tokens nuevos, lo que mantiene la latencia baja en comparacion con tareas generativas abiertas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEntailment-DictaLM-3.0-1.7B-Instruct-lora-hentailment | 1.700 M (base) + LoRA | no disponible | NLI en hebreo | Apache 2.0 | Hugging Face (18 descargas) |
| dicta-il/DictaLM-3.0-1.7B-Instruct | 1.700 M | no disponible | Generacion de texto en hebreo | no disponible en la informacion | Hugging Face |
| Modelos NLI multilingues basados en XLM-R | no disponible | no disponible | NLI multilingue | variable | Hugging Face |
| Modelos NLI en hebreo del articulo (medias por semilla) | no disponible | no disponible | NLI en hebreo | no disponible | Articulo y repositorio |

La comparacion directa con alternativas especializadas en NLI hebreo no puede completarse con los datos disponibles; el propio articulo ofrece las medias multi-semilla como referencia mas fiable que un unico checkpoint.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en NLI en hebreo; no debe esperarse un comportamiento generativo general util.
- Rendimiento muy bajo en benchmarks traducidos (LCHAIM, 0,383), lo que desaconseja su uso fuera de dominios nativos o con textos traducidos automaticamente.
- Riesgo de alucinacion en la etiqueta: la salida se normaliza buscando subcadenas hebreas, por lo que una generacion malformada puede producir un valor nulo o incorrecto.
- Dependencia del prompt exacto documentado; cambios en la plantilla pueden alterar los resultados.
- El repositorio tiene muy poca adopcion (18 descargas, 0 likes) y no ha pasado por una validacion externa independiente.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial esta sujeto tambien a la licencia del modelo base, no detallada en la informacion disponible.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a texto adversarial.
- El identificador arXiv (2611.37176) y la fecha de publicacion (2027) deben verificarse antes de citarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-DictaLM-3.0-1.7B-Instruct-lora-hentailment
- Modelo base: https://huggingface.co/dicta-il/DictaLM-3.0-1.7B-Instruct
- Articulo: https://arxiv.org/abs/2611.37176
- Repositorio del proyecto: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
- Dataset HEntailment: https://huggingface.co/datasets/ronke21/HEntailment
