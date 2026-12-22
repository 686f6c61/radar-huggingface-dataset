# t4t455/so-hmoe-5gb

## Resumen

SO-HMoE 5GB es un paquete de despliegue publicado por el usuario t4t455 que empaqueta un núcleo cuantizado de Qwen2.5-7B-Instruct junto con un conjunto de adaptadores LoRA de rol, un bloque de voz (STT y TTS) y un manifiesto legible por máquina que describe una arquitectura de agentes jerárquica denominada Self-Orchestrating Hierarchical Mixture of Experts. El objetivo declarado es ofrecer un sistema completo y autocontenido de aproximadamente 5 GB que un motor de inferencia pueda reproducir sin configuración externa, leyendo el contrato desde las claves KV del GGUF o desde el manifiesto JSON.

El núcleo es un GGUF IQ4_XS de Qwen2.5-7B-Instruct de unos 4,0 GB, con metadatos `so_hmoe.*` incrustados que definen enrutado de roles, reinicio de contexto entre "pozos" de trabajo, modo de suspensión, ciclo Zero-Trust, protocolo de relevo y el manifiesto completo. Se acompaña de adaptadores LoRA r=8 en formato PEFT (safetensors) y GGUF, un modelo Whisper tiny multilingüe para reconocimiento de voz, una voz Piper en ruso y un motor en Python (`so_hmoe_engine.py`) que orquesta las fases.

Es relevante porque propone un patrón de orquestación multi-rol sobre un único modelo base de 7B en lugar de desplegar varios modelos especializados, orientado explícitamente a Windows con GPU AMD vía Vulkan y a un flujo de trabajo con voz. Conviene señalar que, según la propia model card, los adaptadores están inicializados de forma neutra (B=0), por lo que el comportamiento efectivo coincide con el del modelo base y la especialización depende por ahora de los prompts de sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-7B-Instruct) con orquestación jerárquica de roles mediante LoRA y manifiesto; el paquete se etiqueta como mixture-of-experts y agent-architecture |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-7B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | IQ4_XS para el núcleo GGUF; adaptadores en safetensors (PEFT) y GGUF |
| Idiomas soportados | Ruso (ru) e inglés (en); STT Whisper tiny multilingüe; TTS Piper en ruso |
| Licencia | Apache 2.0 (con la salvedad de la licencia de Qwen Research indicada por el autor para el modelo base) |
| Formato de pesos | GGUF (núcleo y adaptadores), safetensors (adaptadores PEFT), ONNX (TTS), GGML (STT) |

## Arquitectura y entrenamiento

El sistema se construye sobre Qwen2.5-7B-Instruct cuantizado a IQ4_XS mediante imatrix, con soporte de mmap para carga y descarga rápida del modelo. Sobre ese núcleo se define una capa de orquestación descrita en el manifiesto `so_hmoe_manifest.json` y duplicada en las claves KV del GGUF con prefijo `so_hmoe.*`: roles, prompts de sistema de cada "pozo", esquemas de parser, reglas de interrupción de emergencia y formato de microagentes. Cada rol opera en un pozo aislado cuyo contexto se reinicia al terminar, transfiriéndose únicamente el relevo mediante los protocolos `baton_v1` y `baton_v2`, que son inmutables y quedan registrados; su pérdida dispara una escalada de emergencia.

Los adaptadores LoRA tienen rango r=8 y cubren seis funciones: comandante de voz y enrutado, mediadores de departamento (código, diseño, analítica y traducción) con protocolo de consulta previa, expertos estrechos y generadores de parsers personales, fábrica de microagentes y cadenas dinámicas, auditor de seguridad con ciclo Zero-Trust y aprendizaje por reflexión que comprime experiencia en reglas. Según la model card, estos adaptadores son estructuralmente válidos pero neutros (B=0), de modo que el modelo se comporta como el Qwen2.5-7B-Instruct base; la especialización se consigue con prompts de sistema y se prevé un microentrenamiento nocturno para rellenar las deltas sin cambiar los formatos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en ruso e inglés, heredada de Qwen2.5-7B-Instruct.
- Orquestación multi-rol mediante pozos aislados con reinicio de contexto y transferencia por relevo (`baton_v1`/`baton_v2`).
- Enrutado de tareas entre departamentos (código, diseño, analítica, traducción) a través de adaptadores LoRA y prompts de sistema.
- Creación dinámica de microagentes y cadenas de tareas encadenadas.
- Ciclo de seguridad Zero-Trust con reglas de interrupción de emergencia definidas en el manifiesto.
- Aprendizaje por reflexión: compresión de experiencia en reglas de base de reflexión.
- Reconocimiento de voz (STT) con Whisper tiny multilingüe en formato GGML.
- Síntesis de voz (TTS) en ruso con Piper, voz `ru_RU-irina-medium` en ONNX.
- Modo de suspensión y reanudación del núcleo mediante mmap.
- Compatibilidad con `llama-server` y adaptadores LoRA en GGUF para inferencia con Vulkan.
- No se documenta soporte explícito de tool calling, function calling ni visión en la información disponible.

