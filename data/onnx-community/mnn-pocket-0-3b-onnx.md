# onnx-community/MNN-Pocket-0.3B-ONNX

## Resumen

MNN-Pocket-0.3B es un modelo de lenguaje compacto de aproximadamente 300 millones de parametros, desarrollado por el equipo taobao-mnn (Alibaba) y disenado conjuntamente con la pila de inferencia MNN para despliegue en dispositivos (on-device). Esta ficha concreta, `onnx-community/MNN-Pocket-0.3B-ONNX`, es una conversion automatica a formato ONNX del checkpoint original, orientada a su uso con Transformers.js en entornos web y Node.js. El modelo base es de tipo instruct (instruction-tuned) y esta pensado para asistentes locales, extraccion de datos y pipelines agenticos ligeros.

Arquitectonicamente es un transformer decoder-only de 28 capas, hidden size 896, atencion con GQA (14 cabezas de query y 2 de KV, head_dim 64) y FFN con activacion SiLU de dimension intermedia 2560. Soporta hasta 40.960 posiciones de contexto (32K recomendados en despliegue) y un vocabulario de 65.536 tokens con embeddings atados. Su interes principal radica en la relacion tamano/capacidad: segun la model card, obtiene la mejor media (50,00) en 11 benchmarks zh/en entre modelos de ~300M, superando a varios baselines de ~500M, y su build INT4 QAT ocupa solo 173 MB, con hasta 466 tokens/s de decodificacion en un iPad Pro M5.

La relevancia actual del modelo esta en la tendencia hacia la IA en el borde (edge AI): modelos sub-millon que quepan en movil, navegador o dispositivos embebidos sin conexion. La version ONNX aqui descrita facilita su integracion en aplicaciones web mediante Transformers.js, aunque el rendimiento optimo se obtiene con el runtime MNN nativo. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), GQA, FFN SiLU |
| Parametros totales | ~300M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 posiciones (32K recomendados en despliegue) |
| Tipos de cuantizacion | BF16 nativo; INT4 W4A16 (block 64) QAT en build MNN; GGUF F16/Q8_0/Q4_1; ONNX (esta version) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (esta version); safetensors, GGUF y MNN en el repo base |
| Capas | 28 |
| Hidden size | 896 |
| Cabezas de atencion | 14 query / 2 KV (GQA), head_dim 64 |
| FFN intermedio | 2560 (SiLU) |
| Vocabulario | 65.536 |
| Embeddings | atados entrada/salida |
| Plantilla de chat | ChatML (im_start / im_end) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo Qwen3, con 28 capas, atencion por grupos (GQA) con solo 2 cabezas KV para reducir el coste de memoria en inferencia, y FFN con activacion SiLU. El vocabulario de 65.536 tokens y los embeddings atados contribuyen a mantener el tamano reducido. La familia MNN-Pocket incluye variantes Base (pre-entrenada), SFT (supervision intermedia), instruct (esta), GGUF, MNN INT4 y una variante "Dec" no autorregresiva con adaptador LoRA y cabeza pointer que responde en un solo forward pass.

Segun la model card, el modelo fue entrenado con cuantizacion consciente (QAT) para el build INT4 W4A16 con bloque 64, lo que permite mantener calidad con un peso de solo 173 MB. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona un tech report en arXiv (2611.12311) donde presumiblemente se documentan estos detalles, pero su contenido no esta incluido en la informacion proporcionada. La innovacion principal es la co-disenacion con el runtime MNN para maximizar el throughput en hardware de borde, incluyendo soporte Metal en Apple Silicon.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Instrucciones generales y respuesta a preguntas en ingles y chino.
- Extraccion de datos estructurados a partir de texto (mencionado como caso de uso en la model card).
- Pipelines agenticos ligeros y de un solo paso.
- Capacidad bilingue equilibrada (mejor media en 11 benchmarks zh/en entre modelos de ~300M segun el autor).
- Contexto largo de hasta 32K tokens en despliegue.
- No se menciona soporte explicito de tool calling / function calling en la informacion disponible.
- No se menciona soporte de vision, audio ni modo thinking en la informacion disponible.
- No recomendado para razonamiento matematico avanzado ni generacion de codigo de largo alcance.

## Casos de uso

