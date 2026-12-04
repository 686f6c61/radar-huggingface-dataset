# Vlyons/Florence-2-base-ft

## Resumen

Florence-2-base-ft es un modelo vision-language de tipo image-text-to-text desarrollado originalmente por Microsoft Research y redistribuido en este repositorio por el usuario Vlyons en formato ONNX para su uso con Transformers.js. El modelo base, microsoft/Florence-2-base-ft, es un transformer multimodal de aproximadamente 0,23 mil millones de parametros que unifica tareas de vision por computador (captioning, deteccion de objetos, segmentacion, OCR, grounding) bajo una unica interfaz de prompts textuales.

La relevancia de esta redistribucion concreta radica en que permite ejecutar el modelo directamente en el navegador o en entornos JavaScript mediante ONNX Runtime y Transformers.js, sin necesidad de infraestructura Python. Esto lo hace util para aplicaciones web que requieren procesamiento de imagenes en el cliente, con la privacidad y la latencia que ello conlleva.

El repositorio tiene un tamano de 4,7 GB, lo que refleja la presencia de pesos en varios formatos y precisiones dentro de la carpeta onnx. La licencia es MIT, lo que facilita su uso comercial. No se dispone de informacion sobre idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + text decoder), Florence-2 |
| Parametros totales | aproximadamente 0,23 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (segun el ejemplo de la model card); otras precisiones ONNX no detalladas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (carpeta onnx), compatible con Transformers.js |

## Arquitectura y entrenamiento

Florence-2 es un modelo multimodal que combina un encoder visual con un decoder de texto basado en transformer, entrenado por Microsoft Research para abordar multiples tareas de vision mediante un esquema de prompts unificados. El modelo recibe una imagen y un prompt de tarea (por ejemplo, `<MORE_DETAILED_CAPTION>`, `<OD>`, `<CAPTION_TO_PHRASE_GROUNDING>`) y genera texto estructurado que se postprocesa para obtener la salida de la tarea correspondiente.

La variante `-ft` corresponde a un ajuste fino supervisado sobre el modelo preentrenado. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Esta redistribucion concreta no modifica la arquitectura: unicamente exporta los pesos a ONNX para su ejecucion con Transformers.js, segun indica la propia model card.

## Capacidades

- Generacion de descripciones de imagenes (captioning) en varios niveles de detalle, incluida la tarea `<MORE_DETAILED_CAPTION>`.
- Deteccion de objetos con cajas delimitadoras mediante prompts como `<OD>`.
- Segmentacion de regiones y grounding de frases sobre la imagen.
- Reconocimiento optico de caracteres (OCR) y OCR con regiones.
- Respuesta a preguntas visuales (VQA) en formato prompt-respuesta.
- Ejecucion en navegador y entornos JavaScript mediante Transformers.js y ONNX Runtime (incluido WebGPU, segun la demo enlazada).
- Interfaz unificada de tareas mediante prompts textuales, lo que simplifica la integracion en pipelines.

## Casos de uso

- Descripcion automatica de imagenes en aplicaciones web: el modelo puede generar pies de foto o descripciones alternativas en el cliente usando Transformers.js, sin enviar la imagen a un servidor, lo que mejora la privacidad y reduce la latencia de red.
- Accesibilidad: generacion de texto alternativo para imagenes en editores o navegadores, aprovechando que el modelo corre en el navegador y puede procesar contenido local del usuario.
- Deteccion de objetos en herramientas de anotacion: uso de `<OD>` para preanotar cajas delimitadoras en flujos de etiquetado, reduciendo el trabajo manual en datasets de vision.
- Extraccion de texto de documentos escaneados: tareas de OCR integradas en aplicaciones web de digitalizacion, con postprocesado de regiones para estructurar la salida.
- Busqueda visual en aplicaciones de catalogo: grounding de frases para localizar productos o elementos descritos por el usuario dentro de una imagen.
- Prototipado rapido de demos multimodales: al estar disponible en ONNX y con una demo WebGPU publica, permite validar ideas de producto sin infraestructura de GPU dedicada.
- Moderacion o analisis de contenido en el cliente: clasificacion y descripcion de imagenes subidas por usuarios antes de enviarlas a un backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta redistribucion no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de vision, y no se deben inferir cifras del modelo original sin una fuente verificada.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene aproximadamente 0,23 mil millones de parametros; en fp32 los pesos ocupan del orden de 1 GB, por lo que la inferencia cabe en GPUs consumer con holgura. El repositorio completo ocupa 4,7 GB por incluir varias precisiones ONNX.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp32; tambien puede ejecutarse en CPU, aunque con mayor latencia.
- Compatibilidad consumer: si, cabe en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores; en el navegador puede acelerarse mediante WebGPU.
- Opciones de despliegue: Transformers.js (JavaScript, navegador o Node.js), ONNX Runtime; la model card no documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen en gran medida del backend (WebGPU, WASM, CPU) y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Formato |
|---|---|---|---|---|---|
| Florence-2-base-ft (esta redistribucion) | aprox. 0,23 B | no disponible | Captioning, OD, segmentacion, OCR, VQA | MIT | ONNX |
| microsoft/Florence-2-base-ft (original) | aprox. 0,23 B | no disponible | Las mismas | MIT | safetensors / PyTorch |
| Florence-2-large-ft | aprox. 0,77 B | no disponible | Las mismas, mayor capacidad | MIT | safetensors / PyTorch |
| Otros VLM ligeros (p. ej. BLIP-base) | del orden de 0,2 B | no disponible | Principalmente captioning y VQA | variable | PyTorch |

La comparativa se limita a alternativas de la misma familia o categoria; no se dispone de datos de rendimiento comparativo verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como todo modelo generativo, puede producir descripciones o etiquetas que no corresponden a la imagen, especialmente en escenas complejas o con texto poco legible.
- Sesgos: no se documentan evaluaciones de sesgo en la model card; el modelo hereda los sesgos de los datos de entrenamiento originales de Microsoft, no detallados aqui.
- Idiomas: no se especifican los idiomas soportados; el comportamiento multilingue no esta garantizado y debe validarse empiricamente.
- Contexto: no se dispone de la longitud de contexto ni de los limites de tokens de entrada/salida.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base original de Microsoft y de los datos de entrenamiento subyacentes.
- Repositorio de terceros: esta redistribucion la mantiene el usuario Vlyons, no Microsoft; la trazabilidad y el mantenimiento no estan garantizados (0 descargas y 0 likes en el momento de la consulta).
- Produccion: la model card advierte que mantener repositorios ONNX separados es una solucion temporal hasta que WebML madure; para produccion conviene evaluar la conversion con Optimum y fijar versiones de Transformers.js y ONNX Runtime.
- El ejemplo de codigo de la model card referencia `onnx-community/Florence-2-base-ft` en lugar de este repositorio, lo que puede inducir a confusion al integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vlyons/Florence-2-base-ft
- Modelo base original: https://huggingface.co/microsoft/Florence-2-base-ft
- Repositorio ONNX de referencia citado en la model card: https://huggingface.co/onnx-community/Florence-2-base-ft
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Paquete NPM de Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- Demo WebGPU: https://huggingface.co/spaces/Xenova/florence2-webgpu
- Documentacion de Optimum: https://huggingface.co/docs/optimum/index
