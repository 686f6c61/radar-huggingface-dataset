# Sera04/nexus-ner

## Resumen

Nexus NER es un modelo de reconocimiento de entidades nombradas (NER) con soporte para entidades anidadas, desarrollado por Sera04 como componente del proyecto Nexus, una plataforma de analitica de noticias y grafos RAG centrada en Kazajistan. El modelo procesa textos en ruso y kazajo (incluidos textos que mezclan ambos idiomas) y detecta entidades en dos capas: una capa interna con personas, organizaciones, lugares e instalaciones, y una capa externa con cargos, leyes y documentos, eventos y productos.

El modelo se construye sobre XLM-RoBERTa large con dos cabezas de clasificacion de tokens, disenadas para resolver el problema del NER anidado (una entidad puede contener otra, como un cargo dentro de una organizacion). Acepta documentos completos mediante ventana deslizante de 512 tokens, lo que permite procesar articulos de noticias y publicaciones completas en una sola pasada. Su relevancia radica en que cubre un nicho poco atendido: NER de alta calidad para kazajo y ruso con anidamiento de entidades, evaluado en benchmarks abiertos como KazNERD, Collection5 y FactRuEval-2016.

Es importante senalar que el autor no distribuye pesos, codigo ni datos de entrenamiento: la pagina de Hugging Face solo publica resultados y el registro de desarrollo del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large con dos cabezas de clasificacion de tokens (NER anidado en dos capas) |
| Parametros totales | no disponible (el modelo base XLM-RoBERTa large tiene aproximadamente 560 M, pero el autor no lo confirma) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana deslizante sobre documentos completos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ruso (ru), kazajo (kk) y textos que mezclan ambos |
| Licencia | other (sin especificar terminos concretos) |
| Formato de pesos | no disponible (los pesos no se distribuyen) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa large y anade dos cabezas de token classification para resolver el NER anidado: la capa interna etiqueta person, organisation, place y facility; la capa externa etiqueta position, law/document, event y product. La inferencia se realiza con ventana deslizante de 512 tokens para cubrir documentos completos (articulos de noticias, publicaciones, comentarios).

El entrenamiento combino datos propios del proyecto Nexus (articulos y publicaciones de 2025-2026) con KazNERD mediante etiquetado parcial (partial labels), de modo que el modelo no aprende donde los dos estandares de anotacion discrepan. El autor documenta que el fine-tuning solo con KazNERD producia una ganancia de +14 F1 en el test de KazNERD pero una perdida de 8-16 F1 en su propio conjunto de evaluacion; el entrenamiento conjunto con etiquetas parciales preservo las ganancias en ambos dominios. No se especifica el numero total de tokens de entrenamiento ni si se aplico RLHF/DPO (no aplica en un modelo discriminativo de NER).

## Capacidades

- Reconocimiento de entidades nombradas en dos capas anidadas: capa interna (persona, organizacion, lugar, instalacion) y capa externa (cargo, ley/documento, evento, producto).
- Procesamiento de documentos completos mediante ventana deslizante de 512 tokens.
- Soporte bilingue ruso-kazajo, incluidos textos que mezclan ambos idiomas.
- Especializacion en texto periodistico y publicaciones de redes sociales (dominio de noticias).
- Capacidad de adaptacion a estandares de anotacion distintos mediante entrenamiento con etiquetas parciales.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de razonamiento extendido (es un modelo exclusivamente de token classification).

## Casos de uso

- Analisis de noticias en Kazajistan: extraccion de personas, organizaciones, lugares y cargos de articulos completos en ruso y kazajo para alimentar pipelines de analitica periodistica.
- Construccion de grafos de conocimiento: las entidades anidadas (por ejemplo, un cargo dentro de una organizacion, o una ley asociada a un evento) permiten enlazar hechos en un grafo RAG, tal como plantea el proyecto Nexus.
- Monitorizacion de medios y redes sociales: procesamiento de publicaciones y comentarios para detectar menciones a entidades relevantes en tiempo casi real.
- Sistemas de alerta temprana: seguimiento de eventos, productos y documentos legales en fuentes de noticias para detectar cambios regulatorios o lanzamientos.
- Enriquecimiento de bases de datos documentales: indexacion de archivos historicos de noticias con entidades etiquetadas para busqueda semantica.
- Investigacion en PLN para lenguas turquicas: uso como referencia o baseline en tareas de NER en kazajo, donde los recursos abiertos son escasos.
- Analisis de discurso politico: extraccion de cargos, personas y organizaciones para estudiar relaciones de poder en medios de comunicacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (F1 estricto, es decir, coincidencia exacta de tipo y limites):

