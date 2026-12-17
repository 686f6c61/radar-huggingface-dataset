# pbai/materials.str-bamba

## Resumen

STR-Bamba (Molecular String-based Bamba Encoder-Decoder) es un modelo fundacional de quimica computacional desarrollado por pbai (PUC-Rio) en colaboracion con IBM Research, disenado para procesar y generar representaciones textuales de moleculas. Se basa en la arquitectura Bamba de IBM, un hibrido de capas Transformer y Mamba-2, y adopta una estructura encoder-decoder entrenada en dos fases: enmascaramiento de tokens (estilo BERT) para el encoder y prediccion del siguiente token para el decoder.

El modelo se preentreno sobre 588 millones de muestras que suman aproximadamente 29.000 millones de tokens moleculares, abarcando unos 118 millones de moleculas pequenas, 2 millones de estructuras de polimeros y 258 formulaciones. Su principal innovacion es la capacidad de agregar multiples representaciones moleculares (SMILES, SELFIES, formula molecular, InChI, nombre IUPAC, Polymer SMILES en notacion SPG y formulaciones) en una sola entrada de texto sin limite de longitud de tokens impuesto por la arquitectura, solo por el hardware.

Es relevante porque unifica en un unico modelo tareas de prediccion de propiedades, clasificacion y traduccion entre representaciones moleculares, unificando lo que normalmente requiere modelos especializados separados. El repositorio ocupa 1,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bamba (hibrido Transformer + Mamba-2), encoder-decoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Sin limite de tokens impuesto por la arquitectura (limitado por hardware) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoint `STR-Bamba_8.pt`) |

## Arquitectura y entrenamiento

STR-Bamba emplea la arquitectura Bamba de IBM, que combina capas Transformer con capas Mamba-2 (modelos de espacio de estados). Esta combinacion permite procesar secuencias largas de representaciones moleculares sin las limitaciones cuadraticas de atencion de un Transformer puro. El modelo tiene estructura encoder-decoder: el encoder se entrena con enmascaramiento de tokens (masked language modeling, estilo BERT) y el decoder con prediccion del siguiente token condicionada por la salida del encoder.

El preentrenamiento utilizo 588 millones de muestras (~29.000 millones de tokens moleculares) procedentes de ~118 millones de moleculas pequenas, ~2 millones de estructuras de polimeros y 258 formulaciones. El codigo de entrenamiento se probo en GPU Nvidia V100 y A100, y requiere CUDA 12.4, PyTorch 2.4.0, `causal-conv1d` v1.5.0.post8, `mamba-ssm` v2.2.4 y `flash-attn` 2.6.1. No se detalla en la informacion disponible si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Codificacion de representaciones moleculares en embeddings: SMILES, SELFIES, formula molecular, InChI, nombre IUPAC, Polymer SMILES en notacion SPG y formulaciones.
- Generacion y reconstruccion de representaciones moleculares condicionada por el encoder (traduccion entre formatos, por ejemplo SMILES a IUPAC o a InChI).
- Prediccion de propiedades moleculares (regresion) y clasificacion, tanto en moleculas pequenas como en polimeros y formulaciones de electrolitos.
- Agregacion de multiples representaciones en una unica entrada de texto, sin limite arquitectonico de longitud de tokens.
- Extraccion de caracteristicas (feature extraction) mediante `model.encode(...)` para usar en pipelines posteriores.
- Ajuste fino (finetuning) sobre tareas especificas, con ejemplos como ESOL en el repositorio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prediccion de propiedades de moleculas pequenas: ajustando el modelo sobre datasets como ESOL, se pueden estimar propiedades fisicoquimicas (solubilidad, por ejemplo) a partir de SMILES, aprovechando el preentrenamiento sobre 118 millones de moleculas.
- Traduccion entre representaciones moleculares: el decoder puede generar un nombre IUPAC o un InChI a partir de un SMILES de entrada, util en pipelines de registro y normalizacion quimica.
- Descubrimiento de polimeros: el soporte de Polymer SMILES en notacion SPG permite clasificar y predecir propiedades de polimeros, un nicho con pocos modelos fundacionales publicos.
- Diseno de electrolitos y formulaciones: el modelo se preentreno con 258 formulaciones, por lo que puede emplearse para clasificar o predecir propiedades de formulaciones quimicas.
- Busqueda y similitud molecular: extrayendo embeddings con `model.encode`, se pueden construir indices vectoriales para recuperacion de moleculas similares en bases de datos quimicas.
- Filtrado en pipelines de sintesis: clasificacion de candidatos generados por modelos generativos para descartar estructuras no deseadas antes de la validacion experimental.
- Analisis de textos quimicos heterogeneos: al admitir multiples representaciones en una misma entrada, se puede procesar un registro que mezcle SMILES, formula e IUPAC sin preprocesamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica de forma cualitativa que el modelo alcanza "state-of-the-art performance" en varias tareas y muestra un rendimiento competitivo en benchmarks de clasificacion y regresion, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K u otros) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 1,4 GB, lo que sugiere un modelo del orden de cientos de millones de parametros, pero no se confirma el tamano exacto.
- GPU recomendadas: el codigo se ha probado en Nvidia V100 y A100; el entrenamiento de ejemplo requiere una A100.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo (RTX 4090, etc.); las dependencias (`mamba-ssm`, `causal-conv1d`, `flash-attn`) requieren compilacion con GPU y CUDA 12.4.
- Opciones de despliegue: el modelo se carga mediante codigo PyTorch propio (`load_strbamba('STR-Bamba_8.pt')`), no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos numericos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, STR-Bamba se posiciona frente a otros modelos fundacionales quimicos (por ejemplo, modelos basados en Transformer para SMILES como ChemBERTa o MolT5), pero no se incluyen cifras de parametros, contexto ni rendimiento de esos modelos en el material disponible, por lo que no se puede establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| STR-Bamba | no disponible | sin limite arquitectonico | Apache 2.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre bases de datos quimicas, puede heredar los sesgos de cobertura de esas bases (infrarrepresentacion de ciertas clases de compuestos).
- Riesgo de alucinacion: al ser un modelo generativo de representaciones moleculares, puede producir SMILES o nombres IUPAC sintacticamente validos pero quimicamente incorrectos; se recomienda validacion con herramientas quimicas (RDKit, etc.) antes de uso experimental.
- Limitaciones de contexto o idioma: no procesa lenguaje natural; su dominio es exclusivamente quimico. El limite de longitud depende del hardware, no de la arquitectura.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe citar el trabajo original y revisar las licencias de las dependencias (`mamba-ssm`, `flash-attn`, `causal-conv1d`).
- Caveats para produccion: las dependencias de Mamba-2 requieren compilacion especifica con CUDA 12.4 y versiones fijadas; no hay soporte documentado para servidores de inferencia estandar; el modelo es reciente (creado en diciembre de 2026) con solo 31 descargas y 0 likes, por lo que la comunidad y la validacion externa son limitadas.
- La model card no especifica el numero de parametros ni el rendimiento numerico, lo que dificulta la planificacion de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/pbai/materials.str-bamba
- Paper (OpenReview): https://openreview.net/pdf?id=0uWNuJ1xtz
- GitHub (IBM materials, STR-Bamba): https://github.com/IBM/materials/tree/main/models/str_bamba
- Notacion SPG (Polymer SMILES): https://openreview.net/pdf?id=L47GThI95d
- Contacto: victor.shirasuna@pbai.puc-rio.br, evbrazil@pbai.puc-rio.br
