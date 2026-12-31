# oteam/grnade-odesign

## Resumen

gRNAde es un modelo de aprendizaje profundo geometrico para el diseno inverso de ARN (RNA inverse folding): dado un esqueleto tridimensional de ARN, predice la secuencia de nucleotidos que mejor se pliega en esa conformacion. Desarrollado originalmente por Chaitanya K. Joshi y colaboradores (paper arXiv:2305.14749), esta variante `oteam/grnade-odesign` es una implementacion no oficial publicada por el equipo de OFoldX dentro de su libreria `ofoldx`, empaquetada junto con ODesign.

El modelo combina un codificador GVP (geometric-vector perceptron) que procesa una o varias conformaciones alineadas del mismo ARN con un decodificador autorregresivo de nucleotidos. Con 2,157 millones de parametros, 4 bloques de encoder y 4 de decoder, es un modelo pequeno y ligero, disenado para ejecutarse en CPU o GPU de consumo, orientado a bioinformatica estructural y diseno de moleculas de ARN.

Su relevancia actual radica en que el diseno inverso de ARN es una tarea emergente en biologia sintetica y terapeutica (riboswitches, aptameros, vacunas de ARN), y gRNAde aporta una aproximacion geometrica que condiciona la secuencia a la estructura 3D real, incluyendo multiples estados conformacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GVP encoder (4 bloques) + decoder autorregresivo de nucleotidos (4 bloques) |
| Parametros totales | 2,157,118 (2.157 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de la cadena de ARN de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

## Arquitectura y entrenamiento

gRNAde utiliza un codificador geometric-vector perceptron (GVP) que opera sobre una representacion de tres beads por nucleotido (P, C4' y N1/N9 del esqueleto). En la version v1, el grafo de entrada conecta los nucleotidos mediante aristas 1D de orden de esqueleto, aristas 2D de pares de bases y pseudoknots de la estructura secundaria, y aristas espaciales 3D opcionales. La variante v0.3.2 sustituye esas aristas por vecinos mas cercanos en 3D con codificaciones posicionales de distancia y desplazamiento de esqueleto, sin aristas explicitas de pares de bases.

El codificador combina una o varias conformaciones alineadas del mismo ARN antes de predecir las identidades de los nucleotidos mediante un decodificador autorregresivo. La model card indica que el modelo esta entrenado para reconstruir secuencias de ARN a partir de estructuras, pero el detalle completo del proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no esta disponible en la informacion proporcionada. El modelo reporta 0.009006 GFLOPs y 0.004482 GMACs por forward pass en la entrada sintetica pequena de ejemplo.

## Capacidades

- Diseno inverso de ARN: genera secuencias de nucleotidos a partir de un esqueleto 3D de ARN y una estructura secundaria en notacion dot-bracket.
- Diseno multi-conformacion: condiciona una unica secuencia a varias conformaciones alineadas del mismo ARN (por ejemplo, estados abierto y cerrado).
- Muestreo estocastico: permite generar multiples candidatos (`num_candidates`) con control de temperatura.
- Puntuacion de secuencias: devuelve puntuaciones nombradas por candidato junto con los registros de diseno.
- Procesamiento de estructuras en formato mmCIF mediante `ofoldx.io.read_structure`.
- Seleccion de instancia: soporta estructuras con multiples cadenas de ARN mediante `instance_id`.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni agentes; es un modelo especifico de biologia estructural.

## Casos de uso

- Diseno de aptameros: dado un esqueleto 3D de un aptamero unido a su ligando, el modelo propone secuencias candidatas compatibles con esa conformacion, acelerando el cribado experimental.
- Diseno de riboswitches multi-estado: usando la capacidad multi-conformacion, se puede disenar una secuencia que adopte tanto el estado abierto como el cerrado, util para interruptores de ARN.
- Ingenieria de vacunas de ARN: generacion de variantes de secuencia que preserven una estructura secundaria y terciaria objetivo, reduciendo el espacio de busqueda experimental.
- Diseno de ARN guia (gRNA) para edicion genomica: el modelo puede proponer secuencias de gRNA compatibles con la conformacion estructural requerida para el complejo Cas.
- Analisis de pseudoknots: la version v1 incorpora aristas de pseudoknots en el grafo, lo que permite disenar secuencias en estructuras con este tipo de motivos.
- Integracion en pipelines de biologia computacional: la libreria `ofoldx` expone una API de pipeline (`ofoldx.pipeline("design", ...)`) que facilita el uso programatico dentro de flujos de diseno y evaluacion.
- Exploracion de paisajes conformacionales: el muestreo con temperatura permite generar diversidad de secuencias para una misma estructura, util en estudios de robustez estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.157 M de parametros los pesos ocupan aproximadamente 8,6 MB en FP32 y unos 4,3 MB en FP16, por lo que el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en consumer GPU: si, con amplio margen.
- Opciones de despliegue: la model card solo documenta el uso mediante la libreria `ofoldx` (`pip install ofoldx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card reporta 0.009006 GFLOPs y 0.004482 GMACs por forward pass en una entrada sintetica pequena.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/grnade-odesign (este) | 2.157 M | no disponible | Diseno inverso de ARN (v1 + ODesign) | AGPL-3.0 | Hugging Face (oteam) |
| oteam/grnade | 2.157 M | no disponible | Diseno inverso de ARN (v1) | AGPL-3.0 | Hugging Face (oteam) |
| oteam/grnade-v0.3.2-* (varias) | 2.157 M | no disponible | Diseno inverso de ARN (v0.3.2, 1/2/3/5 estados) | AGPL-3.0 | Hugging Face (oteam) |
| chaitjo/geometric-rna-design (oficial) | no disponible | no disponible | Diseno inverso de ARN | no disponible en la informacion | GitHub |

Las variantes listadas comparten arquitectura y numero de parametros; las diferencias estan en el esquema de grafo (v1 con aristas de pares de bases frente a v0.3.2 con vecinos 3D) y en el numero de estados conformacionales soportados.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que el equipo original de gRNAde no escribio esta ficha ni esta implementacion; el repositorio oficial es `chaitjo/geometric-rna-design`.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos derivados requiere revisar compatibilidad y, en su caso, liberar el codigo derivado bajo la misma licencia.
- Dependencia de la libreria `ofoldx`: el modelo no es directamente portable a otros frameworks sin adaptacion.
- Requiere estructuras 3D en mmCIF y estructura secundaria en dot-bracket como entrada; la calidad del diseno depende de la calidad de la estructura de partida.
- En diseno multi-conformacion, las conformaciones deben contener la misma secuencia de ARN; la primera es el objetivo de diseno y las posteriores aportan contexto estructural.
- Riesgo de sobreajuste a estructuras de entrenamiento: no se dispone de datos de evaluacion en la informacion proporcionada.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo ni conversacion, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/grnade-odesign
- Variante v1: https://huggingface.co/oteam/grnade
- Variantes v0.3.2: https://huggingface.co/oteam/grnade-v0.3.2-1state-all, https://huggingface.co/oteam/grnade-v0.3.2-1state-das, https://huggingface.co/oteam/grnade-v0.3.2-1state-multi, https://huggingface.co/oteam/grnade-v0.3.2-2state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-das, https://huggingface.co/oteam/grnade-v0.3.2-3state-multi, https://huggingface.co/oteam/grnade-v0.3.2-5state-all, https://huggingface.co/oteam/grnade-v0.3.2-5state-das, https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Paper original: https://arxiv.org/abs/2305.14749
- Paper bioRxiv: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Libreria ofoldx: https://ofoldx.valtech.ai/
