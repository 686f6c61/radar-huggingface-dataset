# Syninresearch/TRELLIS.2-4B

## Resumen

TRELLIS.2-4B es un modelo generativo de imagen a 3D desarrollado por un equipo de investigacion vinculado a Microsoft (repositorio microsoft/TRELLIS.2 y paper arXiv:2512.14692), distribuido en el espacio de Syninresearch. Se trata de un transformer de flow-matching de 4.000 millones de parametros que genera activos 3D completos —malla con materiales PBR, incluida transparencia— a partir de una unica imagen de entrada.

Su principal aportacion tecnica es la representacion O-Voxel, una estructura de voxeles dispersos "field-free" que codifica geometria y apariencia de forma conjunta. A diferencia de enfoques basados en campos de isosuperficie como SDF o Flexicubes, O-Voxel soporta topologias arbitrarias: superficies abiertas, geometria no manifold y estructuras completamente cerradas, sin conversiones con perdida. Ademas, un VAE 3D disperso con submuestreo espacial de 16x comprime un activo de 1024³ en aproximadamente 9.600 tokens latentes con degradacion perceptual minima.

Es relevante ahora porque permite generacion 3D de alta fidelidad hasta resolucion 1536³ con tiempos de inferencia muy bajos en H100 (unos 3 segundos a 512³, 17 segundos a 1024³ y 60 segundos a 1536³), bajo licencia MIT. El modelo es un foundation model preentrenado sin alineamiento con preferencias humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching transformer con VAE 3D disperso basado en O-Voxel (voxeles dispersos) |
| Parametros totales | 4.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (etiqueta de idioma: en) |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria trellis2; exportacion de salida a GLB) |

## Arquitectura y entrenamiento

TRELLIS.2 combina un transformer de flow-matching de 4.000 millones de parametros con un VAE 3D disperso. La representacion O-Voxel (omni-voxel) almacena de forma conjunta geometria y atributos de apariencia (atributos PBR, incluida la opacidad para superficies translucidas), alineados espacialmente. El VAE aplica un submuestreo espacial de 16x: un activo a 1024³ se codifica en torno a 9.600 tokens latentes. La conversion bidireccional entre mallas y O-Voxels es instantanea y sin optimizacion, en un rango de milisegundos a segundos.

El modelo esta entrenado para generar activos completamente texturizados hasta 1536³ de resolucion de rejilla de voxeles. Tambien soporta generacion de texturas condicionada por forma para mallas 3D de entrada junto con imagenes de referencia. Segun la model card, TRELLIS.2-4B es un modelo base preentrenado que no ha sido alineado con preferencias humanas (no se menciona RLHF ni DPO) ni ajustado a estandares esteticos concretos. El numero de tokens de entrenamiento y la composicion del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de imagen a 3D: produce mallas con materiales PBR a partir de una unica imagen.
- Topologia arbitraria: maneja superficies abiertas, geometria no manifold y estructuras cerradas sin conversion con perdida.
- Apariencia rica: captura atributos PBR alineados con la geometria, incluida transparencia y translucidez.
- Alta resolucion: generacion texturizada hasta 1536³ de rejilla de voxeles.
- Generacion de texturas condicionada por forma: texturiza mallas 3D de entrada con imagenes de referencia.
- Conversion rapida malla-O-Voxel en ambos sentidos, sin optimizacion.
- Exportacion a GLB con postprocesado (decimacion, remeshing, tamano de textura configurable).
- No se mencionan capacidades de tool calling, agentes, razonamiento multilingue ni vision conversacional; es un modelo especializado en generacion 3D.

## Casos de uso

- Prototipado de activos para videojuegos: generar mallas texturizadas con PBR a partir de concept art o renders de referencia en segundos, acelerando la produccion de props y objetos de escena.
- Comercio electronico y visualizacion de producto: convertir fotografias de producto en modelos 3D exportables a GLB para visores web, con soporte de materiales translucidos para vidrio o plasticos.
- Tuberias de impresion 3D: generar geometria a partir de imagenes y aplicar los scripts de postprocesado de relleno de huecos para obtener mallas estancas.
- Diseno industrial y CAD conceptual: explorar variantes de forma con topologias complejas (superficies abiertas, geometria no manifold) que los metodos basados en SDF no representan bien.
- Texturizado de mallas existentes: usar la generacion condicionada por forma para aplicar texturas PBR coherentes a mallas 3D con imagenes de referencia.
- Creacion de contenido para AR/VR: producir activos 3D optimizados (decimacion a un millon de caras, texturas de 4096) listos para motores en tiempo real.
- Investigacion en generacion 3D: modelo base MIT para fine-tuning y experimentacion con latentes estructurados O-Voxel.

## Benchmarks y rendimiento

La model card no incluye tablas de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros). Solo se publican tiempos de inferencia en NVIDIA H100:

| Resolucion | Tiempo |
|---|---|
| 512³ | ~3 segundos |
| 1024³ | ~17 segundos |
| 1536³ | ~60 segundos |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: se requiere una GPU NVIDIA con al menos 24 GB de memoria.
- GPUs verificadas: NVIDIA A100 y H100.
- Consumer GPU: no confirmado; el minimo de 24 GB encaja con RTX 3090/4090 (24 GB), aunque la model card solo cita A100 y H100 como verificadas.
- Sistema operativo: solo Linux (probado).
- Software: CUDA Toolkit 12.4 recomendado, Python 3.8 o superior, Conda recomendado; variable `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` para ahorrar memoria GPU.
- Despliegue: pipeline Python de la libreria `trellis2` (`Trellis2ImageTo3DPipeline`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~3 s (512³), ~17 s (1024³), ~60 s (1536³) en H100. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada; la model card no incluye comparativas cuantitativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS.2-4B | 4.000 millones | no disponible | ~3/17/60 s en H100 (512³/1024³/1536³) | MIT | Hugging Face, GitHub microsoft/TRELLIS.2 |
| Alternativas de imagen a 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefactos geometricos: las mallas generadas pueden contener pequenos huecos o discontinuidades topologicas; para geometria estanca (impresion 3D) hay que aplicar los scripts de relleno de huecos incluidos.
- Sin alineamiento: modelo base preentrenado sin RLHF ni ajuste estetico; los estilos varian segun la distribucion del dataset y puede requerir experimentar con las entradas.
- Idiomas: etiqueta de idioma en ingles; no se documenta soporte multilingue.
- Hardware: minimo 24 GB de VRAM y solo Linux probado.
- Licencia MIT: permisiva para uso comercial, sin restricciones documentadas adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el autor en Hugging Face es Syninresearch, mientras que el codigo y el paper apuntan a Microsoft.
- Riesgo de alucinacion: no aplica en el sentido de texto; no obstante, la fidelidad geometrica respecto a la imagen de entrada no esta cuantificada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Syninresearch/TRELLIS.2-4B
- Paper: https://arxiv.org/abs/2512.14692
- Repositorio GitHub: https://github.com/microsoft/TRELLIS.2
- Pagina del proyecto: https://microsoft.github.io/TRELLIS.2
- CUDA Toolkit: https://developer.nvidia.com/cuda-toolkit-archive
- Conda/Minconda: https://docs.anaconda.com/miniconda/install/#quick-command-line-install
