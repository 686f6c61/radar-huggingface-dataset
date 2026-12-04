# super966/difix

## Resumen

Difix es un modelo de difusion de imagen de un solo paso desarrollado por NVIDIA Research (Toronto AI Lab) para mejorar reconstrucciones 3D. Concretamente, elimina artefactos en vistas novedosas renderizadas por representaciones 3D subrestringidas, tanto en NeRF como en Gaussian Splatting (3DGS). El modelo se presento en el paper "Difix3D+: Improving 3D Reconstructions with Single-Step Diffusion Models" (CVPR 2025, Oral) y esta pensado para integrarse en pipelines de reconstruccion neuronal.

Arquitectonicamente es un UNet de difusion latente acoplado a un VAE, con 865.910.724 parametros totales y pesos en formato safetensors (repo de 5,2 GB). Trabaja con imagenes RGB a resolucion fija de 576x1024 px y opera en dos modos: offline, limpiando vistas pseudo-de-entrenamiento que luego se destilan de vuelta a la representacion 3D, y online, actuando como enhancer neuronal en inferencia para eliminar artefactos residuales.

Su relevancia radica en que unifica la correccion de artefactos para NeRF y 3DGS en un unico modelo, con latencias muy bajas (0,355 s en A100, 0,223 s en H100). La model card indica que es un modelo solo para investigacion y desarrollo no comercial, y remite a la version comercial (Fixer) publicada por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion latente + VAE (difusion de un solo paso) |
| Parametros totales | 865.910.724 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (la model card indica pruebas en FP32) |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | NVIDIA License, solo investigacion y desarrollo no comercial |
| Formato de pesos | safetensors (libreria diffusers, clase DifixPipeline) |

## Arquitectura y entrenamiento

El modelo es un UNet de difusion latente combinado con un VAE, disenado para generar una imagen corregida en un unico paso de difusion (single-step), lo que explica su baja latencia. La entrada y la salida son imagenes RGB de 576x1024 px, procesadas con PyTorch sobre microarquitecturas NVIDIA Ampere y Hopper. La model card especifica pruebas en precision FP32.

El entrenamiento, prueba y evaluacion se realizaron con el dataset DL3DV-10K, un conjunto de 10.510 secuencias de video reales en 4K (aproximadamente 51,2 millones de fotogramas) que cubre 65 categorias de escenas interiores y exteriores, con metadatos de iluminacion, materiales y complejidad de textura. El reparto fue 80% entrenamiento, 10% evaluacion y 10% prueba. La recoleccion y el etiquetado de datos fueron humanos. No se detalla en la informacion disponible el numero exacto de tokens o pasos de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma directa a un modelo de imagen de este tipo).

## Capacidades

- Restauracion de imagenes: recibe una imagen RGB y devuelve una version corregida con artefactos eliminados.
- Eliminacion de artefactos en vistas novedosas renderizadas desde NeRF y 3DGS con un unico modelo.
- Modo offline: limpieza de vistas pseudo-de-entrenamiento para destilarlas de vuelta a la representacion 3D.
- Modo online: enhancer neuronal en inferencia para artefactos residuales por supervision 3D imperfecta.
- Generacion de imagen condicionada a imagen (image-to-image) en un solo paso de difusion.
- Resolucion fija de entrada y salida de 576x1024 px.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no aplica; el modelo opera sobre pixeles.

## Casos de uso

- Limpieza de reconstrucciones NeRF en produccion: aplicar Difix en modo online sobre las vistas renderizadas para eliminar artefactos en regiones subrestringidas antes de entregar el resultado al usuario, con latencias de 0,2-0,4 s por imagen en A100/H100.
- Post-procesado de Gaussian Splatting: integrar el modelo como etapa final del pipeline de 3DGS para corregir halos y ruido en zonas con poca cobertura de camaras.
- Destilacion de vistas pseudo-de-entrenamiento: usar el modo offline para limpiar las vistas renderizadas durante la reconstruccion y reentrenar la representacion 3D con datos de mayor calidad.
- Captura 3D para e-commerce y bienes raices: mejorar los recorridos virtuales generados a partir de video 4K, donde las zonas ocluidas o poco observadas suelen presentar artefactos visibles.
- Investigacion en vision 3D: banco de pruebas reproducible sobre DL3DV-10K para comparar tecnicas de mejora de vistas novedosas con una linea base de NVIDIA.
- Prototipado de pipelines de Physical AI: validar la mejora de calidad de reconstruccion antes de invertir en la version comercial (Fixer) para despliegues productivos.
- Restauracion de fotogramas individuales en flujos de video: al ser un modelo de un solo paso, puede aplicarse fotograma a fotograma en secuencias renderizadas sin acumular latencia significativa.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de calidad (PSNR, SSIM, LPIPS) en la informacion disponible. Solo se publican tiempos de inferencia por hardware:

