# oteam/mpnn-packer

## Resumen

MPNN Packer es un modelo de empaquetamiento de cadenas laterales de proteinas (side-chain packing) condicionado por un esqueleto fijo, una secuencia y, opcionalmente, contexto atomico. Lo publica el equipo OFoldX (organizacion `oteam`) como implementacion no oficial del modelo descrito en el articulo de LigandMPNN (Dauparas et al., *Nature Methods*, 2025). El modelo predice las conformaciones de las cadenas laterales sobre un backbone fijo, reconstruyendo las cadenas laterales seleccionadas mientras el backbone y la secuencia permanecen inalterados.

Tecnicamente es una red de paso de mensajes (message-passing) con representacion de contexto atomico local, que predice una mezcla de tres componentes de von Mises para cada angulo chi de la cadena lateral, seguida de refinamiento iterativo de coordenadas. Con 3,59 millones de parametros y solo 0,361 GFLOPs por forward, es un modelo muy ligero orientado a inferencia rapida en pipelines de diseno de proteinas.

Su relevancia actual radica en que forma parte del ecosistema OFoldX como etapa de empaquetamiento dentro de flujos de diseno de secuencias con backbone fijo (junto a ProteinMPNN y LigandMPNN), y en que reproduce la arquitectura y el checkpoint de LigandMPNN (`ligandmpnn_sc_v_32_002_16.pt`) bajo una licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de paso de mensajes (message-passing) con bloques de contexto atomico y refinamiento iterativo de coordenadas |
| Parametros totales | 3.591.140 (3,591 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; contexto definido por numero de vecinos = 32 y atomos de contexto = 16) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

Especificaciones adicionales de arquitectura (de la model card):

| Parametro | Valor |
|---|---|
| Hidden size | 128 |
| Bloques de encoder | 3 |
| Bloques de contexto atomico | 2 |
| Bloques de contexto | 2 |
| Bloques de decoder | 3 |
| Vecinos (neighbors) | 32 |
| Atomos de contexto | 16 |
| Componentes de la mezcla | 3 |
| FLOPs (G) | 0,361 |
| MACs (G) | 0,180 |

## Arquitectura y entrenamiento

MPNN Packer emplea la arquitectura de LigandMPNN: una red de paso de mensajes que combina un encoder de 3 bloques, 2 bloques de contexto atomico, 2 bloques de contexto y un decoder de 3 bloques, con un tamano oculto de 128. Para cada angulo de torsion de la cadena lateral (chi1 a chi4) predice una mezcla de tres componentes de distribuciones normales circulares (von Mises), lo que modela la multimodalidad de los angulos chi. La distribucion conjunta residuo-chi se factoriza de forma autoregresiva: primero se predicen todos los angulos chi1, despues chi2, chi3 y chi4, y en cada paso se alimentan como entrada los valores seno/coseno del angulo muestreado y las coordenadas atomicas resultantes. Tras la prediccion de angulos se aplica un refinamiento iterativo de coordenadas. El backbone y la secuencia permanecen fijos mientras se reconstruyen las cadenas laterales seleccionadas.

El entrenamiento utiliza el mismo conjunto de datos que el diseno de secuencias de LigandMPNN: ensamblados proteicos del PDB (a fecha de 16 de diciembre de 2022) determinados por cristalografia de rayos X o crio-EM con resolucion mejor que 3,5 A y menos de 6000 residuos, agrupados al 30 % de identidad de secuencia. El objetivo de entrenamiento maximiza la probabilidad logaritmica de las conformaciones de cadena lateral observadas. El checkpoint liberado es `ligandmpnn_sc_v_32_002_16.pt`, cuya nomenclatura sigue la convencion upstream de 32 vecinos, ruido de coordenadas de 0,02 A y 16 atomos de contexto. El articulo no reporta optimizador, numero de pasos ni configuracion de hardware especificos para el modelo de cadenas laterales.

## Capacidades

