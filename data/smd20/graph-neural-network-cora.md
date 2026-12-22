# smd20/Graph-Neural-Network-Cora

## Resumen

Graph Neural Network – Cora (GCN) es una red neuronal de grafos de dos capas implementada con PyTorch Geometric para la tarea de clasificacion de nodos sobre el dataset Cora. Lo publica el usuario smd20 en Hugging Face y resuelve el problema clasico de asignar una de siete categorias tematicas a cada nodo (articulo cientifico) de un grafo de citas. El modelo fue entrenado durante 200 epocas con el optimizador Adam y alcanza un 80,50 % de accuracy en el conjunto de test.

Es relevante ahora por su valor como referencia reproducible y ligera: el dataset Cora tiene 2708 nodos, 10556 aristas y 1433 caracteristicas por nodo, por lo que el modelo entero cabe en memoria de forma trivial y sirve como linea base para experimentos de graph machine learning. No es un modelo de lenguaje: no genera texto ni tiene ventana de contexto en el sentido habitual, sino que propaga informacion por la estructura del grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Convolutional Network (GCN), 2 capas GCNConv |
| Parametros totales | no disponible (capa 1: 1433 x 16; capa 2: 16 x 7, mas sesgos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada = grafo de 2708 nodos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene un notebook Jupyter; no se listan ficheros de pesos) |

## Arquitectura y entrenamiento

La arquitectura es una GCN de dos capas: la primera aplica GCNConv de 1433 a 16 dimensiones seguida de ReLU y dropout con probabilidad 0,5; la segunda aplica GCNConv de 16 a 7 dimensiones, correspondientes a las siete clases del dataset Cora. El entrenamiento usa CrossEntropyLoss, optimizador Adam con learning rate 0,01 y weight_decay 5e-4, durante 200 epocas. No se reporta uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable dado que no es un modelo generativo.

El dataset Cora contiene 2708 nodos, 10556 aristas y 1433 caracteristicas por nodo. No se detalla en la informacion disponible la particion exacta train/validation/test ni si se empleo la division estandar de Planetoid, aunque la implementacion de referencia en la model card carga el dataset mediante `Planetoid(root='/tmp/Cora', name='Cora')`, lo que sugiere el uso de la particion estandar de PyTorch Geometric.

## Capacidades

- Clasificacion de nodos en grafos con siete clases tematicas (Case_Based, Genetic_Algorithms, Neural_Networks, Probabilistic_Methods, Reinforcement_Learning, Rule_Learning, Theory).
- Propagacion de informacion por la estructura de vecindad del grafo mediante convoluciones espectrales de primer orden (GCNConv).
- Aprendizaje transductivo sobre un grafo fijo: el modelo se entrena y evalua sobre el mismo grafo Cora.
- Metricas reportadas: accuracy, F1 macro y F1 ponderado, con informe de clasificacion por clase.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues: el unico idioma declarado es ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de articulos cientificos en un grafo de citas: el modelo asigna una categoria tematica a cada nodo a partir de sus caracteristicas y de las conexiones con articulos vecinos, replicando el escenario original de Cora.
- Linea base para experimentos de graph machine learning: sirve como referencia minima para comparar arquitecturas GNN mas complejas (GAT, GraphSAGE, GIN) sobre el mismo dataset y particion.
- Docencia y formacion: el notebook incluido permite reproducir de principio a fin el entrenamiento, la evaluacion y el informe de clasificacion, util en cursos de aprendizaje profundo sobre grafos.
- Prototipado de sistemas de recomendacion basados en grafo: la misma arquitectura de dos capas puede adaptarse a grafos usuario-item para predecir etiquetas o categorias de nodos.
- Deteccion de comunidades o temas en redes de documentos interconectados: el modelo puede reentrenarse sobre un grafo propio con features textuales y etiquetas de tema.
- Analisis de redes de conocimiento: clasificacion de entidades en un grafo de relaciones cuando existen caracteristicas por nodo y etiquetas parciales para entrenamiento supervisado.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test de Cora:

| Metrica | Valor |
|---|---|
| Test accuracy | 80,50 % |
| F1 macro | 0,7968 |
| F1 ponderado | 0,8065 |

Detalle por clase:

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Case_Based | 0,6463 | 0,7308 | 0,6859 | 130 |
| Genetic_Algorithms | 0,7767 | 0,8791 | 0,8247 | 91 |
| Neural_Networks | 0,8859 | 0,9167 | 0,9010 | 144 |
| Probabilistic_Methods | 0,9163 | 0,7555 | 0,8282 | 319 |
| Reinforcement_Learning | 0,7730 | 0,8456 | 0,8077 | 149 |
| Rule_Learning | 0,8085 | 0,7379 | 0,7716 | 103 |
| Theory | 0,6790 | 0,8594 | 0,7586 | 64 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene dos capas GCNConv con pesos de 1433 x 16 y 16 x 7, y el grafo Cora completo ocupa unos pocos megabytes.
- GPU recomendadas: cualquier GPU consumer sirve; no se requiere A100 ni H100. Incluso es viable en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) y en CPU sin problemas.
- Opciones de despliegue: no se indican frameworks de serving; el modelo se ejecuta directamente con PyTorch Geometric en Python, cargando el dataset con `torch_geometric.datasets.Planetoid` y definiendo la clase GCN del notebook.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en Cora | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| smd20/Graph-Neural-Network-Cora | GCN 2 capas | no disponible | no aplica | 80,50 % accuracy, F1 macro 0,7968 | MIT | Hugging Face (0 descargas) |
| GCN original (Kipf y Welling, 2017) | GCN 2 capas | no disponible | no aplica | ~81,5 % accuracy | no disponible | Implementacion de referencia en PyTorch Geometric |
| GraphSAGE | GNN por muestreo de vecinos | no disponible | no aplica | no disponible | no disponible | Implementacion en PyTorch Geometric |
| GAT (Graph Attention Network) | GNN con atencion | no disponible | no aplica | no disponible | no disponible | Implementacion en PyTorch Geometric |

La comparativa se limita a arquitecturas GNN habituales sobre Cora; no se dispone de datos de rendimiento de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es transductivo: se entrena y evalua sobre el grafo Cora fijo, por lo que no generaliza directamente a grafos nuevos sin reentrenamiento.
- Riesgo de sobreajuste al dataset Cora, de tamano reducido (2708 nodos), y a la particion concreta empleada.
- No se detalla la particion train/validation/test ni la semilla, lo que dificulta la reproducibilidad exacta de los resultados.
- El rendimiento por clase es desigual: Case_Based (F1 0,6859) y Theory (F1 0,7586) son las clases con peor F1, por lo que el modelo puede fallar mas en esas categorias.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el dataset Cora puede tener sus propias condiciones de uso que conviene revisar.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, razonamiento ni tareas de NLP fuera del grafo.
- El repositorio no incluye ficheros de pesos explicitos; solo un notebook, por lo que el despliegue requiere reentrenar o exportar los pesos manualmente.
- El modelo solo declara soporte para ingles en las etiquetas del repositorio, aunque la tarea es de clasificacion de nodos y no de procesamiento linguistico directo.

## Enlaces

- Hugging Face: https://huggingface.co/smd20/Graph-Neural-Network-Cora
- Paper original de GCN (Kipf y Welling): no disponible en la informacion proporcionada
- PyTorch Geometric: no disponible en la informacion proporcionada
- Dataset Cora (Planetoid): no disponible en la informacion proporcionada
