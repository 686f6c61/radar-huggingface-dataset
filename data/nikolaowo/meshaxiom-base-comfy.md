# Nikolaowo/MeshAxiom-Base-Comfy

## Resumen

MeshAxiom-Base-Comfy es un paquete de conversiones de pesos del modelo MeshAxiom-Base (desarrollado por AlayaLab) preparadas específicamente para su uso en ComfyUI. Se trata de un modelo de generación 3D a partir de una imagen (pipeline `image-to-3d`) que produce geometría mediante dos etapas diferenciadas: una etapa de vértices y otra de topología, más un VAE de topología. La relevancia de este repositorio concreto radica en que ofrece los checkpoints en formatos directamente consumibles por el nodo personalizado ComfyUI-MeshAxiom-Base, incluyendo variantes cuantizadas en int8 con rotación Hadamard (ConvRot) pensadas para tarjetas gráficas de 16 GB.

El paquete incluye cinco ficheros safetensors: dos checkpoints en bf16 (vértices de 7,15 GB y topología de 4,72 GB), dos variantes int8_convrot (5,11 GB y 2,37 GB respectivamente) y un VAE de topología de 0,45 GB en fp32. No se trata de un modelo de lenguaje, sino de un modelo de difusión para geometría 3D, por lo que las métricas habituales de benchmarks de texto (MMLU, HumanEval) no aplican. La información disponible no detalla el número de parámetros ni la arquitectura interna más allá de las referencias al paper arXiv:2611.36484.

La licencia es un punto crítico: los pesos upstream no tienen una licencia pública emitida por sus autores, y los checkpoints embeben 415 tensores congelados del backbone DINOv3 de Meta, sujeto a la DINOv3 License. El código, en cambio, es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion 3D (etapas de vertices y topologia); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica, modelo de difusion 3D) |
| Tipos de cuantizacion | bf16, int8_convrot (int8 tensorwise con rotacion Hadamard ConvRot, tamano de grupo = mayor divisor potencia de cuatro de K, tope 256) |
| Idiomas soportados | no disponible |
| Licencia | other (pesos upstream sin licencia publica; DINOv3 License para tensores embebidos; codigo Apache-2.0) |
| Formato de pesos | safetensors (bf16 e int8_convrot) |

## Arquitectura y entrenamiento

La informacion disponible indica que MeshAxiom-Base es un modelo de difusion para generacion 3D con dos ramas o etapas: una dedicada a la prediccion de vertices y otra a la topologia, complementadas por un VAE de topologia. Los checkpoints originales son ficheros `.pt` con pesos EMA (exponential moving average): la etapa de vertices corresponde a un EMA de 250K pasos, la de topologia a 11K y el VAE de topologia a 30K. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en generacion 3D).

Un detalle tecnico relevante es que tanto la etapa de vertices como la de topologia embeben 415 tensores congelados del backbone DINOv3, que actua como torre de condicionamiento visual. En las conversiones bf16, el bloque `net.dit` se convierte a bf16 mientras que la torre de condicionamiento y DINOv3 permanecen en fp32. Las variantes int8_convrot aplican cuantizacion int8 tensorwise con rotacion Hadamard ConvRot sobre las capas lineales cuyo K sea divisible por 4; el resto permanece en bf16. La conversion se valido con `load_state_dict` estricto sobre el stack objetivo y comparacion A/B frente a los ficheros bf16 en una tarjeta de 16 GB.

## Capacidades

- Generacion de mallas 3D a partir de una imagen de entrada (pipeline image-to-3d).
- Prediccion separada de geometria de vertices y de topologia de la malla.
- Integracion nativa con ComfyUI mediante el nodo personalizado ComfyUI-MeshAxiom-Base.
- Ejecucion en tarjetas de 16 GB mediante las variantes int8_convrot.
- Workflows de ejemplo incluidos con el nodo personalizado.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision general ni audio.

## Casos de uso

