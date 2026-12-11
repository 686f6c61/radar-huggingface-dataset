# YutongGoose/multicut-3dobjmap

## Resumen

IDFormer es un checkpoint publicado por YutongGoose (repositorio `YutongGoose/multicut-3dobjmap`) asociado al trabajo "Learning Affinities, Optimizing Identities: Minimum Cost Multicut for 3D Object Mapping". No es un modelo de lenguaje: es un transformer de vision que opera sobre todas las mascaras de instancia 2D de una misma categoria extraidas a lo largo de un video, y predice para cada par de mascaras si corresponden al mismo objeto fisico. Esas afinidades se resuelven despues mediante un problema de multicut de coste minimo, que produce identidades de objeto consistentes en 3D.

El modelo resuelve la asociacion de instancias a lo largo del tiempo, un paso critico en la construccion de mapas de objetos 3D a partir de video. La variante publicada (`idformer.pt`) es "geometry only", es decir, prescinde de caracteristicas de apariencia DINOv2 y se apoya unicamente en informacion geometrica. Fue entrenada durante 30k pasos sobre Infinigen, Hypersim, ScanNet y ScanNet++.

El interes practico es acotado pero especifico: quien trabaje en mapeo semantico de objetos, SLAM con asociacion de instancias o reconstruccion 3D a partir de video puede reutilizar este checkpoint dentro del pipeline oficial. El repositorio pesa 0,4 GB y no registra descargas ni likes en el momento de redactar esta ficha; la licencia de los pesos figura como pendiente ("TODO") en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre mascaras de instancia 2D (IDFormer); prediccion de afinidades par a par y resolucion por multicut de coste minimo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre el conjunto de mascaras de una categoria en un video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | other (licencia de los pesos marcada como "TODO" en la model card) |
| Formato de pesos | `.pt` (PyTorch; contiene `model`, `cfg` y `step`) |

## Arquitectura y entrenamiento

IDFormer es un transformer que recibe todas las mascaras de instancia 2D de una unica categoria detectadas a lo largo de un video y calcula afinidades entre pares de mascaras: para cada par predice si ambas instancias corresponden al mismo objeto. Sobre ese grafo de afinidades se resuelve un problema de multicut de coste minimo, que agrupa las mascaras en identidades de objeto coherentes. La configuracion arquitectonica se almacena en el checkpoint bajo la clave `cfg`, con subclaves `nodes`, `model` y `backbone`; los valores concretos de profundidad, dimensiones o numero de cabezas no se detallan en la informacion disponible.

La variante publicada es la "geometry only", sin caracteristicas de apariencia DINOv2, y se entreno durante 30k pasos sobre una mezcla de Infinigen, Hypersim, ScanNet y ScanNet++. No se especifican en la model card el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste fino adicionales como RLHF o DPO (no aplicables en este dominio). El checkpoint almacena tambien el paso de entrenamiento en la clave `step`. La innovacion principal es el planteamiento del problema: sustituir heuristicas de asociacion por afinidades aprendidas resueltas de forma global mediante optimizacion combinatorial.

## Capacidades

- Prediccion de afinidades entre pares de mascaras de instancia 2D de una misma categoria a lo largo de un video.
- Asociacion de instancias para construir identidades de objeto consistentes mediante multicut de coste minimo.
- Operacion en modo "geometry only", sin depender de caracteristicas de apariencia.
- Integracion en pipelines de mapeo de objetos 3D a partir de secuencias de video.
- Soporte de tool calling / function calling: no disponible (no es un modelo linguistico).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales: no se documentan modos de pensamiento, vision generativa, audio ni otras modalidades.

## Casos de uso

- Mapeo de objetos 3D en interiores: el modelo asocia mascaras de instancia de una categoria a lo largo de un recorrido de video, permitiendo reconstruir la identidad de cada objeto fisico y su trayectoria en la escena; encaja en pipelines de escaneo tipo ScanNet.
- SLAM semantico con asociacion de instancias: integrado en un sistema de odometria y mapeo, aporta la capa de asociacion temporal que evita duplicar objetos cuando la camara los revisita.
- Reconstruccion de escenas para robotica movil: un robot que recorre un entorno puede mantener un inventario consistente de objetos detectados, usando las afinidades para fusionar detecciones parciales del mismo objeto.
- Anotacion automatica de datasets 3D: el modelo puede preasociar instancias en secuencias nuevas y reducir el trabajo manual de etiquetado de identidades de objeto.
- Evaluacion de detectores y segmentadores 2D: al operar sobre mascaras de una categoria, permite medir como afecta la calidad de las mascaras aguas arriba a la consistencia de identidades aguas abajo.
- Investigacion en asociacion de datos: sirve como linea base reproducible (checkpoint y codigo publicos) para comparar metodos de asociacion de instancias y formulaciones de multicut.
- Prototipado de analisis de video con objetos: en secuencias donde interese seguir un tipo de objeto concreto (por ejemplo, sillas o mesas), el modelo agrupa las detecciones por identidad sin necesidad de features de apariencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del modelo no se detalla; el repositorio completo ocupa 0,4 GB, lo que sugiere un checkpoint manejable en GPU de consumo).
- GPU recomendadas: no disponibles de forma explicita; por el tamano del repositorio, es plausible su ejecucion en GPUs consumer recientes, pero no hay confirmacion en la informacion proporcionada.
- Cabe en consumer GPU: probable segun el tamano del fichero, sin datos oficiales que lo confirmen.
- Opciones de despliegue: carga directa en PyTorch mediante el script `scripts/download_weights.sh` del repositorio oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de asociacion de instancias 3D ni resultados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia de los pesos figura como "TODO" en la model card; no hay autorizacion explicita de uso comercial y debe consultarse con los autores antes de cualquier despliegue en produccion.
- La variante publicada es "geometry only": prescinde de caracteristicas de apariencia DINOv2, lo que puede degradar la asociacion en escenarios con geometria ambigua o simetrias.
- El modelo opera por categoria: requiere que las mascaras de instancia 2D se hayan extraido previamente y esten agrupadas por clase.
- Depende de la calidad del segmentador de instancias 2D aguas arriba; errores en las mascaras se propagan a las afinidades y al multicut.
- No hay datos publicados de benchmarks, sesgos, robustez ni rendimiento en dominios distintos de los de entrenamiento (Infinigen, Hypersim, ScanNet, ScanNet++).
- El paper aparece como "link coming" en la model card; la documentacion metodologica completa no esta disponible en el momento de redactar esta ficha.
- Sin descargas ni likes registrados: no hay evidencia de uso en la comunidad que permita validar el checkpoint de forma independiente.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni generacion de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/YutongGoose/multicut-3dobjmap
- Pagina del proyecto: https://multicut-3dobjmap.github.io/
- Codigo: https://github.com/ChenYutongTHU/3D-Object-Mapping-via-Minimum-Cost-Multicut
- Paper: pendiente ("link coming" en la model card)
