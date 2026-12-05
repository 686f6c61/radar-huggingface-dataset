# yale-cultural-heritage/turion-extract-qwen3.5-4b-entity-coref

## Resumen

Turion Extract Entity Coref es un adaptador LoRA sobre Qwen3.5-4B especializado en reconocimiento de entidades y resolucion de correferencia, desarrollado por Yale Cultural Heritage AI. A diferencia de un modelo generativo, no produce texto libre: cada respuesta es una posicion (span de caracteres) dentro del texto de entrada, lo que lo convierte en una herramienta de extraccion estructurada y verificable. El modelo identifica personas, grupos, organizaciones, lugares y objetos, y enlaza cada mencion (incluidos pronombres que aparecen antes o despues del nombre) con su entidad correspondiente.

Tecnicamente combina dos piezas entrenadas desde cero para esta tarea: un adaptador LoRA (r 32, alpha 64, aplicado a todas las capas lineales del decoder) y las cabezas de extraccion Turion Extract sobre el modelo base Qwen3.5-4B. La inferencia se organiza en dos pasadas forward por pasaje: una pasada "flag" que marca cada entidad en su forma nominal mas completa, y una pasada "resolve" que etiqueta todas las menciones de cada entidad marcada.

Su relevancia actual radica en el nicho: la resolucion de correferencia de alta precision es un cuello de botella clasico en pipelines de humanidades digitales, archivos y patrimonio cultural, donde los textos historicos contienen cadenas de pronombres y descripciones complejas. El modelo esta disenado para integrarse como componente de workflows de chai-engine y ofrece un equilibrio entre precision y trazabilidad (cada mencion es un rango de caracteres auditable).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-4B (transformer con capas de atencion lineal) mas cabezas de extraccion Turion Extract |
| Parametros totales | No disponible (adaptador LoRA r 32, alpha 64; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como cifra; ventana deslizante de 220 palabras con solapamiento de 80 palabras para textos largos |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base se carga en su formato original) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); modelo base Qwen/Qwen3.5-4B descargado aparte (9.3 GB) |

## Arquitectura y entrenamiento

El modelo se compone de un adaptador LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales del decoder de Qwen3.5-4B, junto con las cabezas de extraccion de Turion Extract. Ambas piezas se entrenaron desde cero especificamente para la tarea de entidades y correferencia. Qwen3.5 incorpora capas de atencion lineal, para las que existe un kernel rapido mediante el paquete flash-linear-attention en Linux; sin el, transformers ejecuta una version de referencia mas lenta.

El entrenamiento utiliza un esquema de dos pasadas: la pasada "flag" dispone de cinco campos, uno por tipo de entidad, y etiqueta cada entidad de ese tipo una vez en su nombre mas completo; la pasada "resolve" asigna un campo por entidad marcada y etiqueta todas sus menciones (nombres, descripciones y pronombres). La resolucion del antecedente de un pronombre se lee de la cadena resultante: la mencion anterior mas cercana que no sea pronombre, o la primera posterior cuando el pronombre aparece antes. El modelo fue entrenado con el pasaje repetido dos veces en la peticion (ajuste "echo": true). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de entidades de cinco tipos: persona, grupo, organizacion, lugar y objeto.
- Resolucion de correferencia completa: enlaza nombres, descripciones y pronombres con su entidad, incluyendo pronombres cataforicos (que preceden al nombre).
- Extraccion basada en spans: cada respuesta es un rango de caracteres del texto, no texto generado, lo que elimina el riesgo de alucinacion en la salida.
- Procesamiento de textos largos mediante ventana deslizante (220 palabras, solapamiento de 80) con union de las cadenas entre ventanas.
- Salida estructurada en JSON con spans, tipo de mencion (pronombre o sustantivo), confianza, antecedente y direccion (anterior o posterior).
- Integracion como componente de workflows de chai-engine (tipo "entity_coref.EntityCoref").
- Ejecucion en CPU, CUDA y MPS (Apple Silicon).
- No soporta tool calling, agentes ni generacion de texto libre: es un extractor discriminativo, no un modelo conversacional.

## Casos de uso

