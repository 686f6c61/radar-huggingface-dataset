# tevng/PertVC

## Resumen

PertVC UNet-7FC es un checkpoint de 40.000 pasos del modelo PertVC, una arquitectura de red neuronal basada en U-Net orientada a la prediccion de respuestas celulares a perturbaciones en datos de celulas individuales (single-cell). Lo publica el usuario tevng en Hugging Face como checkpoint compatible con la implementacion de referencia de xCompass-AI, bajo el preset `hhx-final`.

El modelo cuenta con 330.152.964 parametros y se distribuye como checkpoint de PyTorch Lightning (2,0 GB en el repositorio), entrenado sobre datos de las lineas celulares H1, Jurkat, K562, K562-GWPS y RPE1. No es un modelo de lenguaje: su dominio es la biologia computacional y la prediccion de efectos de perturbaciones geneticas o quimicas a nivel transcriptomico.

Su relevancia radica en que permite reproducir experimentos de prediccion de respuesta a perturbaciones con un checkpoint concreto y verificado por suma SHA-256, lo que facilita la evaluacion comparativa frente a otros enfoques de modelado de single-cell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (backbone U-Net, preset `hhx-final`) |
| Parametros totales | 330.152.964 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de PyTorch Lightning (`.ckpt`) |

## Arquitectura y entrenamiento

PertVC emplea un backbone U-Net dentro de un pipeline de PyTorch Lightning. El checkpoint contiene 113 entradas en el diccionario de estado, que cargan con coincidencia estricta tanto en CPU como en una NVIDIA RTX 3090 con PyTorch 2.7.1 y Lightning 2.5.5. El archivo incluye el modelo y sus hiperparametros, pero excluye el estado del optimizador y modulos heredados no utilizados.

El entrenamiento se realizo durante 40.000 pasos con el preset `hhx-final` sobre datos de las lineas celulares H1, Jurkat, K562, K562-GWPS y RPE1. El modelo requiere como entradas separadas las embeddings de celulas y los datasets, ademas de un diccionario de features de genes almacenado en `genept_3_large_depmap_crispr_ESM_gene_embeddings.pt`. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens (no aplica) ni si se emplearon tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Prediccion de respuestas celulares a perturbaciones en datos de single-cell.
- Procesamiento de embeddings de celulas y embeddings de genes (GenePT 3 Large, DepMap CRISPR, ESM) como entradas.
- Integracion con el codigo de referencia de xCompass-AI/PertVC.
- Carga verificable mediante suma SHA-256 (`SHA256SUMS.txt`).
- Inferencia en CPU y en GPU consumer (probada en RTX 3090).
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Prediccion de efectos de perturbaciones geneticas: usar el checkpoint para inferir cambios transcriptomicos en lineas celulares como K562 o Jurkat a partir de embeddings de genes y celulas, aprovechando que el modelo fue entrenado especificamente sobre esas lineas.
- Reproduccion de experimentos: cargar el checkpoint con coincidencia estricta de estado en PyTorch Lightning para replicar los resultados del preset `hhx-final` y validar la integridad del archivo con `sha256sum -c SHA256SUMS.txt`.
- Evaluacion comparativa de modelos de single-cell: servir como linea base frente a otros enfoques de prediccion de perturbaciones, dado que se publica un checkpoint concreto con numero de pasos y datos de entrenamiento declarados.
- Analisis de generalizacion entre lineas celulares: entrenado con H1, Jurkat, K562, K562-GWPS y RPE1, permite estudiar el comportamiento del modelo en lineas no vistas o en subconjuntos de las mismas.
- Investigacion en biologia computacional: integrar el modelo en pipelines de analisis de cribados CRISPR (DepMap) usando las embeddings de genes proporcionadas en el repositorio.
- Prototipado en GPU consumer: al caber y cargar en una RTX 3090, es adecuado para laboratorios con recursos limitados que quieran experimentar con prediccion de perturbaciones sin acceso a clusters de GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 2,0 GB en disco y contiene 330.152.964 parametros, lo que sugiere que la inferencia en precision completa requiere del orden de 1,3 GB solo para pesos, mas activaciones no cuantificadas.
- GPU recomendadas: el autor verifico la carga en una NVIDIA RTX 3090; no se especifican otras GPU.
- Cabe en GPU consumer: si, al menos en RTX 3090 segun la model card.
- Opciones de despliegue: carga directa con PyTorch 2.7.1 y PyTorch Lightning 2.5.5; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (prediccion de perturbaciones en single-cell).

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- El modelo esta entrenado exclusivamente sobre cinco lineas celulares (H1, Jurkat, K562, K562-GWPS y RPE1); su generalizacion a otras lineas o tipos celulares no esta documentada.
- Requiere archivos auxiliares externos (`genept_3_large_depmap_crispr_ESM_gene_embeddings.pt`) y entradas separadas de embeddings de celulas y datasets; no es un modelo autocontenido.
- El checkpoint excluye el estado del optimizador, por lo que no esta pensado para reanudar entrenamiento directamente.
- No se han publicado benchmarks ni metricas de rendimiento en la informacion disponible, lo que impide evaluar su calidad frente a alternativas.
- No es un modelo de lenguaje: no debe emplearse para tareas de generacion de texto, codigo o vision.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tevng/PertVC
- Implementacion de referencia (xCompass-AI/PertVC): https://github.com/xCompass-AI/PertVC/tree/763523a0b7683a07ee1ae1db9f0be9174faff277
- Embeddings de genes: https://huggingface.co/tevng/PertVC/blob/main/genept_3_large_depmap_crispr_ESM_gene_embeddings.pt
- Sumas de verificacion: https://huggingface.co/tevng/PertVC/blob/main/SHA256SUMS.txt
- Checkpoint: https://huggingface.co/tevng/PertVC/blob/main/pertvc_unet_7fc_h1_40k_pertvc_repo_compat.ckpt
