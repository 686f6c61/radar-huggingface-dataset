# VGribAI/Tensor-1.5-small-1224-gguf

## Resumen

Tensor 1.5 es un modelo de lenguaje conversacional compacto desarrollado desde cero por VGribAI. Se trata del primer modelo de la línea Tensor cuyo nombre no incluye el tamaño de parámetros, el primero entrenado exclusivamente en inglés y el primero distribuido como asistente completo (con ajuste supervisado) en lugar de como checkpoint base. La variante publicada en este repositorio es una cuantización en formato GGUF derivada de `VGribAI/Tensor-1.5-small-gguf`.

Con 50,26 millones de parámetros y una arquitectura decoder de estilo Qwen2 (12 capas, dimensión oculta 640, GQA con 8 cabezas de consulta y 2 de clave/valor, SwiGLU y embeddings atados), el modelo está diseñado para ejecutarse en hardware muy limitado: CPU, portátiles antiguos, placas SBC y teléfonos. Su contexto es de 512 tokens y la longitud de respuesta por defecto es de 64 tokens.

Es relevante como ejemplo de modelo "from-scratch" de escala mínima con vocabulario propio (4000 tokens BPE a nivel de byte) y licencia Apache 2.0, útil para experimentación educativa, prototipado en dispositivos de borde y estudios de escalado, no para tareas que requieran conocimiento factual fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo Qwen2 (12 capas, hidden 640, GQA 8 query / 2 KV heads, SwiGLU) |
| Parametros totales | 50.264.960 (50,26 M), embeddings atados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | f16 GGUF (esta variante); pesos originales en fp32 safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variante 1224); safetensors fp32 en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea un decoder transformer de estilo Qwen2 con 12 capas, dimensión oculta de 640, atención con 8 cabezas de consulta y 2 de clave/valor (GQA), activación SwiGLU y embeddings atados. El vocabulario es un BPE a nivel de byte de 4000 tokens entrenado específicamente para este modelo. La longitud de contexto es de 512 tokens y la respuesta por defecto se limita a 64 tokens.

El entrenamiento se realizó íntegramente en inglés, tanto el tokenizador como el preentrenamiento y el ajuste supervisado (SFT). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo ha pasado por SFT para convertirse en un asistente conversacional que respeta el formato de chat y termina su turno de forma autónoma.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat (`<|im_start|>` / `<|im_end|>`).
- Respuestas cortas, resúmenes rápidos y reescrituras simples.
- Charla ligera (chit-chat) de baja complejidad.
- Terminación autónoma del turno mediante los tokens de parada `<|im_end|>` (id 2) y `<|eos|>` (id 0).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; el modelo está entrenado exclusivamente en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional en dispositivos de borde: el modelo cabe en CPU, placas SBC y teléfonos, por lo que puede integrarse en aplicaciones locales de chat con respuestas de hasta 64 tokens y contexto de 512 tokens.
- Prototipado educativo de modelos from-scratch: sirve para estudiar el ciclo completo de tokenización, preentrenamiento y SFT en un modelo de 50 M de parámetros con licencia Apache 2.0.
- Resúmenes rápidos de textos muy cortos: con 512 tokens de contexto, puede condensar mensajes, notas o fragmentos breves en una o dos frases.
- Reescritura ligera de frases: útil para reformular textos cortos en inglés dentro de pipelines de preprocesado o normalización.
- Chit-chat en aplicaciones de demostración: permite mostrar un asistente funcional en entornos sin GPU y con requisitos mínimos de memoria.
- Evaluación de técnicas de cuantización GGUF: al disponer de pesos fp32 originales y una build f16 GGUF, es un caso práctico para medir el impacto de la cuantización en modelos pequeños.
- Integración en entornos con restricciones de memoria: el tamaño del repositorio (0,1 GB) facilita su despliegue en contenedores ligeros o sistemas embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una imagen de benchmarks (`bench.jpg`), pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 50,26 M de parámetros, los pesos en f16 ocupan aproximadamente 100 MB, por lo que la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU, portátiles antiguos, SBC y teléfonos.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna, aunque su diseño apunta a ejecución en CPU.
- Opciones de despliegue: formato GGUF compatible con llama.cpp y Ollama; también es cargable con la librería `transformers` (el repositorio declara `library_name: transformers` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas oficiales. Como referencia estructural, se comparan alternativas de escala similar o inferior:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tensor 1.5 small (esta ficha) | 50,26 M | 512 | inglés | Apache 2.0 | GGUF, safetensors |
| Modelos de la familia Qwen2 de menor tamaño | no disponible en la informacion | no disponible | multilingüe | no disponible | no disponible |
| Otros modelos from-scratch de escala similar | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Solo inglés: el tokenizador, el preentrenamiento y el ajuste están en inglés; no se espera que siga instrucciones en otros idiomas.
- Contexto muy limitado: 512 tokens, con respuestas por defecto de 64 tokens.
- Modelo muy pequeño: la model card advierte de que no tiene conocimiento factual fiable, ni capacidad aritmética ni razonamiento largo; las respuestas deben tratarse como texto, no como hechos.
- Riesgo de alucinación: alto en cualquier consulta que requiera datos verificables, dado el tamaño y la ausencia de conocimiento factual fiable.
- Sin memoria más allá de la ventana de contexto actual.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero no exime de las limitaciones técnicas anteriores.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- No se han publicado benchmarks que permitan validar el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/VGribAI/Tensor-1.5-small-1224-gguf
- Modelo base: https://huggingface.co/VGribAI/Tensor-1.5-small-gguf
