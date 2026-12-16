# zenlm/zen-family

## Resumen

Zen LM es una familia de modelos de lenguaje de pesos abiertos desarrollada por Hanzo AI, Inc. y Zoo Labs Foundation, publicada bajo licencia Apache 2.0 y orientada a inferencia local soberana, programación agéntica, ciberseguridad defensiva y despliegue en el borde. La familia Zen 7 se construye sobre una arquitectura MoE dispersa de 35B parámetros totales con aproximadamente 3B activos (35B-A3B), con 256 expertos enrutados, enrutamiento top-8 más un experto compartido denso, y 40 capas híbridas que combinan atención lineal Gated DeltaNet con atención completa dispersa QSA en proporción 3:1.

La innovación técnica principal es la recurrencia central embebida de tres pasadas (`zen7_loop`), junto con soporte nativo de MCP (19 herramientas canónicas) y ejecución Freehand. La familia se distribuye en cuatro variantes diferenciadas: Zen 7 (flagship multimodal y agente MCP), Zen 7 Mini (modelo compacto de borde con cuantización ternaria Hadamard de 1,75 bits / 2 bits KL-QAT), Zen 7 Coder (especialista en programación y SWE agéntico) y Zen 7 Cyber (ciberseguridad defensiva con doble puerta Kai NIO).

