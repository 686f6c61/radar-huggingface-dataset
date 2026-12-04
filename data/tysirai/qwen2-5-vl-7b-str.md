# tysirai/Qwen2.5-VL-7B-STR

## Resumen

Qwen2.5-VL-7B-STR es un modelo alojado (hosted) publicado por TysirAI en Hugging Face para la tarea de reconocimiento de texto en escenas (scene text recognition, STR). No se trata de un modelo entrenado desde cero, sino de un grafo de inferencia que carga los pesos originales de Qwen/Qwen2.5-VL-7B-Instruct (commit cc594898137f) desde su repositorio de origen y los aplica en modo zero-shot al reconocimiento de texto en imagenes. El modelo base es un vision-language model de 7 mil millones de parametros desarrollado por el equipo Qwen de Alibaba, descrito en el informe tecnico arXiv:2502.13923 (Bai et al., 2025).

La relevancia de esta publicacion radica en que empaqueta un VLM generalista bajo una interfaz tipada y reproducible para una tarea concreta: recibe imagenes y devuelve etiquetas de texto junto con una senal booleana de limpieza (text.clean). Las inferencias se generan con decodificacion greedy, un maximo de 16 tokens nuevos, pesos en bfloat16 y un postprocesado que elimina espacios en blanco y los caracteres "'.,\!? en ambos extremos de la respuesta.

