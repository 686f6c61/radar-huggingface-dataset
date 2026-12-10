# Viviannnyang/doodles-come-to-life

## Resumen

Doodles Come to Life es un proyecto de investigacion academica, no un modelo entrenado de forma nativa. Lo firman Weiyang Huang y Baicheng Wu en el marco de la asignatura EE P 596 de la Universidad de Washington (otono de 2026), y su aportacion es un pipeline experimental que convierte garabatos de Quick, Draw! en fotografias realistas usando Stable Diffusion 1.5 como generador base, condicionado mediante un ControlNet de tipo scribble o un T2I-Adapter de tipo sketch.

El repositorio no entrena ninguna red: reutiliza checkpoints publicos preentrenados y se centra en medir dos propiedades de las imagenes generadas, la fidelidad al trazo original (faithfulness) y la plausibilidad visual (plausibility). Para ello procesa 3.000 garabatos de 30 clases de COCO, genera salidas a multiples intensidades de condicionamiento y las compara con una linea base clasica de recuperacion y deformacion (retrieve-and-warp).

Su relevancia es metodologica: ofrece un banco de evaluacion reproducible, con scripts para preparacion de datos, generacion, puntuacion con CLIP y detectores, calibracion de intensidades y analisis estadistico, orientado a quien investigue control espacial en difusion. No es un modelo listo para produccion ni una libreria de inferencia, sino codigo de experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion: Stable Diffusion 1.5 (UNet latente) + ControlNet v1.1 scribble o T2I-Adapter sketch v2 como condicionadores |
| Parametros totales | No disponible (no se entrena red propia; depende de los checkpoints referenciados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en ingles en los experimentos descritos) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se distribuyen pesos; se referencian checkpoints en formato de difusion de Hugging Face) |

## Arquitectura y entrenamiento

El sistema es un pipeline de difusion texto-a-imagen basado en Stable Diffusion 1.5, con el UNet latente estandar y un codificador de texto CLIP. Sobre esa base se anaden dos mecanismos de control espacial alternativos: ControlNet v1.1 scribble, que inyecta el mapa de trazos como condicionamiento adicional en capas del UNet, y T2I-Adapter sketch v2, que actua como adaptador ligero que modula las features del UNet sin duplicar el codificador. El texto de la model card no detalla la composicion interna de cada uno mas alla de su naturaleza de condicionadores.

No hay entrenamiento ni ajuste fino: todos los modelos son checkpoints publicos preentrenados (Stable Diffusion 1.5, ControlNet scribble, T2I-Adapter sketch, CLIP ViT-L/14, Faster R-CNN v2 de torchvision). La innovacion del trabajo esta en la evaluacion: se generan salidas a varias intensidades de condicionamiento (ControlNet 0,4 / 0,7 / 1,0 / 1,3; T2I-Adapter de 0,2 a 1,0) con dos semillas, se comparan contra referencias sin condicionar (40 por clase) y contra una linea base de recuperacion y warp con thin-plate splines, y se puntuan con una metrica de fidelidad de bordes gruesos y una de plausibilidad CLIP calibrada por clase. Tambien se calculan embeddings CLIP para tipicidad y KID.

## Capacidades

- Generacion de imagen a partir de un garabato o sketch, condicionada por ControlNet scribble o T2I-Adapter sketch sobre Stable Diffusion 1.5.
- Control de la intensidad de condicionamiento para explorar el equilibrio entre fidelidad al trazo y realismo fotografico.
- Evaluacion cuantitativa de fidelidad de bordes y plausibilidad visual con CLIP y detectores de objetos.
- Comparacion con linea base clasica de recuperacion en COCO y deformacion con thin-plate splines.
- Calculo de metricas de distribucion (KID) y de tipicidad mediante embeddings CLIP.
- Ejecucion por lotes en cluster Slurm con scripts parametrizables por clase.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un proyecto de generacion de imagen.

## Casos de uso

