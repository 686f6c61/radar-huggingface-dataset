# pvlabs/Hlupak-2-13M-Instruct

## Resumen

Hlupak-2-13M-Instruct es un modelo de chat de muy pequeno tamano (13,1 millones de parametros con embeddings atados, 10,4 millones sin ellos) entrenado desde cero por PingVortex Labs. Emplea una arquitectura de tipo Qwen3 con 10 capas, hidden size de 320, 5 cabezas de atencion y 1 cabeza KV (GQA), MLP SwiGLU de 832 y un vocabulario BPE personalizado de 8.256 tokens. Su ventana de contexto alcanza los 8.192 tokens y esta disenado exclusivamente para ingles.

Lo distintivo del modelo es su enfoque: en lugar de intentar memorizar hechos, aprende a usar dos herramientas (busqueda en Wikipedia y una calculadora) y a razonar antes de responder mediante un plan corto en etiquetas think. Tambien maneja seguimientos conversacionales breves del tipo "and of 64?" o correcciones como "no, I meant 36". Segun el autor, supera al anterior Hlupak-14M-Instruct en sus pruebas internas de chat (aproximadamente 16/20 frente a 10,5/20) pese a tener menos parametros.

Es relevante por su caracter experimental y educativo: demuestra que un modelo de 13M puede ejecutar un bucle de tool calling con planificacion explicita y desplegarse en un navegador mediante una exportacion ONNX int8. No obstante, sus propias limitaciones son notables: sin busqueda comete errores factuales y sus explicaciones, listas y poemas son debiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (10 capas, hidden 320, 5 cabezas de atencion, 1 cabeza KV, head dim 64, MLP SwiGLU 832) |
| Parametros totales | 13.094.720 (13,1M con embeddings atados; 10,4M sin ellos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Exportacion ONNX int8 incluida en `onnx/`; pesos safetensors en fp16 (uso recomendado `dtype=torch.float16`) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con atencion de consultas agrupadas (GQA): 5 cabezas de atencion y una sola cabeza KV, lo que reduce el coste de memoria del cache KV. Usa activacion SwiGLU en el MLP con dimension intermedia de 832 y un vocabulario BPE propio de 8.256 tokens que incluye tokens especiales para herramientas y razonamiento. La arquitectura sigue el diseno Qwen3 adaptado a una escala minima.

El preentrenamiento consumio 1.500 millones de tokens en una unica RTX 5060 Ti durante aproximadamente 3,3 horas: 1.350 millones a contexto de 1k y despues 150 millones a 8k. El corpus combina texto web educativo, articulos enciclopedicos, texto estilo libro de texto, matematicas, aritmetica sintetica, chat y transcripciones sinteticas de pensamiento y busqueda. El ajuste fino anadio unos 125 millones de tokens durante una epoca, con conversaciones en las que cada respuesta empieza por un plan corto en etiquetas think, chats con busqueda, chats con calculadora, seguimientos y correcciones, y un modo "tools off". No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat propio (`<|user|>`, `<|assistant|>`, `<|end|>`).
- Razonamiento explicito: cada respuesta comienza con un plan breve en etiquetas think antes de la respuesta final.
- Tool calling con dos herramientas: `search("query")` para busqueda en Wikipedia y `calc("expression")` para calculo aritmetico.
- Encadenamiento de hasta dos llamadas a herramientas por respuesta, con reinyeccion del resultado mediante `<|tool_result|>`.
- Seguimiento conversacional de referencias breves: "and of 64?", "no, I meant 36", "so what's the answer?".
- Aritmetica basica mediante calculadora: numeros, `+ - * / ^ ( )` y `sqrt()`.
- Modo sin herramientas: iniciando el chat con `<|system|>Tools are off.<|end|>`, responde de memoria y hace las cuentas en sus pensamientos.
- Capacidades multilingues: no disponibles (solo ingles).
- Vision, audio o modo thinking extendido: no disponibles.

## Casos de uso

- Demostraciones educativas de tool calling: el modelo ilustra de forma compacta el ciclo completo de planificacion, llamada a herramienta, lectura de resultado y respuesta, ideal para ensenar agentes a estudiantes.
- Inferencia en navegador: la exportacion ONNX int8 permite ejecutar el modelo del lado del cliente en una pagina web para asistentes ligeros sin backend.
- Prototipado rapido de pipelines de agentes: su formato de tokens de herramienta y su bucle de hasta dos llamadas sirven como banco de pruebas de bajo coste para orquestadores.
- Asistente de consulta factual con busqueda: conectando `search` a una API real de Wikipedia, responde preguntas enciclopedicas citando hasta tres resultados numerados.
- Calculadora conversacional: resuelve operaciones aritmeticas y seguimientos como "and of 64?" delegando en `calc`, util en interfaces de chat de bajo consumo.
- Evaluacion de tecnicas de entrenamiento a escala minima: sirve como referencia reproducible para estudiar como afectan el preentrenamiento y el ajuste fino con trazas sinteticas de pensamiento y herramientas.
- Pruebas de integracion con transformers y text-generation-inference: al ser compatible con endpoints y TGI, permite validar infraestructura de despliegue con un modelo de huella minima.

## Benchmarks y rendimiento

La model card menciona una evaluacion propia con scripts comunes y chats de prueba calificados a mano, pero el texto proporcionado se interrumpe antes de mostrar la tabla de resultados. Los unicos datos explicitos son la comparacion en pruebas internas de chat: aproximadamente 16/20 para Hlupak-2-13M-Instruct frente a aproximadamente 10,5/20 para Hlupak-14M-Instruct. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Evaluacion | Hlupak-2-13M-Instruct | Hlupak-14M-Instruct |
|---|---|---|
| Pruebas internas de chat (sobre 20) | ~16 | ~10,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp16 (13,1M parametros); practicamente despreciable en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU consumer; el autor entreno el modelo en una RTX 5060 Ti, lo que confirma que la inferencia cabe holgadamente en tarjetas de gama baja.
- Cabe en GPU consumer: si, en cualquier GPU con unos pocos cientos de MB libres, e incluso en CPU.
- Opciones de despliegue: transformers (fp16), ONNX Runtime con la exportacion int8 incluida, text-generation-inference (el modelo esta etiquetado como compatible con endpoints) y llama.cpp/Ollama solo si se genera una conversion GGUF, que no se menciona en la informacion disponible.
- Latencia y throughput estimados: no disponibles de forma numerica; por el tamano del modelo, la latencia sera muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Hlupak-2-13M-Instruct | 13,1M | 8.192 | Ingles | Apache 2.0 | Tool calling con busqueda y calculadora, plan en etiquetas think, ONNX int8 |
| Hlupak-14M-Instruct | ~14M | no disponible | Ingles | no disponible | Version anterior; el autor reporta ~10,5/20 en sus pruebas frente a ~16/20 del 13M |
| Hlupak-2-10M-Instruct | ~10M | no disponible | Ingles | no disponible | Version mas pequena de la misma familia, referenciada por el autor |

No se dispone de datos de benchmarks estandar ni de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sin acceso a busqueda, el modelo comete errores factuales con frecuencia; no debe usarse como fuente de conocimiento por si solo.
- Las explicaciones largas, las listas y la generacion creativa (poemas) son debiles segun el propio autor.
- Solo soporta ingles; no hay capacidades multilingues.
- Las penalizaciones por repeticion deben evitarse: penalizan digitos repetidos y rompen la aritmetica.
- El bucle de herramientas esta limitado a dos llamadas por respuesta en el ejemplo de uso; no se documenta un limite mayor.
- Es un modelo experimental y educativo, no validado para produccion con requisitos de fiabilidad.
- Riesgo de alucinacion inherente a su escala; el diseno mitiga parte del problema solo cuando las herramientas estan activas y bien conectadas.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantia de calidad ni de exactitud.
- La busqueda debe implementarse externamente; el modelo solo espera hasta tres resultados numerados con formato `[1] Titulo: primeras frases`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pvlabs/Hlupak-2-13M-Instruct
- Modelo base: https://huggingface.co/pvlabs/Hlupak-2-13M-Base
- Version anterior: https://huggingface.co/pvlabs/Hlupak-14M-Instruct
- Version menor: https://huggingface.co/pvlabs/Hlupak-2-10M-Instruct
- Organizacion: https://github.com/PingVortexLabs