- Prediccion de conformaciones de cadenas laterales (empaquetamiento) sobre un esqueleto proteico fijo.
- Modelado de angulos de torsion chi1-chi4 mediante mezclas de von Mises de tres componentes.
- Condicionamiento por secuencia fija y por contexto atomico opcional (atomos de contexto, util para proteinas unidas a ligandos).
- Refinamiento iterativo de coordenadas tras la prediccion de angulos.
- Salida con metricas de densidad logaritmica de chi (`chi log-density metrics`) junto con la estructura empaquetada.
- Integracion como etapa de empaquetamiento en pipelines de diseno de secuencias con backbone fijo (ProteinMPNN, LigandMPNN).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Diseno de proteinas con backbone fijo: tras generar secuencias candidatas con ProteinMPNN o LigandMPNN, se usa MPNN Packer como etapa de empaquetamiento para reconstruir las cadenas laterales de cada candidato y evaluar su compatibilidad esterica antes de validacion experimental.
- Modelado de proteinas unidas a ligandos: gracias al contexto atomico opcional (16 atomos de contexto), el modelo puede empaquetar cadenas laterales en el entorno de un ligando o cofactor, escenario habitual en diseno de enzimas y sitios de union.
- Refinamiento de estructuras experimentales: dado un backbone de rayos X o crio-EM con cadenas laterales incompletas o mal resueltas, el modelo reconstruye las cadenas laterales seleccionadas manteniendo el backbone fijo.
- Evaluacion de disenos computacionales: las metricas de densidad logaritmica de chi permiten puntuar la plausibilidad conformacional de disenos generados y filtrar candidatos antes de sintesis.
- Pipeline de diseno de enzimas: combinado con un disenador de secuencias, permite iterar secuencia y empaquetamiento para optimizar el entorno de un sitio activo con ligando.
- Analisis de mutaciones: al fijar una secuencia mutante y empaquetar sobre el backbone nativo, se puede estimar el impacto conformacional de la mutacion en las cadenas laterales vecinas.
- Inferencia de bajo coste en produccion: con 3,59 M de parametros y 0,361 GFLOPs por forward, puede ejecutarse en CPU o en GPU consumer dentro de pipelines de alto rendimiento que evaluan miles de candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por el tamano del modelo (3,59 M de parametros, aproximadamente 14 MB en fp32 y 7 MB en fp16), el uso de memoria es minimo y el cuello de botella sera el tamano de la estructura de entrada, no los pesos.
- GPU recomendadas: no disponible. Dado el reducido coste computacional (0,361 GFLOPs por forward), cualquier GPU moderna es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, por el tamano de parametros cualquier GPU consumer (incluso integradas) es suficiente; no se especifican modelos concretos.
- Opciones de despliegue: libreria `ofoldx` (instalacion via `pip install ofoldx`), con pipeline `ofoldx.pipeline("pack", model="oteam/mpnn-packer")` o llamada directa a `MpnnPackerPipeline.pack`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / vecinos | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MPNN Packer (oteam) | 3,591 M | 32 vecinos, 16 atomos de contexto | Side-chain packing | AGPL-3.0 | Hugging Face (`oteam/mpnn-packer`) |
| LigandMPNN (oficial, Dauparas) | no disponible | 32 vecinos, 16 atomos de contexto (checkpoint `ligandmpnn_sc_v_32_002_16.pt`) | Diseno de secuencia y side-chain packing | no disponible en la informacion | GitHub `dauparas/LigandMPNN` |
| ProteinMPNN (OFoldX) | no disponible | no disponible | Diseno de secuencia con backbone fijo | no disponible en la informacion | GitHub OFoldX |
| LigandMPNN (OFoldX) | no disponible | no disponible | Diseno de secuencia con contexto atomico | no disponible en la informacion | GitHub OFoldX |

Nota: MPNN Packer es una implementacion no oficial de la arquitectura de LigandMPNN y utiliza el mismo checkpoint de cadenas laterales; la comparativa con ProteinMPNN y LigandMPNN de OFoldX es por rol en el pipeline (etapa de empaquetamiento frente a etapa de diseno de secuencia), no por rendimiento medido.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo OFoldX escribio la model card y el codigo; el equipo original de LigandMPNN no la ha revisado ni avalado.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios requiere revision legal, ya que puede obligar a liberar el codigo derivado.
- Riesgo de alucinacion en sentido biologico: el modelo predice conformaciones plausibles estadisticamente, no garantiza que correspondan a la conformacion real; las metricas de densidad logaritmica de chi deben usarse como filtro, no como verdad absoluta.
- Dependencia de la secuencia y el backbone: el backbone y la secuencia permanecen fijos; errores en el backbone de entrada se propagan al empaquetamiento.
- Contexto atomico limitado: solo 16 atomos de contexto y 32 vecinos; entornos con muchos ligandos o cofactores pueden quedar fuera de la ventana de contexto.
- Datos de entrenamiento con corte de resolucion de 3,5 A y fecha de corte del PDB (16 de diciembre de 2022): estructuras posteriores o de mayor resolucion no estan representadas.
- Sin datos publicados de benchmarks, cuantizacion, latencia ni requisitos de hardware en la informacion disponible; cualquier cifra de rendimiento debe validarse empiricamente.
- El modelo no es linguistico: no soporta idiomas, generacion de texto ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/mpnn-packer
- Codigo OFoldX (mpnn_packer): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/mpnn_packer
- Repositorio oficial LigandMPNN: https://github.com/dauparas/LigandMPNN
- Articulo (Nature Methods): https://doi.org/10.1038/s41592-025-02626-1
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Guia de pipelines OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- ProteinMPNN en OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/proteinmpnn/README.md
- LigandMPNN en OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/ligandmpnn/README.md
- PDB: https://www.rcsb.org/
