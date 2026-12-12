# oteam/oinvfold-protein

## Resumen

OInvFold es un conjunto de modelos preentrenados para el diseno inverso de polimeros (inverse folding) y la asignacion provisional de elementos atomicos en ligandos a partir de coordenadas fijas. Lo desarrolla el equipo Valhalla (Odin Zhang et al.) y se distribuye como parte del proyecto OFoldX, con implementacion en la libreria `ofoldx`. La variante descrita aqui, `oteam/oinvfold-protein`, predice la secuencia de identidad de una proteina dada su estructura tridimensional de backbone.

El modelo resuelve el problema inverso al plegamiento: en lugar de predecir estructura a partir de secuencia, recupera la secuencia que es compatible con una geometria molecular concreta. Esto resulta util en diseno de proteinas de novo, optimizacion de estabilidad y rediseno de motivos funcionales. Se apoya en modelos de grafos geometricos con paso de mensajes, con un tamano muy contenido: 8,39 millones de parametros totales, 128 de dimension oculta, 12 bloques de encoder y 4 cabezas de atencion.

La relevancia actual radica en su caracter ligero y su integracion en un ecosistema mas amplio (ODesign) que cubre proteinas, DNA, RNA y ligandos, lo que permite pipelines de diseno biomolecular completos con un coste computacional minimo. La licencia AGPL-3.0 condiciona su uso en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de grafo geometrico con paso de mensajes (geometric message passing), encoder de 12 bloques |
| Parametros totales | 8.390.209 (8,374 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre estructuras moleculares, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible (pesos safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Dimension oculta | 128 |
| Cabezas de atencion | 4 |
| Atomos virtuales | 32 |
| Clases de salida | 25 (variante polimero) |
| Libreria | ofoldx |

## Arquitectura y entrenamiento

OInvFold emplea un modelo de grafo geometrico con paso de mensajes sobre las coordenadas atomicas de la estructura de entrada. La variante de polimero comparte configuracion con la de ligando (128 de dimension oculta, 12 bloques de encoder, 4 cabezas de atencion, 32 atomos virtuales), diferenciandose en el numero de clases de salida: 25 para polimeros frente a 37 para ligandos. La decodificacion de polimeros es autorregresiva condicionada por la geometria, mientras que la de ligandos es una prediccion paralela de tipos atomicos.

En cuanto a los datos, la model card indica que el paper de ODesign describe estructuras experimentales del PDB y estructuras predichas usadas en el marco ODesign, pero no especifica por separado los conjuntos de datos empleados para entrenar OInvFold. Tampoco se reporta un calendario de entrenamiento independiente ni detalles sobre RLHF/DPO (no procede en este dominio). La innovacion tecnica destacable es el uso de decodificacion con beam search (hasta 4 beams en el ejemplo de uso) que devuelve candidatos ordenados con sus log-probabilidades totales y medias, lo que facilita el filtrado y la seleccion de disenos.

## Capacidades

- Diseno inverso de proteinas: predice la secuencia de aminoacidos compatible con un backbone estructural dado.
- Decodificacion codiciosa y con beam search, devolviendo candidatos ordenados por log-probabilidad.
- Diseno inverso de acidos nucleicos (variantes DNA y RNA del mismo conjunto).
- Asignacion provisional de elementos atomicos en ligandos a partir de coordenadas fijas.
- Manejo de atomos con identificadores definidos por el usuario (`slot_ids`) para estructuras sin grafo molecular canonico.
- Salida con probabilidades por posicion, util para analisis de incertidumbre.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo biologico especializado.

## Casos de uso

- Diseno de proteinas de novo: dado un backbone generado por un modelo de difusion estructural, OInvFold recupera secuencias candidatas compatibles, sirviendo como paso intermedio en pipelines de diseno computacional.
- Rediseno de motivos funcionales: sustituir la secuencia de un sitio activo manteniendo la geometria del esqueleto para explorar variantes con actividad alterada.
- Optimizacion de estabilidad: generar multiples secuencias para una misma estructura y seleccionar las de mayor log-probabilidad como indicio de compatibilidad estructural.
- Diseno de acidos nucleicos: con las variantes DNA y RNA, disenar secuencias compatibles con estructuras de doble helice o motivos de RNA en contextos de terapeutica o nanotecnologia.
- Anotacion provisional de ligandos: asignar elementos atomicos a coordenadas de ligandos sin topologia resuelta, como paso previo a la determinacion de enlaces y cargas formales.
- Filtrado en cribado virtual: usar las probabilidades por posicion para descartar disenos con baja compatibilidad antes de simulaciones de dinamica molecular costosas.
- Investigacion en plegamiento inverso: banco de pruebas ligero (8,4 M de parametros) para experimentar con decodificacion autorregresiva y beam search en grafos moleculares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en precision nativa (8,4 M de parametros en safetensors); el consumo real dependera del tamano de la estructura de entrada y del numero de beams.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: la libreria `ofoldx` (pip install ofoldx) con su pipeline `design`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OInvFold (protein) | 8,4 M | No aplica | Inverse folding de proteinas | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN | No disponible en la informacion | No aplica | Inverse folding de proteinas | MIT (segun conocimiento general, no verificado aqui) | Codigo abierto |
| ESM-IF1 | No disponible en la informacion | No aplica | Inverse folding de proteinas | No disponible en la informacion | Codigo abierto |
| LigandMPNN | No disponible en la informacion | No aplica | Inverse folding con ligandos | No disponible en la informacion | Codigo abierto |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a la categoria de tarea y a la disponibilidad.

## Limitaciones y advertencias

- La salida de la variante de ligando es provisional: no resuelve topologia de enlaces, cargas formales ni identidad de componente canonico.
- La model card no detalla los datasets de entrenamiento especificos de OInvFold, lo que dificulta evaluar sesgos de composicion estructural.
- Riesgo de alucinacion estructural: secuencias de alta log-probabilidad no garantizan plegamiento ni funcion in vivo; requieren validacion experimental o con predictores de estructura.
- Licencia AGPL-3.0: el uso en productos o servicios en red puede obligar a liberar el codigo derivado; revisar implicaciones antes de uso comercial.
- Dependencia de la libreria `ofoldx` y de su ecosistema; no hay soporte documentado para formatos estandar de inferencia como GGUF u ONNX.
- El modelo esta especializado en biologia molecular; no procesa texto ni lenguaje natural.
- Descargas muy bajas (15) y ausencia de likes: ecosistema joven, con poca validacion comunitaria independiente.
- No se documentan limites de tamano de estructura de entrada ni comportamiento con estructuras de muy alta resolucion o con atomos faltantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/oinvfold-protein
- Variante DNA: https://huggingface.co/oteam/oinvfold-dna
- Variante RNA: https://huggingface.co/oteam/oinvfold-rna
- Variante ligando: https://huggingface.co/oteam/oinvfold-ligand
- Paper (arXiv): https://arxiv.org/abs/2510.22304
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/oinvfold
- Repositorio original ODesign: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Documentacion de la libreria ofoldx: https://ofoldx.valtech.ai/
- Issues de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
