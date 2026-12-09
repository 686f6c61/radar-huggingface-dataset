# OneScience-Group/La-Proteina

## Resumen

La-Proteina es un modelo generativo de estructuras proteicas desarrollado por OneScience-Group, basado en la tecnica de flow matching parcialmente latente (Partially Latent Flow Matching). A diferencia de aproximaciones que modelan explicitamente todos los atomos de las cadenas laterales, La-Proteina representa la columna vertebral de la proteina (backbone CA) de forma explicita y captura la secuencia y el detalle atomico mediante variables latentes de dimension fija por residuo. Esto permite generar simultaneamente la estructura atomica completa y su secuencia de aminoacidos correspondiente.

El modelo se publica bajo licencia Apache 2.0 y va acompanado del articulo "La-Proteina: Atomistic Protein Generation via Partially Latent Flow Matching" (arXiv 2507.09466). El repositorio de Hugging Face tiene un tamano de 0.0 GB, lo que indica que los pesos y datasets aun no estan disponibles para descarga; la model card indica que se subiran proximamente.

La relevancia del modelo reside en su enfoque de diseno computacional de proteinas: permite generacion incondicional, generacion con restricciones de motivos (motif scaffolding) indexados y no indexados, y evaluacion de resultados mediante metricas como RMSD, recuperacion de secuencia y disenabilidad. Esta orientado a flujos de trabajo AI4S (IA para la ciencia) dentro del ecosistema OneScience, con soporte para GPU NVIDIA y DCU Hygon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching parcialmente latente sobre backbone CA con latentes locales por residuo (autoencoder + modelo de difusion/flow) |
| Parametros totales | no disponible (la configuracion de red mencionada es de 160M en el ejemplo de entrenamiento con motivos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generacion de cadenas de 300-800 residuos en configuracion long) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y model card en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (los pesos aun no estan publicados en el repositorio) |

## Arquitectura y entrenamiento

La-Proteina modela explicitamente la columna vertebral de la proteina (coordenadas CA) y delega la secuencia y el detalle a nivel atomico a variables latentes de dimension fija por residuo. Esta decision evita las dificultades asociadas a la representacion explicita de cadenas laterales, manteniendo la capacidad de generar estructuras all-atom. El modelo se compone de dos piezas: un autoencoder de latentes locales (que codifica y decodifica estructuras del PDB) y el modelo principal de flow matching, que opera sobre los latentes y el backbone.

El entrenamiento se realiza sobre el Protein Data Bank (PDB), con configuraciones especificas para entrenamiento con motivos (`pdb/pdb_train_motif_aa`) y variantes de red (`local_latents_score_nn_160M_motif_idx_aa`). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles. La innovacion principal es el esquema de flow matching parcialmente latente, que separa la generacion del esqueleto de la generacion de secuencia y atomos.

## Capacidades

- Generacion incondicional de estructuras proteicas all-atom junto con su secuencia de aminoacidos.
- Generacion con restricciones de motivos (motif-constrained generation): soporta restricciones de posicion y secuencia para disenar el backbone alrededor de motivos funcionales.
- Variantes de scaffolding de motivos: indexado all-atom, indexado tip-atom, no indexado all-atom y no indexado tip-atom.
- Generacion de cadenas largas (300-800 residuos) mediante la configuracion `inference_ucond_notri_long`.
- Entrenamiento del modelo principal de difusion/flow sobre datasets PDB.
- Entrenamiento e inferencia del autoencoder de latentes locales, con evaluacion de codificacion, decodificacion y reconstruccion.
- Evaluacion de resultados generados: calculo de RMSD, recuperacion de secuencia y metricas de (co-)disenabilidad, con soporte para pesos de ProteinMPNN.
- Soporte de ejecucion en GPU NVIDIA y DCU Hygon (DTK 25.04.2 o superior).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Diseno de proteinas de novo: el modelo genera estructuras all-atom y su secuencia de forma conjunta, lo que permite proponer candidatos proteicos completos sin un pipeline separado de secuencia y estructura.
- Scaffolding de motivos funcionales: dado un sitio activo o un motivo de union, se puede fijar su posicion y secuencia y generar el resto del backbone alrededor, util en ingenieria de enzimas y diseno de ligandos.
- Generacion de cadenas largas: la configuracion long (300-800 residuos) permite abordar proteinas de mayor tamano para estudios estructurales y diseno de dominios extendidos.
- Evaluacion de disenabilidad en pipelines de investigacion: el script de evaluacion calcula RMSD y recuperacion de secuencia con ProteinMPNN, lo que permite filtrar candidatos generados antes de validacion experimental.
- Entrenamiento y ajuste del autoencoder: equipos de investigacion pueden reentrenar el autoencoder de latentes locales sobre sus propios conjuntos PDB para adaptar la representacion a familias proteicas concretas.
- Reproduccion de experimentos AI4S: el flujo con Hydra y scripts (`run_train.sh`, `run_generate.sh`, `run_evaluate.sh`, `run_ae_infer.sh`) facilita la reproducibilidad en clusters con GPU o DCU.
- Docencia y prototipado en diseno computacional de proteinas: el entorno OneCode y la instalacion via `onescience[bio]` permiten experimentar con generacion condicionada e incondicional sin montar infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas de evaluacion (RMSD, recuperacion de secuencia, disenabilidad y co-disenabilidad) pero no incluye valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- Se recomienda ejecutar en GPU NVIDIA o DCU Hygon; la CPU solo es apta para comprobaciones de conectividad y resulta lenta.
- Usuarios de DCU deben instalar DTK 25.04.2 o superior (o la version recomendada por OneScience para su cluster).
- VRAM estimada: no disponible. La configuracion de red mencionada (160M parametros) sugiere que la inferencia podria caber en GPU de consumo, pero no se confirma en la documentacion.
- GPUs recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); solo se indica GPU NVIDIA o DCU Hygon.
- Despliegue: scripts propios sobre Python 3.11 con el paquete `onescience[bio]`, gestion de configuracion con Hydra y descarga de pesos via `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos generativos de estructuras proteicas (por ejemplo, modelos de difusion para proteinas) ni datos que permitan establecer una comparativa rigurosa de parametros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- Los pesos y datasets aun no estan publicados en el repositorio (tamano de 0.0 GB); la model card indica que se subiran proximamente, por lo que el modelo no es utilizable de inmediato.
- No se dispone de informacion sobre sesgos del dataset PDB ni sobre la diversidad de las estructuras de entrenamiento.
- Riesgo de alucinacion estructural: como modelo generativo, puede producir estructuras fisicamente implausibles; se recomienda validacion con metricas de disenabilidad y herramientas de comprobacion estereoquimica.
- Limitaciones de idioma: la documentacion y los recursos estan unicamente en ingles.
- No se documentan limitaciones explicitas de longitud de contexto mas alla de las configuraciones de generacion (hasta 800 residuos en la variante long).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las licencias de dependencias externas como ProteinMPNN y los terminos de uso del PDB.
- Para produccion, conviene verificar la disponibilidad de los checkpoints, la version de DTK/CUDA y la compatibilidad del paquete `onescience[bio]` antes de integrar el modelo en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/La-Proteina
- Articulo: https://arxiv.org/abs/2507.09466
- Pesos de ProteinMPNN (dependencia de evaluacion): https://huggingface.co/OneScience-Group/ProteinMPNN
- Entorno OneCode para programacion AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
