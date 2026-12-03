# samsungzone/TRELLIS.2-4B

## Resumen

TRELLIS.2-4B es un modelo generativo de imagen a 3D desarrollado por un equipo de investigadores de Microsoft (Jianfeng Xiang, Xiaoxue Chen, Sicheng Xu y otros) que se distribuye en Hugging Face bajo el identificador `samsungzone/TRELLIS.2-4B`. Resuelve el problema de reconstruir activos 3D de alta fidelidad, con topologias arbitrarias y materiales PBR, a partir de una unica imagen de entrada. Frente a metodos previos basados en campos de iso-superficie (SDF, Flexicubes), que fallan con superficies abiertas o geometria no manifold, TRELLIS.2 introduce una representacion de voxeles dispersos denominada O-Voxel que codifica geometria y apariencia de forma conjunta.

El nucleo del sistema es un transformer de flow matching de 4.000 millones de parametros combinado con un VAE 3D disperso que aplica un downsampling espacial de 16x, comprimiendo un activo de 1024³ en unos 9.600 tokens latentes con perdida perceptual despreciable. El modelo genera mallas texturizadas a resoluciones de voxel de entre 512³ y 1536³, e incorpora una variante de generacion de texturas condicionada por forma para mallas 3D de entrada.

Es relevante ahora porque ofrece inferencia muy rapida (unos 3 segundos a 512³ y 60 segundos a 1536³ en una H100) manteniendo calidad de estado del arte en topologias complejas y materiales con transparencia, algo que los pipelines anteriores resolvian con conversiones con perdida o post-procesado costoso. La licencia MIT y la disponibilidad del codigo en GitHub facilitan su adopcion tanto en investigacion como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching con VAE 3D disperso basado en O-Voxel |
| Parametros totales | 4.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 16,2 GB; exportacion de salida a GLB) |

## Arquitectura y entrenamiento

TRELLIS.2 combina dos componentes: un VAE 3D disperso que opera sobre la representacion O-Voxel y un transformer de flow matching de 4.000 millones de parametros que genera los latentes estructurados. La O-Voxel es una estructura de voxeles omni que codifica simultaneamente geometria y apariencia, incluyendo atributos PBR y opacidad para superficies translucidas, y permite conversion bidireccional entre malla y O-Voxel sin optimizacion, en milisegundos o segundos. El VAE aplica un downsampling espacial de 16x, de modo que un activo de 1024³ se representa con aproximadamente 9.600 tokens latentes.

El modelo se entrena como modelo base preentrenado, sin alineamiento con preferencias humanas (no se ha aplicado RLHF) ni ajuste fino a estandares esteticos concretos, segun indica la propia model card. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de DPO. La innovacion tecnica principal es la representacion O-Voxel "field-free", que evita las limitaciones de los campos de iso-superficie con superficies abiertas y geometria no manifold, junto con la generacion de texturas condicionada por forma.

## Capacidades

- Generacion de activos 3D texturizados a partir de una unica imagen de entrada (image-to-3D).
- Reconstruccion de topologias arbitrarias: superficies abiertas, geometria no manifold y estructuras totalmente cerradas sin conversion con perdida.
- Generacion de materiales PBR alineados con la geometria, incluida opacidad para superficies transparentes o translucidas.
- Generacion de texturas condicionada por forma para mallas 3D de entrada y una imagen de referencia.
- Generacion a alta resolucion, hasta 1536³ de rejilla de voxeles.
- Conversion rapida y sin optimizacion entre mallas y O-Voxels (milisegundos a segundos).
- Exportacion de resultados a GLB con texturas de hasta 4096 px y remallado opcional.
- Renderizado PBR de previsualizacion mediante utilidades incluidas (render_utils, EnvMap).
- No dispone de tool calling, soporte de agentes ni capacidades multimodales de texto; el unico idioma declarado es el ingles.

## Casos de uso

