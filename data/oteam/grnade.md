# oteam/grnade

## Resumen

gRNAde es un modelo de aprendizaje profundo geometrico para el diseno inverso de ARN (RNA inverse folding): dada una o varias conformaciones 3D de un esqueleto de ARN y su estructura secundaria, predice secuencias de nucleotidos compatibles. Lo desarrollan originalmente Chaitanya K. Joshi y colaboradores (paper arXiv:2305.14749), y esta ficha corresponde a una implementacion no oficial publicada por el equipo OFoldX bajo el identificador `oteam/grnade`.

El modelo emplea un codificador GVP (geometric-vector perceptron) con 4 bloques y un decodificador autoregresivo de nucleotidos con 4 bloques, con aproximadamente 2,157 millones de parametros. La variante v1 incorpora orden de secuencia, pares de bases de estructura secundaria explicitos y geometria opcional de P, C4' y nitrogenos de base, con 132 canales de arista de entrada.

Es relevante porque permite condicionar el diseno de una unica secuencia a multiples conformaciones alineadas de la misma molecula de ARN, algo util para riboswitches, aptameros y ARN con cambios conformacionales. El modelo se distribuye en formato safetensors y depende de la libreria `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador GVP (geometric-vector perceptron) con decodificador autoregresivo de nucleotidos; 4 bloques de codificador y 4 de decodificador |
| Parametros totales | 2.157.118 (2,157 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo estructural, no de lenguaje; opera sobre grafos de residuos de ARN) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors |
| Tamano de nodo (escalar / vector) | 128 / 16 |
| Tamano de arista (escalar / vector) | 64 / 4 |
| Canales de arista de entrada | 132 |
| Libreria | ofoldx |
| Pipeline | other |

## Arquitectura y entrenamiento

gRNAde combina un codificador geometrico GVP que procesa grafos de residuos de ARN con un decodificador autoregresivo que genera la secuencia de nucleotidos uno a uno. El codificador puede fusionar una o varias conformaciones alineadas de la misma molecula antes de predecir las identidades de los nucleotidos. La variante v1 anade al grafo el orden de secuencia, los pares de bases de estructura secundaria explicitos y geometria opcional de atomos P, C4' y nitrogenos de base; la variante v0.3.2 usa solo geometria espacial sin canales de secuencia ni de pares de bases.

El entrenamiento se realiza como recuperacion autoregresiva de secuencias de ARN a partir de contexto estructural. El conjunto de datos RNASolo de los autores contiene estructuras de ARN del Protein Data Bank con resolucion de 4 A o mejor, con fecha de corte del 31 de octubre de 2023. Se aplico label smoothing con valor 0.05. No se indica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion, ni el numero exacto de tokens o estructuras de entrenamiento.

## Capacidades

- Diseno inverso de ARN: genera secuencias de nucleotidos compatibles con un esqueleto 3D y una estructura secundaria en notacion dot-bracket.
- Diseno multi-conformacion: condiciona una unica secuencia a varias conformaciones alineadas de la misma molecula de ARN, donde la primera es el objetivo de diseno y las siguientes aportan contexto estructural.
- Generacion de multiples candidatos: permite solicitar varias secuencias candidatas con control de temperatura (por ejemplo, `num_candidates=4`, `temperature=0.2`).
- Puntuacion de secuencias: cada candidato incluye puntuaciones nombradas de la secuencia disenada.
- Soporte de seleccion de cadena: mediante `instance_id` cuando la estructura contiene varias instancias de ARN.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes; es un modelo especifico de biologia estructural.

## Casos de uso

- Diseno de riboswitches: el modelo puede generar secuencias que adopten simultaneamente conformaciones abierta y cerrada usando la modalidad multi-conformacion, lo que resulta adecuado para disenar elementos reguladores que cambian de forma.
- Diseno de aptameros: a partir de una estructura 3D objetivo, se generan secuencias candidatas y se seleccionan las de mayor puntuacion para su validacion experimental.
- Ingenieria de ARN no codificante: permite proponer secuencias compatibles con un plegamiento deseado para ARN con funciones regulatorias, aprovechando la incorporacion de pares de bases de estructura secundaria en el grafo v1.
- Optimizacion de estabilidad termica: al condicionar a una conformacion de referencia, se pueden explorar variantes de secuencia que preserven el esqueleto y evaluar su compatibilidad estructural antes de sintetizar.
- Diseno de ARN para terapeutica: generacion de candidatos de ARN con estructura controlada para vacunas o moleculas terapeuticas, usando la generacion de multiples candidatos y su puntuacion para priorizar.
- Analisis de cambios conformacionales: dado un conjunto de conformaciones alineadas de un ARN, el modelo ayuda a identificar secuencias capaces de soportar dichos estados, util en estudios de dinamica conformacional.
- Integracion en pipelines de diseno computacional: la API de `ofoldx` permite invocar el pipeline de diseno desde scripts, facilitando su inclusion en flujos de diseno y filtrado automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,157 M de parametros, la inferencia en precision completa (fp32) requeriria del orden de 8-9 GB solo para pesos, y en fp16/bf16 del orden de 4-5 GB, mas el coste de las representaciones de grafo.
- GPU recomendadas: no disponible; por tamano, cabria en GPUs consumer de gama alta (por ejemplo, RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100).
- Cabe en consumer GPU: previsiblemente si en GPUs con 8 GB o mas en fp16, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: la libreria `ofoldx` (instalable con `pip install ofoldx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/grnade (v1) | 2,157 M | Grafo de residuos con 1 o mas conformaciones | Diseno inverso de ARN | agpl-3.0 | Hugging Face (oteam/grnade) |
| oteam/grnade-v0.3.2-* | 2,157 M | Grafo espacial sin canales de secuencia ni pares de bases | Diseno inverso de ARN | agpl-3.0 | Hugging Face (varias variantes por numero de estados y modo) |
| Implementacion oficial gRNAde (chaitjo/geometric-rna-design) | no disponible | no disponible | Diseno inverso de ARN | no disponible | GitHub oficial |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo original de gRNAde no escribio esta tarjeta y que se trata de una implementacion no oficial de OFoldX; conviene contrastar resultados con el repositorio oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos derivados puede requerir liberar el codigo fuente, por lo que debe revisarse antes de integrarlo en produccion.
- Riesgo de alucinacion estructural: como modelo generativo de secuencias, puede producir secuencias que no plieguen correctamente o que no cumplan la estructura objetivo; se recomienda validacion experimental o con predictores de estructura independientes.
- Dependencia de la conformacion de entrada: la calidad del diseno depende de la calidad y resolucion de la estructura 3D proporcionada; el conjunto de entrenamiento se limita a estructuras de 4 A o mejor.
- Multi-conformacion: las conformaciones deben contener la misma secuencia de ARN y estar alineadas; la primera se trata como objetivo de diseno.
- Cobertura limitada: el modelo se entrena con estructuras del PDB con corte de octubre de 2023, por lo que puede generalizar peor a motivos o familias de ARN poco representadas.
- Sin datos de benchmarks publicados en la informacion disponible, no es posible verificar su rendimiento frente a alternativas.
- No es un modelo de lenguaje: no soporta idiomas, tool calling ni agentes; su uso esta restringido al dominio de biologia estructural de ARN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade
- Variante con ODesign: https://huggingface.co/oteam/grnade-odesign
- Variantes v0.3.2: https://huggingface.co/oteam/grnade-v0.3.2-1state-all, https://huggingface.co/oteam/grnade-v0.3.2-1state-das, https://huggingface.co/oteam/grnade-v0.3.2-1state-multi, https://huggingface.co/oteam/grnade-v0.3.2-2state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-das, https://huggingface.co/oteam/grnade-v0.3.2-3state-multi, https://huggingface.co/oteam/grnade-v0.3.2-5state-all, https://huggingface.co/oteam/grnade-v0.3.2-5state-das, https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Codigo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Paper original: https://arxiv.org/abs/2305.14749
- Paper bioRxiv: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
