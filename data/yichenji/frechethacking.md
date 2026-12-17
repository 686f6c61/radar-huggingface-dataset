# yichenji/FrechetHacking

## Resumen

FrechetHacking es un repositorio de checkpoints de post-entrenamiento para tokenizadores de imagen, publicado por el usuario yichenji bajo licencia Apache 2.0. No es un modelo generativo de texto ni un modelo multimodal al uso, sino un conjunto de artefactos de investigacion orientados a estudiar la optimizacion de la distancia de Fréchet (FD) en tareas de reconstruccion de imagen. El repositorio compara distintas funciones objetivo: perdidas FD en un unico espacio de caracteristicas, perdidas FD multi-representacion, combinaciones con supervision de reconstruccion emparejada y entrenamiento adversario con supervision emparejada.

El release contiene 95 checkpoints distribuidos en nueve familias de tokenizadores (SDVAE, VAVAE-16, RAE-DINOv2b, REPAE-SDVAE, MAETOK-b128, LLamaGEN-vq16, TITOK-b64, TITOK-l32 y GIGATOK-VQSS), junto con estadisticas de referencia para seis extractores de caracteristicas (Inception-v3, ConvNeXt-v2, DINOv2, MAE, SigLIP2 y CLIP). Su relevancia actual radica en que la distancia de Fréchet se usa habitualmente como metrica de evaluacion de modelos generativos, y este trabajo la emplea tambien como objetivo de entrenamiento, lo que permite analizar hasta que punto se puede "hackear" la metrica y como se comporta frente a metricas emparejadas como PSNR, SSIM y LPIPS.

