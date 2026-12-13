# SpatialHub/sam-onnx

## Resumen

SAM ONNX es una distribucion en formato ONNX del modelo Segment Anything (SAM), un modelo fundacional de segmentacion de imagenes desarrollado originalmente por Meta AI y publicado en el paper arXiv:2304.02643. Este repositorio, mantenido por SpatialHub, no introduce pesos nuevos: empaqueta los pesos oficiales de SAM convertidos a grafos ONNX y desacoplados en dos componentes independientes, un codificador de imagen y un decodificador de mascaras, lo que permite ejecutar la inferencia sin dependencias de PyTorch.

La relevancia de esta distribucion es practica: el codificador de imagen, que es la parte computacionalmente cara, se ejecuta una sola vez por imagen, mientras que el decodificador ligero puede invocarse repetidamente de forma interactiva con distintos prompts de punto sobre CPU o GPU. Esto habilita flujos de segmentacion interactiva y generacion automatica de mascaras (AMG) en entornos de despliegue donde instalar el stack completo de PyTorch no es deseable, como servicios en contenedores ligeros o aplicaciones de escritorio.

El repositorio ofrece tres variantes de backbone (ViT-Base, ViT-Large y ViT-Huge) en pares de ficheros encoder/decoder. El tamano total del repositorio es de 4,2 GB y la licencia es Apache 2.0, heredada del proyecto original. No se trata de un modelo de lenguaje: no genera texto ni soporta instrucciones en lenguaje natural, sino que produce mascaras de segmentacion a partir de prompts geometricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con encoder de imagen y decoder de mascaras desacoplados; grafos ONNX independientes |
| Parametros totales | No disponible en la informacion proporcionada (tres variantes: ViT-Base, ViT-Large y ViT-Huge) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los ficheros se distribuyen como grafos ONNX) |
| Idiomas soportados | No disponible (modelo de vision, no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder y decoder separados por variante: `vit_b_encoder.onnx`, `vit_b_decoder.onnx`, `vit_l_*`, `vit_h_*`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Segment Anything: un codificador de imagen basado en Vision Transformer que produce una representacion densa de la imagen, y un decodificador de mascaras ligero que recibe esa representacion junto con los prompts (puntos, cajas o mascaras) y genera las mascaras correspondientes. En esta distribucion, ambos componentes se exportan como grafos ONNX separados, de modo que el coste de codificacion se amortiza entre multiples consultas al decodificador sobre la misma imagen.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento (el paper original emplea el conjunto SA-1B), el numero de tokens o imagenes vistas, ni sobre si hubo etapas de ajuste adicionales. Tampoco se documentan innovaciones de inferencia mas alla del desacoplamiento encoder/decoder y la exportacion a ONNX, que es la aportacion principal de este repositorio frente a los pesos originales. El autor remite a la cita original de Kirillov et al. (2023) para el trabajo academico.

## Capacidades

- Segmentacion de imagenes con prompts: genera mascaras a partir de puntos, cajas o mascaras de entrada.
- Generacion automatica de mascaras (AMG): propone mascaras de instancia sobre una rejilla uniforme de puntos, configurable mediante el parametro `points_per_side`.
- Segmentacion interactiva: el decodificador ligero permite refinar mascaras de forma iterativa sin recalcular el codificador de imagen.
- Ejecucion sin PyTorch: los grafos ONNX se ejecutan con runtimes de inferencia estandar en CPU y GPU.
- Tres niveles de capacidad y coste: ViT-Base para menor huella de memoria y mayor throughput, ViT-Large como equilibrio, ViT-Huge para maxima fidelidad de segmentacion.
- Integracion con la libreria `spatialhub`, que expone una API de alto nivel para generacion de mascaras y visualizacion de resultados.
- No soporta tool calling, agentes, razonamiento multi-step, procesamiento de lenguaje natural, audio ni modo de razonamiento extendido.

## Casos de uso

- Segmentacion interactiva en herramientas de anotacion: el desacoplamiento encoder/decoder permite codificar la imagen una vez y responder en tiempo interactivo a cada clic del anotador, refinando la mascara sin repetir el coste del ViT.
- Generacion automatica de mascaras para preetiquetado de datasets: ejecutar AMG con `points_per_side=32` sobre un lote de imagenes produce propuestas de instancia que luego un humano revisa, reduciendo el tiempo de anotacion en pipelines de vision por computador.
- Despliegue en servicios sin PyTorch: al distribuirse como ONNX, el modelo puede servirse con runtimes ligeros en contenedores de imagen reducida, lo que simplifica el empaquetado y reduce la superficie de dependencias en produccion.
- Edicion de imagen y recorte por objeto: usar prompts de punto o caja para aislar un objeto concreto y aplicar operaciones de recorte, borrado o reemplazo de fondo sobre la mascara resultante.
- Analisis de imagenes medicas o de microscopia con segmentacion asistida: la variante ViT-Huge ofrece mayor fidelidad para contornos complejos, siempre que el caso de uso se valide con datos propios dado que el modelo no esta entrenado especificamente para esos dominios.
- Procesamiento por lotes en CPU: la variante ViT-Base, orientada a menor huella de memoria, permite ejecutar segmentacion en servidores sin GPU para tareas de moderacion de contenido o catalogacion de imagenes donde la latencia no es critica.
- Integracion en aplicaciones de escritorio o moviles con runtime ONNX: al no requerir PyTorch, el modelo puede embeberse en aplicaciones nativas que ya utilizan un runtime ONNX para otras tareas de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de mIoU, latencia ni throughput para ninguna de las tres variantes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de orden de magnitud, el repositorio completo ocupa 4,2 GB e incluye las seis variantes; la variante ViT-Huge es la de mayor huella y ViT-Base la menor, pero no se documentan cifras de memoria en inferencia.
- GPU recomendadas: no especificadas en la informacion proporcionada. El autor indica soporte de ejecucion en CPU y GPU a traves de runtimes ONNX.
- GPU de consumo: no se confirma que variante cabe en que GPU consumer; la model card solo indica que ViT-Base esta optimizada para reducir la huella de memoria y aumentar el throughput.
- Opciones de despliegue: runtime ONNX (CPU o GPU) y la libreria Python `spatialhub`, que es la via recomendada por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM ONNX (SpatialHub) | No disponible (ViT-B/L/H) | No aplica | Sin benchmarks publicados en la informacion disponible | Apache 2.0 | ONNX en Hugging Face, via libreria `spatialhub` |
| SAM original (Meta AI) | No disponible en la informacion proporcionada | No aplica | Metricas en el paper arXiv:2304.02643 | Apache 2.0 | Pesos originales en PyTorch |
| SAM 2 | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. La diferencia funcional principal frente a los pesos originales de SAM es el formato ONNX con encoder y decoder separados y la ausencia de dependencia de PyTorch.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no sigue instrucciones en lenguaje natural y no admite prompts conversacionales.
- Riesgo de mascaras incorrectas en objetos con bordes ambiguos, oclusiones severas, texturas de bajo contraste o clases no representadas en el entrenamiento original; se recomienda validacion con datos propios antes de produccion.
- Sesgos heredados del dataset de entrenamiento original (SA-1B), cuya composicion no se detalla en la informacion proporcionada; pueden aparecer diferencias de calidad entre dominios visuales.
- No se documentan cifras de cuantizacion ni de memoria, por lo que el dimensionamiento de infraestructura debe medirse empiricamente para cada variante.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion y citar el trabajo original de Kirillov et al. en trabajos academicos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta validacion de la conversion ONNX frente a los pesos originales; conviene verificar la equivalencia numerica antes de adoptarlo.
- Dependencia de la libreria `spatialhub` para la via de uso recomendada; no se documentan alternativas de carga directa con `onnxruntime` en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpatialHub/sam-onnx
- Libreria SpatialHub: https://github.com/spatialhub-ai/spatialhub
- Paper original Segment Anything: https://arxiv.org/abs/2304.02643
