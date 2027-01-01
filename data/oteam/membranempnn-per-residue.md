# oteam/membranempnn-per-residue

## Resumen
MembraneMPNN (variante per-residue) es un modelo de diseño inverso de proteínas (inverse folding) desarrollado por el equipo OFoldX de OTeam AI4S, que implementa de forma no oficial la arquitectura MembraneMPNN descrita en el proyecto LigandMPNN de Justas Dauparas. El modelo predice la secuencia de aminoácidos de una proteína condicionada a una estructura de backbone fija (átomos N, CA, C y O) y a etiquetas de entorno membranoso por residuo.

La variante per-residue utiliza tres etiquetas de membrana por residuo (0 = expuesto/otro, 1 = interfaz de membrana, 2 = enterrado en membrana), lo que permite diseñar secuencias específicas en función de la localización topológica de cada residuo en la membrana. Con 1,69 millones de parámetros y un codificador/decodificador de 3 bloques cada uno, es un modelo extremadamente ligero (0,168 GFLOPs por forward pass), adecuado para ejecutarse en CPU o GPUs consumer.

Es relevante por su nicho específico: el diseño de proteínas de membrana, un caso de uso difícil en biología computacional que requiere condicionamiento espacial detallado, y por su licencia AGPL-3.0, que impone obligaciones copyleft en el software que lo integra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network (message passing) con encoder de 3 bloques y decoder autorregresivo de 3 bloques |
| Parametros totales | 1.691.000 (1,691 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de biología computacional, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
MembraneMPNN es un modelo autoregresivo de diseño inverso de proteínas condicionado a membrana. Codifica la geometría del backbone (átomos N, CA, C y O) como un grafo espacial de residuos con 48 vecinos por nodo y un tamaño oculto de 128 dimensiones. El decodedor con message passing predice las identidades de aminoácidos de forma autorregresiva, condicionado a etiquetas de membrana globales o por residuo. La generación admite posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y sesgos sobre los logits.

La arquitectura concreta tiene 3 bloques de encoder y 3 bloques de decoder, con 1,691 M de parámetros y un coste de 0,168 GFLOPs (0,084 GMACs) por forward pass sobre una entrada sintética pequeña, medido con las utilidades de `multimolecule.utils`. Los detalles exactos del entrenamiento (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada; la model card se remite a la sección Training Details, que no aparece completa en los datos facilitados.

## Capacidades

- Diseño inverso de proteínas condicionado a backbone fijo (átomos N, CA, C, O).
- Condicionamiento por etiqueta de membrana por residuo: 0 (expuesto/otro), 1 (interfaz de membrana), 2 (enterrado en membrana).
- Generación con posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y sesgos sobre logits.
- Puntuación de secuencias (sequence scoring) mediante NLL global y por residuo en nats por residuo.
- Cálculo de log-probabilidades con múltiples órdenes de decodificación (`num_decoding_orders`) y semilla configurable.
- Integración con pipeline de design and packing (MPNN Packer) para generar coordenadas de cadenas laterales tras el diseño de secuencia.
- No incluye capacidades de visión, audio, generación de texto libre ni razonamiento en lenguaje natural.

## Casos de uso

- Diseño de proteínas transmembrana monobarra: a partir de una backbone candidata con una hélice transmembrana, asignar etiquetas 2 a los residuos enterrados en el núcleo de la membrana y 1 a los de interfaz para generar secuencias con perfil hidrofóbico coherente.
- Optimización de canales y transportadores de membrana: usar etiquetas por residuo para fijar los residuos del poro como expuestos (etiqueta 0) y los que interactúan con lípidos como interfaz (etiqueta 1), generando secuencias compatibles con la función de transporte.
- Rediseño de superficies de proteínas de membrana: mantener la región transmembrana fija y rediseñar únicamente las asas extracelulares o citosólicas (etiqueta 0) para mejorar solubilidad o modular interacciones con ligandos.
- Filtrado de candidatos generados por diseño generativo: puntuar secuencias con `sequence scoring` usando NLL por residuo para descartar candidatos con entornos de membrana inconsistentes antes de la síntesis.
- Diseño de péptidos de membrana antimicrobianos: fijar una arquitectura corta con un núcleo hidrofóbico (etiqueta 2) y bordes cargados (etiqueta 1 o 0), generando candidatos con anfifilicidad controlada.
- Integración en pipelines de ingeniería de proteínas: conectar el modelo con un MPNN Packer para obtener coordenadas de cadenas laterales completas tras el diseño de secuencia, cerrando el ciclo diseño–empaquetado en un flujo automatizado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (modelo de 1,691 M de parámetros); el repositorio de pesos ocupa 0,0 GB según los metadatos del Hub.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3090, RTX 4090, A100 o H100; el modelo es lo suficientemente pequeño para no requerir aceleradores de gran memoria.
- Compatible con GPU consumer: sí, cabe en cualquier GPU consumer moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la librería `ofoldx` es la vía oficial de uso (pip install ofoldx); no se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El coste computacional del forward pass son 0,168 GFLOPs y 0,084 GMACs, pero no se publican tiempos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Condicionamiento de membrana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MembraneMPNN per-residue (este) | 1,691 M | Inverse folding condicionado a membrana por residuo | Sí (etiquetas por residuo 0/1/2) | AGPL-3.0 | Hugging Face, librería ofoldx |
| MembraneMPNN global | 1,691 M | Inverse folding condicionado a membrana global | Sí (etiqueta global 0/1) | AGPL-3.0 | Hugging Face, librería ofoldx |
| LigandMPNN (repositorio oficial de dauparas) | No disponible en la información proporcionada | Inverse folding condicionado a ligandos y no-ligandos | Parcial (contexto atómico) | No disponible en la información proporcionada | Repositorio GitHub oficial |
| ProteinMPNN (arquitectura base) | No disponible en la información proporcionada | Inverse folding de backbone fijo | No | No disponible en la información proporcionada | No disponible en la información proporcionada |

## Limitaciones y advertencias

- El modelo es una implementación no oficial de MembraneMPNN; el equipo OFoldX escribe esta model card, no el equipo que entrenó el modelo original.
- La licencia AGPL-3.0 impone obligaciones copyleft: cualquier servicio en red que integre el modelo podría requerir liberar el código fuente bajo la misma licencia. Es una restricción importante para uso comercial en producción.
- No se han publicado benchmarks ni métricas de recuperación de secuencia; el rendimiento real en diseño de proteínas de membrana no está cuantificado en la información disponible.
- El modelo depende de la estructura de backbone en formato CIF/estructural y de la librería `ofoldx`; no es un modelo de texto y no debe evaluarse con métricas de lenguaje natural.
- El condicionamiento de membrana por residuo requiere asignación manual o automática de etiquetas; errores en el etiquetado (p. ej., residuos enterrados marcados como expuestos) degradarán la calidad de la secuencia generada.
- Los residuos no especificados en las etiquetas reciben la etiqueta 0 por defecto, lo que puede no ser adecuado para proteínas ricas en residuos transmembrana.
- No se dispone de información sobre sesgos del dataset de entrenamiento, riesgo de alucinación en secuencias no viables o limitaciones de longitud de proteínas manejadas.
- La fecha de creación del repositorio (2026-12-11) y actualización (2026-12-28) indican un modelo reciente con pocas descargas (23) y ningún like, por lo que su madurez en producción no está acreditada.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/membranempnn-per-residue
- Variante global: https://huggingface.co/oteam/membranempnn-global
- Código en GitHub (OFoldX): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/membranempnn
- Librería ofoldx: https://ofoldx.valtech.ai/
- Guía de pipelines: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Repositorio oficial LigandMPNN: https://github.com/dauparas/LigandMPNN
- Paper ProteinMPNN: https://doi.org/10.1126/science.add2187
- Paper LigandMPNN: https://doi.org/10.1038/s41592-025-02626-1
