# oteam/solublempnn-noise010

## Resumen

ProteinMPNN es un modelo de diseño inverso de proteínas (*inverse folding*) que genera secuencias de aminoácidos compatibles con una estructura tridimensional de esqueleto proteico dada. Este checkpoint concreto, `oteam/solublempnn-noise010`, es una implementación no oficial del ProteinMPNN original de Dauparas et al. (Science, 2022), publicada por el equipo de OFoldX. Se trata de la variante especializada en proteínas solubles, entrenada con ruido de coordenadas de 0,10 Å para hacer el modelo más robusto frente a imprecisiones en las estructuras de entrada.

El modelo es una red neuronal de paso de mensajes (MPNN) autorregresiva que representa cada residuo como un nodo en un grafo de vecinos espaciales, codifica la geometría del esqueleto mediante bloques de *message passing* y decodifica los residuos en un orden causal muestreado. Con 1,67 millones de parámetros, es un modelo extremadamente compacto que puede ejecutarse en CPU sin dificultad.

Su relevancia actual radica en que el diseño computacional de proteínas es un campo en rápida expansión, y ProteinMPNN se ha convertido en una herramienta de referencia dentro de los flujos de trabajo de diseño de proteínas de novo (junto con AlphaFold, RFdiffusion y herramientas similares). Esta variante concreta permite generar secuencias solubles sobre esqueletos ruidosos, algo habitual en estructuras experimentales o predichas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (MPNN) autorregresiva sobre grafo de vecinos espaciales |
| Parametros totales | 1.673.592 (1,674 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo sobre grafo de residuos, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Atomos de esqueleto | N, CA, C, O (full-backbone) |
| Tamano oculto | 128 |
| Bloques de codificador | 3 |
| Bloques de decodificador | 3 |
| Vecinos por nodo | 48 |
| Ruido de entrenamiento | 0,10 Å |
| Libreria | ofoldx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ProteinMPNN original: un codificador de paso de mensajes que opera sobre un grafo k-NN (48 vecinos) construido a partir de las coordenadas de los atomos de esqueleto (N, CA, C, O), seguido de un decodificador autorregresivo que genera la secuencia en un orden causal muestreado. Tanto el codificador como el decodificador constan de 3 bloques con tamano oculto de 128. La variante "soluble" se entrena especificamente para favorecer la solubilidad de las secuencias disenadas, mientras que el sufijo `noise010` indica que durante el entrenamiento se anadieron perturbaciones aleatorias de 0,10 Å a las coordenadas de entrada, lo que confiere robustez frente a estructuras imperfectas.

El modelo es una implementacion no oficial del trabajo de Dauparas et al. (2022). La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este dominio). El modelo soporta restricciones durante la generacion: posiciones fijas, identidades ligadas, restricciones de aminoacidos por posicion y perfiles de secuencia, lo que permite un diseno condicionado y controlado. El checkpoint tiene un tamano de repositorio practicamente nulo (0,0 GB), coherente con sus 1,67 M de parametros.

## Capacidades

- Diseno inverso de proteinas: genera secuencias de aminoacidos compatibles con un esqueleto proteico fijo.
- Puntuacion de secuencias: calcula la verosimilitud negativa (NLL) en nats por residuo para una secuencia dada sobre una estructura, con soporte para multiples ordenes de decodificacion.
- Diseno condicionado: permite fijar posiciones, ligar identidades, imponer restricciones de aminoacidos por posicion y usar perfiles de secuencia.
- Especializacion en solubilidad: la variante soluble favorece secuencias con mayor probabilidad de ser solubles.
- Robustez frente a ruido estructural: el entrenamiento con ruido de 0,10 Å mejora el rendimiento sobre estructuras imperfectas o predichas.
- Integracion con empaquetado de cadenas laterales: puede combinarse con el MPNN Packer de OFoldX para generar coordenadas de cadenas laterales tras el diseno.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas: es un modelo puramente biologico-estructural.