- Procesamiento de archivos historicos y fondos documentales: el modelo resuelve cadenas de pronombres y descripciones en textos de patrimonio cultural (su dominio de entrenamiento principal), permitiendo construir indices de personas y lugares citados a lo largo de un corpus.
- Enriquecimiento de metadatos en bibliotecas digitales: extrae entidades y sus menciones de descripciones de manuscritos, registros de catalogo o articulos, y las exporta como JSON con spans verificables para su integracion en bases de datos.
- Construccion de grafos de conocimiento: las cadenas de correferencia permiten agrupar todas las menciones de una misma entidad, facilitando la creacion de nodos y relaciones en grafos de personas, organizaciones y lugares.
- Analisis de articulos largos: con la ventana deslizante, procesa articulos de miles de palabras (el autor reporta unos cuatro minutos para un articulo de 9.680 palabras en un Apple M4 Max) manteniendo la coherencia de las cadenas entre ventanas.
- Preprocesamiento para pipelines de NLP: al ser un extractor determinista basado en spans, sirve como paso previo fiable para tareas posteriores de anotacion, vinculo de entidades o analisis de redes sociales historicas.
- Anotacion asistida para investigadores: la salida con confianza y direccion del antecedente permite a los humanistas revisar y corregir rapidamente anotaciones, reduciendo el trabajo manual en proyectos de humanidades digitales.
- Verificacion y auditoria: al devolver posiciones exactas en el texto, cualquier resultado es rastreable y auditable, lo que encaja en entornos academicos y de archivo donde la trazabilidad es requisito.

## Benchmarks y rendimiento

Resultados sobre documentos no vistos en entrenamiento, con ambas pasadas y sin ejemplos proporcionados:

| Metrica | Pasajes de Wikipedia (403, de 166 articulos) | Escritos a medida (135 / 165) |
|---|---:|---:|
| F1 de entidades | 72,8 | 87,4 / 90,8 |
| F1 de menciones | 80,5 | 93,3 / 93,4 |
| Correferencia, CoNLL F1 | 75,1 | 89,2 / 89,6 |
| Pronombres en la cadena correcta | 85,4% | 92,4% / 93,5% |

Por tipo en los pasajes de Wikipedia (precision / recall): persona 89 / 89. El resto de tipos no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra concreta; el modelo base Qwen3.5-4B ocupa 9,3 GB de pesos, por lo que se recomienda al menos 12-16 GB de VRAM para inferencia comoda en GPU.
- GPU recomendadas: no especificadas por el autor; por tamano del modelo base, son adecuadas GPUs consumer de gama alta (RTX 4090, 24 GB) y profesionales (A100, H100) para mayor throughput.
- Cabe en GPU consumer: si, el modelo base de 4B (9,3 GB) es compatible con GPUs de 12 GB o mas; el adaptador y las cabezas anaden un peso minimo.
- Opciones de despliegue: el modelo se ejecuta como componente de chai-engine; requiere instalar el codigo de inferencia de Turion Extract desde el repositorio de Hugging Face (no esta en PyPI). Dispositivos soportados: cuda, mps y cpu.
- Latencia: en un Apple M4 Max, el pasaje de ejemplo tarda menos de dos segundos una vez cargados los pesos en memoria, y un articulo de 9.680 palabras unos cuatro minutos.
- Aceleracion: en Linux, instalar flash-linear-attention proporciona kernels rapidos para las capas de atencion lineal de Qwen3.5; sin el, se usa una version de referencia mas lenta.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos de resolucion de correferencia o reconocimiento de entidades comparables en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- Es un extractor discriminativo, no un generador: no puede producir texto, responder preguntas ni mantener conversaciones.
- Depende de un ecosistema especifico (chai-engine y el codigo de Turion Extract, que no esta en PyPI), lo que anade complejidad de despliegue frente a un modelo estandar de transformers.
- La ventana deslizante de 220 palabras con solapamiento de 80 puede introducir errores en la union de cadenas en textos muy largos o con entidades que cruzan ventanas.
- El rendimiento cae en pasajes de Wikipedia (F1 de entidades 72,8; CoNLL F1 75,1) respecto a textos escritos a medida (hasta 90,8 y 89,6), lo que sugiere sensibilidad al dominio y al estilo del texto.
- Requiere el modelo base Qwen3.5-4B (9,3 GB) ademas del adaptador, lo que incrementa los requisitos de almacenamiento y memoria.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B, cuyos terminos propios no se detallan en la informacion disponible.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez fuera del dominio de patrimonio cultural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yale-cultural-heritage/turion-extract-qwen3.5-4b-entity-coref
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Turion Extract (cabezas de extraccion): https://huggingface.co/turion-ai/turion-extract-alpha
- chai-engine (repositorio): https://github.com/yale-ch/chai-engine
