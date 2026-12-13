# wesjos/Nanbeige4.3-3B-HTML

## Resumen

Nanbeige4.3-3B-HTML es un ajuste fino supervisado (SFT) del modelo Nanbeige/Nanbeige4.3-3B, desarrollado por el usuario wesjos. Su peculiaridad es que responde con tarjetas HTML estructuradas en lugar de Markdown: genera un arbol de elementos `<div class="ai-view">` con clases como `.card`, `.callout`, `.stepper`, `.metric-group`, `.badge` y `.code-block`, pensado para renderizarse directamente en un navegador mediante la WebUI incluida en el repositorio. El modelo base es un transformer con bucles (looped transformer) de 4.170 millones de parametros totales, de los cuales 3.000 millones son no-embedding, con 22 capas aplicadas en dos pasadas.

El modelo incorpora modo de razonamiento activado por defecto: emite un bloque de cadena de pensamiento en ingles (etiquetas think) antes de la respuesta visible, y permite desactivarlo con `enable_thinking=False` para obtener respuestas directas mas rapidas. Esta disenado para instrucciones en ingles y chino, y su ventana de contexto alcanza los 524.288 tokens con RoPE theta de 120.000.000, lo que lo hace adecuado para tareas que requieren contexto muy largo.

Es relevante para desarrolladores que necesitan salidas estructuradas y visualmente ricas sin construir un pipeline de generacion de UI aparte, y para quienes trabajan con contextos masivos en un modelo de tamano contenido. La licencia Apache 2.0 facilita su uso comercial, y la existencia de una version GGUF cuantizada a Q4_K_M (2,4 GiB) permite ejecutarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 22 capas x 2 loops |
| Parametros totales | 4.169.800.704 (4,17 B); 3 B no-embedding |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | bf16 (pesos publicados); GGUF Q4_K_M en repo hermano |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 2 shards, 7,77 GiB); GGUF Q4_K_M disponible por separado |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: 22 capas que se aplican dos veces (`num_loops=2`), con 3.072 dimensiones ocultas, 48 cabezas de atencion y 8 cabezas KV (head_dim 128). El vocabulario es de 166.144 tokens con tokenizer SentencePiece; la ruta verificada de carga es el `LlamaTokenizer` lento (`use_fast=False`). El ajuste fino se realizo mediante LoRA con r=64, alpha=128, aplicado unicamente a las proyecciones `[q,k,v,o]_proj`, con 37,5 millones de parametros entrenables (0,90 % del total), posteriormente fusionados en los pesos base en bf16.

