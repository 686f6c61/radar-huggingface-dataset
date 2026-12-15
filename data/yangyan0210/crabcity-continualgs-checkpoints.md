# yangyan0210/CrabCity-ContinualGS-Checkpoints

## Resumen

CrabCity-ContinualGS-Checkpoints es una coleccion de 12 checkpoints preentrenados de 3D Gaussian Splatting (3DGS) orientados a mapeo aereo continuo con drones (UAV) y nubes de puntos LiDAR aerotransportado. Lo desarrolla yangyan0210 y se publica bajo licencia MIT junto con el framework de codigo PyTorch/CUDA y el benchmark de 6 escenas denominado CrabCity. No es un modelo de lenguaje: es un conjunto de modelos de representacion 3D implicita (primitivas gaussianas) que permiten reconstruir y actualizar ciudades a escala metrica.

El problema que resuelve es el conflicto entre estabilidad y plasticidad al actualizar modelos 3DGS de escala urbana (16M-39M primitivas) cuando llegan nuevos vuelos UAV asincronos. La propuesta combina modulacion bilateral de profundidad 4D, una red MLP de plasticidad basada en informacion de Fisher de 5 dimensiones (1.291 parametros) y consolidacion de apariencia crono-solar sobre voxeles de superficie de 2,5 m y 0,35 m. Todo ello dentro de un presupuesto de actualizacion incremental de 30.000 exposiciones, aproximadamente el 5% del tiempo de reentrenamiento conjunto, ejecutable en una unica GPU RTX 4090 de 24 GB.

Es relevante ahora porque el benchmark CrabCity (9.674 imagenes UAV calibradas, 209,8 millones de puntos LiDAR de referencia) y los checkpoints asociados abren la puerta a evaluar tecnicas de aprendizaje continuo en reconstruccion 3D a gran escala, un area con escasez de datos publicos y protocolos reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D Gaussian Splatting (3DGS) con modulos de aprendizaje continuo (modulacion bilateral 4D, MLP Fisher NSP-Net de 1.291 parametros, consolidacion crono-solar sobre voxeles) |
| Parametros totales | 16M-39M primitivas gaussianas por escena (no son parametros de red neuronal en el sentido habitual) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de actualizacion de 30.000 exposiciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (no se especifica formato adicional; el dataset asociado usa `.ply` para LiDAR y estructuras RGB+SfM) |

## Arquitectura y entrenamiento

El sistema se basa en 3D Gaussian Splatting, una representacion explicita de escenas mediante primitivas gaussianas 3D con atributos intrinsecos (posicion, covarianza, opacidad, color). Sobre esa base, el framework introduce tres componentes: (1) modulacion bilateral de profundidad sobre una variedad 4D `[x, y, inv_depth, luma]` ponderada por ocupacion, con un kernel Triton que consulta la deficiencia Beer-Lambert por rayo para sembrar zonas sub-reconstruidas; (2) una red MLP compacta de 1.291 parametros, Fisher NSP-Net, que recibe cinco caracteristicas derivadas de atributos gaussianos y precisiones de Fisher entre sesiones y modula los pasos de actualizacion de centro y covarianza, con lambda de estabilidad por defecto de 0,80; (3) consolidacion de apariencia crono-solar sobre voxeles de superficie de 2,5 m y 0,35 m, resuelta mediante Majorization-Minimization de Jensen en forma cerrada y purificacion de albedo base compartido.