El repositorio tiene un tamano de 458,9 GB, lo que refleja la cantidad de checkpoints y estadisticas almacenadas. La evaluacion se plantea sobre ImageNet a resolucion 256 × 256, usando el split de validacion de 50.000 imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizadores de imagen de distintas familias (SDVAE, VAVAE-16, RAE-DINOv2b, REPAE-SDVAE, MAETOK-b128, LLamaGEN-vq16, TITOK-b64, TITOK-l32, GIGATOK-VQSS); no es un transformer de lenguaje |
| Parametros totales | No disponible (depende de cada tokenizador y checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de evaluacion 256 × 256) |
| Tipos de cuantizacion | No disponible (checkpoints en precision de entrenamiento, formato `.pth.tar`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth.tar`) |
| Libreria | pytorch |
| Dataset de evaluacion | ILSVRC/imagenet-1k (split de validacion, 50.000 imagenes) |
| Numero de checkpoints | 95 en 9 familias de tokenizadores |
| Extractores de caracteristicas de referencia | Inception-v3, ConvNeXt-v2, DINOv2, MAE, SigLIP2, CLIP |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura unica, sino que agrupa checkpoints post-entrenados sobre nueve familias de tokenizadores de imagen preexistentes. Cada familia se post-entrena con uno de cuatro objetivos: perdida FD en un unico espacio de caracteristicas congelado (`singleFD_<extractor>`), perdida FD multi-representacion en los espacios de SigLIP2, Inception-v3 y MAE (`multiFD_SIM`), FD multi-representacion combinada con supervision de reconstruccion emparejada (`multiFD+paired_SIM`), y perdida adversaria con supervision emparejada (`GAN+paired`).

La supervision emparejada combina error cuadratico medio por pixel con una perdida perceptual basada en ConvNeXt entre la imagen de entrada y su reconstruccion. En la familia SDVAE se anaden ademas checkpoints `SingleFD+paired` (FD individual mas supervision emparejada) y un barrido de coeficiente de supervision emparejada (`paired_supervision_sweep`) con valores de 0,1 a 0,9, manteniendo el coeficiente de FD fijo en 1. El entrenamiento se realiza sobre ImageNet a 256 × 256. No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Reconstruccion de imagen a partir de representaciones tokenizadas, evaluada sobre ImageNet a 256 × 256.
- Tokenizacion de imagen mediante nueve familias de tokenizadores distintos (VAE, VQ, MAE-based, entre otras).
- Optimizacion de la distancia de Fréchet en uno o varios espacios de caracteristicas congelados.
- Combinacion de perdidas FD con supervision de reconstruccion emparejada (MSE por pixel mas perdida perceptual ConvNeXt).
- Entrenamiento adversario con supervision emparejada.
- Evaluacion con metricas emparejadas (PSNR, SSIM, LPIPS) y FD en seis espacios de caracteristicas.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Investigacion sobre metricas generativas: el repositorio permite estudiar si optimizar directamente la distancia de Fréchet produce reconstrucciones mejores o simplemente "hackea" la metrica, comparando `singleFD`, `multiFD` y `multiFD+paired` sobre el mismo tokenizador.
- Analisis de sensibilidad a extractores de caracteristicas: los seis espacios de referencia (Inception-v3, ConvNeXt-v2, DINOv2, MAE, SigLIP2, CLIP) permiten medir como cambia el FD segun el extractor usado, util para validar protocolos de evaluacion.
- Seleccion de tokenizador para pipelines de compresion de imagen: los checkpoints de nueve familias permiten comparar tasas de reconstruccion (PSNR, SSIM, LPIPS) a 256 × 256 sobre ImageNet y elegir el tokenizador mas adecuado para un caso concreto.
- Estudio de equilibrio entre perdidas: el barrido `paired_supervision_sweep` de SDVAE (coeficientes 0,1 a 0,9 con FD fijo en 1) sirve para calibrar la ponderacion entre fidelidad pixel a pixel y ajuste distribucional.
- Reproduccion de experimentos academicos: las estadisticas de referencia en `.npz` y los 95 checkpoints permiten reproducir comparativas de FD con preprocesamiento y pesos consistentes.
- Formacion y docencia: el repositorio es util como material practico para explicar por que las metricas de distribucion (FD) y las metricas emparejadas (PSNR, SSIM, LPIPS) pueden divergir en tareas de reconstruccion.
- Base para desarrollo de tokenizadores: los checkpoints post-entrenados pueden servir como punto de partida para ajustar tokenizadores propios con objetivos FD o adversarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (ImageNet 256 × 256, split de validacion de 50.000 imagenes, metricas PSNR, SSIM, LPIPS y FD en seis espacios) pero no incluye cifras numericas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de la familia de tokenizador y del checkpoint concreto; el repositorio no publica tamanos por checkpoint.
- GPU recomendadas: no disponible. No se especifican GPU de referencia para inferencia ni para entrenamiento.
- Cabe en GPU consumer: no disponible; al tratarse de tokenizadores de imagen de distinto tamano, la viabilidad dependera del modelo concreto, pero no hay datos publicados.
- Opciones de despliegue: los pesos estan en formato PyTorch (`.pth.tar`) y se cargan con la implementacion de cada arquitectura de tokenizador; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio completo ocupa 458,9 GB; la descarga selectiva por familia (por ejemplo, solo SDVAE mas estadisticas de referencia) reduce drasticamente el espacio necesario.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo unico sino una coleccion de checkpoints de post-entrenamiento sobre tokenizadores de imagen de terceros (SDVAE, VAVAE-16, RAE-DINOv2b, REPAE-SDVAE, MAETOK-b128, LLamaGEN-vq16, TITOK-b64, TITOK-l32, GIGATOK-VQSS). No se proporcionan datos de rendimiento que permitan compararlo numericamente con alternativas, y no se identifican en la informacion disponible proyectos equivalentes de evaluacion de FD como objetivo de entrenamiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal conversacional: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Los checkpoints estan ligados a arquitecturas de tokenizador concretas; cargarlos requiere la implementacion correspondiente de cada familia.
- La evaluacion se limita a ImageNet a 256 × 256; el comportamiento a otras resoluciones o dominios no esta documentado.
- El objetivo de optimizar FD puede producir reconstrucciones que mejoren la metrica sin mejorar necesariamente la fidelidad perceptual; es precisamente el fenomeno que el repositorio estudia, por lo que conviene no interpretar el FD aislado como indicador de calidad.
- No hay datos publicados de sesgos, tasas de alucinacion (no aplica) ni latencias.
- La licencia Apache 2.0 permite uso comercial, pero los tokenizadores subyacentes pueden tener licencias propias que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en noviembre de 2026; se trata de un release muy reciente y poco validado por la comunidad.
- El tamano de 458,9 GB exige planificar el almacenamiento y usar descargas selectivas.

## Enlaces

- Hugging Face: https://huggingface.co/yichenji/FrechetHacking
- Dataset de evaluacion: https://huggingface.co/datasets/ILSVRC/imagenet-1k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