| Hardware | Tiempo de inferencia (una generacion) |
|---|---|
| NVIDIA A100 | 0,355 s |
| NVIDIA H100 | 0,223 s |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica "This model requires X GB of GPU VRAM" sin concretar la cifra; no disponible.
- GPU recomendadas: NVIDIA A100 y H100 son el hardware de prueba oficial.
- Compatibilidad de microarquitectura: NVIDIA Ampere y Hopper.
- GPU de consumo: no confirmado en la informacion disponible; el repo pesa 5,2 GB, por lo que en FP32 los pesos solos ocuparian en torno a 3,5 GB, pero no hay validacion oficial en GPUs consumer.
- Sistema operativo: Linux (no probado en otros sistemas).
- Runtime: PyTorch; integracion via libreria diffusers (DifixPipeline).
- Precision: FP32 segun las pruebas del autor.
- Latencia: 0,355 s (A100) y 0,223 s (H100) por generacion.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Difix (este modelo) | 865.910.724 | Difusion de un solo paso para correccion de vistas 3D | NVIDIA License, solo investigacion no comercial | Hugging Face + GitHub nv-tlabs |
| NVIDIA Fixer | no disponible | Version comercial del mismo enfoque | Comercial (NVIDIA) | Hugging Face (nvidia/Fixer) |
| Modelos de restauracion de imagen genericos (p. ej. basados en SD-Turbo) | no disponible | Difusion image-to-image de un paso | Segun cada modelo (SD-Turbo usa licencia Stability AI) | Hugging Face |

La model card referencia la licencia de sd-turbo como informacion adicional, lo que sugiere parentesco tecnico con esa familia de modelos de difusion de un solo paso, aunque no se confirma en la informacion disponible. No se dispone de comparativas cuantitativas con alternativas.

## Limitaciones y advertencias

- Licencia restrictiva: el uso esta limitado a investigacion y desarrollo no comercial; para produccion comercial debe usarse la version Fixer de NVIDIA.
- Resolucion fija: solo acepta y devuelve imagenes de 576x1024 px; no se documenta soporte para otras resoluciones.
- Entrenado exclusivamente con DL3DV-10K (escenas reales interiores y exteriores); el rendimiento en dominios muy distintos (medico, satelital, sintetico) no esta validado.
- La model card declara "None" tanto en consideraciones de sesgo como en medidas de mitigacion; no se han documentado evaluaciones de sesgo.
- Riesgo de alucinacion visual: como modelo generativo de difusion, puede inventar texturas o detalles plausibles en regiones con informacion insuficiente.
- Solo probado en Linux y en GPUs Ampere/Hopper; el comportamiento en otras plataformas no esta verificado.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; los metadatos de idioma ("en") no implican capacidades linguisticas.
- No se especifican requisitos exactos de VRAM, lo que complica el dimensionamiento de despliegues.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/super966/difix
- Modelo comercial Fixer: https://huggingface.co/nvidia/Fixer
- Paper (arXiv): https://arxiv.org/abs/2503.01774
- Repositorio de codigo: https://github.com/nv-tlabs/Difix3D
- Pagina del proyecto: https://research.nvidia.com/labs/toronto-ai/difix3d/
- Dataset DL3DV-10K: https://huggingface.co/datasets/DL3DV/DL3DV-10K-Sample
- Licencia de referencia (sd-turbo): https://huggingface.co/stabilityai/sd-turbo/blob/main/LICENSE.md
- Reporte de vulnerabilidades NVIDIA: https://www.nvidia.com/en-us/support/submit-security-vulnerability/
