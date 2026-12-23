# paulccg/Muse-Glimmer-1.5-30B-mmproj-GGUF

## Resumen

Muse-Glimmer-1.5-30B-mmproj-GGUF es un repositorio de cuantizaciones GGUF del proyector multimodal (mmproj) del modelo Muse-Glimmer-1.5-30B, publicado por el usuario paulccg. No es un modelo completo, sino un componente de visión y proyección que se acopla a un GGUF de texto ya existente de Muse-Glimmer-1.5-30B para habilitar la entrada de imágenes en llama.cpp. El modelo base es meta-models/Muse-Glimmer-1.5-30B y la licencia declarada es Apache 2.0.

El repositorio ofrece dos variantes experimentales, Compact y Wide, cuantizadas mayoritariamente en IQ4_XS con algunas matrices en Q5_K, diseñadas para reducir el peso del codificador de visión de 1,66 GB (INT4 original de Meta) a menos de 1 GB (Compact) o aproximadamente 1,02 GB (Wide), manteniendo una fidelidad razonable frente a la referencia BF16. El pipeline declarado es image-feature-extraction y la librería es gguf, orientada a llama.cpp b13638 o superior.

Su relevancia radica en que permite añadir capacidad de visión a despliegues locales de Muse-Glimmer 1.5 30B en hardware con poca memoria, con estimaciones concretas de RAM para el plan de CPU de llama.cpp (1.013 MiB con 256 tokens de imagen para Compact) y datos de similitud coseno de features frente a BF16 (media de 0,9269 para Compact y 0,9628 para Wide). El repositorio ocupa 2,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (vision encoder + projector) en formato GGUF para llama.cpp; el modelo base Muse-Glimmer-1.5-30B usa arquitectura no disponible en la informacion proporcionada |
| Parametros totales | No disponible para el mmproj; el modelo base se denomina 30B, pero no se confirma el recuento exacto |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible para el mmproj; el ejemplo de servidor usa `-c 4096` y la documentacion menciona contextos de 2K a 1M para la cache de texto |
| Tipos de cuantizacion | IQ4_XS (mayor grupo en bytes) y Q5_K (ultimas tres matrices de proyeccion), con mezcla de formatos; variantes Compact y Wide |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mmproj); el modelo de texto asociado tambien en GGUF |

## Arquitectura y entrenamiento

El componente es un mmproj de llama.cpp que contiene el codificador de visión y el proyector del modelo Muse-Glimmer-1.5-30B, es decir, la parte que transforma las imágenes en tokens de features consumibles por el modelo de texto. No se trata de un modelo entrenado de nuevo, sino de una conversión y cuantizacion de los pesos del mmproj original. El repositorio parte del GGUF BF16 publicado por Unsloth (mmproj-Muse-Glimmer-1.5-30B-BF16.gguf) y aplica una asignacion de formatos guiada por estadisticas de calibracion.

El proceso de calibracion midio la entrada de cada matriz sobre ocho imagenes de ejemplo (procedentes de scikit-image 0.26.0) y selecciono formatos bajo dos presupuestos de bytes, generando 1.515 puntuaciones candidatas y dos asignaciones finales. La verificacion cubre los 810 tensores: dos builds de CPU desde la misma calibracion produjeron digests SHA-256 identicos, y se decodificaron los 1.917.321.216 pesos convertidos de cada archivo con gguf-py, comprobando byte a byte los 507 tensores sin cambios. No se dispone de informacion sobre datos de entrenamiento, tokens vistos, RLHF, DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Extraccion de features de imagen para alimentar al modelo de texto Muse-Glimmer-1.5-30B en llama.cpp.
- Soporte multimodal extremo a extremo cuando se combina con el GGUF de texto del modelo base.
- Funcionamiento en CPU con el backend de llama.cpp b13638 y Flash Attention, con planes de memoria estimados para distintos limites de tokens de imagen.
- Control del limite de tokens de imagen mediante `--image-max-tokens` (256 por defecto en los ejemplos, con ahorro de memoria a costa de legibilidad de texto pequeno).
- Dos perfiles de fidelidad/memoria: Compact (menos de 1 GB) y Wide (aproximadamente 1,02 GB, evita Q3_K y se acerca mas a BF16).
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, thinking mode o audio: no disponibles para este componente; dependen del modelo de texto asociado.

## Casos de uso

- Analisis de documentos escaneados en local: el mmproj Compact con un limite de 256 tokens de imagen permite procesar paginas escaneadas en llama.cpp con un plan de CPU de 1.013 MiB, adecuado para entornos sin GPU.
- Lectura de graficos y figuras en investigacion: el repositorio menciona una evaluacion planificada de ChartQA; el componente Wide, con mayor similitud coseno media (0,9628), es preferible cuando la precision en graficos importa.
- Asistente multimodal en portatil o equipo de oficina: combinado con un GGUF de texto cuantizado (por ejemplo IQ3_XXS), se puede levantar un servidor llama-server local con `--mmproj` y atender consultas sobre imagenes sin salir del equipo.
- Prototipado de pipelines de vision-lenguaje: usar el mmproj para extraer features de imagen y validar respuestas del modelo de texto antes de invertir en infraestructura GPU.
- Evaluacion de cuantizaciones: el repositorio incluye CSV de features y verificacion de tensores, util para comparar fidelidad de features entre Compact, Wide, INT4 de Meta y BF16 de Unsloth en tareas propias.
- Despliegue con contexto largo y cache de texto: la documentacion advierte de que la cache de texto puede costar mas memoria que el codificador de vision; el componente permite planificar presupuestos de RAM para contextos de 2K a 1M.
- Integracion en herramientas de linea de comandos: descarga con Hugging Face CLI, verificacion SHA-256 y arranque de llama-server con parametros documentados (`-fa on`, `-ub 128`, `-b 512`, `-ctk f16`, `-ctv f16`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, ChartQA, etc.) en la informacion disponible. La evaluacion de ChartQA estaba en curso segun la model card. Si se publican metricas de similitud coseno de features de imagen frente a BF16:

