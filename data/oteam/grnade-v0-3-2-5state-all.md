# oteam/grnade-v0.3.2-5state-all

## Resumen

gRNAde es un modelo de aprendizaje profundo geometrico disenado para el diseno inverso de secuencias de ARN (RNA inverse folding): dada una o varias conformaciones 3D de un esqueleto de ARN, predice secuencias de nucleotidos compatibles con esa estructura. La implementacion original corre a cargo de Chaitanya K. Joshi y colaboradores (paper arXiv:2305.14749), mientras que esta version `oteam/grnade-v0.3.2-5state-all` es una implementacion no oficial publicada por el equipo OFoldX dentro de su libreria `ofoldx`.

El modelo emplea un codificador de perceptron vectorial geometrico (GVP) que combina hasta cinco conformaciones alineadas del mismo ARN y un decodificador autorregresivo de nucleotidos. Con 2.157 millones de parametros (2,157 M), es un modelo compacto orientado a un dominio cientifico muy especifico, no a generacion de texto general. Su relevancia actual radica en que permite condicionar el diseno de una secuencia de ARN a multiples estados conformacionales simultaneamente, algo util para disenar riboswitches y ARN funcionales que deben mantener su plegamiento en varios estados.

La variante `5state-all` corresponde a la version v0.3.2 del grafo, que usa geometria espacial sin canales de secuencia ni de pares de bases en las aristas, y acepta hasta cinco estados conformacionales como entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador GVP (Geometric Vector Perceptron) multi-conformacion + decodificador autorregresivo de nucleotidos |
| Parametros totales | 2.157.052 (2,157 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica como contexto textual; secuencia de ARN de longitud variable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Variante | v0.3.2, 5 estados (`all`) |
| Bloques codificador / decodificador | 4 / 4 |
| Tamano nodo escalar / vector | 128 / 16 |
| Tamano arista escalar / vector | 64 / 4 |
| Canales de arista de entrada | 131 |
| Pipeline | other |
| Descargas / likes | 10 / 0 |

## Arquitectura y entrenamiento

gRNAde combina un codificador geometrico basado en GVP con un decodificador autorregresivo que predice identidades de nucleotidos (A, C, G, U) condicionadas por la geometria del esqueleto de ARN. En la version v0.3.2 el grafo incorpora unicamente geometria espacial, sin canales de secuencia ni de pares de bases en las aristas (131 canales de entrada frente a 132 en v1), lo que lo hace mas agnostico respecto a la anotacion secundaria. El codificador integra una o varias conformaciones alineadas del mismo ARN antes de decodificar la secuencia.

El entrenamiento se realizo sobre el conjunto RNASolo, compuesto por estructuras de ARN del Protein Data Bank con resolucion de 4 A o mejor y fecha de corte 31 de octubre de 2023. El procedimiento es recuperacion autorregresiva de secuencia a partir de contexto estructural, con un valor de label smoothing de 0.05. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un modelo de diseno biologico. OFoldX proporciona la clase `GrnadeLoss` para entrenamiento y ajuste fino.

## Capacidades

- Diseno inverso de secuencias de ARN a partir de una o varias conformaciones 3D del esqueleto.
- Condicionamiento multi-conformacion: acepta hasta cinco estados alineados del mismo ARN (variante `5state-all`).
- Generacion de multiples candidatos de secuencia con control de temperatura (`num_candidates`, `temperature`).
- Puntuacion de candidatos por nombre mediante `named sequence scores` en la salida del pipeline.
- Integracion con estructuras en formato mmCIF mediante `read_structure`.
- Soporte de cadenas multiples mediante el parametro `instance_id`.
- No soporta tool calling, agentes, razonamiento textual ni capacidades linguisticas: es un modelo especializado en biologia estructural.

## Casos de uso

- Diseno de riboswitches multiestado: la variante `5state-all` permite condicionar una unica secuencia a cinco conformaciones alineadas, de modo que la secuencia disenada sea compatible con el plegamiento abierto y cerrado del riboswitch.
- Ingenieria de ARN funcional: dado un esqueleto 3D de un aptamero, el pipeline genera candidatos de secuencia con `temperature` baja (por ejemplo 0.2) para explorar variantes conservadoras que preserven la geometria.
- Validacion de estructuras experimentales: a partir de una estructura mmCIF de PDB, el modelo predice la secuencia mas probable para ese esqueleto y permite compararla con la secuencia real como control de calidad.
- Diseno de ARN guia en edicion genomica: se puede usar para proponer secuencias de gRNA compatibles con una geometria objetivo, generando varios candidatos para cribado posterior in silico o in vitro.
- Integracion en pipelines de diseno generativo: el modelo se invoca desde Python via `ofoldx.pipeline("design", ...)` y devuelve `result.records` con los registros de diseno, lo que facilita su encadenamiento con herramientas de plegamiento o simulacion.
- Investigacion en aprendizaje geometrico profundo: el modelo sirve como referencia reproducible (2,157 M parametros, arquitectura GVP) para experimentos de diseno inverso de ARN y comparacion de variantes de grafo.
- Cribado de candidatos en laboratorio humedo: la generacion de multiples candidatos con puntuaciones permite priorizar secuencias antes de sintetizarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,157 M de parametros, la huella de pesos en precision completa es de aproximadamente 8,6 MB (float32) y alrededor de 4,3 MB en float16, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, dado el tamano reducido de parametros; no se detallan modelos concretos.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`) mediante `ofoldx.pipeline("design", model=...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/grnade-v0.3.2-5state-all | 2,157 M | Hasta 5 conformaciones alineadas | Diseno inverso de ARN | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/grnade (v1) | 2,157 M | 1 conformacion, grafo con secuencia y pares de bases | Diseno inverso de ARN | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/grnade-odesign | no disponible | no disponible | Diseno inverso de ARN (v1 con ODesign) | AGPL-3.0 | Hugging Face (OFoldX) |
| gRNAde oficial (chaitjo/geometric-rna-design) | no disponible | Multi-conformacion | Diseno inverso de ARN | no disponible en la informacion | GitHub |

La comparativa se limita a variantes de la misma familia gRNAde; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que el equipo original de gRNAde no escribio esta ficha ni esta implementacion; el codigo y los pesos los publica OFoldX.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos derivados puede exigir liberar el codigo fuente, por lo que conviene revisar el cumplimiento antes de integrarlo en produccion.
- Dominio muy restringido: solo disena secuencias de ARN; no es un modelo de lenguaje y no debe evaluarse como tal.
- Dependencia de la libreria `ofoldx`: el modelo no es directamente utilizable con transformers ni con formatos GGUF; requiere instalar `ofoldx`.
- Requisito de alineacion: en modo multi-conformacion, todas las conformaciones deben contener la misma secuencia de ARN y estar alineadas; la primera se usa como objetivo de diseno.
- Datos de entrenamiento acotados: RNASolo se limita a estructuras de PDB con resolucion de 4 A o mejor y corte de 31 de octubre de 2023, lo que puede sesgar el rendimiento hacia estructuras bien resueltas y frecuentes en el PDB.
- Riesgo de sobreajuste a estructuras conocidas: no se documentan metricas de generalizacion en la informacion disponible.
- Sin datos de benchmarks, cuantizacion ni latencia: no es posible estimar rendimiento comparativo con rigor a partir de la informacion proporcionada.
- Sin informacion sobre sesgos biologicos ni sobre validacion experimental de las secuencias generadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-5state-all
- Variante v1: https://huggingface.co/oteam/grnade
- Variante v1 con ODesign: https://huggingface.co/oteam/grnade-odesign
- Variante 1 estado (`all`): https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Variante 1 estado (`das`): https://huggingface.co/oteam/grnade-v0.3.2-1state-das
- Variante 1 estado (`multi`): https://huggingface.co/oteam/grnade-v0.3.2-1state-multi
- Variante 2 estados (`all`): https://huggingface.co/oteam/grnade-v0.3.2-2state-all
- Variante 3 estados (`all`): https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Variante 3 estados (`das`): https://huggingface.co/oteam/grnade-v0.3.2-3state-das
- Variante 3 estados (`multi`): https://huggingface.co/oteam/grnade-v0.3.2-3state-multi
- Variante 5 estados (`das`): https://huggingface.co/oteam/grnade-v0.3.2-5state-das
- Variante 5 estados (`multi`): https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Codigo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Paper gRNAde (arXiv): https://arxiv.org/abs/2305.14749
- Paper bioRxiv 2025: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