- Prototipado rapido de assets 3D en pipelines de ComfyUI: un artista puede introducir una imagen de referencia y obtener una malla con topologia generada, usando los workflows de ejemplo del nodo para iterar sobre el resultado sin salir del entorno.
- Evaluacion de investigacion en generacion 3D: los checkpoints bf16 permiten reproducir el comportamiento del modelo original en un entorno ComfyUI, util para comparar con otros metodos de image-to-3d.
- Despliegue en estaciones de trabajo con GPU de 16 GB: las variantes int8_convrot reducen el peso de 11,87 GB (bf16) a 7,48 GB, permitiendo cargar el modelo completo en tarjetas como RTX 4080 o 4090 con margen para el resto del pipeline.
- Generacion de geometria para videojuegos y visualizacion: a partir de una imagen conceptual se obtiene una malla base que puede retocarse en Blender u otro DCC antes de su uso final.
- Previsualizacion de productos en comercio electronico: convertir fotos de producto en representaciones 3D basicas para vistas interactivas, siempre que la licencia de uso lo permita.
- Docencia y formacion en generacion 3D: el nodo de ComfyUI expone el pipeline de forma visual, lo que facilita explicar las etapas de vertices, topologia y VAE en un aula o taller.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: las variantes int8_convrot estan disenadas para caber en tarjetas de 16 GB (peso combinado de 7,48 GB mas el VAE de 0,45 GB y el resto del pipeline). Las bf16 (11,87 GB de pesos mas VAE) requieren aproximadamente 10 GB libres para las etapas de geometria segun la model card.
- GPU recomendadas: RTX 4080, RTX 4090 o superiores para las variantes int8_convrot; para bf16 se recomienda al menos una GPU con 16 GB o mas, como RTX 4090, A5000, A6000, A100 o H100.
- Cabe en GPU de consumo: si, en RTX 4080/4090 con las variantes int8_convrot.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-MeshAxiom-Base (unico modo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion 3D.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a las variantes internas del propio paquete:

| Variante | Tamano | Precision | Uso previsto |
|---|---|---|---|
| vertex_bf16 | 7,15 GB | bf16 (torre de condicionamiento y DINOv3 en fp32) | GPUs con ~10 GB libres |
| topology_bf16 | 4,72 GB | bf16 completo | GPUs con ~10 GB libres |
| vertex_int8_convrot | 5,11 GB | int8 ConvRot, lineales con K no divisible por 4 en bf16 | GPUs de 16 GB |
| topology_int8_convrot | 2,37 GB | int8 ConvRot | GPUs de 16 GB |
| vae | 0,45 GB | fp32 | Comun a todas las variantes |

## Limitaciones y advertencias

- Licencia: los pesos upstream de MeshAxiom-Base no tienen una licencia publica emitida por sus autores; estas conversiones se destinan a evaluacion personal y de investigacion bajo los terminos upstream y no otorgan derechos adicionales.
- Los checkpoints embeben 415 tensores congelados de DINOv3 de Meta, sujetos a la DINOv3 License, cuya seccion 1.b.i exige distribuir una copia del acuerdo junto con los materiales o derivados (incluida en `external/dinov3/LICENSE.md`).
- El codigo, incluidos los scripts de conversion, es Apache-2.0, pero eso no se extiende a los pesos.
- Riesgo de alucinacion geometrica: como modelo generativo 3D, puede producir mallas con topologia defectuosa, agujeros o artefactos; no se documentan tasas de exito ni metricas de calidad.
- Dependencia estricta del nodo ComfyUI-MeshAxiom-Base y de la version de ComfyUI compatible; no se documentan alternativas de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se dispone de informacion sobre sesgos, idiomas ni evaluaciones de robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nikolaowo/MeshAxiom-Base-Comfy
- Modelo base upstream: https://huggingface.co/AlayaLab/MeshAxiom-Base
- Paper: https://arxiv.org/abs/2611.36484
- Codigo: https://github.com/AlayaLab/MeshAxiom
- Licencia del codigo: https://github.com/AlayaLab/MeshAxiom/blob/main/LICENSE.md
- Terminos de pesos upstream: https://huggingface.co/AlayaLab/MeshAxiom-Base/blob/main/LICENSE.md
- Licencia DINOv3: https://huggingface.co/AlayaLab/MeshAxiom-Base/blob/main/external/dinov3/LICENSE.md
