# strangelab/ovisocr3-mlx-compact-vision

## Resumen

OvisOCR3 MLX Compact Vision es una cuantizacion en 4 bits del modelo OCR OvisOCR3 (0,8B parametros) de ATH-MaaS, empaquetada por strangelab para su ejecucion en Apple Silicon mediante la libreria MLX-VLM. El modelo resuelve el problema del reconocimiento optico de caracteres y el parseo de documentos, con un enfasis particular en la reconstruccion de tablas que continuan entre paginas adyacentes, un escenario habitual en PDFs administrativos y contractuales. La innovacion del paquete es la compresion selectiva de los pesos de la torre de vision: las capas lineales de vision se almacenan en grupos afines de 8 bits, mientras que los tensores del modelo de lenguaje son identicos byte a byte al paquete de referencia de 4 bits, reduciendo el archivo de 625,2 MB a 533,8 MB.

El modelo base OvisOCR3 emplea una arquitectura multimodal imagen-texto (image-text-to-text) con un codificador visual acoplado a un modelo de lenguaje de la familia Qwen3.5, segun las etiquetas del repositorio. Con 852.985.920 parametros totales, esta pensado para inferencia local en equipos de sobremesa y portatiles con chip de Apple, sin necesidad de GPU dedicada. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia actual del paquete radica en su tamano reducido (0,6 GB en repositorio) y en la inclusion de prompts especializados para dos tareas concretas: la conversion de una pagina a Markdown con regiones de imagen etiquetadas y la fusion de tablas que se extienden entre dos paginas consecutivas. El autor documenta un caso reproducible sobre un PDF publico de TenderNed, lo que facilita la validacion del comportamiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal imagen-texto (codificador visual + LLM Qwen3.5) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (grupos afines) en el LLM; 8 bits (grupos afines) en capas lineales de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del modelo | 533,8 MB (frente a 625,2 MB del paquete de referencia 4 bits) |
| Libreria de inferencia | MLX-VLM 0.8.1 |
| Modelo base | ATH-MaaS/OvisOCR3 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base OvisOCR3 sigue el patron de los modelos multimodales de la familia Ovis: un codificador visual que procesa la imagen y proyecta las representaciones al espacio del modelo de lenguaje, que actua como decodificador autorregresivo. Las etiquetas del repositorio indican que el LLM subyacente pertenece a la familia Qwen3.5, con 852,9 millones de parametros totales en el paquete cuantizado. El paquete de strangelab no reentrena el modelo: solo recomprime los pesos de vision a 8 bits y conserva intactos los tensores del lenguaje en 4 bits, de modo que el comportamiento linguistico es identico al del paquete de referencia.

No se dispone de informacion detallada sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada. La model card del paquete cuantizado se centra en el proceso de cuantizacion y en las instrucciones de uso, no en el entrenamiento original. La innovacion tecnica destacable del paquete es la cuantizacion asimetrica por modulo: vision en 8 bits para preservar la fidelidad en la lectura de caracteres pequenos y tablas densas, lenguaje en 4 bits para mantener el tamano reducido, con verificacion byte a byte de los tensores linguisticos frente al paquete de referencia.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos y paginas de PDF renderizadas.
- Conversion de una pagina completa a Markdown estructurado, incluyendo regiones de imagen etiquetadas con coordenadas de bounding box.
- Deteccion y reconstruccion de tablas en HTML dentro del Markdown generado.
- Fusion de tablas que continuan entre dos paginas adyacentes, incluyendo filas que se cortan a mitad y tablas separadas con columnas similares.
- Generacion de JSON estructurado con los numeros de pagina de entrada y el HTML fusionado resultante.
- Procesamiento multimodal imagen-texto en un unico paso, sin pipeline externo de deteccion de layout.
- Modo de pensamiento desactivable mediante el parametro `enable_thinking` del chat template (el ejemplo lo fija en `False`).
- Inferencia local en Apple Silicon mediante MLX-VLM, sin dependencia de CUDA ni de servicios en la nube.

## Casos de uso