El repositorio tiene un tamano de 0.0 GB porque no copia los pesos: los carga desde el repositorio de Qwen en tiempo de ejecucion. La licencia declarada es Apache-2.0 tanto para el codigo como para los pesos, aunque los datos de entrenamiento figuran como no divulgados (undisclosed). El modelo se publico el 4 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal) heredado de Qwen2.5-VL-7B-Instruct; el wrapper es un grafo hosted de TysirAI |
| Parametros totales | 7 mil millones (modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | bfloat16 en la configuracion de fidelidad; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | safetensors (cargados desde Qwen/Qwen2.5-VL-7B-Instruct, no copiados en el repo) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje de 7 mil millones de parametros. El wrapper publicado por TysirAI no entrena ni ajusta los pesos: define un grafo de inferencia con una entrada de tipo imagen (images) y dos salidas, text:labels (texto) y text:clean (tensor booleano por lote). La configuracion de decodificacion es greedy, con un limite de 16 tokens nuevos y pesos en bfloat16.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base dentro de la informacion proporcionada. Los datos de entrenamiento del wrapper figuran explicitamente como no divulgados. La innovacion tecnica destacable es el empaquetado reproducible: el grafo fija el commit exacto de los pesos externos (cc594898137f460bfe9f0759e9844b3ce807cfb5) y declara tolerancias de fidelidad (atol 0, rtol 0) para la salida text:labels, lo que permite verificar la reproducibilidad numerica de las inferencias.

## Capacidades

- Reconocimiento de texto en escenas (STR): recibe imagenes y devuelve las etiquetas de texto detectadas.
- Salida de limpieza booleana (text.clean) por cada elemento del lote, util para filtrar resultados poco fiables.
- Procesamiento por lotes: la interfaz declara dimension de lote B tanto en la entrada como en las salidas.
- Capacidades heredadas del VLM base (Qwen2.5-VL-7B-Instruct): comprension de imagenes, respuesta a preguntas visuales y generacion de texto, si bien el wrapper las expone unicamente a traves de la tarea STR.
- Postprocesado integrado: eliminacion de espacios en blanco y de los caracteres "'.,\!? en los extremos de la respuesta.
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Digitalizacion de carteles y senalizacion: el modelo puede procesar fotografias de carteles en la calle y devolver el texto reconocido, con la senal text.clean para descartar lecturas dudosas antes de volcarlas a una base de datos.
- Extraccion de texto en documentos escaneados: aplicable a facturas, tickets o formularios fotografados, donde el VLM base maneja variaciones de iluminacion y perspectiva que un OCR clasico puede no resolver.
- Moderacion de contenido en plataformas: deteccion del texto incrustado en imagenes subidas por usuarios (memes, capturas) para alimentar filtros de politicas, usando el lote para procesar varias imagenes por llamada.
- Accesibilidad: generacion de descripciones textuales del texto visible en imagenes para lectores de pantalla, con el flag text.clean como indicador de calidad de la lectura.
- Automatizacion de inventario y logistica: lectura de etiquetas y codigos impresos en fotografias de almacen, integrada en un pipeline que descarte las lecturas marcadas como no limpias.
- Investigacion en STR: el grafo fija commit y tolerancias de fidelidad, lo que lo hace adecuado como referencia reproducible en estudios comparativos de reconocimiento de texto en escenas (el propio autor lo vincula al estudio DeepTextRecognition).
- Preprocesado para pipelines RAG multimodales: extraccion del texto de imagenes antes de indexarlas en un sistema de recuperacion, con el limite de 16 tokens que acota la latencia por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada es la fidelidad del grafo: para la salida text:labels se especifican atol 0 y rtol 0 sobre el conjunto de fidelidad, lo que indica coincidencia exacta con la referencia en las pruebas realizadas en una GPU NVIDIA L4 con bfloat16.

## Requisitos de hardware

- VRAM estimada: en bfloat16, un modelo de 7 mil millones de parametros requiere aproximadamente 14 GB solo para los pesos, mas el codificador visual y las activaciones; se recomienda un minimo de 24 GB para inferencia comoda.
- GPU recomendadas: NVIDIA L4 (configuracion usada por el autor para las pruebas de fidelidad), A100, H100 o RTX 4090.
- GPU de consumo: cabe en tarjetas con 24 GB o mas (RTX 3090, RTX 4090); en tarjetas de 16 GB requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: el acceso documentado es mediante la libreria tysirai (tysirai.load con el identificador hf://tysirai/Qwen2.5-VL-7B-STR@v1); el despliegue con vLLM, llama.cpp, Ollama o TGI no esta documentado para este wrapper.
- Latencia y throughput: no disponibles. El limite de 16 tokens nuevos por respuesta acota el coste de decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen2.5-VL-7B-STR | 7B (base) | no disponible | STR zero-shot sobre VLM | Apache-2.0 | Hugging Face (grafo hosted) |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | no disponible | VLM generalista | Apache-2.0 | Hugging Face (pesos originales) |
| OCR clasicos especializados (p. ej. PaddleOCR, Tesseract) | no disponible | no aplica | OCR/STR dedicado | variable | multiple |

La comparacion directa con OCR clasicos no puede cuantificarse porque no se publican metricas de precision en la informacion disponible. Frente al modelo base Qwen2.5-VL-7B-Instruct, este wrapper anade la interfaz tipada, el postprocesado y la fijacion de commit, pero restringe la salida a la tarea STR con 16 tokens maximos.

## Limitaciones y advertencias

- El modelo no ha sido entrenado ni ajustado para STR: es uso zero-shot del VLM base, por lo que la precision depende enteramente de Qwen2.5-VL-7B-Instruct.
- Limite de 16 tokens nuevos por respuesta: textos largos o densos pueden truncarse.
- El postprocesado elimina espacios en blanco y los caracteres "'.,\!? en los extremos, lo que puede alterar etiquetas que empiecen o terminen legitimamente con esos caracteres.
- Riesgo de alucinacion inherente a los VLM: el modelo puede generar texto que no aparece en la imagen; la senal text.clean mitiga pero no elimina este riesgo.
- Los datos de entrenamiento figuran como no divulgados, lo que impide evaluar sesgos de origen.
- La fidelidad numerica se verifico en una GPU NVIDIA L4 con bfloat16; el autor advierte que el modelo puede responder de forma distinta en otro dispositivo o version de libreria.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Dependencia de pesos externos: el grafo carga desde el repositorio de Qwen en un commit fijo; si ese repositorio cambia de disponibilidad, el modelo deja de funcionar.
- Sin descargas ni likes registrados y creado en diciembre de 2026: madurez y soporte de la comunidad no verificables.
- La licencia Apache-2.0 permite uso comercial de codigo y pesos, pero no cubre los datos de entrenamiento no divulgados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen2.5-VL-7B-STR
- Pesos originales: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Commit de los pesos externos: cc594898137f460bfe9f0759e9844b3ce807cfb5
- Paper de referencia: Bai et al., Qwen2.5-VL Technical Report, arXiv:2502.13923 (2025), https://arxiv.org/abs/2502.13923
