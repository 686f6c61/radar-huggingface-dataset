# thdhst/my-python-coder-3b-GGUF

## Resumen
`thdhst/my-python-coder-3b-GGUF` es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3B) derivado de la familia Qwen2.5-Coder-3B-Instruct, según indica el nombre del archivo de pesos incluido en el repositorio. Está publicado por el usuario `thdhst` como un fine-tuning orientado a programación en Python y distribuido únicamente en formato GGUF cuantizado (Q4_K_M), lo que lo hace directamente ejecutable con llama.cpp y Ollama.

El repositorio incluye un `Modelfile` de Ollama y está etiquetado con `llama.cpp`, `llama-cpp`, `unsloth`, `gguf` y `endpoints_compatible`. El autor señala que el ajuste fino y la conversión a GGUF se realizaron con Unsloth. No se documentan detalles del dataset de ajuste, la licencia, los idiomas ni resultados de evaluación.

Su relevancia actual es limitada: se trata de un modelo muy reciente (creado el 27 de diciembre de 2026) con cero descargas y cero likes, sin model card técnica detallada. Resulta útil como ejemplo de fine-tuning ligero y despliegue local en hardware de consumo, pero no como referencia contrastada frente a los modelos base de la familia Qwen2.5-Coder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, inferido de los tags `qwen2`) |
| Parametros totales | 3.085.938.688 (aproximadamente 3B, según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento
El modelo se basa en Qwen2, una arquitectura transformer decoder-only con el esquema habitual de Qwen2.5-Coder-3B-Instruct (atención con query/key/value projections, RoPE, normalización RMSNorm y capas MLP SwiGLU), aunque la model card no detalla la configuración interna. El archivo publicado se llama `Qwen2.5-Coder-3B-Instruct.Q4_K_M.gguf`, lo que indica que parte de un checkpoint base ya ajustado para instrucciones y programación, al que el autor aplicó un fine-tuning adicional sobre datos no descritos.

Según la model card, el ajuste fino y la conversión a GGUF se hicieron con Unsloth, que el autor destaca como "2x faster". No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre técnicas específicas como decodificación especulativa o atención lineal. La única cuantización publicada es Q4_K_M, orientada a un equilibrio entre tamaño (el repositorio ocupa 1.9 GB) y calidad.

## Capacidades
- Generación de texto y de código Python, herencia directa del ajuste sobre Qwen2.5-Coder-3B-Instruct.
- Conversación multi-turno (etiqueta `conversational`).
- Ejecución en llama.cpp mediante `llama-cli -hf thdhst/my-python-coder-3b-GGUF --jinja`, lo que implica soporte de plantillas de chat con Jinja.
- Compatibilidad con endpoints tipo OpenAI (`endpoints_compatible`).
- Despliegue directo en Ollama mediante el `Modelfile` incluido.
- Tool calling y function calling: no confirmado (la model card no lo menciona; el tag `endpoints_compatible` no especifica herramientas).
- Modo de razonamiento ("thinking"): no disponible.
- Capacidades multimodales: no disponibles. La card incluye la plantilla `llama-mtmd-cli` genérica de Unsloth, pero no indica que el modelo tenga visión.
- Capacidades multilingües: no documentadas.

## Casos de uso
- Autocompletado y asistencia de código Python en el editor: el modelo puede recibir contexto de un archivo y generar fragmentos o explicaciones, integrándose mediante llama.cpp o un servidor compatible con OpenAI.
- Generación de scripts de automatización: para tareas repetitivas de procesamiento de archivos, scraping o limpieza de datos en entornos donde no se pueden enviar datos a la nube.
- Chat de soporte técnico sobre Python: con la etiqueta `conversational` y la plantilla Jinja activada, puede mantenersebo conversaciones sobre librerías como pandas, requests o pytest.
- Prototipado local en portátiles o equipos sin GPU dedicada: al ser un GGUF Q4_K_M de 1.9 GB, permite pruebas en CPU o en GPU de consumo con pocos recursos.
- Generación de tests unitarios sencillos: para funciones concretas de Python, el modelo puede proponer casos de pytest a partir de la firma y la docstring.
- Despliegue en Ollama como servicio interno ligero: el `Modelfile` incluido permite crear el modelo con `ollama create` y exponerlo a aplicaciones internas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 2,2-2,5 GB para la única cuantización publicada (Q4_K_M, 1.9 GB de pesos) más margen para el contexto KV.
- GPU de consumo: sí cabe en tarjetas con 4 GB o más (RTX 3050, GTX 1650 4 GB, RTX 4060, etc.) y en portátiles con GPU integrada reciente si se usa llama.cpp.
- GPU de servidor: sobre A100, H100, L40S o RTX 4090 el modelo ocupa una fracción mínima de la memoria y quedaría infrautilizado; no es su público objetivo.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`) y Ollama mediante el `Modelfile` incluido. No hay soporte documentado para vLLM ni TGI en formato GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thdhst/my-python-coder-3b-GGUF` | 3B | no disponible | no documentado | no disponible | GGUF Q4_K_M en HF; 0 descargas |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | 32.768 (según documentación pública de Qwen; no verificable en esta ficha) | benchmarks публиados por Qwen | Apache 2.0 (según documentación pública) | HF y múltiples formatos |
| DeepSeek-Coder-1.3B / 6.7B | 1,3B / 6,7B | 4.096-16.384 según variante | benchmarks publicados | licencia propia | HF, GGUF comunitarios |
| StarCoder2-3B | 3B | 16.384 | benchmarks publicados | licencia BigCode OpenRAIL-M | HF, GGUF comunitarios |

La comparativa con los modelos base se basa en información pública no incluida en esta ficha; los datos del modelo analizado proceden únicamente de los metadatos y la model card disponibles. El fine-tuning no presenta métricas publicadas que permitan afirmar mejora sobre el base.

## Limitaciones y advertencias
- Licencia no disponible: no se puede confirmar si permite uso comercial. La licencia del modelo base (Qwen2.5-Coder-3B-Instruct) debería verificarse antes de cualquier despliegue.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el fine-tuning haya mejorado el modelo base o cómo afecta a tareas fuera de Python.
- Dataset de ajuste no documentado: se desconocen posibles sesgos, contaminaciones o problemas de licencia en los datos de entrenamiento.
- Riesgo de alucinación propio de modelos de 3B: especial cuidado en la generación de APIs, funciones de librerías poco comunes o versiones de paquetes.
- Idioma: la model card está en inglés y no documenta idiomas soportados; el rendimiento en castellano no está evaluado.
- Contexto no disponible: no se puede dimensionar el uso en tareas que requieran ventanas largas.
- Etiqueta `conversational` sin plantilla documentada: es necesario usar `--jinja` en llama.cpp o el `Modelfile` de Ollama para obtener el formato de chat correcto.
- Repositorio con cero descargas y única versión Q4_K_M: no hay otras cuantizaciones (Q5, Q8, FP16) ni versiones de referencia para comparar calidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/thdhst/my-python-coder-3b-GGUF
- Unsloth (herramienta usada para el ajuste fino y la conversión): https://github.com/unslothai/unsloth
- llama.cpp (motor de ejecución GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue mediante el `Modelfile` incluido): https://ollama.com
- Modelo base de referencia (Qwen2.5-Coder-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
