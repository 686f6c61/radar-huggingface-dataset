# NisargRhino/pharmacophore-pocket2fragments

## Resumen

`pharmacophore-pocket2fragments` es un modelo de clasificación tabular desarrollado por NisargRhino que resuelve un problema concreto en el descubrimiento de fármacos basado en fragmentos: dado un sitio de unión proteico, ordenar qué fragmentos químicos tienden a aparecer unidos en sitios similares. A diferencia de los modelos de interacción proteína-ligando por átomo, este no requiere ni pose ni ligando candidato, lo que le permite operar sobre estructuras apo (sin ligando) y responder a la pregunta que se plantea antes de que exista una molécula candidata.

El modelo se apoya en un descriptor de bolsillo basado en composición y tamaño de residuos, y produce un ranking sobre un vocabulario fijo de 453 fragmentos construidos con BRICS a partir de los ligandos de entrenamiento. Se entrenó con 33.144 complejos del Protein Data Bank (difracción de rayos X, resolución ≤ 2,5 Å), agrupando proteínas por accesión UniProt.

Es relevante ahora porque introduce una comparación honesta contra una línea base de frecuencia que ignora el bolsillo: el prior de frecuencia alcanza un recall@10 de 0,3842 frente al 0,4284 del modelo, de modo que el margen real atribuible a la información estructural es de 0,0442. El autor documenta además que en sitios con proteína y química ambas no vistas el margen cae a 0,0008, prácticamente indistinguible del prior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificación tabular sobre descriptores de bolsillo; pesos en PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: lista de residuos del bolsillo; salida: ranking sobre 453 fragmentos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo químico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`reverse.pt`) |
| Pipeline | tabular-classification |
| Tamaño del repositorio | 0,0 GB |
| Vocabulario de salida | 453 fragmentos (BRICS) |
| Descriptor de entrada | composición y tamaño de residuos del bolsillo |
| Descargas | 18 |
| Likes | 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red. El modelo se presenta como un clasificador tabular implementado en PyTorch cuyo descriptor de entrada es la composición de residuos y el tamaño del bolsillo, y cuya salida es una puntuación sobre un vocabulario fijo de 453 fragmentos generados mediante descomposición BRICS de los ligandos del corpus de entrenamiento. El checkpoint almacena su propio vocabulario de residuos y rechaza cargarse en código que defina uno distinto, lo que evita desajustes silenciosos de features.

El entrenamiento empleó 33.144 complejos del Protein Data Bank obtenidos por difracción de rayos X con resolución igual o inferior a 2,5 Å. Los bolsillos se delimitaron por residuos a menos de 6,5 Å del ligando unido. Las proteínas se agruparon por accesión UniProt para construir el split de proteínas no vistas; el autor advierte que este criterio es más laxo que un agrupamiento al 30 % de identidad de secuencia, por lo que el conjunto de validación resulta más fácil de lo que sería con un clustering más estricto.

Como innovación destacable, cada fragmento devuelto incluye el campo `driven_by`, que identifica los tipos de residuo cuya abundancia modifica más su puntuación, calculado elevando la abundancia de un tipo y volviendo a puntuar. El autor lo describe explícitamente como una sensibilidad del modelo, no como una afirmación de causalidad física.

## Capacidades

- Recuperación de fragmentos condicionada al bolsillo: ordena los 453 fragmentos del vocabulario según su enriquecimiento en sitios similares al consultado.
- Funcionamiento sobre estructuras apo: no necesita ligando ni pose, solo la lista de residuos del sitio de unión.
- Atribución de sensibilidad por tipo de residuo mediante el campo `driven_by`.
- Validación de vocabulario: el checkpoint rechaza cargarse con un vocabulario de residuos distinto al suyo.
- Entrada en formato de nombres de residuo con cadena, por ejemplo "ASP 189 A".
- No genera moléculas, no predice poses, no estima afinidad y no produce coordenadas.

## Casos de uso