El entrenamiento SFT utilizo el dataset wesjos/mario-html-sft v3, compuesto por 2.611 muestras. La plantilla de chat (`chat_template.jinja`) no incluye prompt de sistema por defecto y emplea un prefill de etiquetas think al estilo Qwen3. Los parametros de muestreo por defecto son temperature 0.6, top_p 0.95 y top_k 20. No se dispone de informacion sobre el volumen total de tokens de entrenamiento del modelo base ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con salida en HTML estructurado (arbol de tarjetas con clases CSS predefinidas).
- Razonamiento en cadena de pensamiento (chain-of-thought) en ingles, emitido en un bloque separado antes de la respuesta visible; desactivable con `enable_thinking=False`.
- Generacion de componentes visuales: callouts, steppers, metric-groups, badges y bloques de codigo.
- Resolucion de problemas matematicos con desglose visual paso a paso.
- Instrucciones en ingles y chino.
- Conversaciones multi-turno con contexto muy largo (hasta 524.288 tokens).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes multi-paso.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Asistentes conversacionales con interfaz visual: el modelo genera directamente tarjetas HTML que pueden renderizarse en un navegador mediante la WebUI incluida, eliminando la necesidad de un pipeline separado de generacion de UI.
- Explicaciones matematicas didacticas: para consultas como "¿cuanto es 8,2 x 9,12 / 2,3?", el modelo produce un desglose visual con pasos (multiplicacion, division, redondeo) y metricas destacadas, util en plataformas educativas.
- Documentacion tecnica estructurada: la capacidad de generar bloques de codigo y callouts dentro de tarjetas HTML facilita la creacion de guias y tutoriales con formato enriquecido.
- Analisis de documentos largos: con 524.288 tokens de contexto, puede procesar libros completos, expedientes o bases de codigo extensas y devolver resumenes estructurados en formato de tarjeta.
- Prototipado rapido de interfaces: desarrolladores que necesitan generar maquetas HTML funcionales a partir de descripciones en lenguaje natural pueden usar el modelo para producir estructuras de tarjetas listas para renderizar.
- Chatbots de atencion al cliente con respuestas visuales: el modelo puede gestionar conversaciones multi-turno y presentar estados, metricas o pasos de resolucion en tarjetas claras para el usuario final.
- Despliegue en hardware de consumo: gracias a la version GGUF Q4_K_M (2,4 GiB), puede ejecutarse con llama.cpp en equipos sin GPU dedicada de gama alta, adecuado para demos locales y entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,4 GB para los pesos mas overhead de activaciones y cache KV; se recomienda un minimo de 12 GB para contexto moderado.
- VRAM estimada con cuantizacion Q4_K_M: aproximadamente 2,4 GiB para los pesos; cabe en GPUs con 4-6 GB.
- GPU recomendadas: A100 o H100 para contexto completo de 524.288 tokens y produccion; RTX 4090 (24 GB) para bf16 con contexto largo; RTX 3060/4060 (8-12 GB) para bf16 con contexto moderado o Q4_K_M con contexto amplio.
- Cabe en GPU de consumo: si, tanto en bf16 (RTX 3090/4090) como en Q4_K_M (practicamente cualquier GPU con 4 GB o mas).
- Opciones de despliegue: transformers con `trust_remote_code=True` (ruta verificada), llama.cpp para la version GGUF, y la WebUI FastAPI incluida en el repositorio (streaming SSE, separacion de think/content, renderizado HTML en vivo).
- Latencia y throughput: la model card reporta 137 tok/s y 4,46 s para 611 tokens en una ejecucion de demostracion con Q4_K_M, aunque no se especifica el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-HTML | 4,17 B (3 B no-embedding) | 524.288 | HTML estructurado | Apache 2.0 | Hugging Face, GGUF, LoRA |
| Nanbeige4.3-3B (base) | 4,17 B | 524.288 | Texto plano / Markdown | no disponible en la informacion | Hugging Face |
| Qwen3-4B | no disponible en la informacion | no disponible en la informacion | Texto plano / Markdown | no disponible en la informacion | no disponible en la informacion |

La comparativa con alternativas de la misma categoria queda limitada a los datos disponibles. El modelo base Nanbeige4.3-3B comparte arquitectura y contexto pero no produce HTML estructurado. No se dispone de datos de benchmarks que permitan comparar rendimiento con otros modelos de tamano similar.

## Limitaciones y advertencias

- La salida es HTML crudo: los clientes de texto plano mostraran el marcado sin renderizar; es necesario usar la WebUI incluida o cargar la hoja de estilos de tarjetas en una pagina.
- El modo de razonamiento esta activado por defecto y anade latencia; para respuestas rapidas debe desactivarse explicitamente con `enable_thinking=False`.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- El ajuste fino se realizo sobre solo 2.611 muestras, lo que puede limitar la variedad y robustez de las respuestas HTML en dominios no representados en el dataset.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso con agentes, lo que limita su uso en pipelines automatizados complejos.
- Requiere `trust_remote_code=True` y codigo personalizado (`configuration_nanbeige.py`, `modeling_nanbeige.py`), lo que implica revisar el codigo antes de ejecutarlo en produccion.
- Con transformers >= 5.x existe un problema conocido: el buffer no persistente `inv_freq` de RoPE queda sin inicializar (todo ceros en CUDA), lo que hace que RoPE se comporte como identidad y el modelo pierda informacion posicional. Es necesario reconstruirlo manualmente tras `from_pretrained`.
- La ruta verificada del tokenizer es el `LlamaTokenizer` lento (`use_fast=False`); el tokenizer rapido puede no estar validado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la generacion de HTML estructurado no exime de validar el contenido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Nanbeige4.3-3B-HTML
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Version GGUF (Q4_K_M): https://huggingface.co/wesjos/Nanbeige4.3-3B-HTML-GGUF
- Adaptador LoRA (sin fusionar): https://modelscope.cn/models/wesjos/Nanbeige4.3-3B-Mario-HTML-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/wesjos/mario-html-sft