- Digitalizacion de contratos y pliegos administrativos: el modelo convierte cada pagina a Markdown con tablas en HTML, lo que permite indexar el contenido en un buscador o en un sistema RAG sin perder la estructura tabular. El caso reproducible sobre TenderNed ilustra este escenario con documentos de contratacion publica.
- Extraccion de tablas que cruzan paginas: en informes financieros, anexos tecnicos o catalogos, las tablas suelen cortarse entre paginas; el prompt `crosspage_table.txt` fusiona los fragmentos y devuelve un unico HTML con las filas continuadas, evitando la perdida de la ultima fila de cada pagina.
- Procesamiento por lotes en portatiles de desarrollo: al ocupar 533,8 MB y ejecutarse sobre MLX, el modelo puede procesar cientos de paginas en un MacBook sin GPU dedicada, lo que abarata la fase de preprocesado de corpus documentales.
- Enriquecimiento de repositorios documentales: la salida Markdown con rutas de imagen (`page_N/images/bbox_*.jpg`) permite reconstruir la relacion entre cada fragmento de texto y su region visual original, util para auditoria y trazabilidad.
- Preprocesado para pipelines de IA generativa: el Markdown estructurado y las tablas HTML sirven como entrada limpia para modelos mayores de razonamiento o para motores de busqueda semantica, reduciendo el ruido de los PDFs originales.
- Validacion de extraccion en flujos de compliance: el JSON de salida con indices de pagina permite contrastar automaticamente el contenido extraido contra el documento original, un requisito habitual en procesos de revision regulatoria.
- Prototipado rapido de herramientas OCR en macOS: la instalacion via `pip install mlx-vlm==0.8.1` y `hf download` permite tener un OCR funcional en minutos, adecuado para pruebas de concepto antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta comparaciones de tamano de archivo entre el paquete compacto (533,8 MB) y el paquete de referencia (625,2 MB), asi que no hay datos de precision, MMLU, HumanEval ni metricas OCR como CER o WER.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 0,85B parametros en 4 bits, el peso ronda los 0,5 GB; con overhead de MLX y buffers de atencion se puede estimar un consumo de memoria unificada en torno a 1-2 GB, aunque el autor no publica cifras exactas.
- GPU recomendadas: cualquier chip de Apple Silicon (serie M1, M2, M3, M4 y variantes Pro, Max y Ultra) con memoria unificada suficiente. No esta pensado para GPUs NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de Apple; no se distribuye para GPUs de consumo tipo RTX 4090, que requeririan otra ruta de despliegue (por ejemplo, llama.cpp con un conversor GGUF, no incluido en este paquete).
- Opciones de despliegue: MLX-VLM 0.8.1 sobre macOS con Apple Silicon; el paquete no incluye pesos en GGUF ni plantillas para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de la model card fija `max_tokens=16384` y `temperature=0.` para la generacion, lo que sugiere que la transcripcion de una pagina puede consumir bastantes tokens y conviene monitorizar el limite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/ovisocr3-mlx-compact-vision | 852.985.920 | no disponible | Apache 2.0 | safetensors MLX | Hugging Face, MLX-VLM |
| arlenecc/OvisOCR3-0.8B-MLX-4bit | 0,8B (referencia) | no disponible | Apache 2.0 | safetensors MLX | Hugging Face, MLX-VLM |
| ATH-MaaS/OvisOCR3 | 0,8B (base) | no disponible | Apache 2.0 | safetensors | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que en la informacion proporcionada no se citan alternativas OCR de otros autores. Frente al paquete de referencia de arlenecc, la version compacta reduce el archivo en 91,4 MB manteniendo los tensores de lenguaje identicos. Frente al modelo base original, anade la cuantizacion y los prompts especializados, a costa de una posible perdida de precision en la torre de vision por el paso a 8 bits.

## Limitaciones y advertencias

- La cuantizacion de la torre de vision a 8 bits puede degradar la lectura de caracteres muy pequenos o tablas densas; el autor recomienda revisar la asignacion de celdas y el contenido contra el original cuando la precision importe.
- El modelo esta disenado para Apple Silicon y MLX; no hay pesos GGUF ni soporte para CUDA, por lo que no es portable a infraestructura NVIDIA sin conversion adicional.
- El ejemplo de la model card advierte de que el HTML generado debe tratarse como no confiable al renderizarse, ya que puede contener contenido inyectado desde el documento de entrada.
- El limite de 16384 tokens de generacion puede agotarse en paginas muy densas; el script de ejemplo lanza un error si se alcanza, lo que obliga a trocear la entrada o aumentar el limite.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base; conviene validar el comportamiento en el dominio concreto antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base ATH-MaaS/OvisOCR3 debe verificarse por separado para confirmar que mantiene la misma licencia en su version original.
- El paquete tiene muy pocas descargas (55) y cero likes en el momento de la consulta, lo que indica poca validacion comunitaria; conviene probarlo en un entorno controlado antes de adoptarlo.
- No se publican cifras de latencia ni de consumo de memoria, por lo que el dimensionamiento de infraestructura debe hacerse empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/ovisocr3-mlx-compact-vision
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3/tree/5b252386ba615bd464a5a26597560eaba87dae5c
- Paquete de referencia 4 bits: https://huggingface.co/arlenecc/OvisOCR3-0.8B-MLX-4bit/tree/e322b68bca200f40d50147678e6ce6a00e01b700
- PDF de ejemplo TenderNed: https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties/441502/documenten/14368606/content
