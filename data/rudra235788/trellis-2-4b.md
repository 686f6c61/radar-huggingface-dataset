# Rudra235788/TRELLIS.2-4B

## Resumen

TRELLIS.2-4B es un modelo generativo de 3D de 4.000 millones de parametros desarrollado por un equipo de investigacion vinculado a Microsoft (repositorio en `microsoft/TRELLIS.2`) para la tarea de imagen-a-3D. A partir de una unica imagen de entrada, genera activos 3D completos: mallas con materiales PBR, incluyendo opacidad y translucidez, con topologias arbitrarias (superficies abiertas, geometria no manifold y estructuras cerradas).

La innovacion central es la representacion **O-Voxel**, una estructura de vóxeles dispersos "sin campos" que codifica geometria y apariencia de forma conjunta, frente a los enfoques previos basados en campos de isosuperficie (SDF, Flexicubes) que pierden detalle en geometrias complejas. El modelo combina un VAE 3D disperso con un transformer de flow-matching de 4B de parametros, y alcanza resoluciones de rejilla de vóxeles de hasta 1536³.

Es relevante ahora porque demuestra que es posible generar activos 3D de alta fidelidad con materiales PBR fisicamente plausibles en tiempos de inferencia bajos: aproximadamente 3 segundos a 512³, 17 segundos a 1024³ y 60 segundos a 1536³ sobre una NVIDIA H100. El modelo se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow-matching con VAE 3D disperso basado en vóxeles (representacion O-Voxel) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | no disponible en la model card; tamaño del repositorio: 16,2 GB |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Entrada | Una unica imagen |
| Salida | Activo 3D (malla con materiales PBR; exportable a GLB) |
| Resolucion de rejilla de vóxeles | 512³ a 1536³ |
| Downsاملampling espacial del VAE | 16x (un activo de 1024³ se codifica en unos 9.600 tokens latentes) |
| Libreria | `trellis2` |
| Pipeline | `image-to-3d` |
| Sistema operativo probado | Linux |
| VRAM minima | 24 GB |

## Arquitectura y entrenamiento

TRELLIS.2-4B es un transformer de flow-matching de 4.000 millones de parametros acoplado a un VAE 3D disperso que opera sobre la representacion O-Voxel. Esta representacion codifica simultaneamente geometria y apariencia en una estructura de vóxeles dispersos, lo que permite manejar topologias arbitrarias (superficies abiertas, geometria no manifold y estructuras completamente cerradas) sin las conversiones con perdida que exigen los enfoques basados en SDF o Flexicubes. La atribucion de apariencia incluye atributos PBR completos, con soporte de opacidad para superficies translucidas.

El VAE aplica un downsاملampling espacial de 16x: un activo de 1024³ se comprime a aproximadamente 9.600 tokens latentes con degradacion perceptual negligible. La conversion bidireccional entre mallas y O-Voxels es directa, sin optimizacion, y tarda de milisegundos a segundos. El modelo tambien soporta generacion de texturas condicionada por forma, es decir, texturizado de mallas 3D con imagenes de referencia.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO. La propia model card indica explicitamente que se trata de un modelo base preentrenado, no alineado con preferencias humanas ni ajustado a estandares esteticos concretos.

## Capacidades

- Generacion de activos 3D a partir de una unica imagen (imagen-a-3D).
- Reconstruccion de geometria con topologia arbitraria: superficies abiertas, geometria no manifold y estructuras cerradas.
- Generacion de materiales PBR completos, incluida opacidad y translucidez.
- Generacion de texturas condicionada por forma (texturizado de mallas 3D con imagenes de referencia).
- Salida en malla exportable a GLB, con postprocesado configurable (decimacion, remallado, tamano de textura, extension WebP).
- Generacion a alta resolucion, hasta 1536³ de rejilla de vóxeles.
- Conversion bidireccional rapida entre mallas y O-Voxels.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Idioma: la model card solo declara ingles como idioma; no se documentan capacidades multilingues.

## Casos de uso

- **Creacion de activos para videojuegos y motores 3D**: a partir de una imagen conceptual (un objeto, un prop o una pieza de escenario) se genera una malla con materiales PBR y se exporta a GLB, lista para importar en motores como Unity o Unreal. La resolucion de hasta 1536³ permite detalle fino en primeros planos.
- **Comercio electronico y visualizacion de producto**: generar un modelo 3D texturizado desde una fotografia de producto para ofrecer vistas interactivas en 3D de la ficha, reduciendo el coste de modelado manual. El soporte de PBR y translucidez es util para materiales como vidrio, plasticos o liquidos.
- **Impresion 3D y prototipado**: reconstruccion de piezas desde imagenes para evaluar volumen y silueta antes del modelado CAD. La model card advierte de que las mallas crudas pueden tener pequenos agujeros y aporta scripts de postprocesado de relleno de huecos para aplicaciones que exigian geometria estanca.
- **Diseno de interiores y arquitectura**: generacion rapida de mobiliario y elementos decorativos a partir de imagenes de catalogo o referencias, con materiales PBR para renderizado fisicamente correcto en visualizaciones.
- **Creacion de contenido para AR y VR**: generacion de activos ligeros (el pipeline permite decimacion a un objetivo de 1.000.000 de caras y texturas ajustables) para experiencias de realidad aumentada en dispositivos con presupuesto grafico limitado.
- **Investigacion en generacion 3D**: uso como modelo base para experimentos de flow-matching en 3D, estudio de representaciones de vóxeles dispersos o fine-tuning sobre dominios concretos, dado que se publica bajo licencia MIT y con codigo de referencia.
- **Catalogos y repositorios de activos**: generacion por lotes de mallas texturizadas a partir de bancos de imagenes; con un tiempo de inferencia de unos 17 segundos a 1024³ en H100, un proceso batch puede producir miles de activos al dia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa proporcionada es la velocidad de inferencia sobre NVIDIA H100:

| Resolucion de rejilla | Tiempo de inferencia |
|---|---|
| 512³ | ~3 segundos |
| 1024³ | ~17 segundos |
| 1536³ | ~60 segundos |

## Requisitos de hardware

- **VRAM estimada**: la model card exige un minimo de 24 GB de memoria de GPU para inferencia. No se detalla el consumo por cuantizacion, ya que no se publican tipos de cuantizacion soportados.
- **GPU verificadas**: NVIDIA A100 y NVIDIA H100 son las tarjetas en las que el codigo ha sido validado.
- **GPU de consumo**: no caben en GPUs de consumo con 16 GB o menos segun el requisito de 24 GB; tarjetas como la RTX 4090 (24 GB) cumplen el minimo nominal, aunque no se han publicado pruebas especificas. No hay datos para GPUs con menos memoria.
- **Sistemas operativos**: unicamente Linux; el modelo ha sido probado solo en esta plataforma.
- **Software**: CUDA Toolkit (version recomendada 12.4) para compilar ciertos paquetes, Python 3.8 o superior, Conda recomendado para la gestion de dependencias. La variable `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` puede reducir el consumo de memoria.
- **Opciones de despliegue**: la model card proporciona un pipeline Python con `trellis2` (`Trellis2ImageTo3DPipeline`), el modulo `o_voxel` para postprocesado y exportacion a GLB, y utilidades de renderizado con mapas de entorno EXR. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput**: aproximadamente 3 s a 512³, 17 s a 1024³ y 60 s a 1536³ sobre H100. No se publican datos de throughput por lote.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de imagen-a-3D (parametros, contexto o benchmarks). La unica comparacion que hace la propia model card es cualitativa, frente a metodos previos basados en campos de isosuperficie (SDF, Flexicubes) que presentan problemas con superficies abiertas y geometria no manifold. No hay tabla comparativa con cifras.

## Limitaciones y advertencias

- **Artefactos geometricos**: las mallas crudas generadas pueden contener pequenos agujeros o discontinuidades topologicas menores. Para aplicaciones que exigen geometria estanca (como impresion 3D) la model card recomienda usar los scripts de postprocesado de relleno de huecos.
- **Sin alineacion con preferencias humanas**: TRELLIS.2-4B es un modelo base preentrenado, no alineado mediante RLHF ni ajustado a estandares esteticos; los resultados reflejan la distribucion de los datos de entrenamiento y pueden variar de estilo, por lo que puede ser necesario experimentar con las imagenes de entrada.
- **Riesgo de alucinacion geometrica**: al ser un modelo generativo, la geometria inferida a partir de una sola imagen puede no corresponder a las partes no visibles del objeto real; no se documenta este riesgo de forma explicita en la model card, pero es inherente a la tarea imagen-a-3D.
- **Limitacion de plataforma**: probado unicamente en Linux; no se documenta compatibilidad con Windows o macOS.
- **Licencia MIT**: permite uso comercial y modificacion, con la obligacion de mantener el aviso de copyright y la licencia. No se indican restricciones adicionales de uso.
- **Idioma**: la model card solo declara ingles; la salida es 3D, no texto, por lo que la implicacion practica de esta etiqueta es limitada.
- **Dependencias fragiles**: requiere CUDA Toolkit (recomendado 12.4) para compilar paquetes y el modulo `o_voxel` para exportacion; el pipeline depende de `nvdiffrast`, con limitacion de caras (el ejemplo simplifica la malla a 16.777.216 caras).
- **Sin cuantizacion publicada**: el requisito de 24 GB de VRAM no tiene alternativa documentada en cuantizacion, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Rudra235788/TRELLIS.2-4B
- Espejo oficial de pesos (referenciado en el codigo): `microsoft/TRELLIS.2-4B` en Hugging Face
- Paper (arXiv): https://arxiv.org/abs/2512.14692
- Repositorio GitHub: https://github.com/microsoft/TRELLIS.2
- Pagina del proyecto: https://microsoft.github.io/TRELLIS.2
- Benchmark de curso IA para desarrolladores: [roadmap](https://roadmap.sh/ai)
