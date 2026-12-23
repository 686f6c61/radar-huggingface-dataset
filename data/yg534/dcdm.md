# yg534/dcdm

## Resumen

DCDM (Dirichlet Concept Diffusion Models) es un conjunto de pesos preentrenados publicados por Yuchong Geng y Ao Tang (NeurIPS 2026) para la investigacion en descubrimiento no supervisado de conceptos mediante modelos de difusion. El modelo entrena un diffusion model en espacio de pixeles junto con una posterior de Dirichlet sobre conceptos aprendidos; su variante LDCD realiza el mismo proceso en el espacio latente de un autoencoder congelado de primera etapa.

El repositorio incluye cinco checkpoints entrenados sobre FashionMNIST (32x32), CIFAR-10 (32x32), CelebA (64x64), LSUN Bedroom (64x64) y LSUN Church (64x64), ademas de los autoencoders de primera etapa y un UNet base de CIFAR-10 sin condicionamiento por conceptos. Es relevante para investigadores interesados en interpretabilidad y descomposicion no supervisada de representaciones generativas, no como un modelo de lenguaje o de proposito general.

El tamano total del repositorio es de 16.4 GB y los pesos se distribuyen como checkpoints de PyTorch, con licencia restringida a investigacion y uso educativo no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion model en espacio de pixeles (DCDM) o en espacio latente con autoencoder congelado (LDCD) con posterior de Dirichlet sobre conceptos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no aplica contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de imagenes) |
| Licencia | dcdm-research-only (uso no comercial, investigacion y educativo); el codigo se publica aparte bajo MIT |
| Formato de pesos | Checkpoints de PyTorch (`.ckpt`) con `state_dict`, `global_step` y `epoch`; cargables con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

DCDM combina un modelo de difusion con una distribucion posterior de Dirichlet sobre un conjunto de conceptos latentes aprendidos de forma no supervisada. En la variante DCDM la difusion opera directamente sobre pixeles; en LDCD opera en el espacio latente de un autoencoder de primera etapa congelado. Los checkpoints incluidos cubren distintas configuraciones de conceptos y grupos: FashionMNIST con 10 conceptos y un grupo (138.460 pasos globales), CIFAR-10 con 16 conceptos y un grupo (500.000 pasos), CelebA con 24 conceptos y cuatro grupos (400.000 pasos), LSUN Bedroom con 24 conceptos y un grupo (1.000.000 pasos) y LSUN Church con 24 conceptos y un grupo (800.000 pasos).

Los pesos incluyen las medias EMA utilizadas para muestreo. El estado del optimizador y del entrenador fue eliminado, por lo que los checkpoints permiten inferencia y evaluacion pero no reanudar el entrenamiento. Algunos nombres de buffer (`cluster_centers`, `_cluster_prior_logits`, `posterior_cluster_coef`) proceden de un renombrado previo y el codigo los mapea al cargarlos. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de difusion).

## Capacidades

- Generacion condicional de imagenes por concepto aprendido en los dominios FashionMNIST, CIFAR-10, CelebA, LSUN Bedroom y LSUN Church.
- Descubrimiento no supervisado de conceptos mediante la posterior de Dirichlet.
- Evaluacion de generacion condicional por concepto con scripts dedicados (`eval_conditional_concept_generation`).
- Analisis de distribuciones fuente representativas por concepto y galerias top-k.
- Generacion de muestras representativas por concepto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de pensamiento (etiquetas think) ni de capacidades de vision, audio o texto.

## Casos de uso

- Investigacion en interpretabilidad generativa: usar los checkpoints para reproducir los experimentos del paper y analizar como la posterior de Dirichlet descompone las representaciones en conceptos interpretables en CIFAR-10 o CelebA.
- Evaluacion de metodos de descubrimiento de conceptos: emplear el script `eval_conditional_concept_generation` con las configuraciones del repositorio para comparar DCDM frente a LDCD en las mismas condiciones y conjuntos de datos.
- Generacion condicional controlada en dominios acotados: emplear los checkpoints de LSUN Bedroom o LSUN Church para generar muestras condicionadas a conceptos especificos y estudiar el efecto de la condicion en la salida.
- Estudio de modelos de difusion en espacio latente: cargar los autoencoders de primera etapa en `models/first_state_models/` y los checkpoints LDCD para analizar el impacto de la representacion latente en la calidad de la generacion.
- Reproduccion de resultados academicos: usar los checkpoints con los pasos globales documentados para verificar las cifras del paper en NeurIPS 2026.
- Experimentacion con agrupaciones de conceptos: comparar la configuracion de CelebA con cuatro grupos frente a las configuraciones de un solo grupo para estudiar el efecto de la estructura jerarquica de conceptos.
- Punto de partida para ajuste en nuevos dominios: reutilizar el UNet base de CIFAR-10 (`CIFAR10LDCDZeroCluster`) como inicializacion para entrenar modelos LDCD en otros conjuntos de imagenes de 32x32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 16.4 GB e incluye cinco checkpoints, autoencoders y un UNet base, por lo que la carga de un checkpoint individual requiere menos memoria que el total del repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada; los scripts de evaluacion aceptan `--device cuda`.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: scripts de evaluacion del repositorio de codigo (`python -m scripts.eval.eval_conditional_concept_generation`), con soporte de `--batch_size`, `--num_workers` y `--device`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de descubrimiento de conceptos con modelos de difusion ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Licencia `dcdm-research-only`: los pesos solo pueden usarse para investigacion no comercial y fines educativos; el uso comercial esta restringido.
- Los datos de entrenamiento tienen sus propios terminos de uso; CelebA, por ejemplo, se distribuye solo para investigacion no comercial, lo que anade restricciones al uso derivado.
- Los checkpoints no permiten reanudar el entrenamiento porque se elimino el estado del optimizador y del entrenador.
- Algunos nombres de buffer proceden de un renombrado previo y requieren el mapeo implementado en el codigo para cargarse correctamente.
- El modelo no es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.
- El ambito de aplicacion se limita a imagenes de 32x32 (FashionMNIST, CIFAR-10) y 64x64 (CelebA, LSUN Bedroom, LSUN Church).
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplicable a difusion) ni evaluaciones de robustez.
- El repositorio no incluye pipeline de Hugging Face, por lo que la integracion requiere usar el codigo del repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/yg534/dcdm
- Paper en arXiv: https://arxiv.org/abs/2612.20190
- OpenReview (NeurIPS 2026): https://openreview.net/forum?id=ahE8Fplb25
- Repositorio de codigo: https://github.com/Yuchong-Geng/dcdm
