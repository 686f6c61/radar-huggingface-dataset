# oteam/membranempnn-per-residue

## Resumen

MembraneMPNN (variante per-residue) es un modelo de inverse folding condicionado por etiquetas de membrana, es decir, disena secuencias de aminoacidos para una estructura de esqueleto proteico fija teniendo en cuenta el entorno de membrana de cada residuo. Lo desarrolla el equipo OFoldX (OTeam-AI4S) como implementacion no oficial de los modelos MembraneMPNN publicados junto al articulo LigandMPNN (Dauparas et al., *Nature Methods*, 2025), cuyo repositorio oficial es dauparas/LigandMPNN. La arquitectura base es ProteinMPNN: un encoder-decoder de paso de mensajes sobre un grafo espacial de residuos que codifica los atomos N, CA, C y O del esqueleto.

Este checkpoint concreto es la variante *per-residue*: en lugar de una etiqueta global binaria (soluble/transmembrana), asigna a cada residuo una de tres etiquetas de entorno (0 = expuesto/otro, 1 = interfaz de membrana, 2 = enterrado en membrana). Con solo 1,69 millones de parametros, es un modelo muy ligero pensado para integrarse en pipelines de diseno de proteinas de membrana, un caso especialmente dificil por la anisotropia del entorno lipidico.