| Benchmark | Idioma | Person | Organisation | Place | Todos los tipos reportados |
|---|---|---:|---:|---:|---:|
| KazNERD (test) | kk | 97.6 | 72.5 | 87.1 | 84.7 (8 tipos) |
| Collection5 | ru | 96.9 | 69.2 | 82.9 | 84.1 |
| FactRuEval-2016 (test) | ru | 94.8 | 64.4 | 86.1 | 80.1 |

Notas del autor: el modelo no se entreno con Collection5 ni FactRuEval, y KazNERD se uso solo para person/place/position. Con coincidencia de solapamiento, el F1 es 91.9 en Collection5 y 89.6 en KazNERD. Entrenado bajo las reglas de anotacion de KazNERD, el modelo iguala al modelo publico de los autores de KazNERD (`yeshpanovrustem/xlm-roberta-large-kaznerd`) con 96.2 frente a 96.2 de F1 estricto en los 8 tipos compartidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un XLM-RoBERTa large (aproximadamente 560 M de parametros) en FP32 ocupa alrededor de 2,2 GB de pesos; en FP16 alrededor de 1,1 GB. La VRAM total depende del tamano de batch y de la ventana de 512 tokens.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente para inferencia en FP16, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con 4 GB o mas de VRAM, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: no disponibles, ya que los pesos no se distribuyen. En caso de disponer de ellos, seria compatible con frameworks de token classification como Hugging Face Transformers, vLLM o TGI, pero no hay confirmacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus NER (Sera04) | XLM-RoBERTa large (aprox. 560 M) | 512 tokens (ventana deslizante) | 84.7 F1 estricto en KazNERD; 84.1 en Collection5; 80.1 en FactRuEval | other | Pesos no distribuidos |
| `yeshpanovrustem/xlm-roberta-large-kaznerd` | XLM-RoBERTa large | 512 tokens | 96.2 F1 estricto en los 8 tipos compartidos de KazNERD (segun comparativa del autor) | no disponible | Pesos publicos en Hugging Face |
| Modelos NER rusos basados en XLM-R o ruBERT | Variable | 512 tokens | No disponible en la informacion proporcionada | Variable | Publicos en Hugging Face |

La comparativa se limita a los datos aportados por el autor; no se dispone de informacion sobre otros modelos comparables en kazajo o ruso con NER anidado.

## Limitaciones y advertencias

- Los pesos, el codigo y los datos de entrenamiento no se distribuyen: el modelo no es utilizable en produccion por terceros, solo se publican resultados.
- La licencia es "other" sin terminos concretos, por lo que no se puede determinar si el uso comercial estaria permitido.
- El rendimiento en organizaciones, leyes y productos es inferior (F1 estricto entre 64 y 72), en parte por diferencias de estandar de anotacion, no solo por errores del modelo.
- El modelo esta especializado en texto periodistico y publicaciones de 2025-2026; su rendimiento en otros dominios (texto clinico, legal, tecnico) no esta evaluado.
- La ventana de 512 tokens con solapamiento puede introducir errores en entidades que cruzan los limites de ventana.
- No se han documentado sesgos especificos, pero al entrenarse con noticias de Kazajistan podria reflejar sesgos de las fuentes utilizadas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si puede haber falsos positivos o etiquetas incorrectas en entidades ambiguas.
- El modelo no cubre otros idiomas distintos del ruso y el kazajo, ni tareas distintas de NER.

## Enlaces

- Hugging Face: https://huggingface.co/Sera04/nexus-ner
- KazNERD (repositorio): https://github.com/IS2AI/KazNERD
- Modelo de referencia de los autores de KazNERD: https://huggingface.co/yeshpanovrustem/xlm-roberta-large-kaznerd