## Casos de uso

- Asistente de voz en escritorio Windows con GPU AMD: el paquete integra STT (Whisper tiny) y TTS (Piper en ruso), de modo que un flujo de entrada de audio a respuesta hablada puede montarse con `whisper-cli` y `piper` alrededor de `llama-server` con el núcleo IQ4_XS y el adaptador de comandante de voz.
- Enrutado de peticiones por departamento en un pipeline interno: el adaptador `department_mediators` y los prompts de pozo permiten clasificar una solicitud en código, diseño, analítica o traducción antes de enviarla a un ejecutor especializado, con el relevo registrado en `baton_v1`.
- Generación de parsers y extractores a medida: el adaptador `narrow_experts` está pensado para producir generadores de parsers personales, útil en tareas de extracción estructurada sobre documentos con esquemas cambiantes.
- Auditoría de seguridad en flujos automatizados: el adaptador `security_auditor` y el ciclo Zero-Trust con reglas de interrupción permiten insertar una etapa de validación entre la propuesta de una acción y su ejecución, con escalada ante pérdida de relevo.
- Automatización de tareas multi-paso con microagentes: la fábrica de microagentes y las cadenas dinámicas permiten descomponer una tarea en subtareas ejecutadas en pozos separados, reiniciando el contexto en cada uno para evitar arrastre de información irrelevante.
- Traducción ruso-inglés en flujos conversacionales: el soporte declarado de ambos idiomas y el adaptador de mediación de traducción permiten atender conversaciones bilingües con un único modelo de 7B cuantizado a IQ4_XS, apto para equipos con VRAM limitada.
- Prototipado de arquitecturas de agentes sin infraestructura adicional: el motor `so_hmoe_engine.py` incluye modo `--dry-run`, lo que permite validar el manifiesto, los pozos y el protocolo de relevo sin necesidad de tener llama.cpp instalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el núcleo: el GGUF IQ4_XS ocupa aproximadamente 4,0 GB en disco; la VRAM necesaria para inferencia completa depende de la longitud de contexto y del número de capas descargadas a GPU, datos no disponibles en la información proporcionada.
- El paquete completo ocupa 4,8 GB en el repositorio, incluyendo adaptadores, STT (75 MB) y TTS (60 MB).
- GPU objetivo declarada: Windows con GPU AMD mediante Vulkan, con `llama-server -m so-hmoe-5gb.gguf -ngl 99` para descargar capas a la GPU.
- No se especifican modelos concretos de GPU recomendados (A100, H100, RTX 4090 u otros) en la información disponible.
- Despliegue: `llama.cpp` / `llama-server` con backend Vulkan; adaptadores LoRA en GGUF cargados con `--lora`; STT con `whisper-cli`; TTS con `piper`; motor de orquestación en Python (`engine/so_hmoe_engine.py`).
- No se documentan latencias ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-HMoE 5GB (este paquete) | No disponible (núcleo Qwen2.5-7B-Instruct) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, GGUF + adaptadores + motor Python |
| Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | No disponible en esta ficha | Qwen Research / Apache 2.0 según release | Hugging Face, ampliamente disponible |
| Alternativas de 7B cuantizadas en GGUF | Variable | Variable | No disponible | Variable | Hugging Face |

La comparación directa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el propio Qwen2.5-7B-Instruct, del que este paquete hereda el comportamiento mientras los adaptadores permanezcan neutros.

## Limitaciones y advertencias

- Los adaptadores LoRA están inicializados con B=0 y son neutros: el comportamiento efectivo es el del Qwen2.5-7B-Instruct base, y la especialización por rol depende únicamente de los prompts de sistema hasta que se realice el microentrenamiento previsto.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos ni usarse para estimar VRAM.
- No hay benchmarks publicados que respalden mejoras de rendimiento frente al modelo base.
- Riesgo de alucinación inherente a un modelo de 7B cuantizado a IQ4_XS; la cuantización de 4 bits puede degradar tareas de razonamiento y código.
- Cobertura de idiomas limitada a ruso e inglés según la model card; el TTS incluido solo ofrece voz en ruso.
- La licencia Apache 2.0 del paquete convive con la licencia de Qwen Research indicada por el autor para el modelo base; conviene verificar las condiciones aplicables antes de uso comercial.
- El motor de orquestación (`so_hmoe_engine.py`) es un componente de ~26 KB incluido en el repositorio; su robustez en producción no está documentada.
- El protocolo de relevo `baton_v1`/`baton_v2` es inmutable y su pérdida provoca escalada de emergencia, lo que introduce un punto de fallo en flujos multi-rol.
- No se documentan soporte de tool calling, visión ni contexto máximo efectivo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/t4t455/so-hmoe-5gb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Piper TTS: https://github.com/rhasspy/piper
