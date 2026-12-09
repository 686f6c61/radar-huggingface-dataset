# srmortal/SilentVision-52M

## Resumen

SilentVision-52M es un modelo de lenguaje conversacional bilingüe (inglés-árabe) publicado por el autor independiente srmortal (Youssef Mohamed Aly) bajo licencia Apache 2.0. Se trata de un modelo pequeño de 52.078.080 parámetros derivado de Qwen/Qwen2.5-0.5B, orientado a entornos de cómputo extremo como la Raspberry Pi Zero 2 W, con solo 512 MiB de RAM física y CPU ARM Cortex-A53 de cuatro núcleos a 1,0 GHz. El repositorio incluye pesos en safetensors, ONNX y GGUF, lo que facilita su despliegue en pipelines de inferencia ligeros y en dispositivos de borde.

El modelo se presenta como la variante pequeña de la familia SilentVision, cuyo componente principal es un sistema segmentado y de streaming basado en Qwen3-4B que carga una capa a la vez desde disco. La ficha actual corresponde al modelo de 52M, que sirve como base rápida y de referencia (baseline) dentro de esa arquitectura: según la model card, alcanza unos 14,28 tokens por segundo en la Raspberry Pi Zero 2 W con un consumo de RAM de aproximadamente 94,7 MB, en contraste con los 0,008 tok/s del sistema segmentado de 4B. Es relevante ahora porque demuestra que es posible ejecutar modelos conversacionales con soporte bilingüe inglés-árabe en hardware de menos de 100 MB de RAM, sin paginación ni swap.

La información disponible sobre este checkpoint concreto es limitada: la model card describe principalmente el sistema SilentVision-4B y sus componentes (motor de inferencia híbrido GGML/NumPy, motor simbólico AST, recuperación de conocimiento en SQLite y adaptadores LoRA), mientras que los detalles específicos del modelo de 52M se reducen a su tamaño, su base Qwen2.5-0.5B y sus métricas de rendimiento en borde. No se han publicado datos de benchmarks de calidad lingüística ni detalles del proceso de entrenamiento específico de este checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-0.5B; etiquetado como qwen2/qwen3 en los tags) |
| Parámetros totales | 52.078.080 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona un límite de 384 tokens para el seguimiento de entidades entre turnos en la fase de alineamiento, no la ventana máxima del modelo) |
| Tipos de cuantización | GGUF (Q4_K_M mencionado en el sistema); safetensors y ONNX en el repo |
| Idiomas soportados | inglés (en), árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 52M de parámetros construido a partir de Qwen/Qwen2.5-0.5B, según el campo de modelo base del repositorio. Los tags incluyen tanto qwen2 como qwen3, lo que sugiere compatibilidad declarada con ambas familias en el ecosistema SilentVision, aunque el dato real de safetensors y el modelo base apuntan a Qwen2.5-0.5B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO específicas para este checkpoint.

La model card describe un proceso de alineamiento en cinco fases aplicado al sistema SilentVision: núcleo de multiturno con enmascaramiento de pérdida en turnos de usuario y seguimiento de entidades entre turnos limitado a 384 tokens; seguridad epistémica y rechazo honesto ante consultas fuera de dominio o privadas; seguimiento estricto de restricciones negativas y estructurales; y estabilidad de marcos de code-switching entre árabe e inglés sin colapso de idioma. No queda claro si estas fases se aplicaron al modelo de 52M o solo al de 4B; la model card las presenta como parte del sistema general. El sistema completo incorpora además un motor simbólico AST determinista para expresiones aritméticas (latencia inferior a 0,7 ms y 100 % de exactitud en coincidencia exacta), recuperación de conocimiento factual en SQLite en disco con cero RAM y adaptadores LoRA opcionales de rango 32 para matemáticas, física e historia.

## Capacidades

