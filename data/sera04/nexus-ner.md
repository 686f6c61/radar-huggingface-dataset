# Sera04/nexus-ner

## Resumen

nexus-ner es un modelo de reconocimiento de entidades nombradas (NER) con soporte de entidades anidadas, desarrollado por el usuario Sera04, y disenado especificamente para un sistema RAG sobre un grafo de conocimiento centrado en noticias de Kazajistan. El modelo procesa textos en ruso y kazajo, ademas de textos que mezclan ambos idiomas, y extrae entidades en dos capas: una capa interna con personas, organizaciones, lugares e instalaciones, y una capa externa con posiciones, leyes y documentos, eventos y productos.

Se basa en XLM-RoBERTa large con dos cabezas de clasificacion de tokens, una por capa, lo que permite detectar entidades solapadas o anidadas en una sola pasada. Acepta documentos completos mediante ventana deslizante de 512 tokens. El modelo no distribuye pesos, codigo ni datos de entrenamiento: la model card solo publica resultados de evaluacion y el registro de desarrollo.

La relevancia actual radica en sus resultados estrictos F1 sobre benchmarks abiertos en kazajo y ruso, especialmente en KazNERD, Collection5 y FactRuEval-2016, donde alcanza valores altos en persona y lugar y valores mas modestos en organizacion y otros tipos, atribuidos a diferencias de convenciones de anotacion. Es un caso practico de NER para idiomas de bajos recursos y textos de noticias reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large con dos cabezas de token-classification para entidades anidadas |
| Parametros totales | No disponible (base XLM-RoBERTa large, sin desglose publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana deslizante sobre documentos completos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso, kazajo y textos que mezclan ambos |
| Licencia | Otra (no estándar; pesos no distribuidos) |
| Formato de pesos | No disponible (el autor indica que no se distribuyen pesos, codigo ni datos) |

Capas de entidades segun la model card:

| Capa | Tipos |
|---|---|
| Interna | persona, organizacion, lugar, instalacion |
| Externa | posicion, ley/documento, evento, producto |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa large y anade dos cabezas de clasificacion de tokens para resolver NER anidado en una sola pasada: una cabeza detecta la capa interna (persona, organizacion, lugar, instalacion) y la otra la capa externa (posicion, ley/documento, evento, producto). La entrada se segmenta con una ventana deslizante de 512 tokens para cubrir articulos de noticias, publicaciones y comentarios completos.

El entrenamiento combino datos propios con KazNERD mediante etiquetas parciales, de modo que el modelo no aprende en los puntos donde las convenciones de anotacion discrepan. El autor documenta que el ajuste fino solo con KazNERD mejoraba +14 F1 en ese test pero degradaba entre 8 y 16 F1 en su propio conjunto de prueba, tanto en la capa simple como en la anidada. Collection5 y FactRuEval-2016 se usaron solo para evaluacion, sin entrenamiento. KazNERD se empleo para evaluacion y como fuente parcial de entrenamiento (persona, lugar, posicion). No se indica el numero total de tokens de entrenamiento ni la composicion detallada del dataset propio. No se menciona uso de RLHF o DPO.

## Capacidades

- Reconocimiento de entidades nombradas en ruso y kazajo, incluidos textos que alternan ambos idiomas.
- NER anidado: deteccion simultanea de dos capas de entidades en una sola pasada.
- Tipos de entidad: persona, organizacion, lugar, instalacion, posicion, ley o documento, evento y producto.
- Procesamiento de documentos completos mediante ventana deslizante de 512 tokens, orientado a articulos de noticias, publicaciones y comentarios.
- Evaluacion publicada con metrica F1 estricta (coincidencia exacta de tipo y limites) y tambien con coincidencias solapadas.
- Diseñado como capa de extraccion de entidades para un sistema RAG sobre grafo de conocimiento.
- No se documentan capacidades de generacion de texto, *tool calling*, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Extraccion de entidades para un grafo de conocimiento de noticias: el modelo detecta personas, organizaciones, lugares y entidades de nivel superior en articulos completos, lo que permite construir nodos y relaciones de forma automatizada.
- Analitica de medios en Kazajistan: con F1 estricto de 97,6 en persona y 87,1 en lugar sobre KazNERD, es adecuado para monitorizar menciones de figuras publicas y ubicaciones en medios en kazajo.
- Procesamiento de noticias en ruso: sobre Collection5 logra 96,9 en persona y 82,9 en lugar, lo que permite indexar y enlazar entidades en corpus de noticias rusas.
- Resolucion de entidades anidadas en documentos legales o administrativos: la capa externa reconoce leyes o documentos y posiciones, util para vincular cargos con organizaciones mencionadas en el mismo texto.
- Enriquecimiento de publicaciones y comentarios para sistemas de recuperacion: la ventana deslizante de 512 tokens permite procesar textos breves de redes sociales y alimentar un indice de entidades.
- Normalizacion de entidades en flujos de analisis de riesgo reputacional: al detectar organizaciones y eventos en un mismo documento, el modelo facilita la asociacion de senales entre personas y entidades en noticias recientes.
- Limpieza previa a tareas de enlazado de entidades (entity linking): las etiquetas de tipo y los limites de entidad sirven como entrada para fases posteriores de desambiguacion y vinculacion a bases de conocimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card con F1 estricto (un acierto solo cuenta si coinciden tipo y limites exactos):

| Benchmark | Idioma | Persona | Organizacion | Lugar | Todos los tipos reportados |
|---|---|---:|---:|---:|---:|
| KazNERD test | kk | 97,6 | 72,5 | 87,1 | 84,7 (8 tipos) |
| Collection5 | ru | 96,9 | 69,2 | 82,9 | 84,1 |
| FactRuEval-2016 test | ru | 94,8 | 64,4 | 86,1 | 80,1 |

Datos adicionales publicados:

| Comparacion | Resultado |
|---|---|
| F1 con coincidencias solapadas, Collection5 | 91,9 |
| F1 con coincidencias solapadas, KazNERD | 89,6 |
| F1 estricto en KazNERD (8 tipos compartidos) frente a `yeshpanovrustem/xlm-roberta-large-kaznerd`, entrenado con las mismas reglas | 96,2 frente a 96,2 |
| Discrepancias revisadas en el test de KazNERD | 281; el referente correcto en 189 casos; 65 anotaciones corregidas (aprox. 1,3 % de 5106 entidades) |
| Inconsistencia de etiquetas en KazNERD para entidades frecuentes | 0,2 % en personas, 0,6 % en ciudades |

## Requisitos de hardware

- No se publican pesos, por lo que no se puede ejecutar inferencia localmente con esta version; todos los requisitos son estimaciones basadas en XLM-RoBERTa large y no estan confirmados por el autor.
- VRAM estimada para inferencia en precision completa o fp16: aproximadamente 1,1 a 2,2 GB de memoria para los parametros (XLM-RoBERTa large ronda los 560 millones de parametros), mas memoria de activaciones escalada con el tamano de lote y la longitud de secuencia.
- GPU recomendadas: una GPU consumer con 8 GB o mas (por ejemplo, RTX 3060, RTX 4070, RTX 4090) es suficiente para inferencia en secuencias de 512 tokens; para lotes grandes o despliegues con alta concurrencia se recomienda A100 o H100.
- Cabe en GPU consumer: si, segun la estimacion anterior, aunque no verificable por falta de pesos publicados.
- Opciones de despliegue: no disponibles en el repositorio actual porque no se distribuyen pesos ni codigo; los formatos compatibles no estan confirmados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad de pesos |
|---|---|---:|---:|---|---|---|
| nexus-ner (Sera04) | XLM-RoBERTa large, doble cabeza NER anidado | No disponible | 512 tokens | F1 estricto 84,7 en KazNERD, 84,1 en Collection5, 80,1 en FactRuEval-2016 | Otra | No distribuidos |
| `yeshpanovrustem/xlm-roberta-large-kaznerd` | XLM-RoBERTa large, cabeza NER | ~560 millones (no confirmado en la model card de nexus-ner) | No disponible | 96,2 F1 estricto en 8 tipos compartidos de KazNERD, segun la comparacion del autor | No disponible en la informacion proporcionada | Disponible en Hugging Face, segun el enlace de la model card |

No se identifican en la informacion proporcionada otros modelos comparables de NER anidado para kazajo y ruso.

## Limitaciones y advertencias

- No se publican pesos, codigo ni datos de entrenamiento: el modelo no es utilizable en produccion por terceros en el estado actual.
- La licencia es "other" sin terminos detallados en la informacion disponible; no se puede confirmar si se permite uso comercial.
- Se ha entrenado unicamente con textos de noticias y publicaciones, especialmente de Kazajistan; el rendimiento fuera de ese dominio no esta documentado.
- Los resultados en organizacion, leyes y productos son inferiores a los de persona y lugar, en parte por diferencias de convenciones de anotacion; conviene validar con un conjunto propio antes de usarlo.
- El NER no genera texto: no hay riesgo de alucinacion entendido como generacion libre, pero si de etiquetado incorrecto de limites o tipos de entidad.
- El rendimiento depende de la segmentacion en ventanas de 512 tokens; entidades que cruzan el limite de la ventana pueden quedar mal etiquetadas.
- No se documentan pruebas de sesgo ni evaluaciones en dominios distintos al periodistico.
- La informacion sobre cuantizacion, formato de pesos y requisitos exactos de despliegue no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Sera04/nexus-ner
- Paper de KazNERD (LREC 2022, CC BY 4.0): https://github.com/IS2AI/KazNERD
- Modelo de referencia de los autores de KazNERD: https://huggingface.co/yeshpanovrustem/xlm-roberta-large-kaznerd
