# SrtaMP/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario SrtaMP. Se trata de un trabajo de clase de segundo curso de DAM (Fundamentos de IA Generativa) cuyo objetivo es ofrecer versiones ligeras del modelo original listas para ejecutarse con llama.cpp y LM Studio en hardware modesto. El modelo base pertenece a la familia Qwen2.5 de Alibaba Cloud y cuenta con 494.032.768 parámetros, lo que lo sitúa en la gama de modelos de menos de mil millones de parámetros.

El repositorio incluye dos ficheros GGUF: una cuantización Q8_0 de 531,07 MB y otra Q4_K_M de 397,81 MB, generadas a partir de una conversión previa a F16 mediante `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp. La relevancia práctica de este tipo de cuantizaciones radica en que permiten desplegar un modelo conversacional en CPU o en GPUs de gama baja sin necesidad de infraestructura dedicada, a costa de una pérdida de calidad que en modelos tan pequeños como 0,5B puede ser notable.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio declara soporte para español e inglés. La plantilla de chat está embebida en el GGUF (`tokenizer.chat_template`), por lo que no requiere configuración adicional en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura del modelo base Qwen2.5-0.5B-Instruct; detalles finos no disponibles en la información proporcionada) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF); el proceso pasa por F16 intermedio |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con plantilla de chat embebida |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base Qwen/Qwen2.5-0.5B-Instruct, que es un transformer decoder-only de 0,5B parámetros entrenado por Alibaba Cloud. La información proporcionada no detalla la arquitectura interna del modelo base (número de capas, dimensiones de atención, mecanismos de normalización, etc.), ni los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco se describe ninguna innovación técnica específica del modelo base en la información disponible.

El proceso de cuantización documentado en la model card es el siguiente: primero se ejecuta `convert_hf_to_gguf.py` (llama.cpp, commit `58a8fd55d`) para obtener un fichero F16, y después se aplica `llama-quantize` (llama.cpp build 13494, commit `22089e2be`) para generar las versiones Q8_0 y Q4_K_M. No se indica el método de calibración ni los parámetros exactos usados en `llama-quantize` más allá de los tipos de cuantización resultantes.

## Capacidades

- Generación de texto conversacional en español e inglés, con plantilla de chat embebida en el GGUF.
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 0,5B parámetros.
- Generación de código y matemáticas elementales, con calidad reducida respecto a modelos de mayor tamaño.
- Soporte de conversaciones multi-turno mediante la plantilla de chat incluida.
- Ejecución local en CPU y en GPU de gama baja mediante llama.cpp y LM Studio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Asistente conversacional local en equipos sin GPU dedicada: el fichero Q4_K_M (397,81 MB) puede cargarse en LM Studio o llama.cpp sobre CPU con RAM moderada, ofreciendo respuestas en español e inglés para tareas de chat sencillas sin depender de la nube.
- Prototipado educativo de pipelines de IA generativa: el repositorio sirve como ejemplo reproducible de conversión HF a GGUF y cuantización con llama.cpp, útil en asignaturas o talleres de fundamentos de IA generativa.
- Pruebas de integración de plantillas de chat: al incluir `tokenizer.chat_template` en el GGUF, permite validar el flujo de conversación multi-turno en clientes compatibles sin configurar manualmente el formato de prompt.
- Generación de texto de bajo coste en entornos embebidos o de recursos limitados: el tamaño reducido del fichero Q4_K_M facilita su distribución y carga en dispositivos con poca memoria.
- Clasificación y resumen de textos breves en español: el modelo puede usarse para tareas de extracción o resumen de documentos cortos, siempre que se acepte la pérdida de calidad propia de un modelo de 0,5B.
- Evaluación comparativa de cuantizaciones: el repositorio incluye dos niveles (Q8_0 y Q4_K_M), lo que permite medir empíricamente la degradación de calidad y el ahorro de memoria entre ambos en un mismo equipo.
- Base para fine-tuning ligero o experimentación con LoRA: al estar bajo licencia Apache 2.0, puede servir como punto de partida para ajustes en tareas específicas de bajo presupuesto computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una batería de 8 preguntas con temperatura 0 en LM Studio, pero los resultados aparecen como marcadores sin rellenar (`Q8_0 x/8`, `Q4_K_M x/8`) y la velocidad también queda como marcador (`<tok/s Q8_0>` y `<tok/s Q4_K_M>`), por lo que no hay cifras verificables.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,53 GB para Q8_0 y 0,40 GB para Q4_K_M solo en pesos; hay que sumar el overhead del runtime (contexto, KV cache y buffers de llama.cpp), que en la práctica suele situar el consumo total en torno a 1-2 GB según la longitud de contexto configurada.
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, cualquier GPU con al menos 2 GB de VRAM es suficiente, incluidas integradas como Intel Arc (mencionada en la model card).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer actual (RTX 3050, RTX 4060, GTX 1650, Intel Arc, etc.) y también en CPU.
- Opciones de despliegue: llama.cpp, LM Studio (la model card indica `lms import qwen05-Q4_K_M.gguf --copy`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles; la model card deja los valores de tokens/s como marcadores sin rellenar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SrtaMP/Qwen2.5-0.5B-Instruct-GGUF | 494 M | no disponible | Apache 2.0 | GGUF (Q8_0, Q4_K_M) | Cuantización comunitaria del base Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible en la información proporcionada | Apache 2.0 | safetensors | Modelo base original de Alibaba Cloud |
| Otros modelos de ~0,5B (p. ej. familias Llama 3.2 1B o Gemma 2 2B) | 1-2 B | no disponible | licencias variables | safetensors/GGUF | Alternativas de tamaño cercano; no se dispone de datos comparativos en la información proporcionada |

La comparativa se limita a señalar que este repositorio es una derivación cuantizada del modelo base Qwen2.5-0.5B-Instruct; no se dispone de datos de rendimiento que permitan comparar objetivamente con alternativas.

## Limitaciones y advertencias

- Modelo muy pequeño (0,5B parámetros): la calidad de razonamiento, código y matemáticas es limitada incluso en precisión completa, y la cuantización a 4 bits (Q4_K_M) puede degradarla aún más.
- Validación insuficiente: la model card reconoce que la validación se hizo con pocas preguntas (8), una sola ejecución y un solo equipo, y además los resultados quedaron sin rellenar; no hay evidencia publicada de calidad.
- Riesgo de alucinación elevado, propio de modelos de este tamaño, especialmente en preguntas factuales o de conocimiento específico.
- Longitud de contexto no documentada en la información proporcionada; conviene consultar la model card del modelo base antes de usarlo en tareas que requieran ventanas largas.
- Soporte multilingüe declarado para español e inglés, pero sin evaluación publicada de calidad en español; el rendimiento en español puede ser inferior al del inglés.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir las condiciones de la licencia (atribución, aviso de cambios) y verificar la licencia del modelo base.
- Repositorio de carácter académico y comunitario, sin mantenimiento garantizado ni soporte del autor original de Qwen.
- No se documenta soporte de tool calling, agentes ni funciones avanzadas; no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SrtaMP/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp (repositorio del runtime utilizado): https://github.com/ggerganov/llama.cpp
- LM Studio (cliente mencionado en la model card): https://lmstudio.ai