- Priorización temprana de química en fragment-based drug discovery: dado un bolsillo de interés, obtener un ranking de fragmentos enriquecidos antes de disponer de candidatos, para orientar la selección de una librería de screening.
- Análisis de estructuras apo: cuando solo se dispone de una estructura cristalográfica sin ligando, el modelo permite obtener una señal de química preferente tras aplicar un detector de bolsillos, sin necesidad de resolver un complejo.
- Triaje de dianas en pipelines de descubrimiento: integrar el ranking como filtro previo para descartar química poco plausible en un bolsillo concreto antes de lanzar cálculos de docking o simulaciones más costosas.
- Exploración de familias proteicas representadas: aplicar el modelo a nuevos miembros de familias ya presentes en el entrenamiento, donde el autor mide que la transferencia sí se mantiene.
- Interpretación mecanística preliminar: usar `driven_by` para identificar qué tipos de residuo están impulsando la preferencia por un fragmento, como hipótesis para validación experimental.
- Benchmarking interno de descriptores de bolsillo: emplear la comparación contra el prior de frecuencia como referencia para evaluar si un método propio aporta información estructural real o solo reproduce frecuencias globales.

## Benchmarks y rendimiento

| Metrica | Prior de frecuencia (ignora el bolsillo) | Este modelo |
|---|---|---|
| recall@10 | 0,3842 | 0,4284 |
| recall@50 | no disponible | 0,7439 |
| Margen sobre el prior (recall@10) | — | 0,0442 |
| Margen sobre el prior en sitios con proteína y química no vistas | — | 0,0008 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el checkpoint es un único archivo `reverse.pt`, por lo que la huella es muy reducida.
- GPU recomendadas: no disponibles; por el tamaño del artefacto, la inferencia en CPU es viable.
- Cabe en cualquier GPU de consumo y previsiblemente en CPU; no se especifican modelos concretos.
- Opciones de despliegue: carga directa con PyTorch y la función `reverse_serve.predict` del paquete `pharmacophore`, descargando el checkpoint con `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (recuperación de fragmentos condicionada por bolsillo) en la documentación proporcionada. La única referencia de comparación incluida es la línea base de frecuencia descrita en la sección de benchmarks.

| Modelo | Enfoque | Requiere ligando/pose | recall@10 | Licencia |
|---|---|---|---|---|
| Prior de frecuencia | Frecuencia global de fragmentos | No | 0,3842 | no aplica |
| `pharmacophore-pocket2fragments` | Descriptor de bolsillo (residuos) | No | 0,4284 | MIT |
| Modelos por átomo de interacción proteína-ligando | Puntuación por átomo | Sí | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo recupera, no genera: la salida es un ranking sobre un vocabulario fijo de 453 fragmentos y nunca puede devolver un fragmento ausente de ese vocabulario.
- No proporciona coordenadas, pose ni afinidad; solo indica qué química está enriquecida en sitios similares.
- Los bolsillos de entrenamiento se delimitaron con un ligando unido (residuos a menos de 6,5 Å), por lo que aplicarlo a estructuras apo requiere un detector de bolsillos previo y ese cambio de distribución no está evaluado.
- La transferencia a proteínas y químicas genuinamente nuevas es prácticamente nula: el margen sobre el prior cae a 0,0008 en ese escenario, según medición del propio autor.
- El split por accesión UniProt es más laxo que un agrupamiento al 30 % de identidad de secuencia, lo que puede inflar las métricas reportadas.
- El campo `driven_by` es una medida de sensibilidad del modelo y no debe interpretarse como causalidad física.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas por tratarse de un modelo químico y no lingüístico.
- Licencia MIT, que permite uso comercial; conviene verificar los términos de las fuentes de datos del PDB empleadas en el entrenamiento.
- No se ha publicado el manuscrito asociado (la citación figura pendiente de publicación), lo que limita la reproducibilidad del método.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NisargRhino/pharmacophore-pocket2fragments
- Manuscrito asociado: pendiente de publicación según la model card (sin enlace disponible)
