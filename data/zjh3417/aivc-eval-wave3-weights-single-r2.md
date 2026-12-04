# zjh3417/aivc-eval-wave3-weights-single-r2

## Resumen

AIVC-Eval wave3-weights-single-r2 es un repositorio de pesos publicado por el usuario zjh3417 en Hugging Face, concebido como material de reproducibilidad academica para el proyecto AIVC-Eval. No se trata de un modelo de lenguaje generativo, sino de un paquete de artefactos cientificos: por un lado, una copia sin modificar del checkpoint Geneformer-V2-316M (un transformer de 316 millones de parametros especializado en biologia celular) y, por otro, varios modelos de anotacion de tipos celulares entrenados con scANVI (un metodo de integracion y transferencia de etiquetas sobre datos de expresion genica de celula unica).

El repositorio agrupa el modelo base Geneformer y seis checkpoints scANVI ajustados sobre distintos conjuntos de datos (identificados como SCA-R3971, R3972, R3973, R3976, R3978 y R3979). Su proposito es permitir que terceros reproduzcan los resultados de evaluacion del proyecto AIVC-Eval sin depender de descargas externas, preservando la trazabilidad de cada artefacto mediante hashes SHA-256.

Es relevante en el contexto de la investigacion en bioinformatica y single-cell, no en el de la IA generativa de proposito general. El tamano total del repositorio es de 1,6 GB, dominado por los 1,26 GB del checkpoint Geneformer en safetensors. La licencia del repositorio figura como "other", aunque los artefactos de Geneformer conservan su licencia Apache 2.0 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Geneformer-V2-316M (transformer tipo BERT para expresion genica) + modelos scANVI (VAE con clasificador) |
| Parametros totales | 316 M (Geneformer-V2-316M); parametros de los scANVI no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | other (repositorio); Apache 2.0 para los artefactos Geneformer |
| Formato de pesos | safetensors (Geneformer), PyTorch `.pt` (scANVI) |

## Arquitectura y entrenamiento

El componente principal es Geneformer-V2-316M, un transformer de 316 millones de parametros desarrollado originalmente por ctheodoris y colaboradores, entrenado sobre datos de transcriptomica de celula unica para aprender representaciones de redes de expresion genica. En este repositorio se incluye sin modificaciones (config.json de 591 bytes y model.safetensors de 1.265.455.076 bytes), conservando la licencia Apache 2.0 y los avisos de atribucion originales.

El segundo componente son seis modelos scANVI, un metodo que combina un autoencoder variacional (scVI) con un clasificador semi-supervisado para transferir etiquetas de tipo celular entre conjuntos de datos. Cada checkpoint tiene un tamano distinto (entre 41 MB y 80 MB aproximadamente), lo que sugiere que fueron ajustados sobre subconjuntos de datos de distinta cardinalidad. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo por otra parte esperable dado que no son modelos generativos de texto.

## Capacidades

- Extraccion de representaciones (embeddings) de perfiles de expresion genica de celula unica mediante Geneformer.
- Anotacion y transferencia de etiquetas de tipos celulares mediante los modelos scANVI.
- Integracion de datos de single-cell entre lotes o condiciones experimentales.
- Reproducibilidad de pipelines de evaluacion del proyecto AIVC-Eval.
- Verificacion de integridad de artefactos mediante hashes SHA-256 documentados.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.

## Casos de uso

- Reproduccion de experimentos academicos: un investigador puede descargar los checkpoints exactos empleados en AIVC-Eval y verificar sus hashes SHA-256 para garantizar que los resultados son comparables.
- Anotacion automatizada de tipos celulares: los modelos scANVI permiten asignar etiquetas a nuevas celulas a partir de un conjunto de referencia, agilizando el analisis de experimentos de scRNA-seq.
- Integracion de lotes en estudios multi-muestra: scANVI corrige el efecto de lote mientras transfiere etiquetas, util para estudios con varias condiciones experimentales.
- Extraccion de embeddings para clustering: Geneformer-V2-316M puede generar representaciones de celulas que alimenten analisis de agrupamiento o clasificacion downstream.
- Validacion de pipelines de bioinformatica: sirve como referencia fija contra la que comparar implementaciones propias de anotacion celular.
- Docencia y formacion: el repositorio ofrece artefactos listos para usar en practicas sobre modelos de single-cell sin necesidad de reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Geneformer-V2-316M en inferencia: aproximadamente 2,5-3 GB en fp32 (316 M de parametros); en fp16 en torno a 1,3-1,5 GB.
- Los modelos scANVI son ligeros (41-80 MB cada uno) y caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Geneformer; una RTX 3060, RTX 4090 o A100 son suficientes.
- Cabe en GPU consumer: si, practicamente en cualquier modelo con 8 GB o mas.
- Opciones de despliegue: PyTorch nativo (Geneformer y scANVI se cargan con sus librerias respectivas, `geneformer` y `scvi-tools`); no se contempla vLLM, llama.cpp ni Ollama por no ser modelos generativos de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIVC-Eval wave3-weights-single-r2 | 316 M (Geneformer) + scANVI | Single-cell / transcriptomica | no disponible | other / Apache 2.0 | Hugging Face |
| Geneformer-V2-316M (original) | 316 M | Single-cell / transcriptomica | no disponible | Apache 2.0 | Hugging Face (ctheodoris) |
| scGPT | no disponible | Single-cell / transcriptomica | no disponible | no disponible | Hugging Face |
| scVI / scANVI (scvi-tools) | no disponible | Single-cell / integracion | no disponible | BSD-3-Clause | GitHub / PyPI |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts conversacionales; su uso esta restringido a datos de expresion genica.
- La licencia del repositorio figura como "other", lo que puede imponer condiciones adicionales; conviene revisar los terminos de cada artefacto antes de un uso comercial.
- Los artefactos Geneformer conservan Apache 2.0, pero los scANVI remiten a "original upstream terms", que deben consultarse en las fuentes citadas.
- Riesgo de sesgo biologico: los modelos se ajustaron sobre conjuntos de datos concretos (SCA-R3971 a R3979) y su rendimiento puede degradarse en tejidos, especies o plataformas no representadas.
- La anotacion de tipos celulares puede ser incorrecta en poblaciones poco frecuentes o mal representadas en el conjunto de referencia.
- No se documentan en la informacion disponible los datos de entrenamiento, la composicion del dataset ni las metricas de validacion, lo que limita la evaluacion independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjh3417/aivc-eval-wave3-weights-single-r2
- Fuentes de datos y modelos de AIVC-Eval: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Geneformer-V2-316M config original: https://huggingface.co/ctheodoris/Geneformer/resolve/1f7fbae4e469a5f4f1af8c111a529cfe1b3829f5/Geneformer-V2-316M/config.json
- Geneformer-V2-316M pesos originales: https://huggingface.co/ctheodoris/Geneformer/resolve/1f7fbae4e469a5f4f1af8c111a529cfe1b3829f5/Geneformer-V2-316M/model.safetensors
- Modelo Geneformer original: https://huggingface.co/ctheodoris/Geneformer
