# syed-waleed-ahmed/fastapi-assistant-gguf

## Resumen
FastAPI Assistant GGUF es una adaptación del modelo Qwen2.5-Coder-1.5B-Instruct ajustada mediante LoRA para responder preguntas sobre el framework web FastAPI. Lo publica syed-waleed-ahmed y se distribuye como un único archivo GGUF cuantizado, listo para ejecutarse con llama.cpp o llama-cpp-python. El objetivo es ofrecer respuestas concisas con ejemplos de código mínimos sobre FastAPI, evitando la dispersión de un modelo generalista.

El modelo deriva de la familia Qwen2.5-Coder, de 1,5B de parámetros, y mantiene la plantilla de chat y el idioma inglés del modelo base. Se publica bajo licencia Apache 2.0 y ocupa 1,7 GB en el repositorio; la cuantización Q4_K_M requiere aproximadamente 1,0 GB de RAM, por lo que puede ejecutarse en CPU sin GPU dedicada.

Es relevante porque ilustra un caso de ajuste fino de nicho (LoRA con pérdida solo en los tokens de respuesta) empaquetado para despliegue ligero, con una compuerta de evaluación automatizada sobre 108 preguntas de FastAPI y un endpoint compatible con OpenAI en el repositorio de origen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer; ajuste LoRA sobre Qwen/Qwen2.5-Coder-1.5B-Instruct (la arquitectura base concreta no se detalla en la información disponible) |
| Parámetros totales | 1,5B (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (configurado en el ejemplo de uso; el modelo base admite más, pero la información no detalla el límite efectivo tras el ajuste) |
| Tipos de cuantización | GGUF cuantizado; el archivo referenciado es model-Q4_K_M.gguf |
| Idiomas soportados | Inglés (etiqueta language: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-Coder-1.5B-Instruct y se ajusta con LoRA usando pérdida solo en los tokens de respuesta (completion-only loss). La configuración de LoRA es r=16, alpha=32, dropout=0,05, aplicada a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se entrenó durante 3 épocas con tasa de aprendizaje 0,0002 y max_seq_length de 512. Los datos son pares de preguntas y respuestas curados sobre FastAPI incluidos en el directorio `data/` del repositorio de origen; el conjunto de evaluación (108 preguntas retenidas) no se usó para entrenamiento ni selección de checkpoints.

El ajuste se fusiona con los pesos base y se convierte a GGUF. La plantilla de chat del modelo base se almacena en el archivo GGUF, y el prompt de sistema empleado en entrenamiento, evaluación y servicio es el mismo: "You are a senior Python engineer specialized in the FastAPI web framework..." Según la model card, los marcadores de rol de la plantilla (`<|im_end|>`, `<|im_start|>`, `<|user|>`, `<|system|>`, `<|assistant|>`) son texto plano para este modelo, no tokens especiales, por lo que hay que detener la generación explícitamente en ellos para evitar que continúe con un turno inventado.

## Capacidades
- Generación de texto y código en inglés, orientada a preguntas y respuestas sobre FastAPI.
- Respuestas concisas con ejemplos de código mínimos y ejecutables.
- Conversación de un solo turno o multi-turno mediante plantilla de chat; el contexto configurado en el ejemplo es de 2.048 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe no disponible: etiquetado únicamente en inglés.
- Capacidades especiales: ninguna documentada fuera del ajuste de dominio FastAPI.

## Casos de uso
- Asistente de documentación de FastAPI en el editor: consultas puntuales sobre cómo declarar códigos de estado, dependencias o validaciones, con respuestas breves y ejemplos mínimos adecuados para pegar en el código.
- Integración en un IDE o plugin de autocompletado: al ser un GGUF de 1,5B y ~1,0 GB en Q4_K_M, puede ejecutarse en local en CPU o en portátiles sin GPU, respondiendo consultas de desarrolladores con baja latencia y sin salida a red.
- Endpoint interno de preguntas y respuestas: el repositorio de origen incluye servicio HTTP con streaming, recuperación sobre la documentación de FastAPI y endpoint compatible con OpenAI, útil para desplegar un asistente de equipo sin coste de API externa.
- Soporte a desarrolladores junior en revisión de código: el modelo puede explicar el uso de routers, middlewares o manejo de errores y señalar APIs relevantes; el contexto de 2.048 tokens limita el tamaño de los fragmentos analizados.
- Generación de ejemplos didácticos: creación de snippets de endpoints POST, autenticación o validación con Pydantic que luego revisa un desarrollador; la calidad del código requiere validación manual porque el modelo es propenso a inventar parámetros.
- Evaluación y benchmark de ajustes de nicho: el repositorio proporciona una compuerta automatizada (recuperación de palabras clave, validez sintáctica del código y ROUGE-L) sobre 108 preguntas, útil como referencia para comparar ajustes LoRA de dominio en modelos pequeños.
- Prototipado de agentes documentales: combinado con recuperación (RAG) sobre la documentación oficial, puede servir como capa de generación en un sistema de búsqueda semántica técnica, siempre que se valide la salida.

## Benchmarks y rendimiento
Los datos provienen de la compuerta de evaluación del autor sobre 108 preguntas retenidas de FastAPI, con decodificación greedy, evaluadas con transformers sobre el modelo no cuantizado y re-evaluadas con llama.cpp sobre el GGUF antes del despliegue.

| Métrica | Esta versión | Modelo base |
|---|---|---|
| Puntuación compuesta | 0,672 | 0,576 |
| Recuperación de palabras clave | 0,711 | 0,622 |
| Validez del código | 0,856 | 0,779 |
| ROUGE-L | 0,455 | 0,345 |

Las métricas son automáticas y léxicas: premian mencionar las APIs correctas y generar código que parsea, no la corrección funcional. La model card indica que la puntuación de validez de código del modelo base se recalculó con un evaluador más preciso (2.4.5), subiéndola de 0,721 a 0,779 y la puntuación compuesta de 0,558 a 0,576; las cifras de esta versión no cambiaron.

## Requisitos de hardware
- VRAM/RAM para inferencia: aproximadamente 1,0 GB de RAM con cuantización Q4_K_M, según la model card; el ejemplo recomienda ejecución en CPU con llama-cpp-python.
- GPU recomendadas: no se especifican; por el tamaño (1,5B en GGUF), cualquier GPU con unos pocos GB de VRAM podría alojarlo, aunque no hay datos de rendimiento en GPU en la información proporcionada.
- Cabida en GPU de consumo: sí, en principio cualquier GPU de consumo con al menos 2 GB de VRAM; el uso documentado es CPU.
- Opciones de despliegue: llama.cpp y llama-cpp-python (documentados); el repositorio de origen incluye servicio HTTP con endpoint compatible con OpenAI. No se documentan vLLM, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastAPI Assistant GGUF (este modelo) | 1,5B | 2.048 tokens (configurado) | Compuerta propia: 0,672 compuesto, 0,856 validez de código | Apache 2.0 | GGUF en Hugging Face, demo web y repositorio de código |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | No disponible en la información | Misma compuerta: 0,576 compuesto, 0,779 validez de código | Apache 2.0 | Hugging Face (formato original, no GGUF en este contexto) |
| Otros modelos de código de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Precisión limitada: con 1,5B de parámetros comete errores con frecuencia, incluido código que parsea pero usa APIs o parámetros inventados afirmados con confianza; hay que contrastar con la documentación oficial de FastAPI.
- Código generado no confiable: debe revisarse y ejecutarse únicamente en sandbox.
- Dominio restringido: entrenado solo para FastAPI y en inglés; las preguntas fuera de ámbito se responden brevemente indicándolo, según el prompt de sistema.
- Ventana de contexto de 2.048 tokens, insuficiente para archivos o conversaciones largas.
- Los marcadores de plantilla son texto plano; si no se aplican stop tokens, el modelo puede continuar con un turno inventado.
- Las métricas de evaluación son automáticas y léxicas, no miden corrección funcional; no hay evaluación humana documentada.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 con NOTICE: uso comercial permitido manteniendo atribución y avisos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/syed-waleed-ahmed/fastapi-assistant-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Demo en vivo: https://fastapi-assistant-edge.fastapi-assistant-edge.workers.dev
- Repositorio de código, pipeline de entrenamiento y servicio: https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model
- Model card completo: https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model/blob/main/MODEL_CARD.md
- Documentación: https://syed-waleed-ahmed.github.io/Niche-Finetuned-Model/
- Datos de entrenamiento: https://github.com/syed-waleed-ahmed/Niche-Finetuned-Model/tree/main/data
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- FastAPI: https://fastapi.tiangolo.com/
