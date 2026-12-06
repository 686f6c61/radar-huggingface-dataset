# onnx-community/sam2.1-hiera-tiny-ONNX

## Resumen

SAM 2.1 (Segment Anything Model 2.1) es la evolucion del modelo de segmentacion de imagenes y video desarrollado por Meta AI. Esta ficha concreta corresponde a la version `sam2.1-hiera-tiny` exportada a formato ONNX por la comunidad `onnx-community`, pensada para ejecucion en el ecosistema de Transformers.js y entornos de inferencia ligeros basados en ONNX Runtime. El modelo original segmenta objetos en imagenes y realiza seguimiento de objetos a lo largo de secuencias de video, resolviendo el problema de la segmentacion promptable (con puntos, cajas o mascaras como entrada) de forma generalista.

La variante `hiera-tiny` es la mas pequena de la familia SAM 2.1, con un backbone jerarquico Hiera de parametros reducidos, lo que la hace adecuada para despliegues con recursos limitados, navegador o dispositivos de borde. El repositorio pesa aproximadamente 0,5 GB, lo que confirma que se trata de pesos cuantizados o de baja precision optimizados para inferencia ONNX. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que democratiza la segmentacion promptable de alta calidad en entornos sin GPU dedicada, al tiempo que mantiene la API de SAM 2.1 (predictor de imagen, predictor de video, memoria de objetos). Es una pieza util para pipelines de vision por computador que necesitan segmentacion zero-shot sin entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (backbone jerarquico) + prompt encoder + mask decoder, segun SAM 2.1 |
| Parametros totales | no disponible (variante "tiny" de la familia SAM 2.1) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | exportacion ONNX (pesos del repo ~0,5 GB, probablemente cuantizados; detalle exacto no disponible) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de SAM 2.1: un codificador de imagen basado en Hiera (un transformer jerarquico con atencion por ventanas y convoluciones depthwise) que extrae caracteristicas multiescala, un codificador de prompts que transforma puntos, cajas o mascaras en embeddings, y un decodificador de mascaras que produce las segmentaciones. Para video, SAM 2.1 incorpora un modulo de memoria que propaga informacion entre fotogramas para mantener la identidad de los objetos segmentados.

Los detalles de entrenamiento (numero de tokens, composicion del dataset SA-1B y SA-V, uso de RLHF/DPO) corresponden al modelo original `facebook/sam2.1-hiera-tiny` y no se reproducen en esta model card. La model card del repositorio ONNX es practicamente vacia: solo declara licencia y modelo base. La exportacion a ONNX no modifica la arquitectura, solo el formato de pesos y el grafo de ejecucion.

## Capacidades

- Segmentacion promptable de imagenes con puntos, cajas o mascaras como entrada.
- Segmentacion automatica de todos los objetos de una imagen (modo "everything").
- Seguimiento de objetos en video con propagacion de mascaras a traves de la memoria del modelo.
- Segmentacion zero-shot sin entrenamiento especifico por dominio.
- Refinamiento iterativo de mascaras mediante prompts adicionales.
- Ejecucion en ONNX Runtime, incluido el navegador via Transformers.js/onnxruntime-web.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Edicion de imagen asistida: el modelo permite seleccionar objetos con un clic y generar mascaras precisas para herramientas de retoque o eliminacion de fondos, sin necesidad de GPU dedicada.
- Segmentacion en navegador: al estar en ONNX, puede integrarse en aplicaciones web con onnxruntime-web para recorte interactivo de imagenes en el cliente, sin enviar datos a un servidor.
- Anotacion de datasets: acelera el etiquetado de mascaras en proyectos de vision por computador generando propuestas que el anotador solo tiene que validar.
- Seguimiento de objetos en video de vigilancia o deportes: la memoria del modelo permite mantener la mascara de un objeto a lo largo de los fotogramas.
- Preprocesado en pipelines de vision medica o industrial: segmentacion de regiones de interes antes de clasificacion o medicion.
- Prototipado rapido en dispositivos de borde: el tamano tiny y el formato ONNX permiten desplegar en Raspberry Pi o moviles con runtime compatible.
- Automatizacion de tareas de recorte en e-commerce: extraccion de producto sobre fondo para catalogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 2 GB en precision reducida, dado el tamano del repo (~0,5 GB) y la variante tiny.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1050 en adelante) e incluso en iGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS), onnxruntime-web, Transformers.js; no es compatible directamente con vLLM, llama.cpp ni TGI (no son runtimes para este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| onnx-community/sam2.1-hiera-tiny-ONNX | variante tiny | no aplica | Segmentacion imagen/video | Apache 2.0 | ONNX |
| facebook/sam2.1-hiera-tiny | variante tiny | no aplica | Segmentacion imagen/video | Apache 2.0 | PyTorch |
| facebook/sam2.1-hiera-large | variante large | no aplica | Segmentacion imagen/video | Apache 2.0 | PyTorch |
| facebook/sam2.1-hiera-small | variante small | no aplica | Segmentacion imagen/video | Apache 2.0 | PyTorch |

La ventaja de esta version frente a las de PyTorch es la portabilidad a ONNX Runtime y navegador; la desventaja es la posible perdida de precision por cuantizacion y la menor madurez del ecosistema ONNX para tareas de video.

## Limitaciones y advertencias

- La model card del repositorio no documenta el proceso de exportacion ni la cuantizacion aplicada; conviene validar la calidad de las mascaras frente al modelo original en PyTorch.
- La variante tiny tiene menor calidad de segmentacion que las variantes small, base o large, especialmente en objetos pequenos o con bordes complejos.
- Puede fallar en dominios muy alejados de los datos de entrenamiento (imagenes medicas, satelitales de alta resolucion, microscopia).
- El seguimiento en video puede derivar si hay oclusiones prolongadas o cambios bruscos de apariencia.
- No es un modelo generativo: no produce texto ni razonamiento; no debe usarse para tareas de lenguaje.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base original por si hubiera terminos adicionales de uso aceptable.
- El rendimiento en navegador depende del soporte de WebGPU/WebAssembly del cliente y puede ser limitado en moviles.

## Enlaces

- Hugging Face: https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Repositorio oficial SAM 2: https://github.com/facebookresearch/sam2
- Paper SAM 2: https://arxiv.org/abs/2408.00714
- Web de SAM 2: https://ai.meta.com/sam2/
