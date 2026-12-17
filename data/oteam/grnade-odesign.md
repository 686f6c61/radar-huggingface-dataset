# oteam/grnade-odesign

## Resumen

gRNAde es un modelo de aprendizaje profundo geometrico disenado para el diseno inverso de ARN (RNA inverse folding): dado un esqueleto tridimensional de ARN y su estructura secundaria, predice secuencias de nucleotidos compatibles con esa conformacion. El modelo original fue desarrollado por Chaitanya K. Joshi y colaboradores (paper arXiv:2305.14749), y esta variante concreta, `oteam/grnade-odesign`, es una implementacion no oficial publicada por el equipo OFoldX dentro de su libreria `ofoldx`.

La arquitectura combina un codificador de perceptron vectorial geometrico (GVP) con un decodificador autorregresivo de nucleotidos. Con 2,157 millones de parametros, es un modelo compacto orientado a un dominio cientifico muy especifico: el diseno computacional de moleculas de ARN. Su relevancia radica en que permite condicionar el diseno a una o varias conformaciones alineadas del mismo ARN, lo que resulta util para disenar secuencias estables en multiples estados conformacionales.

Esta version se distribuye bajo licencia AGPL-3.0 y requiere la libreria `ofoldx` para su uso. No es un modelo de lenguaje generalista: no genera texto ni codigo, sino secuencias de ARN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador GVP multi-conformacion con decodificador autorregresivo de nucleotidos |
| Parametros totales | 2.157.118 (2,157 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la longitud de la cadena de ARN de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

## Arquitectura y entrenamiento

gRNAde emplea un codificador de perceptron vectorial geometrico (GVP) que procesa una o varias conformaciones alineadas del mismo ARN y las combina antes de predecir las identidades de los nucleotidos. El decodificador es autorregresivo y genera la secuencia nucleotido a nucleotido condicionada por el contexto estructural. La variante v1 (la de este modelo) incorpora en el grafo el orden de la secuencia, los pares de bases de la estructura secundaria explicita y geometria opcional de los atomos P, C4' y nitrogeno de las bases; la variante v0.3.2 usa solo geometria espacial sin canales de secuencia ni de pares de bases.

El modelo tiene 4 bloques de codificador y 4 de decodificador, con tamanos de nodo 128 escalar / 16 vectorial y de arista 64 escalar / 4 vectorial, y 132 canales de entrada en las aristas. Se entrena para recuperar las identidades de los nucleotidos de ARN a partir de una o mas conformaciones del esqueleto. Los datos de entrenamiento provienen del conjunto RNASolo, con estructuras de ARN del Protein Data Bank a resolucion de 4 A o mejor y fecha de corte del 31 de octubre de 2023. El procedimiento usa recuperacion autorregresiva de secuencia con un valor de label smoothing de 0.05. La libreria `ofoldx` proporciona `GrnadeLoss` para entrenamiento y ajuste fino.

## Capacidades

- Diseno inverso de ARN: predice secuencias de nucleotidos a partir de un esqueleto 3D y una estructura secundaria en notacion dot-bracket.
- Diseno multi-conformacion: condiciona una unica secuencia a varias conformaciones alineadas del mismo ARN.
- Generacion de multiples candidatos con control de temperatura (`num_candidates`, `temperature`).
- Puntuacion de secuencias disenadas mediante scores nombrados incluidos en cada candidato.
- Manejo de estructuras con multiples instancias de ARN mediante `instance_id`.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Diseno de ribozimas y aptameros: el modelo permite proponer secuencias que adopten una conformacion catalitica o de union conocida, partiendo de la estructura 3D de referencia y su estructura secundaria.
- Diseno de ARN termoestable multi-estado: al condicionar sobre varias conformaciones alineadas (por ejemplo, abierta y cerrada), se pueden generar secuencias compatibles con ambos estados, util en el diseno de interruptores de ARN.
- Ingenieria de ARN mensajero: para una estructura secundaria objetivo, el modelo genera candidatos de secuencia que pueden evaluarse posteriormente con herramientas de plegamiento para seleccionar los mas estables.
- Aumento de datos para entrenamiento biologico: generar secuencias alternativas para una misma estructura permite ampliar conjuntos de datos de plegamiento de ARN.
- Investigacion en diseno generativo de ARN: como linea base reproducible para comparar metodos de diseno inverso, dado que el codigo y los pesos estan disponibles.
- Filtrado y priorizacion en pipelines de biologia sintetica: generar un conjunto de candidatos con `num_candidates` y usar los scores para priorizar los que se sintetizaran en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,157 M de parametros, la inferencia en precision completa ocupa del orden de pocos GB, pero el consumo real depende de la longitud de la cadena y del numero de conformaciones.
- GPU recomendadas: no disponible. Por tamano, el modelo es ejecutable en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no hay datos oficiales.
- Opciones de despliegue: la libreria `ofoldx` (pipeline `design`), instalable con `pip install ofoldx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo incluye variantes del mismo modelo (v1 y v0.3.2 con distintos numeros de estados), no modelos de terceros comparables.

| Variante | Bloques codificador/decodificador | Canales de entrada | Parametros (M) |
|---|---|---|---|
| v1 (`grnade-odesign`) | 4 / 4 | 132 | 2.157 |
| v0.3.2 | 4 / 4 | 131 | 2.157 |

## Limitaciones y advertencias

- Implementacion no oficial: el equipo que desarrollo gRNAde no escribio esta model card; la mantiene el equipo OFoldX.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de software derivado; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Dependencia de la libreria `ofoldx`: el modelo no es utilizable sin esa dependencia.
- Dominio muy restringido: solo disena secuencias de ARN; no sirve para tareas de lenguaje general.
- Riesgo de alucinacion en sentido biologico: las secuencias generadas no garantizan plegamiento ni funcion correctos y requieren validacion experimental o computacional posterior.
- Las conformaciones multiples deben contener la misma secuencia de ARN; la primera se usa como objetivo de diseno.
- Sesgos potenciales derivados del conjunto de entrenamiento (estructuras del PDB a 4 A o mejor, corte de octubre de 2023), que puede no representar toda la diversidad de estructuras de ARN.
- No hay datos publicados de benchmarks, latencia ni requisitos de hardware en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade-odesign
- Variante v1: https://huggingface.co/oteam/grnade
- Paper original: https://arxiv.org/abs/2305.14749
- Paper posterior: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Codigo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