El entrenamiento se organiza en dos fases por escena: un modelo base "Initial 100k" (iteracion 99997) entrenado solo con datos de la fase BASE, y un modelo "Updated 30k" obtenido tras una actualizacion incremental de 30.000 exposiciones con vistas de la fase UPDATE. No se dispone de informacion detallada sobre el dataset de entrenamiento mas alla de las 6 escenas del benchmark CrabCity (9.674 imagenes UAV a resolucion 1320x989, co-registradas con LiDAR aerotransportado). No se indica si hubo RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Reconstruccion 3D de entornos urbanos a escala metrica a partir de imagenes UAV oblicuas y nadir.
- Renderizado en tiempo real de escenas 3DGS con calidad fotometrica.
- Actualizacion incremental de modelos 3DGS existentes con nuevas sorties UAV sin reentrenamiento conjunto.
- Manejo de cambios de iluminacion, sombras proyectadas y exposiciones variables entre vuelos mediante consolidacion crono-solar.
- Extraccion de malla TSDF a partir del modelo 3DGS actualizado.
- Registro metrico contra nubes de puntos LiDAR aerotransportado (transformacion identidad `T = I`).
- Escalado a escenas de 16M-39M primitivas gaussianas.
- No soporta generacion de texto, codigo, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Actualizacion periodica de gemelos digitales urbanos: el modelo permite incorporar nuevas sorties UAV sobre una ciudad ya reconstruida sin reentrenar desde cero, gracias al presupuesto de 30.000 exposiciones y a la modulacion de plasticidad Fisher NSP-Net.
- Inspeccion de infraestructura critica: comparar el checkpoint "Initial 100k" con el "Updated 30k" de una misma escena para detectar cambios estructurales (edificios nuevos, zonas modificadas) usando la malla TSDF extraida.
- Planificacion de vuelos UAV: utilizar los modelos 3DGS metricos como referencia para evaluar cobertura y zonas sub-reconstruidas (deficiencia Beer-Lambert) antes de lanzar una nueva mision.
- Investigacion en aprendizaje continuo 3D: el benchmark CrabCity con 6 escenas y 12 checkpoints permite reproducir experimentos de estabilidad-plasticidad en reconstruccion 3D a gran escala.
- Monitorizacion ambiental y forestal: las escenas Forest y Wetland Park sirven para estudiar cambios de vegetacion entre vuelos con iluminacion variable, aprovechando la consolidacion crono-solar.
- Renderizado interactivo para visualizacion arquitectonica: los checkpoints actualizados permiten generar vistas en tiempo real de escenas urbanas con calidad fotometrica, utiles en presentaciones y analisis de visibilidad.
- Generacion de datos sinteticos para percepcion aerea: renderizar vistas noveles desde los modelos 3DGS para aumentar datasets de deteccion o segmentacion en imagenes UAV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras operativas (presupuesto de 30.000 exposiciones, ~5% del tiempo de reentrenamiento conjunto, ~40 ms/vista para la modulacion bilateral, GPU RTX 4090 de 24 GB) pero no incluye tablas comparativas de metricas como PSNR, SSIM, LPIPS o error geometrico frente a metodos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card indica que la actualizacion incremental cabe en una unica GPU RTX 4090 de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) como referencia del autor; para escenas de 16M-39M primitivas se recomienda al menos 24 GB de VRAM.
- Cabe en GPU consumer: si, en RTX 4090 segun la model card; no se especifica comportamiento en GPUs de menor VRAM.
- Opciones de despliegue: framework PyTorch/CUDA propio (repositorio GitHub del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a 3DGS).
- Latencia y throughput: ~40 ms por vista en la etapa de modulacion bilateral 4D; no se indican cifras de FPS de renderizado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / escala | Contexto / actualizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrabCity-ContinualGS | 3DGS con aprendizaje continuo | 16M-39M primitivas | 30.000 exposiciones por actualizacion | MIT | Checkpoints y dataset en Hugging Face |
| 3D Gaussian Splatting original | 3DGS estatico | variable segun escena | requiere reentrenamiento completo | no disponible en la informacion | publico |
| NeRF / Instant-NGP | NeRF implicito | variable | requiere reentrenamiento completo | no disponible en la informacion | publico |

No se dispone de datos comparativos de rendimiento entre CrabCity-ContinualGS y estos metodos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (perplejidad, MMLU, etc.).
- Los checkpoints estan asociados a escenas concretas del benchmark CrabCity; su generalizacion a otras ciudades o sensores no esta documentada.
- No se especifican sesgos conocidos ni riesgos de alucinacion en el sentido habitual; en reconstruccion 3D el riesgo equivalente es la generacion de geometria o apariencia inexistente en zonas con poca cobertura, parcialmente mitigado por la deficiencia Beer-Lambert.
- La licencia MIT permite uso comercial, pero el dataset LiDAR y las imagenes UAV asociadas pueden tener restricciones adicionales no detalladas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.
- No se proporcionan pesos en formatos alternativos (GGUF, ONNX) ni herramientas de despliegue estandar.
- La actualizacion incremental asume disponibilidad de tracks SfM dispersos y calibracion de camaras; sin ellos el pipeline no es directamente aplicable.

## Enlaces

- Hugging Face (checkpoints): https://huggingface.co/yangyan0210/CrabCity-ContinualGS-Checkpoints
- Hugging Face (dataset): https://huggingface.co/datasets/yangyan0210/CrabCity-ContinualGS
- Repositorio GitHub: https://github.com/dengyangyan0210/CrabCity-ContinualGS
