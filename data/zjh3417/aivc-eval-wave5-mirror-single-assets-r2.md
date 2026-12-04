# zjh3417/aivc-eval-wave5-mirror-single-assets-r2

## Resumen

AIVC-Eval wave5-mirror-single-assets-r2 es un repositorio de artefactos cientificos publicado por el usuario zjh3417 en Hugging Face, no un modelo de lenguaje generativo. Contiene checkpoints, cabezas de clasificacion y metadatos de configuracion generados con el flujo de trabajo totalVI de scvi-tools, una herramienta de analisis de datos de celulas unicas (single-cell) que combina mediciones de ARN y proteinas de superficie (CITE-seq). El objetivo declarado es la reproducibilidad academica de un estudio de evaluacion denominado AIVC-Eval.

El repositorio agrupa varios "miembros cientificos exactos" identificados por rutas, tamanos en bytes y hashes SHA-256. Cada miembro corresponde a un ajuste de totalVI sobre conjuntos de datos biologicos concretos (MS, Myeloid, hPancreas y el linaje Lung del benchmark CellFM). Los ficheros son pesos de PyTorch (`model.pt`, `best_model.pt`) de entre aproximadamente 8 KB y 8,1 MB, acompanados de ficheros `annotation_meta.json` con metadatos de clases.

No se trata, por tanto, de un modelo con parametros de lenguaje, contexto, tokenizador ni capacidades de generacion de texto. La ficha siguiente documenta lo que el repositorio contiene realmente y marca como "no disponible" todos los campos propios de un modelo de IA generativa que no aplican o no se especifican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | totalVI (scvi-tools): modelo variational autoencoder para datos multi-omicos de celula unica (ARN + proteinas) |
| Parametros totales | no disponible (pesos por checkpoint entre ~8 KB y ~8,1 MB; no se declara el numero de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch nativo, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | other (terminos especificos por fuente; ver seccion de limitaciones) |
| Formato de pesos | PyTorch `.pt` (`model.pt`, `best_model.pt`) y JSON de metadatos (`annotation_meta.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es totalVI, implementada en scvi-tools (version de referencia citada: 1.4.2). totalVI es un autoencoder variacional que modela conjuntamente recuentos de expresion genica y de proteinas de superficie en experimentos CITE-seq, con el objetivo de obtener representaciones latentes e imputar proteinas faltantes. Los artefactos publicados son ajustes ("fits") de ese flujo de trabajo sobre varios conjuntos de datos, no un entrenamiento nuevo desde cero.

Cada miembro del repositorio incluye un backbone (`model.pt`), en algunos casos una cabeza de clasificacion (`best_model.pt`) y metadatos de anotacion de clases. Los datos de entrada proceden de fuentes externas enlazadas: MS, Myeloid y hPancreas a traves del indice de datos procesados de scGPT, y el linaje Lung del benchmark documentado en el deposito CellFM de Zenodo. No se especifican en la informacion disponible el numero de celulas, genes ni epocas de entrenamiento, ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Ajuste e inferencia de un modelo totalVI sobre datos multi-omicos de celula unica (ARN y proteinas).
- Generacion de representaciones latentes de celulas y soporte para tareas de imputacion de proteinas, segun el flujo estandar de totalVI.
- Clasificacion mediante cabezas especificas (`best_model.pt`) para los conjuntos con metadatos de clases asociados.
- Reproducibilidad de resultados cientificos: los ficheros se identifican por hash SHA-256 para verificacion de integridad.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados academicos: cargar los checkpoints con scvi-tools para replicar los ajustes de totalVI del estudio AIVC-Eval y verificar las cifras publicadas.
- Verificacion de integridad de artefactos: usar los hashes SHA-256 documentados para comprobar que los ficheros descargados coinciden con los originales del estudio.
- Punto de partida para analisis de CITE-seq: reutilizar los backbones ajustados sobre MS, Myeloid, hPancreas o Lung como inicializacion en experimentos propios con scvi-tools.
- Evaluacion comparativa de metodos: emplear estos ajustes como referencia en comparaciones entre herramientas de integracion de datos de celula unica.
- Auditoria de procedencia de datos: rastrear las fuentes originales (scGPT, CellFM, totalVI) a traves de los enlaces de atribucion para cumplir requisitos de citacion.
- Docencia en bioinformatica computacional: ilustrar el flujo totalVI con artefactos reales y sus metadatos de clases asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minima. Los checkpoints individuales ocupan entre ~8 KB y ~8,1 MB, por lo que caben en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA y PyTorch es suficiente. Una RTX 3060 o superior es mas que adecuada.
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: no aplican servidores de inferencia de LLM (vLLM, TGI, llama.cpp, Ollama). El uso previsto es mediante scvi-tools y PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIVC-Eval wave5-mirror-single-assets-r2 | Artefactos totalVI (scvi-tools) | no disponible | no aplica | other (por fuente) | Hugging Face |
| totalVI (scvi-tools) | Modelo VAE multi-omico | no disponible | no aplica | BSD-3-Clause (scvi-tools) | PyPI / GitHub |
| scGPT | Modelo fundacional de celula unica | no disponible en la informacion | no aplica | segun repositorio original | GitHub / Hugging Face |
| CellFM | Modelo fundacional de celula unica | no disponible en la informacion | no aplica | CC BY 4.0 (deposito Zenodo citado) | Zenodo |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; cualquier uso como LLM es inadecuado.
- Licencia "other": los terminos se aplican por fuente enlazada (totalVI/scvi-tools, scGPT, CellFM), no al repositorio completo. Es necesario revisar cada licencia upstream antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y el tamano declarado es 0.0 GB; la adopcion y el mantenimiento por parte de terceros no estan contrastados.
- Los ajustes estan vinculados a conjuntos de datos biologicos concretos; su transferencia a otros dominios o tejidos no esta validada en la informacion disponible.
- No se documentan metricas de calidad, sesgos biologicos ni evaluaciones de calibracion.
- La fecha de creacion indicada (2026-12-01) es posterior a la fecha actual en el momento de redactar; conviene verificar la autenticidad y vigencia del repositorio antes de confiar en el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjh3417/aivc-eval-wave5-mirror-single-assets-r2
- Fuentes y atribuciones del dataset AIVC-Eval: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Articulo de totalVI (Gayoso et al.): https://pubmed.ncbi.nlm.nih.gov/33589839/
- Documentacion de totalVI en scvi-tools: https://docs.scvi-tools.org/en/1.4.2/user_guide/models/totalvi.html
- Indice de datos procesados de scGPT: https://github.com/bowang-lab/scGPT/blob/main/data/README.md
- Deposito CellFM en Zenodo: https://zenodo.org/records/15138665
