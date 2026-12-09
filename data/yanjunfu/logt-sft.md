# yanjunfu/LogT-SFT

## Resumen

LogT-SFT es un checkpoint de ajuste fino supervisado (SFT) del modelo Qwen2.5-VL-7B-Instruct, desarrollado por Yanjun Fu y colaboradores en el marco del trabajo "LogT: Logically Think with Images for Visual Search", presentado en NeurIPS 2026. El modelo aborda el problema de la busqueda visual y el razonamiento sobre imagenes: parte de una imagen y una consulta en lenguaje natural, y el modelo razona de forma encadenada apoyandose en recortes o regiones de la propia imagen para localizar el objeto o responder a la pregunta.

La propuesta tecnica clave de LogT es el razonamiento visual iterativo: en lugar de responder directamente, el modelo genera un proceso de pensamiento en el que identifica regiones candidatas, las examina con mayor resolucion y refina progresivamente la respuesta. Este SFT se entrena sobre 7.1k ejemplos durante tres epocas con una tasa de aprendizaje de 1e-5 y un tamano de lote efectivo de 128, construyendo sobre la base multimodal ya instruida de Qwen2.5-VL-7B.

Es relevante porque demuestra como un ajuste fino relativamente pequeno sobre un VLM abierto de 7B puede dotar al modelo de capacidades de razonamiento visual estructurado orientadas a tareas de busqueda visual, un area donde los modelos generalistas suelen fallar por falta de exploracion activa de la imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), basada en Qwen2.5-VL-7B-Instruct |
| Parametros totales | 848.896 (segun safetensors del repo); el modelo base Qwen2.5-VL-7B-Instruct tiene aproximadamente 7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del VLM Qwen2.5-VL-7B-Instruct, que combina un codificador visual con un decoder de lenguaje transformer. LogT anade sobre esta base un comportamiento de razonamiento visual iterativo: el modelo aprende a generar cadenas de pensamiento que incluyen la seleccion y el examen de regiones de la imagen (recortes), refinando la localizacion de la respuesta a lo largo de varios pasos antes de emitir la conclusion final.

El entrenamiento consistio en SFT sobre 7.1k ejemplos, durante tres epocas, con learning rate de 1e-5 y tamano de lote efectivo de 128. La model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO; el trabajo se presenta como SFT dentro de la propuesta mas amplia de LogT para busqueda visual. No se documentan innovaciones adicionales de decodificacion o atencion en la informacion disponible.

## Capacidades

- Razonamiento visual encadenado: genera pasos intermedios de pensamiento que examinan regiones de la imagen antes de responder.
- Busqueda visual: localizacion de objetos o regiones relevantes en una imagen a partir de una consulta textual.
- Comprension imagen-texto: respuesta a preguntas sobre el contenido visual (pipeline image-text-to-text).
- Generacion de texto conversacional en el contexto multimodal, heredada del modelo base.
- Capacidad de recortar y reexaminar regiones de la imagen como parte del proceso de razonamiento.
- Soporte de tool calling, agentes y modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no declaradas).

## Casos de uso

- Busqueda visual en catalogos de producto: dado un catalogo de imagenes y una descripcion textual, el modelo localiza el articulo relevante examinando regiones de cada imagen; el razonamiento por recortes mejora la precision en objetos pequenos o poco visibles.
- Inspeccion de documentos y capturas: localizar campos, tablas o elementos concretos en capturas de pantalla o documentos escaneados, usando el razonamiento visual para enfocar la region correcta.
- Analisis de imagenes medicas o tecnicas asistido: apoyar la localizacion de regiones de interes en imagenes donde el objeto ocupa una fraccion pequena del encuadre, aprovechando el examen iterativo de recortes.
- Moderacion y verificacion de contenido visual: comprobar la presencia de elementos concretos en imagenes (logos, objetos, texto) mediante busqueda visual guiada por consulta.
- Asistencia a usuarios en tareas de "encuentra el objeto": interfaces donde el usuario describe lo que busca en una foto y el modelo lo localiza con explicacion del razonamiento seguido.
- Investigacion en razonamiento multimodal: banco de pruebas para estudiar como el razonamiento encadenado con recortes afecta al rendimiento en tareas de busqueda visual, al ser un checkpoint abierto sobre una base conocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia el paper de NeurIPS 2026 y no incluye tablas de metricas para este checkpoint.

## Requisitos de hardware

- El repositorio ocupa 16.6 GB en safetensors, coherente con un modelo de aproximadamente 7B en precision bf16/fp16.
- VRAM estimada para inferencia en bf16: alrededor de 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 24 GB o mas.
- En cuantizacion de 8 bits: aproximadamente 8-9 GB de pesos, viable en GPUs consumer de 12-16 GB.
- En cuantizacion de 4 bits: aproximadamente 4-5 GB de pesos, viable en GPUs consumer de 8 GB, aunque las cuantizaciones no estan publicadas por el autor y habria que generarlas.
- GPUs recomendadas: A100 40/80 GB o H100 para produccion en bf16; RTX 4090 (24 GB) para inferencia en bf16 justa o en 8 bits; RTX 3090/4080 para cuantizaciones reducidas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags; vLLM, llama.cpp u Ollama no estan confirmados para esta variante multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LogT-SFT | ~7B (848.896 en safetensors) | no disponible | Razonamiento visual con recortes para busqueda visual | other | Hugging Face (32 descargas) |
| Qwen2.5-VL-7B-Instruct | ~7B | no disponible en esta ficha | VLM generalista instruido | Qwen license (segun modelo base) | Hugging Face, ampliamente usado |
| Otros VLM de 7B para busqueda visual | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas especificas de busqueda visual no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el propio modelo base Qwen2.5-VL-7B-Instruct.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos exactos; es imprescindible revisar las condiciones del modelo base Qwen2.5-VL-7B-Instruct y del paper antes de cualquier uso comercial.
- El checkpoint se entrena sobre solo 7.1k ejemplos, lo que puede limitar la generalizacion a dominios visuales distintos del dataset de entrenamiento.
- Riesgo de alucinacion en la localizacion de regiones: el modelo puede "razonar" sobre recortes que no contienen el objeto buscado y emitir una respuesta incorrecta con aparente confianza.
- Idiomas soportados no declarados; el comportamiento multilingue depende del modelo base y no esta verificado para este ajuste.
- Longitud de contexto no confirmada en la model card; no asumir la del modelo base sin verificacion.
- Numero de descargas muy bajo (32) y sin likes, lo que sugiere poca validacion comunitaria y ausencia de reportes independientes de calidad.
- No hay benchmarks publicados en la informacion disponible; el rendimiento real en produccion no puede estimarse a partir de los datos aportados.
- El conteo de parametros de safetensors (848.896) no es coherente con un modelo de 7B y probablemente refleja un recuento parcial o mal etiquetado; conviene verificar los pesos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanjunfu/LogT-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper (Hugging Face Papers): https://huggingface.co/papers/2611.19200
- arXiv: https://arxiv.org/abs/2611.19200
- Space con modelos y datos de LogT: https://huggingface.co/spaces/yanjunfu/LogT
