# yg534/dcdm

## Resumen

DCDM (Dirichlet Concept Diffusion Models) es un conjunto de pesos preentrenados publicado por Yuchong Geng y Ao Tang (Universidad de Cornell) que acompaña al articulo "Unsupervised Concept Discovery with Dirichlet Concept Diffusion Models", aceptado en NeurIPS 2026. No se trata de un modelo de lenguaje, sino de modelos de difusion entrenados para descubrir conceptos latentes de forma no supervisada: cada modelo aprende una posterior de Dirichlet sobre un conjunto fijo de conceptos y la usa para condicionar la generacion de imagenes.

El repositorio incluye dos variantes. DCDM opera directamente en espacio de pixeles, mientras que LDCD lo hace en el espacio latente de un autoencoder congelado de primera etapa. Los pesos cubren cinco conjuntos de datos de imagen de baja resolucion (FashionMNIST 32x32, CIFAR-10 32x32, CelebA 64x64, LSUN Bedroom 64x64 y LSUN Church 64x64), con entre 10 y 24 conceptos por modelo, en uno o varios grupos.

La relevancia es fundamentalmente de investigacion: ofrece un artefacto reproducible para estudiar interpretabilidad y descomposicion conceptual en modelos generativos sin etiquetas. La licencia es estrictamente no comercial (dcdm-research-only), el repo pesa 16,4 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (UNet) con posterior de Dirichlet sobre conceptos aprendidos; variante en pixeles (DCDM) y en espacio latente (LDCD) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no aplica (generacion de imagenes; sin capacidades linguisticas) |
| Licencia | dcdm-research-only (uso no comercial, solo investigacion y educacion); el codigo se publica aparte bajo MIT |
| Formato de pesos | Checkpoints PyTorch (`.ckpt`) con `state_dict` (incluye pesos EMA), `global_step` y `epoch`; cargables con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

DCDM entrena un modelo de difusion en espacio de pixeles conjuntamente con una posterior de Dirichlet sobre un numero fijo de conceptos latentes. LDCD replica el esquema en el espacio latente de un autoencoder de primera etapa congelado, lo que reduce el coste computacional y permite trabajar a 64x64. En ambos casos el modelo aprende asignaciones conceptuales sin supervision, de modo que cada concepto deberia corresponder a un factor semantico interpretable del conjunto de datos (por ejemplo, prenda o color en FashionMNIST).

Los checkpoints documentados son: `fashionmnist_10c1g.ckpt` (10 conceptos, un grupo, paso global 138.460), `cifar10_16c1g.ckpt` (16 conceptos, un grupo, paso 500.000), `celeba_24c4g.ckpt` (24 conceptos en cuatro grupos, paso 400.000), `lsun_bedroom_24c1g.ckpt` (24 conceptos, un grupo, paso 1.000.000) y `lsun_church_24c1g.ckpt` (24 conceptos, un grupo, paso 800.000). El repositorio incluye ademas los autoencoders de primera etapa para cada dataset LDCD y un UNet de CIFAR-10 entrenado sin condicionamiento conceptual (`CIFAR10LDCDZeroCluster`), que sirve como punto de partida de la configuracion CIFAR-10. No se documentan en la informacion disponible el numero de tokens o muestras vistas, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este contexto). Los pesos incluyen las medias EMA usadas para muestreo; el estado del optimizador y del entrenador se elimino, por lo que no es posible reanudar el entrenamiento desde estos ficheros.

## Capacidades

- Descubrimiento no supervisado de conceptos: aprende una posterior de Dirichlet sobre conceptos latentes sin etiquetas.
- Generacion condicional por concepto: permite muestrear imagenes condicionadas a un concepto concreto mediante scripts de evaluacion.
- Generacion incondicional: el UNet base de CIFAR-10 (`CIFAR10LDCDZeroCluster`) genera sin condicionamiento conceptual.
- Analisis de distribuciones fuente: los scripts permiten inspeccionar las distribuciones de asignacion concepto-muestra (`--num_top_source_distributions_per_concept`).
- Galerias de muestras representativas por concepto (`--num_representative_samples`, `--topk_gallery_size`).
- Trabajo en dos espacios: pixeles (DCDM) y latente con autoencoder congelado (LDCD).
- Soporte multi-grupo de conceptos (hasta cuatro grupos en CelebA).
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio.

## Casos de uso

