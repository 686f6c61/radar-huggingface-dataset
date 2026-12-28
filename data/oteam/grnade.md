# oteam/grnade

## Resumen
gRNAde es un modelo de deep learning geometrico para el diseno inverso de ARN (RNA inverse folding): dada una conformacion 3D de backbone de ARN (y opcionalmente su estructura secundaria), predice la secuencia de nucleotidos que probablemente adopte esa estructura. Lo desarrollan Chaitanya K. Joshi, Arian R. Jamasb, Ramon Vinas, Charles Harris, Simon V. Mathis, Alex Morehead, Rishabh Anand, Pietro Lio, Edoardo Gianni, Samantha L. Y. Kwok y Philipp Holliger, y esta version concreta en Hugging Face (`oteam/grnade`) es una implementacion no oficial publicada por el equipo OFoldX.

El modelo combina un encoder Geometric Vector Perceptron (GVP) sobre un grafo de nucleotidos con un decoder autorregresivo de nucleotidos (A/C/G/U). La variante v1, que es la que corresponde a este repositorio, tiene 2,157 millones de parametros, 4 bloques de encoder y 4 de decoder, y puede condicionar el diseno a una o varias conformaciones alineadas del mismo ARN.

Su relevancia actual radica en que aborda un problema inverso del diseno de ARN (secuencia -> estructura se resuelve con plegado; estructura -> secuencia es un problema combinatorio con aplicaciones en terapeutica, ribozimas y biosensores), y lo hace con un modelo ligero (2,157 M de parametros) ejecutable en GPU de consumo mediante la libreria `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder GVP (Geometric Vector Perceptron) multi-conformacion + decoder autorregresivo de nucleotidos |
| Parametros totales | 2.157 M (2.157.118 parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera sobre grafos de longitud variable de ARN; no se indica limite maximo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (salida de secuencias de nucleotidos A/C/G/U, no lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Configuracion de la arquitectura v1 (segcondatos del autor):

| Componente | Valor |
|---|---|
| Bloques de encoder | 4 |
| Bloques de decoder | 4 |
| Tamano de nodo (escalar / vector) | 128 / 16 |
| Tamano de arista (escalar / vector) | 64 / 4 |
| Canales de entrada de arista | 132 |
| FLOPs (forward unico, input sintetico) | 0,009006 G |
| MACs (forward unico, input sintetico) | 0,004482 G |

## Arquitectura y entrenamiento
gRNAde usa un encoder Geometric Vector Perceptron (GVP) que procesa un grafo de nucleotidos con representacion de tres beads por nucleotido (P, C4' y N1/N9 del backbone). El grafo de la version v1 conecta los nucleotidos mediante aristas de tipo 1D (orden del backbone), 2D (pares de bases de la estructura secundaria y pseudoknots) y 3D espaciales opcionales. Sobre ese grafo, un decoder autorregresivo genera la secuencia nucleotido a nucleotido. En la version v0.3.2 el grafo cambia a vecinos mas cercanos en 3D con codificaciones posicionales de distancia y offset de backbone, sin aristas explicitas de pares de bases.

El modelo admite varias conformaciones alineadas de la misma molecula de ARN: la primera se usa como objetivo de diseno y las siguientes aportan contexto estructural, lo que permite disenar secuencias compatibles con varios estados conformacionales simultaneamente. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; el paper de referencia (arXiv:2305.14749) es la fuente para esos detalles. FLOPs y MACs indicados corresponden a una estimacion de forward unico sobre un input sintetico pequeno del ejemplo de API, medidas con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`.

## Capacidades
- Diseno inverso de ARN: predice secuencias de nucleotidos a partir de un backbone 3D en formato CIF/PDB.
- Condicionamiento por estructura secundaria: acepta una cadena en notacion dot-bracket para restringir el diseno.
- Diseno multi-conformacion: puede condicionar una unica secuencia a varias conformaciones alineadas del mismo ARN.
- Generacion de multiples candidatos: el parametro `num_candidates` permite muestrear varias secuencias y devolver scores por candidato.
- Control de diversidad mediante temperatura de muestreo (`temperature`).
- Gestion de cadenas e instancias: seleccion de cadena mediante `instance_id` en estructuras con varios ARN.
- Salida con registros de diseno (`result.records`) y puntuaciones nombradas por secuencia.
- No es un modelo de lenguaje natural: no genera texto, no soporta tool calling ni agentes, ni vision o audio.

