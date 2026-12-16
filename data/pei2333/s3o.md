# pei2333/S3O

## Resumen
S³O (Selective Spatial-Spectral Operator for Cross-Scale Fusion) es un modelo de fusion de imagenes hiperespectrales y de superresolucion desarrollado por Jieyuan Pei y colaboradores, publicado en Findings of CVPR 2026. El modelo resuelve el problema de reconstruir imagenes hiperespectrales de alta resolucion espacial (LR-HSI a HR-HSI) combinando informacion de sensores de distinta escala mediante un operador selectivo espacial-espectral.

El repositorio de Hugging Face `pei2333/S3O` distribuye los checkpoints entrenados para los factores de escala x4 y x8 sobre el dataset CAVE, con metricas de PSNR, SSIM, SAM y ERGAS publicadas por el autor. La arquitectura combina capas de espacio de estados (state-space) con mecanismos de atencion selectiva espacial y espectral, y se apoya en una implementacion de scan selectivo equivalente a `mamba_ssm` basada en convolucion causal con FFT.

Es relevante porque pone a disposicion publica, bajo licencia MIT, los pesos y el codigo de entrenamiento de un metodo de fusion hiperespectral de referencia en CVPR, lo que permite reproducir los resultados del paper y adaptar el modelo a otros datasets satelitales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space (Mamba-like) con operador selectivo espacial-espectral |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pth` (state_dict de PyTorch) |

## Arquitectura y entrenamiento
S³O es un modelo de fusion de imagenes hiperespectrales basado en capas de espacio de estados (state-space models) con un operador selectivo espacial-espectral que procesa conjuntamente la informacion de las bandas espectrales y de las escalas espaciales. Las capas de espacio de estados son invariantes en el tiempo (Δ, B y C no dependen de la entrada), lo que permite sustituir el scan selectivo oficial de `mamba_ssm` por una convolucion causal equivalente calculada mediante FFT (`lti_scan/mamba_ssm`), sin perdida de exactitud.

Los checkpoints se entrenaron con `train/train_cave.py` durante 1000 epocas con factor de escala 4 y 8, usando el split 20/12 del dataset CAVE definido en `data/splits/CAVE/` del repositorio de codigo. No se especifica en la informacion disponible el numero de parametros ni la composicion detallada del dataset de entrenamiento mas alla del CAVE.

## Capacidades
- Superresolucion de imagenes hiperespectrales con factores de escala x4 y x8.
- Fusion de imagenes hiperespectrales de baja resolucion espacial (LR-HSI) con informacion de escala superior.
- Reconstruccion de imagenes de alta resolucion espacial (HR-HSI) con metricas PSNR, SSIM, SAM y ERGAS.
- Procesamiento de imagenes multiespectrales/hiperespectrales con 20 imagenes de entrenamiento y 12 de test en CAVE.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo de vision especializado).
- No dispone de modo de razonamiento ni vision generalista fuera del dominio hiperespectral.

## Casos de uso
- Reconstruccion de imagenes satelitales hiperespectrales: aplicar el checkpoint x4 o x8 sobre imagenes LR-HSI de sensores de baja resolucion espacial para obtener HR-HSI utilizable en analisis de superficie, con PSNR de 52.74 dB (x4) y 50.37 dB (x8) en CAVE.
- Teledeteccion agricola: fusionar bandas espectrales de baja resolucion con imagenes de mayor resolucion para estimar indices de vegetacion (NDVI, etc.) a escala de parcela.
- Monitorizacion medioambiental: reconstruir cubos hiperespectrales para deteccion de contaminantes o cambios de cobertura del suelo, aprovechando el bajo error espectral (SAM 1.82 en x4).
- Investigacion academica en fusion hiperespectral: servir como baseline reproducible de CVPR 2026 para comparar nuevos operadores espaciales-espectrales sobre CAVE.
- Validacion de pipelines de superresolucion: los scripts `test/test_cave.py` permiten evaluar los checkpoints con metricas por imagen y comparar frente a `model_1000.pth` y `BestModel.pth`.
- Integracion en sistemas de analisis de imagenes medicas o industriales hiperespectrales: el modelo puede adaptarse a otros datasets con el mismo formato LR-HSI/HR-HSI reentrenando con `train/train_cave.py`.

## Benchmarks y rendimiento
Resultados publicados por el autor en la model card sobre el split 20/12 de CAVE:

| Checkpoint | Epoca | PSNR | SSIM | SAM | ERGAS |
|---|---|---|---|---|---|
| `cave_x4/BestModel.pth` | 485 | 52.74 | 0.9974 | 1.82 | 0.70 |
| `cave_x4/model_1000.pth` | 1000 | 52.72 | 0.9974 | 1.80 | 0.70 |
| `cave_x8/BestModel.pth` | 439 | 50.37 | 0.9959 | 2.19 | 0.48 |
| `cave_x8/model_1000.pth` | 1000 | 50.27 | 0.9959 | 2.17 | 0.49 |

La Tabla 1 del paper reporta 52.77 dB en x4 y 50.30 dB en x8, coherente con los checkpoints liberados. No se proporcionan comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (el tamano del repositorio es 0.0 GB y no se detalla el numero de parametros).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una maquina sin compilacion CUDA de `mamba_ssm`, usando la implementacion FFT `lti_scan`.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: inferencia directa con PyTorch (`test/test_cave.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia de la misma categoria (fusion hiperespectral y superresolucion) podrian considerarse metodos como HSF-Net, SSRNet o FusionNet, pero no se dispone de datos de comparacion en la model card ni en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo especializado exclusivamente en fusion y superresolucion de imagenes hiperespectrales; no es un modelo de lenguaje ni de vision general.
- Los checkpoints estan entrenados y evaluados unicamente sobre el dataset CAVE (20 imagenes de entrenamiento, 12 de test); la generalizacion a otros datasets no esta verificada en la informacion disponible.
- No se especifica el numero de parametros, la composicion del dataset ni detalles de cuantizacion, lo que dificulta estimar requisitos de despliegue.
- Los pesos son `state_dict` de PyTorch (`.pth`), no safetensors ni GGUF; no hay versiones cuantizadas publicadas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- La implementacion `lti_scan` asume capas de espacio de estados invariantes en el tiempo; si se modifica la arquitectura para hacerlas dependientes de la entrada, sera necesario usar `mamba_ssm` oficial.
- Riesgo de sobreajuste al split CAVE por el reducido numero de imagenes de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/pei2333/S3O
- Codigo: https://github.com/GuobaPei/Selective-Spatial-Spectral-Operator
- Paper (Findings of CVPR 2026): citado en la model card como "S³O: Selective Spatial-Spectral Operator for Cross-Scale Fusion", sin URL directa disponible en la informacion proporcionada.
