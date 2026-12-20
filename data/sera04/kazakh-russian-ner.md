# Sera04/kazakh-russian-ner

## Resumen

`Sera04/kazakh-russian-ner` es un modelo de reconocimiento de entidades nombradas (NER) anidadas para ruso y kazajo, desarrollado por el usuario Sera04 como capa de extraccion de entidades de un sistema RAG sobre un grafo de conocimiento orientado a noticias de Kazajistan. El modelo parte de XLM-RoBERTa large y anade dos cabezas de clasificacion de tokens que etiquetan entidades en dos capas simultaneas: una capa interna (persona, organizacion, lugar, instalacion) y una capa externa (cargo, ley o documento, evento, producto).

La propuesta es relevante porque cubre un nicho poco servido: NER de calidad en kazajo y en textos que mezclan kazajo y ruso, con entidades anidadas (por ejemplo, un cargo dentro de una organizacion o un documento asociado a un evento). El autor publica resultados en benchmarks abiertos (KazNERD, Collection5 y FactRuEval-2016) pero no distribuye pesos, codigo ni datos de entrenamiento; la pagina funciona como registro de progreso, no como modelo descargable.

El repositorio tiene 0 descargas y 1 like, y el tamano del repo es de 0.0 GB, lo que confirma que no hay artefactos de pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large con dos cabezas de clasificacion de tokens (NER anidado en dos capas) |
| Parametros totales | no disponible (base XLM-RoBERTa large, ~560 M, segun el backbone declarado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | ventana deslizante de 512 tokens sobre documentos completos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru) y kazajo (kk), incluidos textos que mezclan ambos |
| Licencia | other |
| Formato de pesos | no disponible (los pesos no se distribuyen) |

## Arquitectura y entrenamiento

El modelo se construye sobre XLM-RoBERTa large con dos cabezas de token classification para resolver el problema del NER anidado: una capa interna etiqueta persona, organizacion, lugar e instalacion, y una capa externa etiqueta cargo, ley o documento, evento y producto. El procesamiento de documentos largos (noticias, posts, comentarios) se hace con una ventana deslizante de 512 tokens.

El entrenamiento combina datos propios del autor con KazNERD mediante etiquetado parcial (partial labels), de modo que el modelo no se penaliza donde los criterios de anotacion de ambos conjuntos discrepan (por ejemplo, si «ауданы» forma parte del nombre de un lugar). El autor documenta que el ajuste fino solo con KazNERD produjo una ganancia de +14 F1 en el test de KazNERD pero una perdida de 8-16 F1 en su propio conjunto de evaluacion, tanto en la capa simple como en la anidada; el entrenamiento conjunto con etiquetas parciales conservo las ganancias en ambos.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO. El autor indica que los pesos, el codigo y los datos de entrenamiento no se distribuyen.

## Capacidades

- Reconocimiento de entidades nombradas en ruso y kazajo, incluidos textos mixtos en ambos idiomas.
- NER anidado en dos capas: capa interna (persona, organizacion, lugar, instalacion) y capa externa (cargo, ley o documento, evento, producto).
- Procesamiento de documentos completos (noticias, posts, comentarios) mediante ventana deslizante de 512 tokens.
- Extraccion de entidades y hechos orientada a la construccion de grafos de conocimiento para sistemas RAG.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.

## Casos de uso

- Extraccion de entidades para RAG sobre noticias de Kazajistan: el modelo procesa articulos completos con ventana deslizante de 512 tokens y devuelve entidades en dos capas, lo que permite poblar nodos y aristas de un grafo de conocimiento con personas, organizaciones, lugares, cargos, documentos y eventos.
- Analisis de medios en kazajo y ruso: al cubrir ambos idiomas y textos mixtos, es adecuado para redacciones y agregadores que publican en las dos lenguas y necesitan una unica capa de extraccion.
- Seguimiento de cargos y documentos en noticias politicas: la capa externa detecta cargos, leyes y documentos, lo que facilita enlazar una persona con su posicion y con la normativa mencionada en el texto.
- Monitorizacion de eventos y productos en prensa economica: la capa externa de evento y producto permite construir series de eventos y catalogo de productos citados en noticias y posts.
- Enriquecimiento de bases de datos de entidades existentes: los resultados en KazNERD (84.7 F1 estricto en 8 tipos), Collection5 (84.1) y FactRuEval-2016 (80.1) indican un nivel util para desambiguacion y vinculacion de entidades en pipelines de datos.
- Analisis de redes sociales y comentarios: el modelo esta disenado para posts y comentarios, no solo noticias, por lo que sirve para extraer menciones de personas y organizaciones en conversaciones.
- Evaluacion comparativa de anotadores: el autor lo usa como referencia frente al modelo publico de KazNERD (`yeshpanovrustem/xlm-roberta-large-kaznerd`), con 96.2 frente a 96.2 de F1 estricto en los 8 tipos compartidos bajo las reglas de anotacion de KazNERD.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. F1 estricto: una entidad cuenta solo si coinciden tipo y limites exactos.

