# supermanai6666/TRELLIS.2-4B

## Resumen

TRELLIS.2-4B es un modelo generativo de imagen a 3D desarrollado por Jianfeng Xiang, Xiaoxue Chen, Sicheng Xu y colaboradores (repositorio asociado a Microsoft), presentado en el paper arXiv:2512.14692. Genera activos 3D completos con geometria y materiales PBR a partir de una unica imagen de entrada, empleando una arquitectura de transformer de flow matching de 4.000 millones de parametros junto con un VAE 3D disperso.

Su innovacion principal es la representacion O-Voxel, una estructura de voxeles dispersos "sin campos" que sustituye a los enfoques basados en superficies implicitas (SDF, Flexicubes). Esto permite manejar topologias arbitrarias, superficies abiertas, geometria no-manifold y materiales translucidos sin conversiones con perdida. El modelo genera a resoluciones de rejilla de voxeles de 512³ a 1536³.

Es relevante porque combina alta fidelidad visual (PBR con opacidad) con una latencia baja: aproximadamente 3 segundos a 512³, 17 segundos a 1024³ y 60 segundos a 1536³ en una H100. La model card publicada en Hugging Face bajo el identificador supermanai6666/TRELLIS.2-4B tiene licencia MIT y cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching con VAE 3D disperso basado en O-Voxel |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a 3D, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en la model card) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 16,2 GB; no se detalla el formato) |
| Entrada | Imagen unica |
| Salida | Activo 3D (malla con materiales PBR) |
| Resolucion de generacion | 512³ a 1536³ (rejilla de voxeles) |
| Libreria | trellis2 |
| Pipeline | image-to-3d |

## Arquitectura y entrenamiento

El modelo combina un transformer de flow matching de 4.000 millones de parametros con un VAE 3D disperso que aplica un downsampling espacial de 16×. Gracias a esta compresion, un activo de 1024³ se codifica en aproximadamente 9,6K tokens latentes con degradacion perceptual despreciable.

La representacion O-Voxel ("omni-voxel") codifica simultaneamente geometria y apariencia: soporta topologia arbitraria (superficies abiertas, geometria no-manifold y estructuras cerradas) y atributos PBR alineados con la geometria, incluida la opacidad para superficies translucidas. La conversion bidireccional entre mallas y O-Voxels es instantanea y sin optimizacion (de milisegundos a segundos). El modelo tambien incorpora generacion de texturas condicionada por forma para mallas 3D de entrada junto con imagenes de referencia.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card indica explicitamente que TRELLIS.2-4B es un modelo base preentrenado y que no ha sido alineado con preferencias humanas.

## Capacidades

- Generacion de activos 3D a partir de una unica imagen de entrada, con malla y materiales PBR.
- Representacion O-Voxel con soporte de topologia arbitraria (superficies abiertas, geometria no-manifold, estructuras cerradas).
- Materiales PBR con atributos de apariencia, incluida la opacidad para superficies translucidas.
- Generacion de texturas condicionada por forma para mallas 3D existentes con imagen de referencia.
- Generacion a alta resolucion: hasta 1536³ en rejilla de voxeles.
- Conversion bidireccional instantanea entre mallas y O-Voxels (milisegundos a segundos).
- Exportacion a GLB con postprocesado (decimacion, remesh, texturizado de hasta 4096 px).
- Renderizado PBR con mapas de entorno HDR para visualizacion.
- No se menciona soporte de tool calling, agentes, codigo, matematicas ni capacidades conversacionales.

## Casos de uso

- Generacion de assets 3D para videojuegos: a partir de una referencia 2D se obtiene una malla con materiales PBR y opacidad, exportable a GLB para motores como Unreal o Unity.
- Prototipado rapido de productos en e-commerce: convertir fotografias de producto en modelos 3D renderizables a 512³ en unos 3 segundos en H100, util para catalogos interactivos.
- Impresion 3D: la salida es una malla; con los scripts de postprocesado de relleno de huecos incluidos se puede obtener geometria estanca para fabricacion aditiva.
- Diseno interior y arquitectura: generacion de mobiliario y elementos decorativos con materiales translucidos (cristal, plasticos transparentes) gracias al soporte de opacidad en PBR.
- Escenarios de realidad aumentada y virtual: exportacion a GLB con texturas de hasta 4096 px y decimacion configurable para ajustar el presupuesto de poligonos.
- Texturizado de mallas existentes: la generacion de texturas condicionada por forma permite texturizar modelos 3D ya modelados usando una imagen de referencia.
- Investigacion en generacion 3D: modelo base de 4B disponible bajo MIT y con paper publico para reproducir resultados y realizar experimentos de flow matching en 3D.