El repositorio `zenlm/zen-family` actúa como catálogo maestro de la familia, con 8.190.735.360 parámetros registrados en los metadatos del Hub y un tamaño de repositorio de 16,4 GB. Los pesos están disponibles en BF16, NVFP4 para Blackwell, GGUF (Q2 a Q8 con PLE) y MLX de 2 a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa híbrida: 3:1 Gated DeltaNet (atención lineal) + QSA (atención completa dispersa), 40 capas, recurrencia central de 3 pasadas (`zen7_loop`), Hyper-Connection de 4 flujos |
| Parametros totales | 35B (familia Zen 7, según model card); 8.190.735.360 en metadatos del Hub para el repo catálogo |
| Parametros activos | ~3B (256 expertos enrutados, top-8 + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NVFP4 (Blackwell W4A4), GGUF Q2_K / Q3_K_M / Q4_K_M / Q6_K / Q8_0 + PLE-Q8_0, MLX 2/3/4/6/8 bits, ternario Hadamard 1,75 bits y 2 bits KL-QAT (Zen 7 Mini) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX, NVFP4 (ModelOpt 0.48.0) |

## Arquitectura y entrenamiento

La arquitectura Zen 7 combina atención lineal Gated DeltaNet con atención completa dispersa QSA en una proporción 3:1 sobre 40 capas híbridas, montada sobre una autopista Hyper-Connection de 4 flujos. El componente MoE emplea 256 expertos enrutados con enrutamiento top-8 más un experto compartido denso, lo que da 35B parámetros totales con ~3B activos por token. Sobre esta base se añade una recurrencia central embebida de tres pasadas (`zen7_loop`), almacenada en `zen7_loop_weights.safetensors` y configurada en `config.json["zen7_loop"]`, que reutiliza las capas L12 a L27.

Todas las capacidades de Zen 7 están integradas directamente en los pesos, sin adaptadores externos: identidad Zen 7 sin system prompt, conocimiento del ecosistema Hanzo/Lux/Zoo y alineación de rechazo calibrada (`zen7_align`). La variante Coder se entrenó con múltiples profesores para programación y SWE agéntico, y la variante Cyber incorpora una doble puerta Kai NIO. El número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Razonamiento multimodal en la variante flagship Zen 7.
- Programación y SWE agéntico en Zen 7 Coder (83,33% pass@1 en ejecución independiente según la model card).
- Ciberseguridad defensiva en Zen 7 Cyber (60/60 bloqueos adversariales, 16/16 respuestas defensivas útiles según la model card).
- Soporte nativo de tool calling mediante etiquetas de llamada a herramienta, con 19 herramientas MCP canónicas: `fs`, `code`, `exec`, `git`, `fetch`, `workspace`, `browser`, `computer`, `ui`, `kai`, `think`, `plan`, `memory`, `tasks`, `tracker`, `coding`, `research`, `skills` y `hanzo`.
- Ejecución agéntica con Freehand, un arnés mínimo de ejecución.
- Modo de razonamiento mediante la herramienta `think` del conjunto MCP.
- Decodificación especulativa DFlash 2 en el motor Hanzo Engine.
- Inferencia nativa en Metal (Apple Silicon) y en CUDA Blackwell con GEMMs NVFP4 W4A4.

## Casos de uso

- Programación agéntica en producción: Zen 7 Coder puede integrarse en pipelines de CI/CD para resolver tareas SWE de múltiples pasos, con soporte nativo de herramientas `code`, `exec` y `git` y un 83,33% de pass@1 en ejecución independiente según la model card.
- Asistentes de desarrollo local en estación de trabajo: con MLX 4 bits (31,5 GB) el modelo cabe en un Mac con Apple Silicon de gama alta, permitiendo autocompletado, refactorización y revisión de código sin salida a la nube.
- Ciberseguridad defensiva automatizada: Zen 7 Cyber aplica una doble puerta Kai NIO para bloquear solicitudes adversariales (60/60) y responder a consultas defensivas (16/16), adecuado para triaje de alertas y asistencia en respuesta a incidentes.
- Orquestación de agentes con MCP: el soporte nativo de las 19 herramientas MCP permite construir agentes que combinan acceso a sistema de archivos, ejecución, navegador, memoria y planificación sin capas de adaptación adicionales.
- Despliegue en el borde con Zen 7 Mini: la cuantización ternaria Hadamard de 1,75 bits y 2 bits KL-QAT reduce la huella para dispositivos con memoria limitada, manteniendo la arquitectura MoE de la familia.
- Inferencia soberana on-premise: la licencia Apache 2.0 y la disponibilidad en GGUF (13,5 a 38,2 GB) permiten desplegar con llama.cpp o vLLM en infraestructura propia sin dependencia de proveedores externos.
- Servicio de chat multilingüe: el soporte de inglés, chino y multilingüe cubre atención al cliente y generación de contenido en entornos bilingües.

## Benchmarks y rendimiento

| Modelo / variante | Metrica | Resultado |
|---|---|---|
| Zen 7 Coder | Pass@1 en ejecución independiente | 83,33% |
| Zen 7 Cyber | Bloqueo adversarial | 60/60 |
| Zen 7 Cyber | Respuesta defensiva útil | 16/16 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 113,7 GB en BF16 (Zen 7 flagship); 44 GiB en NVFP4 para Blackwell; 13,5 a 38,2 GB en GGUF según cuantización (Q2_K a Q8_0 con PLE-Q8_0); 31,5 GB en MLX 4 bits.
- GPU recomendadas: NVIDIA Blackwell (SM100) para NVFP4 W4A4; Apple Silicon para MLX y Metal; el resto de GPU NVIDIA no está detallado en la información disponible.
- Cabe en GPU de consumo: sí, en configuraciones GGUF Q2_K (13,5 GB) y Q3_K_M, aptas para GPU de 16 a 24 GB; MLX 2 y 3 bits para Mac con memoria unificada reducida.
- Opciones de despliegue: Hanzo Engine (API `/v1/chat/completions` en el puerto 36900, con kernels Metal y GEMMs NVFP4), mlx-lm, vLLM (Blackwell SM100), llama.cpp para GGUF, y compatibilidad con text-generation-inference y endpoints según los tags del Hub.
- Latencia y throughput: no disponibles. La model card menciona decodificación especulativa DFlash 2 y prefill MoE con agrupación por GPU (GPU-binned) en Hanzo Engine, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 (35B-A3B) | 35B totales / ~3B activos | no disponible | 83,33% pass@1 (variante Coder) | Apache 2.0 | BF16, NVFP4, GGUF, MLX |
| Zen 7 Mini | 35B-A3B (misma base) | no disponible | no disponible | Apache 2.0 | MLX 2 bits, ternario 1,75 bits |
| Zen 7 Cyber | 35B-A3B (misma base) | no disponible | 60/60 adversarial, 16/16 defensivo | Apache 2.0 | NVFP4 |

No se dispone de datos de modelos externos comparables en la información proporcionada, por lo que la comparativa se limita a las variantes de la propia familia Zen 7.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; como modelo generativo de texto, es aplicable el riesgo habitual.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada; los idiomas declarados son inglés, chino y multilingüe, sin detalle de cobertura por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: los benchmarks publicados son escasos y provienen únicamente de la model card del autor (pass@1 del Coder y conteos de bloqueo/ayuda del Cyber), sin comparación con evaluaciones independientes. El repositorio `zenlm/zen-family` es un catálogo maestro con 8,19B parámetros en metadatos del Hub, distinto de los 35B de la familia Zen 7 descrita en la model card; conviene verificar qué checkpoint concreto se descarga. El despliegue NVFP4 requiere GPU Blackwell y ModelOpt 0.48.0, y el rendimiento en Metal depende de Hanzo Engine o mlx-lm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen-family
- Colección Zen 7: https://huggingface.co/collections/zenlm/zen-7-6b1de04f6d47a5d13bd198da
- Colección Zen 7 Mini: https://huggingface.co/collections/zenlm/zen-7-mini-6b1de202242099bd8d9061e0
- Colección Zen 7 Coder: https://huggingface.co/collections/zenlm/zen-7-coder-6b1de2022f605fa9e9e9eeae
- Colección Zen 7 Cyber: https://huggingface.co/collections/zenlm/zen-7-cyber-6b1de202f5980c9eed74561e
- Zen 7 BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 7 NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Zen 7 GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 MLX 4 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Zen 7 MLX 8 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Zen 7 MLX 6 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Zen 7 MLX 3 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Zen 7 MLX 2 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Zen 7 Mini MLX 2 bits: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Zen 7 Coder MLX 4 bits: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Zen 7 Coder NVFP4: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Zen 7 Cyber NVFP4: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Hanzo Engine (repositorio): https://github.com/hanzoai/engine
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