- Asistentes locales en movil: el modelo puede ejecutarse en un iPhone o iPad con el runtime MNN (build INT4 de 173 MB) para conversaciones multi-turno sin conexion, con latencia compatible con uso interactivo (hasta 466 tok/s en iPad Pro M5).
- Inferencia en navegador con Transformers.js: esta version ONNX permite integrar un chatbot directamente en una pagina web sin backend, usando WebGPU o WASM, adecuado para demos y asistentes de documentacion.
- Extraccion de datos estructurados: la model card lo indica como uso previsto; se puede usar para convertir texto libre en JSON o campos tabulares en pipelines de ingestion, gracias a su bajo coste y contexto de 32K.
- Preprocesamiento en pipelines agenticos: como primer eslabon de un sistema multi-agente, clasificando intenciones, resumiendo entradas o generando llamadas a herramientas antes de delegar en un modelo mayor.
- Asistencia embebida en dispositivos IoT o electrodomesticos: el peso de 173 MB en INT4 permite incluirlo en firmware de dispositivos con recursos limitados para interaccion por voz o texto en ingles/chino.
- Filtrado y moderacion local de contenido: clasificacion rapida de mensajes en el propio dispositivo, reduciendo la necesidad de enviar datos a la nube y mejorando la privacidad.
- Prototipado rapido de aplicaciones conversacionales: al ser Apache 2.0 y estar disponible en ONNX, GGUF y MNN, permite validar ideas en multiples plataformas sin coste de licencia.

## Benchmarks y rendimiento

La model card indica que MNN-Pocket-0.3B obtiene la mejor media (50,00) en 11 benchmarks zh/en entre modelos de ~300M, superando a varios baselines de ~500M, y reporta hasta 466 tokens/s de decodificacion en iPad Pro M5 con Metal (por encima del objetivo de 200 tok/s en tiempo real). Sin embargo, no se incluye en la informacion proporcionada la tabla detallada con resultados por benchmark (MMLU, HumanEval, GSM8K, etc.) ni los nombres exactos de los 11 benchmarks evaluados.

No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el build INT4 QAT ocupa 173 MB de pesos; en FP16/BF16 los pesos rondan los 600 MB. Con overhead de contexto y runtime, se puede estimar entre 0,5 y 1,5 GB de memoria en funcion de la longitud de contexto y la cuantizacion.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de moviles y portatiles. En GPU de escritorio, cualquier tarjeta con soporte WebGPU (integrada o dedicada) es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en GPU integradas y moviles.
- Opciones de despliegue: runtime MNN (recomendado para on-device), Transformers.js (esta version ONNX), llama.cpp (via GGUF), Transformers con PyTorch.
- Latencia y throughput: hasta 466 tokens/s de decodificacion en iPad Pro M5 (Metal) segun el autor. No se dispone de cifras para otras plataformas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B | ~300M | 40.960 (32K en despliegue) | Apache 2.0 | ONNX, safetensors, GGUF, MNN | Optimizado para on-device con MNN; bilingue zh/en |
| Qwen2.5-0.5B | ~500M | 32.768 | Apache 2.0 | safetensors, GGUF, ONNX | Mayor tamano, ecosistema amplio; no optimizado especificamente para MNN |
| SmolLM2-360M | ~360M | 8.192 | Apache 2.0 | safetensors, GGUF, ONNX | Enfoque en ingles; contexto menor |
| Gemma 3 270M | ~270M | 32.768 | Gemma license | safetensors, GGUF | Licencia no Apache; requiere aceptacion de terminos |

No se dispone de datos de benchmarks comparativos detallados en la informacion proporcionada para establecer una comparacion cuantitativa rigurosa con estas alternativas.

## Limitaciones y advertencias

- Modelo sub-millon: no recomendado para razonamiento matematico avanzado ni generacion de codigo de largo alcance, segun el propio autor.
- Riesgo de alucinacion inherente a modelos de este tamano; conviene validar salidas en produccion.
- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- La version ONNX es una conversion automatica del checkpoint original; puede no reproducir exactamente el comportamiento del build MNN optimizado.
- El rendimiento optimo (466 tok/s) se obtiene con el runtime MNN y hardware Apple; en Transformers.js u otros runtimes el throughput sera previsiblemente menor.
- No se documenta en la informacion disponible el proceso de alineacion (RLHF/DPO) ni los sesgos conocidos; se recomienda evaluar en el dominio de aplicacion antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben conservar los avisos de licencia correspondientes.

## Enlaces

- Hugging Face (esta version ONNX): https://huggingface.co/onnx-community/MNN-Pocket-0.3B-ONNX
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Coleccion MNN-Pocket: https://huggingface.co/collections/taobao-mnn/mnn-pocket-03b
- Repositorio MNN en GitHub: https://github.com/alibaba/MNN
- Documentacion MNN-LLM: https://github.com/alibaba/MNN/blob/master/transformers/README.md
- Tech report (arXiv): https://arxiv.org/pdf/2611.12311
- Documentacion de Transformers.js (pipeline text-generation): https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.TextGenerationPipeline
- Espacio de conversion a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
- Variante GGUF: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-GGUF
- Variante MNN INT4: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-MNN
- Variante Base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-Base
- Variante SFT: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-SFT
- Variante Dec (no autorregresiva): https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-Dec
