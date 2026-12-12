# oteam/oinvfold-dna

## Resumen

OInvFold es una familia de modelos preentrenados para el diseno inverso de polimeros biologicos (proteinas, ADN y ARN) y para la asignacion provisional de elementos atomicos en ligandos a partir de coordenadas fijas. Lo desarrolla el equipo Valhalla (Cheng Tan y Yijie Zhang) en el marco del proyecto OFoldX, y se describe en el articulo "ODesign: A World Model for Biomolecular Interaction Design" (arXiv:2510.22304). La variante cubierta en esta ficha, oinvfold-dna, se especializa en recuperar la secuencia de ADN compatible con una estructura tridimensional dada.

El modelo resuelve el problema inverso al plegamiento: en lugar de predecir la estructura a partir de la secuencia, predice la secuencia (o la identidad quimica de los atomos) a partir de la geometria. Emplea modelos de grafo geometricos con paso de mensajes y decodificacion autorregresiva condicionada por la geometria para polimeros, con 8,39 millones de parametros en el checkpoint de ADN (8,374 M segun la model card para la variante de polimero).

Es relevante porque ofrece una herramienta ligera y de codigo abierto (AGPL-3.0) para tareas de diseno computacional de acidos nucleicos, un area donde la mayoria de los modelos publicos se centran en proteinas. Su tamano reducido permite ejecutarlo en hardware modesto y su integracion con la libreria ofoldx facilita incorporarlo a pipelines de diseno molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de grafo geometrico con paso de mensajes y decodificacion autorregresiva condicionada por geometria |
| Parametros totales | 8.390.209 (8,39 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre estructuras, no sobre texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamano oculto | 128 |
| Bloques del codificador | 12 |
| Cabezas de atencion | 4 |
| Atomos virtuales | 32 |
| Clases de salida liberadas | 25 (variante polimero) |
| Libreria | ofoldx |

## Arquitectura y entrenamiento

OInvFold se basa en modelos de grafo geometricos con paso de mensajes. La variante de polimero (que incluye ADN, ARN y proteinas) usa un tamano oculto de 128, 12 bloques de codificador, 4 cabezas de atencion y 32 atomos virtuales, con 25 clases de salida liberadas. La decodificacion de polimeros es autorregresiva y esta condicionada por la geometria, generando la secuencia molecular; la decodificacion de ligandos, en cambio, realiza una prediccion paralela de tipos atomicos. Los checkpoints de polimero y ligando son modelos de grafo independientes.

Segun la model card, el articulo de ODesign describe estructuras experimentales del PDB y estructuras predichas usadas en el marco ODesign, pero no especifica por separado los conjuntos de datos empleados para entrenar OInvFold. Tampoco se reporta un calendario de entrenamiento especifico para OInvFold ni detalles sobre RLHF/DPO (no aplicables a este tipo de modelo). No se dispone de informacion sobre el numero de tokens o estructuras de entrenamiento ni sobre innovaciones como decodificacion especulativa.

## Capacidades

- Diseno inverso de secuencias de ADN a partir de coordenadas estructurales fijas: predice la identidad de los nucleotidos compatible con una geometria dada.
- Decodificacion con busqueda greedy (un candidato) o beam search (varios candidatos ordenados por rango), con probabilidades logaritmicas totales y medias por candidato.
- Forma parte de una familia con variantes para proteinas (oinvfold-protein), ARN (oinvfold-rna) y ligandos (oinvfold-ligand).
- La variante de ligando asigna elementos atomicos de forma provisional, manteniendo identificadores y coordenadas, aunque sin resolver topologia de enlaces, carga formal ni identidad canonica del componente.
- Integracion con la libreria ofoldx mediante pipelines (`ofoldx.pipeline("design", ...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo cientifico especializado, no un modelo de lenguaje.

## Casos de uso

- Diseno computacional de acidos nucleicos: dado un esqueleto tridimensional de ADN, el modelo genera secuencias candidatas compatibles con esa geometria, util para disenar sondas, aptameros o estructuras de ADN de interes.
- Ingenieria de estructuras de ADN en nanotecnologia: la prediccion de secuencias a partir de coordenadas fijas permite construir origami de ADN y ensamblajes donde la geometria esta predeterminada y se necesita la secuencia que la codifica.
- Validacion de estructuras experimentales: comparar la secuencia recuperada por el modelo con la secuencia real de una estructura del PDB sirve como control de coherencia geometrica.
- Pipelines de diseno molecular integrados: al usar la libreria ofoldx, el modelo se puede encadenar con las variantes de proteina, ARN y ligando para disenar complejos multimoleculares.
- Investigacion en diseno inverso: como modelo ligero (8,39 M de parametros) y de codigo abierto, es adecuado para experimentacion academica y para reproducir o extender los resultados del articulo ODesign.
- Prototipado rapido en entornos con recursos limitados: su tamano reducido permite ejecutarlo en estaciones de trabajo sin GPU de gran capacidad, facilitando iteraciones de diseno.
- Asignacion provisional de elementos en ligandos (variante oinvfold-ligand): cuando se dispone de coordenadas atomicas sin identidad quimica resuelta, el modelo propone elementos y probabilidades como paso previo a la resolucion de la topologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de rendimiento (por ejemplo, tasa de recuperacion de secuencia) para la variante oinvfold-dna ni comparaciones cuantitativas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8,39 M de parametros, el modelo ocupa del orden de decenas de MB en precision completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son suficientes.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales, y probablemente tambien en CPU para estructuras de tamano moderado.
- Opciones de despliegue: la via oficial es la libreria ofoldx (`pip install ofoldx`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oinvfold-dna | 8,39 M | No aplica | Diseno inverso de ADN | AGPL-3.0 | Hugging Face (oteam) |
| oinvfold-protein | 8,374 M (variante polimero) | No aplica | Diseno inverso de proteinas | AGPL-3.0 | Hugging Face (oteam) |
| oinvfold-rna | No disponible | No aplica | Diseno inverso de ARN | AGPL-3.0 | Hugging Face (oteam) |
| oinvfold-ligand | 6,429 M | No aplica | Asignacion de elementos en ligandos | AGPL-3.0 | Hugging Face (oteam) |

No se dispone de informacion sobre modelos de terceros comparables (por ejemplo, otras herramientas de diseno inverso de acidos nucleicos) en la documentacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento con alternativas externas.

## Limitaciones y advertencias

- La model card no especifica los conjuntos de datos de entrenamiento de OInvFold, lo que dificulta evaluar sesgos o cobertura estructural.
- Riesgo de predicciones poco fiables fuera de la distribucion de estructuras de entrenamiento (PDB y estructuras predichas); no se documentan analisis de robustez.
- La variante de ligando produce asignaciones provisionales: no resuelve topologia de enlaces, carga formal ni identidad canonica del componente, por lo que no debe usarse como sustituto de una caracterizacion quimica completa.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial o la integracion en servicios en red requiere revisar las condiciones y, en su caso, liberar el codigo derivado bajo la misma licencia.
- No es un modelo de lenguaje: no procesa texto ni idiomas, carece de capacidades conversacionales, tool calling o agentes.
- Dependencia de la libreria ofoldx y de su ecosistema; la integracion con otras herramientas no esta documentada.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa publica de su calidad frente a alternativas.
- El repositorio tiene muy pocas descargas y likes (15 y 0 en el momento de la consulta), lo que sugiere una adopcion limitada y escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/oinvfold-dna
- Variante de proteina: https://huggingface.co/oteam/oinvfold-protein
- Variante de ARN: https://huggingface.co/oteam/oinvfold-rna
- Variante de ligando: https://huggingface.co/oteam/oinvfold-ligand
- Articulo: https://arxiv.org/abs/2510.22304
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/oinvfold
- Repositorio original ODesign: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Documentacion de la libreria ofoldx: https://ofoldx.valtech.ai/
- Incidencias de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