- Investigacion en interpretabilidad de modelos generativos: usar los checkpoints para analizar si los conceptos aprendidos corresponden a factores semanticos reales (por ejemplo, genero o tono de piel en CelebA) y comparar con metodos de descubrimiento conceptual supervisados.
- Reproduccion de resultados de NeurIPS 2026: ejecutar `scripts/eval/eval_conditional_concept_generation` con las configs del repositorio para validar las cifras del articulo en FashionMNIST o CIFAR-10.
- Docencia en modelos generativos: el tamano reducido de los datasets (32x32 y 64x64) permite ilustrar difusion condicionada y aprendizaje no supervisado en un curso de posgrado con recursos limitados.
- Estudio de descomposicion de factores en caras: el checkpoint de CelebA con 24 conceptos en cuatro grupos permite investigar agrupaciones de atributos faciales y su independencia.
- Experimentos de comparacion pixel vs. latente: entrenar o evaluar DCDM y LDCD sobre el mismo dataset para medir la diferencia de calidad y coste entre ambos espacios.
- Base para extensiones metodologicas: partir del UNet sin condicionamiento (`CIFAR10LDCDZeroCluster`) o de los autoencoders de primera etapa para probar nuevas priors (por ejemplo, sustituir la Dirichlet por otra familia) en un entorno controlado.
- Analisis de sesgos en datasets de referencia: estudiar que conceptos emergen en CelebA o LSUN y si reproducen correlaciones espurias del dataset original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de las imagenes (32x32 y 64x64) y el uso de UNets de difusion, es esperable que quepa en GPUs consumer, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible; los scripts de evaluacion aceptan `--device cuda` y `--batch_size 64` como valores de ejemplo, lo que sugiere GPUs con al menos 8-16 GB para lotes moderados.
- Cabe en GPU consumer: probablemente si, dado el tamano del repo (16,4 GB incluye todos los checkpoints y autoencoders) y la resolucion baja; no confirmado.
- Opciones de despliegue: scripts Python del repositorio oficial (`scripts/eval/...`), carga directa con PyTorch (`torch.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion | Conceptos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DCDM / LDCD (este) | Difusion con posterior de Dirichlet | no disponible | 32x32 y 64x64 | 10-24 | dcdm-research-only (no comercial) | Pesos en HF, codigo en GitHub (MIT) |
| Difusion estandar (DDPM) | Difusion incondicional | no disponible | variable | no aplica | variable | Amplia |
| Modelos con conceptos supervisados (p. ej. Concept Bottleneck) | Clasificacion/generacion con conceptos etiquetados | no disponible | variable | definidos por el usuario | variable | Amplia |

No se dispone de datos numericos para comparar rendimiento con alternativas; la comparativa anterior es cualitativa y se limita a la categoria metodologica.

## Limitaciones y advertencias

- Licencia estrictamente no comercial (`dcdm-research-only`): prohibido uso comercial de los pesos; el codigo se distribuye aparte bajo MIT, pero eso no habilita el uso comercial de los checkpoints.
- Restricciones derivadas de los datasets: CelebA se distribuye solo para investigacion no comercial, lo que anade una capa adicional de restriccion al checkpoint de CelebA.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes; cualquier ficha que lo trate como LLM seria incorrecta.
- Riesgo de conceptos no interpretables: al ser descubrimiento no supervisado, los conceptos aprendidos pueden no corresponder a factores semanticos claros; la evaluacion cualitativa es imprescindible.
- Sesgos heredados de los datasets: FashionMNIST, CelebA y LSUN contienen sesgos demograficos y de representacion que el modelo reproducira.
- Alucinacion en sentido generativo: el modelo puede producir imagenes plausibles pero inexistentes; no hay mecanismo de verificacion factual.
- No reanudable: los checkpoints no incluyen estado del optimizador ni del entrenador, por lo que no sirven para continuar el entrenamiento.
- Nombres de buffers obsoletos (`cluster_centers`, `_cluster_prior_logits`, `posterior_cluster_coef`) requieren el mapeo que aplica el codigo al cargar; usos fuera del repositorio oficial pueden fallar.
- Sin descargas ni validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de reproducibilidad.
- Resolucion limitada: 32x32 y 64x64 no son adecuados para produccion de imagen realista.

## Enlaces

- Hugging Face: https://huggingface.co/yg534/dcdm
- Codigo, configs y scripts de evaluacion: https://github.com/Yuchong-Geng/dcdm
- Articulo (OpenReview, NeurIPS 2026): https://openreview.net/forum?id=ahE8Fplb25
- Licencia de los pesos: LICENSE en el repositorio de Hugging Face