| Benchmark | Idioma | Persona | Organizacion | Lugar | Todos los tipos reportados |
|---|---|---:|---:|---:|---:|
| KazNERD test | kk | 97.6 | 72.5 | 87.1 | 84.7 (8 tipos) |
| Collection5 | ru | 96.9 | 69.2 | 82.9 | 84.1 |
| FactRuEval-2016 test | ru | 94.8 | 64.4 | 86.1 | 80.1 |

Notas del autor sobre estos resultados:

- El modelo se evalua sin entrenamiento en Collection5 ni en FactRuEval; KazNERD se usa solo para persona, lugar y cargo.
- Los F1 estrictos mas bajos en organizaciones, leyes y productos reflejan en gran medida diferencias de criterio de anotacion, no entidades no detectadas. Contando coincidencias solapadas, el F1 es 91.9 en Collection5 y 89.6 en KazNERD.
- Entrenado con las reglas de anotacion de KazNERD, el modelo iguala al modelo publico de los autores de KazNERD (`yeshpanovrustem/xlm-roberta-large-kaznerd`): 96.2 frente a 96.2 de F1 estricto en los 8 tipos compartidos.
- El autor reviso 281 desacuerdos con la referencia de KazNERD mediante jueces LLM: la referencia era correcta en 189 casos y se corrigieron 65 anotaciones (~1.3 % de 5,106 entidades).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al no distribuirse pesos, no hay estimaciones publicadas.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se publican pesos ni codigo; el pipeline declarado es `token-classification`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Idiomas | Contexto | F1 estricto (8 tipos, KazNERD) | Licencia | Pesos disponibles |
|---|---|---|---|---|---|---|
| Sera04/kazakh-russian-ner | XLM-RoBERTa large, dos cabezas | ru, kk | 512 tokens (ventana deslizante) | 96.2 | other | No |
| yeshpanovrustem/xlm-roberta-large-kaznerd | XLM-RoBERTa large | kk | no disponible | 96.2 | no disponible | Si |

El unico comparable documentado en la model card es el modelo publico de los autores de KazNERD, con el que el modelo de Sera04 empata en F1 estricto (96.2 frente a 96.2) bajo las reglas de anotacion de KazNERD. Sin esa adaptacion, cada modelo rinde mejor en su propio estandar y en su tipo de texto, lo que el autor atribuye a convenciones de anotacion y no a calidad. No se han publicado comparativas con otros modelos NER ruso-kazajo en la informacion disponible.

## Limitaciones y advertencias

- Los pesos, el codigo y los datos de entrenamiento no se distribuyen: el repositorio no es utilizable para inferencia pese a declarar el pipeline `token-classification`.
- Licencia "other" sin texto de licencia publicado: no se puede verificar si el uso comercial esta permitido.
- Los resultados en organizaciones, leyes y productos son mas bajos en F1 estricto (69.2 y 72.5 en organizacion en Collection5 y KazNERD) por diferencias de criterio de anotacion; en produccion conviene revisar esos tipos.
- El modelo esta orientado a noticias y posts en kazajo y ruso; no hay datos sobre otros idiomas ni sobre dominios muy alejados (texto legal, medico, tecnico).
- La evaluacion se hace con ventana deslizante de 512 tokens: entidades que cruzan los limites de ventana pueden fragmentarse o perderse.
- No hay datos publicados sobre sesgos, tasa de alucinacion (en NER, falsos positivos) ni comportamiento con texto ruidoso o informal.
- La model card documenta que el ajuste fino solo con KazNERD degrada el rendimiento en el conjunto propio del autor (8-16 F1), lo que advierte de que el modelo es sensible al dominio y al estandar de anotacion.
- El repositorio tiene 0 descargas y 1 like, y fue creado y actualizado el 2026-12-20: es un proyecto en desarrollo sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sera04/kazakh-russian-ner
- KazNERD (dataset y repositorio): https://github.com/IS2AI/KazNERD
- Modelo de referencia de los autores de KazNERD: https://huggingface.co/yeshpanovrustem/xlm-roberta-large-kaznerd
- Paper de KazNERD: Yeshpanov, Khassanov, Varol, "KazNERD: Kazakh Named Entity Recognition Dataset", LREC 2022, CC BY 4.0 (referenciado en la model card; no se proporciona URL directa)
- Datasets rusos publicos citados: Collection5 y FactRuEval-2016 (referenciados en la model card; no se proporciona URL directa)
