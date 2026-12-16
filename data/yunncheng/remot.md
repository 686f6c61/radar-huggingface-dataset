# Yunncheng/ReMoT

## Resumen

ReMoT es un modelo de clasificacion de imagenes para deteccion de imagenes generadas por IA (image forensics), desarrollado por Yuncheng Guo, Ying Dong y Xiaodong Gu, y publicado en el repositorio de Hugging Face `Yunncheng/ReMoT`. El modelo parte del backbone congelado DINOv3 ViT-L/16 (`facebook/dinov3-vitl16-pretrain-lvd1689m`) y anade un modulo de lectura (readout) entrenable de tan solo 3.074 parametros, que combina vistas alineadas en RGB y en dominio wavelet para discriminar imagenes sinteticas de reales.

La propuesta tecnica del trabajo, titulado "Reading, Not Adapting: Unlocking Frozen Visual Knowledge for AI-Generated Image Detection", es no adaptar el backbone (sin fine-tuning completo ni adaptadores) y en su lugar explotar el conocimiento visual ya presente en DINOv3 mediante un readout ligero. El checkpoint publicado corresponde a la receta de entrenamiento sobre GenImage SD v1.4 y se distribuye en formato `.pth` (PyTorch), con un tamano de repositorio de 1,2 GB.

Su relevancia radica en que reduce drasticamente el coste de entrenamiento y el riesgo de sobreajuste a un generador concreto, manteniendo el backbone congelado. Es un modelo especializado de pipeline `image-classification`, no un modelo generativo, y esta pensado para evaluacion con el codigo fuente del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 (DINOv3) congelado con readout entrenable sobre vistas RGB y wavelet |
| Parametros totales | No disponible de forma explicita (backbone DINOv3 ViT-L/16 mas readout de 3.074 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (`license: other`, `dinov3-license`); codigo fuente bajo Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`, fichero `remot-vitl16.pth`) |

## Arquitectura y entrenamiento

ReMoT emplea un backbone ViT-L/16 de DINOv3 completamente congelado, es decir, no se actualizan sus pesos durante el entrenamiento. Sobre ese backbone se entrena unicamente un readout de 3.074 parametros que opera sobre dos vistas alineadas de la imagen: la vista RGB convencional y una vista en dominio wavelet. La combinacion de ambas representaciones permite capturar artefactos de alta frecuencia caracteristicos de imagenes sinteticas que la vista RGB sola puede pasar por alto.

El checkpoint publicado corresponde a la receta de entrenamiento sobre el conjunto GenImage SD v1.4 (imagenes generadas con Stable Diffusion v1.4). No se dispone en la informacion proporcionada de datos sobre numero de tokens, composicion completa del dataset, uso de RLHF/DPO (no aplica a un clasificador) ni innovaciones adicionales como decodificacion especulativa. La innovacion principal declarada es precisamente el enfoque de "lectura en lugar de adaptacion": mantener el backbone congelado y aprender solo un readout minimo.

## Capacidades

- Clasificacion binaria de imagenes: distingue imagenes generadas por IA de imagenes reales.
- Deteccion forense de imagenes sinteticas (image forensics) orientada a pipelines de verificacion.
- Procesamiento de vistas duales: RGB y wavelet alineadas.
- Inferencia con backbone congelado, lo que reduce requisitos de entrenamiento y memoria de ajuste.
- No soporta generacion de texto, codigo, matematicas, vision generativa, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo puramente visual).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Moderacion de contenido en plataformas: integrar ReMoT como clasificador previo para marcar imagenes potencialmente sinteticas antes de la revision humana, aprovechando su bajo coste de readout y su backbone congelado.
- Verificacion en medios de comunicacion: comprobar imagenes recibidas de agencias o redes sociales para detectar posibles manipulaciones generadas con modelos de difusion.
- Pipelines de autenticacion documental: analizar imagenes adjuntas en procesos KYC o seguros para detectar documentos o fotos generadas artificialmente.
- Investigacion en forense digital: usar el checkpoint como linea base reproducible sobre GenImage SD v1.4 para comparar metodos de deteccion.
- Filtrado en mercados online: detectar imagenes de producto generadas por IA que puedan infringir politicas de publicacion.
- Sistemas de alerta temprana en redes sociales: clasificar en lote imagenes virales para priorizar revisiones forenses.
- Evaluacion academica de robustez: servir como referencia de un metodo que no adapta el backbone, para medir la contribucion del readout frente a enfoques con fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,2 GB, lo que sugiere que el checkpoint con backbone ViT-L/16 en precision estandar puede requerir del orden de varios GB de VRAM, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: evaluacion mediante el codigo fuente del proyecto (`scripts/eval.sh --resume checkpoints/remot-vitl16.pth`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador visual).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de imagenes generadas por IA ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El checkpoint esta entrenado especificamente con la receta GenImage SD v1.4; su generalizacion a otros generadores (Midjourney, DALL-E, Flux, etc.) no esta documentada en la informacion disponible.
- Riesgo de falsos positivos y falsos negativos en imagenes con post-procesado, compresion o edicion; no se aportan metricas de robustez.
- Licencia DINOv3: el checkpoint incluye parametros de DINOv3 y se distribuye bajo la DINOv3 License, con posibles restricciones para uso comercial; revisar el texto de la licencia antes de desplegar en produccion.
- El codigo fuente se licencia por separado bajo Apache 2.0, por lo que las condiciones del checkpoint y del codigo no son identicas.
- Modelo de vision sin capacidades linguisticas ni de razonamiento; no debe usarse para tareas fuera de la clasificacion de imagenes.
- El modelo requiere el codigo fuente de ReMoT para la evaluacion; no se describe un pipeline estandar de Hugging Face `transformers` para carga directa.
- Numero de descargas registrado: 0 en el momento de la consulta; proyecto muy reciente (creado el 25 de noviembre de 2026), sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Yunncheng/ReMoT
- Paper en arXiv: https://arxiv.org/abs/2611.34719
- Codigo fuente y configuracion: https://github.com/yunncheng/ReMoT
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