- Creacion de assets para videojuegos: a partir de un concepto 2D se genera una malla con materiales PBR lista para importar en motores como Unity o Unreal, gracias a la exportacion a GLB y a la resolucion de hasta 1536³.
- Prototipado rapido de productos en e-commerce: convertir fotos de producto en modelos 3D texturizados para visores web, usando la generacion de texturas condicionada por forma sobre una malla base.
- Escaneo y reconstruccion 3D: reconstruir objetos con topologias complejas (superficies abiertas, geometria no manifold) que los metodos basados en SDF no capturan correctamente.
- Efectos visuales y animacion: generar activos con materiales translucidos y opacidad para integrarlos en pipelines de renderizado PBR con mapas de entorno HDR.
- Investigacion en generacion 3D: servir como modelo base preentrenado para experimentos de flow matching, latentes estructurados o alineamiento estetico mediante ajuste fino.
- Generacion de contenido para impresion 3D: producir mallas y aplicar los scripts de post-procesado incluidos (relleno de agujeros) para obtener geometria estanca en aplicaciones que lo requieran.
- Automatizacion de catalogos 3D: procesar lotes de imagenes y generar activos en minutos, ya que la inferencia tarda unos 3 segundos a 512³ en una H100.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros). El unico dato de rendimiento disponible es la velocidad de inferencia en una NVIDIA H100:

| Resolucion | Tiempo de inferencia (H100) |
|---|---|
| 512³ | ~3 segundos |
| 1024³ | ~17 segundos |
| 1536³ | ~60 segundos |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 24 GB de memoria de GPU, segun la model card.
- GPU verificadas: NVIDIA A100 y H100; el codigo se ha probado solo en estas.
- GPU de consumo: no se confirma compatibilidad con GPU consumer; el minimo de 24 GB encaja con una RTX 4090 (24 GB) en teoria, pero no esta verificado oficialmente.
- Sistema operativo: solo Linux (probado).
- Software: CUDA Toolkit 12.4 recomendado, Python 3.8 o superior, Conda recomendado para gestionar dependencias.
- Despliegue: pipeline propio de la libreria `trellis2` (`Trellis2ImageTo3DPipeline`), con exportacion a GLB mediante `o_voxel`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 3 s a 512³, 17 s a 1024³ y 60 s a 1536³ en H100.
- El repositorio ocupa 16,2 GB, por lo que conviene disponer de espacio en disco y de memoria de sistema suficiente para cargar los pesos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La model card menciona como referencia a los metodos basados en campos de iso-superficie (SDF y Flexicubes), que TRELLIS.2 supera en el manejo de superficies abiertas y geometria no manifold, pero no se ofrecen cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TRELLIS.2-4B | 4.000 millones | no aplica | MIT | Hugging Face y GitHub |
| Alternativas basadas en SDF/Flexicubes | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Artefactos geometricos: las mallas generadas pueden contener pequenos agujeros o discontinuidades topologicas; para aplicaciones que exigen geometria estanca (por ejemplo, impresion 3D) hay que aplicar los scripts de post-procesado incluidos, como el relleno de agujeros.
- Modelo base sin alineamiento: no se ha alineado con preferencias humanas (sin RLHF) ni ajustado a estandares esteticos, por lo que los resultados reflejan la distribucion de los datos de entrenamiento y pueden variar en estilo; puede requerir probar varias entradas para obtener el resultado artistico deseado.
- Riesgo de alucinacion geometrica: al ser un modelo generativo, puede inventar detalles no presentes en la imagen de entrada.
- Idioma: solo se declara soporte de ingles; no hay capacidades de texto multilingue.
- Limitaciones de plataforma: probado solo en Linux y en GPU NVIDIA A100 y H100 con al menos 24 GB de VRAM.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero conviene revisar las dependencias (CUDA, nvdiffrast y otras librerias) por si imponen condiciones adicionales.
- Caveat de produccion: no se han publicado datos de benchmarks, de sesgos ni de robustez frente a entradas fuera de distribucion, por lo que la validacion en produccion debe ser propia.

## Enlaces

- Hugging Face: https://huggingface.co/samsungzone/TRELLIS.2-4B
- Paper: https://arxiv.org/abs/2512.14692
- Repositorio GitHub: https://github.com/microsoft/TRELLIS.2
- Pagina del proyecto: https://microsoft.github.io/TRELLIS.2
- CUDA Toolkit: https://developer.nvidia.com/cuda-toolkit-archive
- Miniconda: https://docs.anaconda.com/miniconda/install/#quick-command-line-install