| Entrada | Tokens | Meta INT4 | Compact | Wide |
|---|---:|---:|---:|---:|
| Pagina escaneada | 98 | 0.9905 | 0.9580 | 0.9640 |
| Gato | 187 | 0.9732 | 0.9407 | 0.9616 |
| Camara | 324 | 0.9783 | 0.8788 | 0.9619 |
| Campo profundo de Hubble | 255 | 0.9758 | 0.9300 | 0.9638 |
| Media entre imagenes | | 0.9795 | 0.9269 | 0.9628 |

Estas cifras miden similitud de vectores de features, no calidad de OCR ni de respuestas. Los archivos INT4 de Meta y BF16 de Unsloth difieren en `mm.2.weight` aunque ambos lo almacenen en BF16, por lo que la comparacion con INT4 incluye esa diferencia.

## Requisitos de hardware

- VRAM/RAM del mmproj segun la model card (plan de CPU de llama.cpp b13638 con Flash Attention, limite por defecto de 1.024 tokens de imagen):
  - Compact: 953,67 MiB de archivo; 1.013 MiB de plan a 256 tokens; 1.216 MiB a 1.024 tokens.
  - Wide: 1.023,98 MiB de archivo; 1.084 MiB a 256 tokens; 1.286 MiB a 1.024 tokens.
  - Meta INT4: 1.587,19 MiB de archivo; 1.647 MiB a 256 tokens; 1.850 MiB a 1.024 tokens.
  - Unsloth BF16: 3.674,30 MiB de archivo; 3.734 MiB a 256 tokens; 3.937 MiB a 1.024 tokens.
- El modelo de texto y su contexto requieren RAM adicional; la cache de texto puede superar el coste del codificador de vision.
- GPU recomendadas: no disponible; la model card indica que no se ha medido VRAM pico ni probado CUDA, y los planes son estimaciones de buffers en CPU.
- Cabe en GPU de consumo: no confirmado; los datos disponibles son de backend CPU.
- Opciones de despliegue: llama.cpp b13638 (llama-server con `--mmproj`), con backend CPU; vLLM, Ollama, TGI u otros no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Componente mmproj | Tamano de archivo | Plan CPU a 256 tokens | Similitud coseno media vs BF16 | Licencia |
|---|---:|---:|---:|---|
| Compact (paulccg) | 953,67 MiB | 1.013 MiB | 0.9269 | Apache 2.0 |
| Wide (paulccg) | 1.023,98 MiB | 1.084 MiB | 0.9628 | Apache 2.0 |
| Meta INT4 | 1.587,19 MiB | 1.647 MiB | 0.9795 | No disponible en la informacion proporcionada |
| Unsloth BF16 | 3.674,30 MiB | 3.734 MiB | Referencia | No disponible en la informacion proporcionada |

No se dispone de comparativas con mmproj de otros modelos multimodales (por ejemplo, de familias distintas) en la informacion proporcionada.

## Limitaciones y advertencias

- Las variantes Compact y Wide son experimentales; la propia model card lo indica.
- La similitud coseno de features no equivale a calidad de OCR ni de respuestas; el rendimiento en tareas reales (ChartQA) no estaba cerrado.
- Compact presenta una caida notable en la imagen de camara (0,8788 frente a 0,9732 de Meta INT4), lo que sugiere mayor deriva en imagenes con detalle fino.
- Limitar los tokens de imagen a 256 ahorra memoria pero puede dificultar la lectura de texto pequeno.
- No se ha medido VRAM pico ni probado CUDA; los planes de memoria son estimaciones de buffers en CPU.
- La cache de texto puede consumir mas memoria que el mmproj completo en contextos largos.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles para este componente; dependen del modelo de texto Muse-Glimmer-1.5-30B.
- Licencia Apache 2.0 declarada en el repositorio; conviene verificar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- El repositorio no registra descargas ni likes, y el recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de la etiqueta 30B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paulccg/Muse-Glimmer-1.5-30B-mmproj-GGUF
- Descarga Compact: https://huggingface.co/paulccg/Muse-Glimmer-1.5-30B-mmproj-GGUF/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Compact-IQ4_XS.gguf
- Descarga Wide: https://huggingface.co/paulccg/Muse-Glimmer-1.5-30B-mmproj-GGUF/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Wide-IQ4_XS.gguf
- Calculadora de memoria: https://paul-cch.github.io/which-gguf/muse-glimmer/?vision=compact&cap=256
- MMProj INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/916bf4e6737f6e99751310a7d4c569f21da516aa/mmproj-Muse-Glimmer-1.5-30B-INT4.gguf
- MMProj BF16 de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/blob/3fd47b689ebdc2e160b537717cae869a85e1811a/mmproj-Muse-Glimmer-1.5-30B-BF16.gguf
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Herramientas de conversion y evaluacion: https://github.com/paul-cch/which-gguf/tree/13da2abc0e1fcb5cd7f4c7a0f5c038ef9698c589/tools/glimmer
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Documentacion de scikit-image: https://scikit-image.org/docs/stable/api/skimage.data.html
- Builds de texto de Magnitude: https://huggingface.co/magnitudedev/Muse-Glimmer-1.5-30B-GGUF/tree/a0b873f58bfa56735dbf948ca50f84178e1c7754/IQ3_XXS