## Casos de uso
- Diseno de ribozimas y aptameros: dada una estructura 3D objetivo de un ARN catalitico o de union, generar candidatos de secuencia compatibles con el backbone y filtrar por puntuaciones del modelo antes de validacion experimental.
- Diseno de riboswitches de doble estado: usando la capacidad multi-conformacion, condicionar una misma secuencia a dos o mas estados alineados (por ejemplo abierto y cerrado) para obtener candidatos que oscilen entre ambos.
- Rediseno de ARN terapeutico: reoptimizar la secuencia de un ARNm o siRNA manteniendo la conformacion estructural deseada, con la estructura secundaria impuesta mediante dot-bracket.
- Cribado computacional previo: generar 4 o mas candidatos por estructura con `num_candidates` y distintas temperaturas para construir una biblioteca inicial que luego se evalua con plegadores tipo AlphaFold/RNAfold.
- Integracion en pipelines de diseno generativo: gRNAde puede actuar como modulo de secuencia en flujos mas amplios (ODesign, variantes v0.3.2) donde la estructura se genera primero y la secuencia se asigna despues.
- Investigacion en plegado inverso: servir de baseline o componente en estudios de aprendizaje geometrico sobre representaciones de ARN, con pesos safetensors y API reproducible via `ofoldx`.
- Diseno de ARN con pseudoknots: la version v1 incluye aristas de pseudoknot en el grafo, lo que permite atacar estructuras secundarias no anidadas donde otros metodos fallan.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamano del modelo: 2,157 M de parametros (2,157.118), con peso safetensors agregado en el Hub; el repositorio ocupa 0,0 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; por el orden de magnitud del modelo (poco mas de 2 M de parametros) cabe con holgura en cualquier GPU moderna, incluso en CPU.
- GPU recomendadas: no se especifica ninguna en la model card; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, previsiblemente en todas las gamas actuales, aunque no se aporta medicion concreta.
- Opciones de despliegue: pipeline `design` de la libreria `ofoldx` (`ofoldx.pipeline("design", model="oteam/grnade")`), invocable desde Python; no se listan soportes de vLLM, llama.cpp, Ollama ni TGI (no aplican al ser un modelo especifico de ARN).
- Latencia y throughput estimados: no disponibles; solo se reportan 0,009006 GFLOPs y 0,004482 GMACs por forward en un input sintetico pequeno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/grnade (gRNAde v1) | 2,157 M | grafo de ARN de longitud variable, multi-conformacion | Diseno inverso de ARN | AGPL-3.0 | Hugging Face (oteam/grnade) |
| oteam/grnade-v0.3.2 (varias variantes) | 2,157 M | 1, 2, 3 o 5 estados, grafos knn 3D | Diseno inverso de ARN | AGPL-3.0 | Hugging Face |
| oteam/grnade-odesign | no disponible | no disponible | Diseno con ODesign | AGPL-3.0 | Hugging Face |
| Otras alternativas de RNA inverse folding | no disponible | no disponible | Diseno inverso de ARN | no disponible | no disponible |

El propio autor compara la version v1 con la rama v0.3.2 en el grafo de entrada (aristas 2D de pares de bases frente a vecinos 3D) y en el numero de estados soportados; no se aportan comparativas cuantitativas con terceros modelos.

## Limitaciones y advertencias
- Implementacion no oficial: el equipo original de gRNAde no redacto esta model card, la publico OFoldX; para resultados reproducibles conviene contrastar con el repositorio oficial `chaitjo/geometric-rna-design`.
- No se han publicado datos de benchmarks en la informacion disponible, por lo que no hay evidencia numerica en esta ficha sobre la calidad de las secuencias generadas.
- Dependencia obligatoria de la libreria `ofoldx`; no se documentan formatos alternativos de ejecucion (GGUF, ONNX, etc.).
- Licencia AGPL-3.0: uso comercial permitido pero con obligaciones de copyleft que pueden afectar a productos derivados; revisar antes de integrar en produccion.
- No se detalla la composicion del dataset de entrenamiento, por lo que no se puede evaluar sesgo hacia clases de ARN sobre-representadas.
- Las conformaciones de entrada deben contener la misma secuencia de ARN cuando se usa modo multi-conformacion; el pipeline no corrige desalineamientos.
- El modelo predice secuencias, no valida que la secuencia plegada adopte realmente la estructura objetivo: es imprescindible un filtro posterior con un plegador independiente.
- No se documentan resultados para estructuras con modificaciones quimicas, nucleotidos no canonicos ni cadenas de ARN muy largas.
- No es un modelo generico de lenguaje: no debe usarse para texto, codigo ni tareas conversacionales.

## Enlaces
- Hugging Face: https://huggingface.co/oteam/grnade
- Variante con ODesign: https://huggingface.co/oteam/grnade-odesign
- Variantes v0.3.2: https://huggingface.co/oteam/grnade-v0.3.2-1state-all, https://huggingface.co/oteam/grnade-v0.3.2-1state-das, https://huggingface.co/oteam/grnade-v0.3.2-1state-multi, https://huggingface.co/oteam/grnade-v0.3.2-2state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-das, https://huggingface.co/oteam/grnade-v0.3.2-3state-multi, https://huggingface.co/oteam/grnade-v0.3.2-5state-all, https://huggingface.co/oteam/grnade-v0.3.2-5state-das, https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Paper principal: https://arxiv.org/abs/2305.14749
- Paper preprint 2025: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial de gRNAde: https://github.com/chaitjo/geometric-rna-design
- Codigo de esta implementacion: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Libreria ofoldx: https://ofoldx.valtech.ai/
