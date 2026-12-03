# Otozure/gemma4-e2b-bible-ONNX

## Resumen

`Otozure/gemma4-e2b-bible-ONNX` es una version cuantizada a 4 bits en formato ONNX de Gemma 4 E2B-it, el modelo multimodal compacto de Google, ajustado mediante QLoRA con Unsloth sobre un corpus de 9.504 pares de pregunta-respuesta de teologia cristiana procedentes de GotQuestions.org. El autor, Otozure, lo ha empaquetado especificamente para inferencia en el navegador con WebGPU y en Node.js a traves de `@huggingface/transformers` v4 (transformers.js), lo que permite ejecutar el modelo sin coste de GPU en servidor.

El modelo hereda del base Gemma 4 E2B-it la arquitectura multimodal (texto, vision y audio) y una ventana de contexto que el autor entrena a 4.096 tokens, aunque la longitud de contexto nativa del modelo base no se detalla en la informacion disponible. El ajuste fino se limita a las capas de atencion y MLP del decodificador de lenguaje, manteniendo congelados los codificadores de vision y audio y las capas de embeddings.

Su relevancia radica en dos factores: por un lado, demuestra un flujo completo de ajuste fino con Unsloth, fusion de LoRA, exportacion a ONNX opset 18 y cuantizacion INT4 con `MatMulNBitsQuantizer`; por otro, resuelve el problema practico de desplegar un LLM especializado en el cliente, con sharding de pesos que respeta el limite de 2 GB por `ArrayBuffer` de Chrome y cuantizacion INT4 numericamente estable para GPUs sin soporte de `shader-f16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje de 35 capas + codificador de vision + codificador de audio), exportado a ONNX opset 18 |
| Parametros totales | no disponible (modelo base Gemma 4 E2B-it; tamano del repo 4,9 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrenado con `max_seq_length=4096`) |
| Tipos de cuantizacion | INT4 (`q4`, `MatMulNBits`, block size 32, simetrica, `accuracy_level=4`) con activaciones FP32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | ONNX (`decoder_model_merged_q4.onnx`, `embed_tokens_q4.onnx`, `vision_encoder_q4.onnx`, `audio_encoder_q4.onnx`, con ficheros `.onnx_data` asociados) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B-it de Google, un transformer multimodal con un decodificador de lenguaje de 35 capas que combina capas con KV-cache de dimensiones de cabeza mixtas (256 y 512) y soporta `num_logits_to_keep`. Incluye ademas un codificador de vision y otro de audio, ambos heredados sin cambios del modelo original. El paquete ONNX replica el contrato multi-sesion de `onnx-community/gemma-4-E2B-it-ONNX`, con el decodificador (~1,33 GB), los embeddings (~1,68 GB), el codificador de vision (~107 MB) y el de audio (~181 MB).

El ajuste fino se realizo con QLoRA mediante Unsloth (`r=16`, `lora_alpha=16`, `lora_dropout=0`), aplicado unicamente a las capas de atencion y MLP del lenguaje, con vision, audio y embeddings congelados. Se entreno durante 1 epoca sobre 9.504 pares de pregunta-respuesta limpios, con `max_seq_length=4096`, `packing=True`, `train_on_responses_only`, programacion coseno (`lr=2e-4`, `warmup_steps=30`) y `adamw_8bit`. Posteriormente se fusiono el LoRA sobre los pesos base en `bfloat16` con `merge_and_unload`, se exporto el decodificador a ONNX con `attn_implementation="eager"` y se cuantizo directamente de FP32 a INT4. La cuantizacion INT4 con activaciones FP32 evita el desbordamiento en FP16 que afecta a Gemma 4 y mantiene compatibilidad con GPUs que no exponen `shader-f16`.

## Capacidades

- Generacion de texto conversacional especializado en pregunta-respuesta de teologia cristiana.
- Razonamiento y respuesta multi-turno mediante plantilla de chat (`apply_chat_template`).
- Procesamiento de imagen y texto (`image-text-to-text`), heredado del codificador de vision del modelo base.
- Procesamiento de audio, heredado del codificador de audio del modelo base.
- Inferencia 100% en cliente: navegador con WebGPU o WASM/CPU, y Node.js.
- Streaming de tokens mediante `TextStreamer`.
- Generacion con parametros de muestreo configurables (temperatura, top-p, top-k, penalizacion por repeticion).
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta modo thinking ni capacidades de agente multi-paso.

## Casos de uso

- Asistente de estudio biblico en navegador: el modelo responde preguntas teologicas directamente en la pagina web del usuario, sin enviar datos a un servidor, gracias a la inferencia WebGPU y al cacheado de pesos en el navegador tras la primera carga.
- Aplicacion educativa offline: despliegue en Node.js con `device: "cpu"` para entornos sin GPU, util en aulas o dispositivos con conectividad limitada.
- Demo interactiva de LLM en el cliente: integracion en una web de documentacion o portafolio para mostrar generacion de texto en tiempo real con `TextStreamer` y sin coste de infraestructura.
- Prototipado de asistentes especializados: punto de partida para experimentar con ajuste fino QLoRA sobre dominios concretos y exportacion a ONNX, reutilizando el pipeline documentado.
- Chat de preguntas frecuentes sobre doctrina: el ajuste sobre pares pregunta-respuesta de GotQuestions.org lo hace adecuado para responder consultas recurrentes con un tono consistente.
- Investigacion sobre cuantizacion INT4 en WebGPU: caso de referencia para evaluar `MatMulNBits` con block size 32 y activaciones FP32 en GPUs sin `shader-f16`.
- Extension de navegador o widget embebido: al no requerir backend, puede integrarse en una extension que responda dudas teologicas mientras el usuario navega.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Descarga total de pesos: aproximadamente 3,3 GB (el repositorio completo ocupa 4,9 GB).
- Inferencia en navegador: requiere WebGPU para aceleracion por GPU; alternativa WASM/CPU con rendimiento muy inferior.
- Los ficheros `.onnx_data` estan fragmentados para no superar el limite de 2 GB por `ArrayBuffer` de Chrome.
- VRAM estimada: no disponible de forma explicita; los pesos INT4 suman aproximadamente 3,3 GB, por lo que se necesita una GPU con al menos ese orden de memoria disponible para cargar todas las sesiones.
- GPU de consumo: compatible con GPUs que soporten WebGPU; el autor destaca compatibilidad con GPUs sin `shader-f16`, lo que amplia el rango de tarjetas validas.
- Despliegue en servidor: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI; el formato ONNX esta pensado para `@huggingface/transformers` v4 y ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Otozure/gemma4-e2b-bible-ONNX | no disponible (base E2B) | no disponible (entrenado a 4096) | ONNX INT4 | Gemma | Q&A teologico en navegador |
| google/gemma-4-E2B-it | no disponible (E2B) | no disponible | safetensors | Gemma | Modelo base multimodal generalista |
| onnx-community/gemma-4-E2B-it-ONNX | no disponible (E2B) | no disponible | ONNX | Gemma | Version ONNX sin ajuste fino |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo compacto de 4 bits y 2B efectivos: puede parafrasear citas biblicas de forma inexacta o perder matices teologicos; el autor recomienda verificar toda referencia contra el texto biblico primario.
- Riesgo de alucinacion en citas, versiculos y referencias doctrinales.
- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- El ajuste fino se limita a las capas de lenguaje: las capacidades de vision y audio son las del modelo base sin especializar.
- Uso previsto declarado: exploracion educativa y de investigacion; no esta disenado ni validado para produccion critica.
- Licencia Gemma Terms of Use: impone restricciones y obligaciones especificas para uso comercial; es necesario revisarlas antes de cualquier despliegue productivo.
- Proyecto comunitario independiente, no afiliado ni respaldado por GotQuestions Ministries; los datos de ajuste provienen de GotQuestions.org.
- La inferencia en navegador depende de WebGPU, cuya disponibilidad varia segun navegador, version y sistema operativo.
- Requiere una descarga inicial de aproximadamente 3,3 GB antes de poder cachear el modelo en el cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Otozure/gemma4-e2b-bible-ONNX
- Dataset de ajuste fino: https://huggingface.co/datasets/Otozure/gotquestionsdotorg
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base alternativo (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it
- Referencia ONNX comunitaria: https://huggingface.co/onnx-community/gemma-4-E2B-it-ONNX
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Fuente de los datos: https://www.gotquestions.org/
- Libreria transformers.js: https://github.com/huggingface/transformers.js
