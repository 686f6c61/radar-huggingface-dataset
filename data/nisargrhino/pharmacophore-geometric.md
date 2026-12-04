# NisargRhino/pharmacophore-geometric

## Resumen

Pharmacophore predictor (geometric pocket conditioning) es un modelo de aprendizaje automatico grafico desarrollado por NisargRhino que predice, para cada atomo pesado de un ligando, que interacciones establece con la proteina diana: puentes de hidrogeno, puentes salinos, apilamiento pi, contacto hidrofobico y otras. A diferencia de los enfoques basados en puntuaciones de docking, el modelo se entrena con interacciones medidas directamente en estructuras cristalinas del Protein Data Bank (difraccion de rayos X, resolucion igual o inferior a 2,5 A).

El modelo resuelve un problema concreto de descubrimiento de farmacos: dado un ligando y, opcionalmente, su pose unida a la proteina, etiquetar los atomos del ligando segun el tipo de interaccion que realizan. Como la tarea consiste en etiquetar atomos del propio input, el farmacoforo predicho es por construccion un subconjunto estructural del ligando aportado: el modelo no puede inventar atomos inexistentes.

Es relevante porque introduce una condicionacion geometrica explicita sobre la bolsa de union (pocket) y porque el autor documenta de forma transparente una linea base de reglas heuristicas sin parametros ajustados, lo que permite calibrar la mejora real del modelo mas alla de la comparacion con el azar. El repositorio es pequeno (0,0 GB reportados) y la licencia es MIT, lo que facilita su evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sobre grafos moleculares con condicionacion geometrica de la bolsa de union (graph-ml); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre grafos de atomos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de quimica computacional, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`geometric.pt`) |
| Libreria | PyTorch |
| Pipeline | graph-ml |
| Descargas | 23 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo opera como un predictor a nivel de atomo sobre representaciones graficas de moleculas. Recibe distancias por atomo a atomos proteicos cercanos (condicionacion de bolsa) y produce, para cada atomo pesado del ligando, una etiqueta de interaccion dentro de un vocabulario fijo almacenado en el propio checkpoint. La model card menciona explicitamente una "geometric net" condicionada por la bolsa, comparada contra una "descriptor net" y una "forest" en los experimentos de ablacion, lo que sugiere un ensemble o comparativa de arquitecturas; los detalles de capas, dimensiones y funcion de perdida no estan disponibles en la informacion proporcionada.

Los datos de entrenamiento proceden del Protein Data Bank (estructuras de rayos X con resolucion igual o inferior a 2,5 A): 48.150 complejos, 8.121 proteinas unicas, 25.042 ligandos unicos y 1.195.427 atomos pesados etiquetados. El checkpoint de produccion se ajusto sobre 33.144 complejos (particion de entrenamiento y validacion del split de proteinas no vistas). Las proteinas se agrupan por accesion UniProt, no por identidad de secuencia. Se excluyen ligandos aciclicos y cofactores. No se menciona uso de RLHF ni DPO (no aplica a este dominio). Como innovacion destacable, el checkpoint almacena sus propias dimensiones de features y vocabulario de interacciones y rechaza cargarse en codigo que los defina de forma distinta, evitando desajustes silenciosos.

## Capacidades

- Prediccion de interacciones proteina-ligando a nivel de atomo pesado: puentes de hidrogeno, puentes salinos, apilamiento pi, contacto hidrofobico y otras categorias del vocabulario del checkpoint.
- Etiquetado de farmacoforos restringido al esqueleto del ligando de entrada (no genera atomos nuevos).
- Modo ligando-solo: sin pose, responde que atomos de la molecula tienden a interactuar en general.
- Modo especifico de sitio: con la conformacion unida y la bolsa definida, responde que atomos interactuan con la proteina concreta.
- Extraccion de bolsa desde PDB mediante la utilidad `serve.pocket_from_pdb` (residuos a 6,5 A del ligando).
- Entrada via SMILES y, opcionalmente, registro de bolsa.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (fuera del alcance del modelo).

## Casos de uso

- Triaje de poses en docking: dada una conformacion generada, el modelo etiqueta los atomos que realizan interacciones clave, lo que permite priorizar poses con farmacoforos coherentes con el sitio antes de simulaciones mas costosas.
- Analisis de relaciones estructura-actividad: identificando que atomos de una serie de analogos tienden a interactuar con la diana, se pueden guiar modificaciones quimicas dirigidas a reforzar contactos concretos.
- Anotacion automatizada de complejos cristalograficos: procesar estructuras depositadas en el PDB y generar etiquetas de interaccion por atomo para bases de datos internas o pipelines de curacion.
- Filtrado temprano en hit finding: descartar candidatos cuyos farmacoforos predichos no encajan con el perfil de interacciones esperado para la diana, reduciendo el espacio de busqueda.
- Explicabilidad de modelos de docking o scoring: usar las etiquetas por atomo como capa interpretativa que justifica por que una pose se considera favorable.
- Generacion de features para modelos aguas abajo: las etiquetas de interaccion por atomo pueden alimentar modelos de prediccion de afinidad o de QSAR como descriptores estructurados.
- Evaluacion comparativa de farmacoforos: contrastar farmacoforos derivados de reglas geometricas con los predichos por el modelo para detectar discrepancias en definiciones de interaccion.