Su relevancia actual radica en que el diseno computacional de proteinas de membrana (receptores, transportadores, canales) sigue siendo un cuello de botella frente al diseno de proteinas solubles, y condicionar el inverse folding por el entorno de membrana mejora la plausibilidad de las secuencias generadas en regiones transmembrana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ProteinMPNN (encoder-decoder de paso de mensajes sobre grafo espacial de residuos) condicionado por etiquetas de membrana per-residue |
| Parametros totales | 1.690.744 (1,691 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre grafos de residuos con 48 vecinos por nodo; sin ventana de tokens definida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; salida en alfabeto de aminoacidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Atomos de esqueleto de entrada | N, CA, C, O |
| Tamano oculto | 128 |
| Bloques encoder / decoder | 3 / 3 |
| Vecinos por residuo (k-NN) | 48 |
| Etiquetas de membrana | 0 = expuesto/otro, 1 = interfaz de membrana, 2 = enterrado en membrana |
| Libreria | ofoldx |
| Pipeline HF | other |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ProteinMPNN: un encoder que construye un grafo espacial k-NN (k = 48) sobre los atomos de esqueleto N, CA, C y O de cada residuo, con un tamano oculto de 128 y 3 bloques de encoder y 3 de decoder con paso de mensajes. La decodificacion es autoregresiva sobre el orden de residuos, prediciendo la identidad aminoacidica de cada posicion condicionada por la geometria del esqueleto y por las etiquetas de membrana. En esta variante, cada residuo recibe una etiqueta de entorno (expuesto, interfaz o enterrado) que se incorpora como condicionamiento adicional; los residuos sin etiqueta especificada reciben la etiqueta 0.

El entrenamiento consiste en recuperacion de secuencia (sequence recovery) a partir de la geometria del esqueleto y las etiquetas de membrana, siguiendo el procedimiento descrito en el proyecto LigandMPNN. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO (no aplica en este dominio). La generacion admite posiciones fijas, identidades ligadas (tied identities), restricciones de aminoacidos por posicion y sesgos sobre logits, lo que permite control fino del diseno.

## Capacidades

- Diseno de secuencias proteicas condicionado por esqueleto fijo (inverse folding) con etiquetas de membrana por residuo.
- Puntuacion de secuencias: calculo de log-verosimilitud negativa (NLL) en nats por residuo, tanto global como por posicion, con multiples ordenes de decodificacion.
- Condicionamiento fino: posiciones fijas, identidades ligadas, restricciones de aminoacidos especificas por posicion y sesgos de logits.
- Modelado explicito del entorno de membrana (expuesto, interfaz, enterrado), lo que permite disenar regiones transmembrana e interfases con mayor plausibilidad.
- Integracion con un MPNN Packer independiente para generar coordenadas de cadenas laterales tras el diseno (pipeline Design and Pack).
- No soporta tool calling, function calling, agentes ni capacidades multimodales; no es un modelo de lenguaje.

## Casos de uso

- Diseno de receptores acoplados a proteina G (GPCR): dado un esqueleto de receptor con sus helices transmembrana, el modelo asigna etiquetas 2 a los residuos enterrados y 1 a los de interfaz, generando secuencias compatibles con el entorno lipidico.
- Ingenieria de transportadores y canales de membrana: se puede fijar el sitio de union o el poro con restricciones de aminoacidos y dejar que el modelo disene el resto del esqueleto respetando las etiquetas de membrana.
- Rediseno de superficie de proteinas de membrana para mejorar la expresion heterologa: etiquetando residuos expuestos como 0 y manteniendo fijas las regiones transmembrana, se generan variantes con superficies mas solubles.
- Puntuacion y filtrado de disenos generados por otros metodos: el pipeline de scoring calcula NLL por residuo, permitiendo descartar candidatos con secuencias poco probables en regiones de membrana.
- Diseno de peptidos antimicrobianos o peptidos de fusion: con etiquetas per-residue se puede modelar la transicion entre dominio soluble y segmento membranal.
- Pipeline Design and Pack en produccion: combinado con el MPNN Packer, genera estructura completa (secuencia y cadenas laterales) para cribado computacional de bibliotecas de proteinas de membrana.
- Analisis de compatibilidad secuencia-estructura en proteinas de membrana experimentales: el scoring con multiples ordenes de decodificacion permite evaluar si una secuencia observada encaja con su esqueleto y entorno de membrana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los pesos (1,69 M de parametros, ~6,8 MB), aunque el consumo real depende del tamano del grafo de residuos y del numero de ordenes de decodificacion.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada pueden ejecutar el modelo.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: libreria `ofoldx` (pip install ofoldx); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 1,7 M de parametros, la latencia estara dominada por la construccion del grafo k-NN y el numero de ordenes de decodificacion, no por el calculo de la red.

## Comparativa con modelos similares

| Modelo | Parametros | Condicionamiento | Contexto / vecinos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MembraneMPNN per-residue (este) | 1,691 M | Etiquetas de membrana por residuo (0/1/2) | 48 vecinos k-NN | AGPL-3.0 | Hugging Face (oteam) |
| MembraneMPNN global | 1,691 M (misma arquitectura) | Etiqueta global binaria (soluble/transmembrana) | 48 vecinos k-NN | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN (base) | ~1,7 M | Sin condicionamiento de membrana | 48 vecinos k-NN | MIT (repo original) | GitHub dauparas/ProteinMPNN |
| LigandMPNN | no disponible | Condicionamiento por atomos de ligando | no disponible | no disponible | GitHub dauparas/LigandMPNN |

## Limitaciones y advertencias

- Es una implementacion no oficial: el equipo que publico los pesos originales (Dauparas et al.) no escribio esta model card ni valida esta implementacion; los resultados pueden diferir de los del repositorio oficial.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente derivado; revisar implicaciones antes de integrarlo en productos propietarios.
- Sesgos de los datos de entrenamiento: el modelo hereda los sesgos de las estructuras de proteinas de membrana disponibles en PDB, con posible infrarepresentacion de ciertas familias (p. ej., transportadores eucariotas complejos).
- Riesgo de secuencias no plausibles: como todo inverse folding, puede generar secuencias que recuperan el esqueleto pero que no pliegan correctamente in vivo; se recomienda validacion experimental.
- Dependencia de la calidad de las etiquetas de membrana: etiquetas per-residue incorrectas o mal asignadas degradan la calidad del diseno; los residuos sin etiqueta reciben 0 por defecto.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje, por lo que no aplica el uso conversacional.
- Documentacion de entrenamiento incompleta: no se especifican el numero de tokens, la composicion del dataset ni los detalles de regularizacion, lo que dificulta reproducir el entrenamiento.
- Sin benchmarks publicados en la informacion disponible: no se puede comparar cuantitativamente su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/membranempnn-per-residue
- Variante global: https://huggingface.co/oteam/membranempnn-global
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/membranempnn
- Repositorio oficial LigandMPNN: https://github.com/dauparas/LigandMPNN
- Articulo LigandMPNN: https://doi.org/10.1038/s41592-025-02626-1
- Articulo ProteinMPNN (arquitectura base): https://doi.org/10.1126/science.add2187
- Documentacion de pipelines OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Sitio de la libreria ofoldx: https://ofoldx.valtech.ai/