## Benchmarks y rendimiento

La model card no incluye resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Solo se publican datos de velocidad de inferencia en NVIDIA H100:

| Resolucion | Tiempo de inferencia (H100) |
|---|---|
| 512³ | ~3 segundos |
| 1024³ | ~17 segundos |
| 1536³ | ~60 segundos |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card exige una GPU NVIDIA con al menos 24 GB de memoria. El repositorio de pesos ocupa 16,2 GB.
- GPU recomendadas: NVIDIA A100 y H100 (verificadas en la model card). Cualquier GPU NVIDIA con 24 GB o mas de VRAM cumple el requisito minimo.
- GPU de consumo: no se indica compatibilidad; una RTX 4090 con 24 GB cumple el minimo nominal de 24 GB, pero no se ha verificado en la model card (solo constan A100 y H100 como probadas).
- Sistema operativo: solo Linux, segun la model card.
- Software: CUDA Toolkit 12.4 (version recomendada), Python 3.8 o superior, Conda para dependencias.
- Opciones de despliegue: pipeline `Trellis2ImageTo3DPipeline` de la libreria `trellis2` con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: ~3 s a 512³, ~17 s a 1024³ y ~60 s a 1536³ en H100, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Representacion | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS.2-4B | 4B | O-Voxel + flow matching transformer | 512³ a 1536³ | MIT | Hugging Face (supermanai6666/TRELLIS.2-4B), repo GitHub |
| Modelos basados en SDF/Flexicubes (mencionados en la model card) | no disponible | Campos implicidos | no disponible | no disponible | no disponible |

La model card contrasta TRELLIS.2 con metodos previos basados en SDF y Flexicubes, a los que atribuye dificultades con superficies abiertas y geometria no-manifold, pero no incluye una comparativa cuantitativa ni nombra modelos concretos de su misma categoria de tamano. No hay datos suficientes para elaborar una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- Artefactos geometricos: las mallas generadas en crudo pueden contener pequenos huecos o discontinuidades topologicas. Para aplicaciones que requieran geometria estanca (por ejemplo, impresion 3D) es necesario aplicar los scripts de postprocesado, como relleno de huecos.
- Modelo base sin alineacion: TRELLIS.2-4B es un modelo preentrenado y no ha sido alineado con preferencias humanas (ni RLHF) ni ajustado a estandares esteticos concretos; el estilo de salida refleja la distribucion de los datos de entrenamiento.
- Idiomas: la model card declara solo ingles; no hay indicacion de soporte multilingue para las instrucciones o referencias textuales.
- Licencia MIT: permisiva y permite uso comercial, con la obligacion de conservar el aviso de copyright y la licencia; no se indican restricciones adicionales en la informacion disponible.
- Entorno de ejecucion: probado solo en Linux; el requisito de 24 GB de memoria limita su uso a GPUs profesionales o de gama alta.
- Estado del paquete en Hugging Face: el repositorio supermanai6666/TRELLIS.2-4B registra cero descargas y cero likes en el momento de la consulta y fue creado y actualizado el mismo dia; el ejemplo de codigo de la model card carga los pesos desde otro identificador (`microsoft/TRELLIS.2-4B`), por lo que conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- Alucinacion y sesgos: la model card no describe riesgos de sesgo ni alucinacion especificos para la tarea de imagen a 3D.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/supermanai6666/TRELLIS.2-4B
- Paper (arXiv): https://arxiv.org/abs/2512.14692
- Repositorio GitHub: https://github.com/microsoft/TRELLIS.2
- Pagina de proyecto: https://microsoft.github.io/TRELLIS.2
- CUDA Toolkit: https://developer.nvidia.com/cuda-toolkit-archive
- Miniconda: https://docs.anaconda.com/miniconda/install/#quick-command-line-install