- Generación de texto conversacional en inglés y árabe, con soporte de code-switching entre ambos idiomas.
- Conversaciones multiturno con seguimiento de entidades entre turnos (limitado a 384 tokens según la fase de alineamiento).
- Razonamiento aritmético delegado a un motor simbólico AST determinista con latencia inferior a 0,7 ms y exactitud del 100 % en coincidencia exacta (componente del sistema, no del modelo en sí).
- Recuperación de conocimiento factual sobre entidades del mundo, monedas y geografía mediante SQLite en disco (componente del sistema).
- Rechazo honesto ante consultas fuera de dominio o que solicitan información privada, según la fase de seguridad epistémica.
- Seguimiento estricto de restricciones negativas y estructurales en las respuestas.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponibles.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo cabe en menos de 100 MB de RAM y funciona en una Raspberry Pi Zero 2 W a 14,28 tok/s, por lo que puede integrarse en altavoces inteligentes, termostatos o dispositivos IoT con recursos muy limitados.
- Atención al cliente bilingüe en kioscos o terminales de bajo coste: al soportar inglés y árabe con code-switching, puede gestionar consultas de usuarios en ambos idiomas sin necesidad de infraestructura en la nube.
- Procesamiento de lenguaje natural en entornos sin conectividad: al ejecutarse localmente en ARM, es adecuado para aplicaciones de campo, agricultura o logística donde no hay acceso a internet.
- Filtrado y clasificación de texto en el dispositivo: su reducido tamaño permite preprocesar o clasificar mensajes antes de enviarlos a un modelo mayor, reduciendo el ancho de banda y la latencia.
- Prototipado rápido de aplicaciones conversacionales: al estar disponible en safetensors, ONNX y GGUF, puede desplegarse con llama.cpp, Ollama o TGI para validar flujos de diálogo antes de escalar a modelos mayores.
- Educación y demostraciones de IA en hardware asequible: sirve como modelo de referencia para enseñar inferencia en el borde, cuantización y despliegue en ARM en cursos y talleres.
- Sustituto ligero en pipelines de generación aumentada por recuperación (RAG): combinado con la recuperación SQLite del sistema SilentVision, puede responder preguntas factuales sobre geografía y monedas sin cargar un modelo grande en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad lingüística (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones físicas del sistema en Raspberry Pi Zero 2 W:

| Configuración | RAM activa | RAM libre | Velocidad de generación | Paginación/swap |
|---|---|---|---|---|
| SilentVision-4B streaming (Q4_K_M, GGML 4 hilos) | ~184 MB | ~230 MB | ~0,008 tok/s (limitado por I/O de SD) | Cero |
| SilentVision-4B streaming (Q4_K_M, 1 hilo) | ~184 MB | ~230 MB | ~0,005 tok/s | Cero |
| Baseline llama.cpp Q4_K_M (modelo de 52M) | ~95 MB | ~320 MB | 14,28 tok/s | Cero |
| Modelo de 52M (medición previa) | 94,7 MB | ~250 MB | 14,28 tok/s | Cero |

La model card indica que el modelo de 52M es aproximadamente 1.800 veces más rápido que el sistema segmentado de 4B en el mismo hardware, a costa de ser un modelo mucho menor.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 94,7 MB en cuantización Q4_K_M, según las mediciones del autor en Raspberry Pi Zero 2 W.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU ARM. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) puede ejecutarlo con holgura, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM; también en CPU y en dispositivos ARM de 512 MiB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, TGI y el runtime propio de SilentVision (backend llama_cpp o streaming). El repositorio incluye pesos en safetensors, ONNX y GGUF.
- Latencia y throughput estimados: 14,28 tok/s en Raspberry Pi Zero 2 W con llama.cpp Q4_K_M y cuatro hilos; no hay datos de latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilentVision-52M | 52,08 M | no disponible | en, ar | Apache 2.0 | Hugging Face (safetensors, ONNX, GGUF) |
| Qwen2.5-0.5B (base) | 494 M | 32.768 tokens (según Qwen) | multilingüe | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135 M | 8.192 tokens (según Hugging Face) | en (principalmente) | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | en (principalmente) | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5-0.5B es directa porque es su modelo base, pero SilentVision-52M es aproximadamente diez veces menor en parámetros. Frente a SmolLM2-135M y TinyLlama-1.1B, SilentVision-52M es más pequeño y está específicamente orientado a árabe e inglés y a hardware de 512 MiB, aunque no hay datos públicos de calidad que permitan comparar su rendimiento lingüístico. No se dispone de información sobre modelos comparables con soporte bilingüe inglés-árabe en este rango de tamaño.

## Limitaciones y advertencias

- El modelo es muy pequeño (52M de parámetros), por lo que su capacidad de razonamiento, conocimiento factual y coherencia en conversaciones largas es limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación elevado en preguntas factuales; el sistema SilentVision mitiga esto con recuperación en SQLite, pero el modelo por sí solo no garantiza respuestas veraces.
- El seguimiento de entidades entre turnos está acotado a 384 tokens según la fase de alineamiento, lo que limita la coherencia en conversaciones multiturno extensas.
- Idiomas soportados únicamente inglés y árabe; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- No se han publicado benchmarks de calidad, por lo que no es posible evaluar su rendimiento frente a alternativas con datos objetivos.
- La model card describe principalmente el sistema SilentVision-4B; los detalles específicos del checkpoint de 52M (datos de entrenamiento, proceso de alineamiento aplicado, ventana de contexto real) no están disponibles, lo que dificulta evaluar su idoneidad para producción.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor no ofrece garantías ni soporte; conviene validar el modelo en el dominio de aplicación antes de desplegarlo.
- El rendimiento en Raspberry Pi Zero 2 W (14,28 tok/s) se midió con llama.cpp y cuantización Q4_K_M; en otros hardware o configuraciones los números pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srmortal/SilentVision-52M
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo Qwen3-4B (referenciado en la model card del sistema): https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del sistema SilentVision-4B (referenciado en la model card): https://huggingface.co/srmortal/SilentVision-4B
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