## Casos de uso

- Diseno de proteinas de novo sobre esqueletos generados por difusion: tras obtener un esqueleto con herramientas como RFdiffusion, se usa este modelo para asignar una secuencia soluble compatible, aprovechando su especializacion en solubilidad y su robustez al ruido.
- Rediseno de secuencias sobre estructuras experimentales ruidosas: estructuras de cristalografia o criomicroscopia con imprecisiones se benefician del entrenamiento con ruido de 0,10 Å, que hace al modelo menos sensible a desviaciones geometricas.
- Puntuacion y filtrado de candidatos en pipelines de diseno: la funcion de puntuacion (NLL en nats por residuo) permite clasificar y descartar secuencias poco probables antes de su sintesis.
- Diseno con restricciones funcionales: el soporte de posiciones fijas y restricciones de aminoacidos permite preservar sitios activos o residuos cataliticos mientras se rediseña el resto de la secuencia.
- Ingenieria de proteinas solubles: la variante soluble es adecuada para rediseñar proteinas de membrana o agregantes hacia formas solubles, un paso habitual en la produccion recombinante.
- Integracion en flujos de diseno y empaquetado completos: combinado con el MPNN Packer, permite pasar del esqueleto a la secuencia y a las coordenadas completas de atomos en un unico pipeline.
- Prototipado rapido en CPU: con 1,67 M de parametros, permite iterar sobre disenos en entornos sin GPU, util para docencia o validacion de pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo cabe holgadamente en cualquier GPU e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente. A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: la libreria `ofoldx` (instalable via `pip install ofoldx`), que expone pipelines `design` y `score`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Esqueleto | Ruido de entrenamiento | Especializacion | Licencia |
|---|---|---|---|---|---|
| solublempnn-noise010 (este) | 1,674 M | N, CA, C, O | 0,10 Å | Proteinas solubles | AGPL-3.0 |
| oteam/solublempnn | 1,674 M | N, CA, C, O | Sin ruido | Proteinas solubles | AGPL-3.0 |
| oteam/proteinmpnn | 1,674 M | N, CA, C, O | Sin ruido | Full-backbone general | AGPL-3.0 |
| oteam/proteinmpnn-ca-only-noise010 | 1,642 M | Solo CA | 0,10 Å | Esqueleto reducido | AGPL-3.0 |

Las diferencias entre variantes del mismo equipo se limitan al nivel de ruido de entrenamiento, la especializacion (soluble vs. general) y los atomos de esqueleto considerados. No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo original de ProteinMPNN no ha validado este checkpoint; la model card la ha redactado el equipo de OFoldX.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios puede requerir revision legal o liberacion del codigo derivado.
- Dependencia de la estructura de entrada: la calidad del diseno depende de la calidad del esqueleto; aunque el ruido de 0,10 Å aporta robustez, esqueletos muy deformados pueden producir secuencias no viables.
- Sin validacion experimental: las secuencias generadas son predicciones computacionales que requieren validacion en laboratorio (expresion, plegamiento, funcion).
- Especializacion en solubilidad: la variante soluble puede no ser optima para proteinas de membrana o contextos donde la insolubilidad sea deseada.
- Sin benchmarks publicados: no hay datos de rendimiento comparativo en la informacion disponible, lo que dificulta evaluar su calidad frente a alternativas.
- Modelo de nicho: no es un modelo de lenguaje; no soporta texto, codigo, vision ni interaccion conversacional.
- Documentacion limitada: la model card no detalla el dataset de entrenamiento, el numero de tokens ni los procedimientos de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/solublempnn-noise010
- Variante soluble sin ruido: https://huggingface.co/oteam/solublempnn
- Variante full-backbone: https://huggingface.co/oteam/proteinmpnn
- Variante CA-only con ruido 0,10 Å: https://huggingface.co/oteam/proteinmpnn-ca-only-noise010
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Libreria ofoldx: https://ofoldx.valtech.ai/