## Benchmarks y rendimiento

Resultados reportados en la model card (AUC macro sobre conjunto de test no visto por el checkpoint de produccion):

| Regimen | AUC macro | Ganancia de bolsa: forest | descriptor net | geometric net | Linea base de reglas |
|---|---|---|---|---|---|
| Ligando no visto | 0,9887 | +0,0083 | +0,0061 | +0,0363 | 0,7722 |
| Proteina no vista | 0,9912 | +0,0007 | +0,0028 | +0,0264 | 0,7615 |
| Ambos no vistos | 0,9815 | +0,0061 | +0,0120 | +0,0470 | 0,8155 |

La "ganancia de bolsa" es la AUC macro perdida al eliminar la bolsa, medida cada modelo contra su propio control. Para las redes, el control es la misma arquitectura con la bolsa enmascarada (mismo numero de parametros, profundidad y esquema de entrenamiento), de modo que la diferencia atribuye a la condicionacion y no a la capacidad. Los resultados de MMLU, HumanEval, GSM8K y similares no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo reporta 0,0 GB y el checkpoint es un unico fichero `geometric.pt` de una red sobre grafos, por lo que se espera un consumo modesto, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tipo de modelo (graph-ml, inferencia por molecula) es probable que funcione en GPU consumer, pero no hay datos que lo confirmen.
- Cabe en GPU consumer: no confirmado; no disponible.
- Opciones de despliegue: uso directo con PyTorch y el paquete `pharmacophore` (`serve.predict`), descarga del checkpoint via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NisargRhino/pharmacophore-geometric | GNN con condicionacion de bolsa | no disponible | no aplica | AUC macro 0,98-0,99 (segun regimen) | MIT | Hugging Face, 23 descargas |
| Linea base de reglas geometricas (del propio autor) | Heuristica sin parametros | 0 | no aplica | AUC macro 0,76-0,82 | no aplica | incluida en la model card |
| Alternativas de prediccion de interacciones proteina-ligando | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de terceros de la misma categoria con datos verificables. La comparacion mas informativa es contra la linea base de reglas del propio autor, que alcanza AUC 0,76-0,82 sin parametros ajustados.

## Limitaciones y advertencias

- Se requiere una pose para respuestas especificas de sitio. Sin conformacion unida, el modelo cae a una respuesta ligando-solo: que atomos tienden a interactuar, no cuales interactuan con la proteina concreta.
- Las bolsas se definen por ligando unido (residuos a 6,5 A). Las estructuras apo necesitan un buscador de bolsa previo y ese cambio de distribucion no se ha evaluado.
- Las proteinas se agrupan por accesion UniProt, no por identidad de secuencia, por lo que el split de proteinas no vistas es mas facil que un agrupamiento al 30 % de identidad.
- No hay validacion prospectiva: todas las metricas son retrospectivas sobre estructuras reservadas.
- Los ligandos aciclicos y los cofactores se excluyen del entrenamiento, lo que limita la cobertura.
- Las interacciones se definen geometricamente (por ejemplo, puente salino: atomo cargado del ligando a 5,0 A de un atomo proteico de carga opuesta), y el modelo recibe distancias por atomo, por lo que gran parte de la senal es geometrica; debe juzgarse frente a la linea base de reglas, no frente al azar.
- Riesgo de alucinacion estructural bajo por diseno (el farmacoforo es subconjunto del input), pero las etiquetas de interaccion pueden ser incorrectas si la pose o la bolsa son erroneas.
- No se documentan sesgos de datos mas alla de la composicion del PDB y los criterios de resolucion y exclusion.
- Licencia MIT permite uso comercial, pero no hay validacion prospectiva que respalde decisiones en produccion sin evaluacion adicional.
- El checkpoint rechaza cargarse si el codigo define dimensiones de features o vocabulario distintos, lo que exige usar la version de codigo compatible.
- La cita del manuscrito acompante aun no esta disponible (pendiente de publicacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NisargRhino/pharmacophore-geometric
- Manuscrito acompante: pendiente de publicacion (no disponible)
- Repositorio de codigo del paquete `pharmacophore`: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