- Investigacion en control espacial de modelos de difusion: el pipeline permite reproducir experimentos de condicionamiento por sketch y comparar ControlNet frente a T2I-Adapter con las mismas semillas y garabatos.
- Evaluacion de metricas de fidelidad y plausibilidad: util para validar si una metrica de bordes o una puntuacion CLIP calibrada por clase discrimina bien entre intensidades de condicionamiento.
- Prototipado de herramientas de dibujo asistido: el codigo de generacion puede adaptarse para convertir bocetos de usuario en imagenes, aunque sin interfaz ni servicio listo.
- Docencia y trabajos fin de asignatura: el repositorio sirve como plantilla de proyecto completo con preparacion de datos, generacion, puntuacion y figuras.
- Benchmarking de lineas base: la comparacion con retrieve-and-warp es reutilizable para contrastar metodos generativos frente a metodos de recuperacion.
- Analisis de sensibilidad a hiperparametros: los scripts de calibracion y ablaciones permiten estudiar como varia la calidad con la fuerza de condicionamiento y la semilla.
- Experimentacion en cluster: los ficheros Slurm permiten lanzar barridos por clase en entornos HPC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el diseno experimental y las metricas empleadas (fidelidad de bordes gruesos, plausibilidad CLIP calibrada, KID), pero no incluye tablas de resultados numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por la base Stable Diffusion 1.5 mas un condicionador, se situa tipicamente en el rango de 8-16 GB en precision completa, aunque el autor no lo especifica.
- GPU recomendadas: no disponibles en la informacion; el repositorio incluye un script para particiones GPU de Slurm, sin modelos concretos.
- Cabe en GPU de consumo: no confirmado por el autor; la base SD 1.5 sugiere que si en tarjetas con suficiente VRAM, pero es una inferencia no verificada.
- Opciones de despliegue: no se describen integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a difusion); el despliegue previsto es ejecucion directa de scripts Python y trabajos Slurm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Base | Entrenamiento propio | Licencia | Enfoque |
|---|---|---|---|---|---|
| Doodles Come to Life | Pipeline de evaluacion | SD 1.5 + ControlNet / T2I-Adapter | No | MIT | Fidelidad y plausibilidad en sketch-to-image |
| ControlNet (lllyasviel) | Modelo condicionador | SD 1.5 | Si | No disponible en esta ficha | Control espacial por scribble, edges, pose, etc. |
| T2I-Adapter (TencentARC) | Modelo adaptador | SD 1.5 | Si | No disponible en esta ficha | Control ligero por sketch, depth, etc. |
| Stable Diffusion 1.5 | Modelo generativo base | — | Si | No disponible en esta ficha | Texto-a-imagen sin control espacial |

La comparativa es estructural: Doodles Come to Life no compite como modelo, sino que orquesta y evalua los otros tres. No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado ni un servicio: es codigo de investigacion con dependencias externas (Quick, Draw!, COCO, checkpoints de terceros) que hay que descargar por separado.
- Los pesos no se distribuyen en el repositorio; la licencia MIT cubre el codigo, pero el uso de los checkpoints subyacentes queda sujeto a sus propias licencias.
- Ambito limitado a 30 clases de COCO y a garabatos de Quick, Draw!; no se ha validado en otros dominios ni estilos de dibujo.
- Las metricas de plausibilidad se basan en CLIP y en un detector Faster R-CNN, con los sesgos y errores propios de esos modelos.
- No hay datos publicados de sesgos, tasas de alucinacion visual ni evaluaciones multilingues.
- Sin garantias de reproducibilidad completa: depende de versiones de librerias, semillas y hardware no fijados en la model card.
- Proyecto academico de 2026 con cero descargas y cero likes en el momento de la consulta; sin mantenimiento garantizado.
- No apto para produccion sin trabajo adicional de empaquetado, interfaz y control de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Viviannnyang/doodles-come-to-life
- Quick, Draw! dataset: https://github.com/googlecreativelab/quickdraw-dataset
- COCO dataset: https://cocodataset.org
- Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- ControlNet v1.1 scribble: https://huggingface.co/lllyasviel/control_v11p_sd15_scribble
- T2I-Adapter sketch v2: https://huggingface.co/TencentARC/t2iadapter_sketch_sd15v2
- CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
