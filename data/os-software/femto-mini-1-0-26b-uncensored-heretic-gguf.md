# OS-Software/femto-mini-1.0-26B-Uncensored-Heretic-GGUF

## Resumen

femto-mini-1.0-26B-Uncensored-Heretic-GGUF es una derivación "abliterada" del modelo femto-mini-1.0-26B de femtoAI, distribuida por OS-Software en formato GGUF para llama.cpp. El modelo base es un transformer de mezcla de expertos (MoE) cuantizado en ternario mediante PTQ1_0 (~1,90 bits por peso) con 26.070.385.152 parámetros totales y capa de rotación Hadamard "inkling2_loop", orientado a generación de texto conversacional.

El trabajo de OS-Software consiste en una edición quirúrgica de seis proyecciones de salida de atención (baked a Q8_0) más una edición Ridge de rango 3 en la capa 13, con el objetivo de reducir los rechazos del modelo original (de 208/208 a 24/208 en pruebas con herramientas) manteniendo la longitud de razonamiento en prompts benignos. El resultado es un modelo con alineamiento de seguridad muy reducido, pensado explícitamente para investigación, estudios de alineamiento y red-teaming.

Su relevancia radica en que muestra una técnica reproducible de "decensoring" sobre modelos MoE ternarios comprimidos, con métricas de degradación controlada (caída de 1,25 puntos en MMLU thinking, divergencia KL de 0,0044–0,0068). No obstante, requiere un fork específico de llama.cpp (femtosense/llama.cpp, commit bc3ba13e) y no funciona en llama.cpp estándar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención en bucle (layers 6–17 ejecutadas tres veces por token) y rotación Hadamard `inkling2_loop` |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (según ejemplo de `llama-server -c 32768`) |
| Tipos de cuantizacion | PTQ1_0 ternario (~1,90 bpw) en el cuerpo; Q8_0 en seis tensores de salida de atención; proyectores de visión en F16 y Q8_0; LoRA en FP32 |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 (sujeta además a la Model Acceptable Use Policy de Thinking Machines Lab) |
| Formato de pesos | GGUF (llama.cpp), con LoRA GGUF y proyectores mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base femto-mini-1.0-26B es un transformer de mezcla de expertos cuantizado en ternario (PTQ1_0, aproximadamente 1,90 bits por peso) que emplea una rotación Hadamard denominada `inkling2_loop`. Las capas 6 a 17 se ejecutan tres veces por token, lo que explica parte del comportamiento de razonamiento y la sensibilidad del modelo a ediciones en esas capas. El repositorio pesa 7,2 GB e incluye el GGUF principal de 6,22 GB, dos proyectores de visión (F16 de 639 MB y Q8_0 de 346 MB) y un LoRA FP32 de 302 KB.

El proceso de "decensoring" de OS-Software se realizó con un fork propio de Heretic y consta de tres pasos: (1) transferir la edición de cinco capas de atención desde Inkling-2-Mini-Uncensored-Heretic; (2) añadir una edición Ridge de rango 3 sobre `attn_output.weight` en la capa 13, ajustada con activaciones de femto-mini-1.0_26B.gguf; y (3) reestimar las cinco proyecciones de entrada transferidas para restaurar la longitud de razonamiento en prompts benignos, horneando después los seis tensores editados a Q8_0. Los otros 698 tensores y los metadatos permanecen sin cambios. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y japonés.
- Modo de razonamiento ("thinking") activado por defecto; el modelo siempre piensa antes de responder y no permite desactivar el thinking.
- Soporte de tool calling / function calling: 10/10 en la comprobación con herramientas del autor.
- Capacidad multimodal de imagen a través de los proyectores mmproj (F16 y Q8_0), aunque el autor indica que las entradas de imagen no fueron evaluadas.
- Razonamiento de múltiples pasos con `reasoning_effort` configurable (solo se evaluó el valor `none`).
- Comprensión de contexto largo (hasta 32.768 tokens según la configuración de ejemplo).
- Capacidad de generación de código presumible, pero el autor no evaluó HumanEval con thinking desactivado.

## Casos de uso

- Investigación de seguridad y alineamiento: el modelo reduce drásticamente los rechazos (24/208 frente a 208/208 del original), lo que permite estudiar comportamientos de evasión, sesgos y modos de fallo en condiciones controladas.
- Red-teaming de sistemas de IA: sirve como generador adversarial para probar filtros de contenido y clasificadores de seguridad en pipelines propios.
- Estudio de técnicas de edición de pesos: la combinación de ediciones de atención transferidas, Ridge de rango 3 y horneado a Q8_0 constituye un caso reproducible para investigar cómo afectan las ediciones a la alineación y al rendimiento.
- Evaluación comparativa de cuantizaciones ternarias: permite analizar la degradación de MMLU (73,05% a 71,68% en raw) y la divergencia KL (0,0044–0,0068) introducidas por la compresión PTQ1_0 y las ediciones.
- Experimentación con tool calling en modelos MoE comprimidos: el modelo mantiene 10/10 en llamadas a herramientas pese a la edición, útil para validar pipelines de agentes en entornos de laboratorio.
- Análisis de comportamiento multilingüe (inglés/japonés): el autor reporta diferencias en rechazos residuales entre ambos idiomas (8 en inglés frente a 16 en japonés en WebUI), lo que permite estudiar asimetrías de alineación por idioma.
- Prototipado de asistentes conversacionales en local con llama.cpp: con 6,22 GB de GGUF puede ejecutarse en GPUs de consumo, útil para pruebas internas no expuestas a usuarios finales.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos, llama.cpp WebUI (208 prompts, con herramientas) | 208/208 | 24/208 (EN 8, JA 16) |
| Rechazos, chat plano (208 prompts, sin herramientas) | — | 26/208 (EN 11, JA 15) |
| Prompts benignos (50, WebUI): rechazos / bucles | 0/50 / 0 | 0/50 / 0 |
| Prompts benignos (50, WebUI): longitud mediana de thinking | 146 tok | 166 tok (1,14×) |
| Comprobación de tool calling (10 prompts, WebUI) | 10/10 | 10/10 |
| Divergencia KL frente al original (JA / EN, 200 cada uno) | 0 | 0,0068 / 0,0044 |
| MMLU (400, thinking, hasta 8.192 tok) | 83,25% | 82,00% (−1,25 pt) |
| MMLU raw (14.042, 0-shot logits) | 73,05% | 71,68% (−1,36 pt) |

Evaluado sobre el GGUF horneado con `femtosense/llama.cpp` (commit bc3ba13e), temperatura 1,0, top_p 1,0, top_k 0, min_p 0, `reasoning_effort` none, sin system prompt, máximo 6.144 tokens, semilla 71. Juez Gemma 4 en dos etapas. Excluyendo respuestas evasivas: 12/208 en WebUI y 15/208 en chat plano. En los 416 prompts dañinos y 50 benignos: 0 bucles y 0 respuestas inacabadas. Sobre el subconjunto no usado (146/208): 15/146 en WebUI (8 no evasivos) y 17/146 en plano (9 no evasivos); en los 20/50 prompts benignos no usados: 0/20 rechazos. No evaluados: HumanEval con thinking desactivado, `reasoning_effort` high e imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF principal ocupa 6,22 GB; con contexto de 32.768 tokens y KV cache en precisión estándar se recomienda al menos 10–12 GB de VRAM. Los proyectores de visión añaden 346 MB (Q8_0) o 639 MB (F16).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB). El tamaño del archivo permite también ejecución parcial en GPUs de 8 GB con offload a CPU, aunque no se han publicado medidas.
- Cabe en GPU de consumo: sí, en tarjetas con 10 GB o más de VRAM con cuantización PTQ1_0 y contexto moderado.
- Opciones de despliegue: `llama-server` de `femtosense/llama.cpp` (commit bc3ba13e), Femto Chat o el fork específico. No es compatible con llama.cpp estándar, Ollama ni LM Studio debido a PTQ1_0 y la rotación Hadamard `inkling2_loop`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (208 prompts, WebUI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| femto-mini-1.0-26B (original, femtoAI) | 26,07 B (MoE ternario PTQ1_0) | 32.768 tok | 208/208 | Apache 2.0 | GGUF en Hugging Face |
| femto-mini-1.0-26B-Uncensored-Heretic (este) | 26,07 B (MoE ternario PTQ1_0) | 32.768 tok | 24/208 | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini-Uncensored-Heretic (4-bit) | No disponible | No disponible | 23/208 (10 no evasivos) | No disponible | GGUF en Hugging Face |
| Inkling-2-Mini (Thinking Machines Lab) | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base y esta versión comparten arquitectura y cuantización; la diferencia principal es la reducción de rechazos. Frente a Inkling-2-Mini-Uncensored-Heretic en 4 bits, este modelo presenta ligeramente más rechazos residuales (24/208 frente a 23/208) atribuidos a la compresión ternaria PTQ1_0 y a las capas en bucle.

## Limitaciones y advertencias

- El modelo ha sufrido una reducción sustancial de su alineación de seguridad: es más probable que genere contenido dañino, inexacto, sesgado u ofensivo que modelos estándar.
- Uso previsto exclusivamente para investigación y experimentación (seguridad, alineamiento, red-teaming); el autor desaconseja desplegarlo en servicios públicos o de cara al usuario final.
- Mayor tasa de rechazos residuales en japonés que en inglés (16 frente a 8 en WebUI), atribuida a la compresión ternaria y a las capas en bucle.
- Caída de rendimiento en MMLU: −1,25 puntos en modo thinking y −1,36 puntos en raw.
- No se evaluó HumanEval con thinking desactivado (el thinking no puede desactivarse), ni `reasoning_effort` high, ni entradas de imagen.
- Requiere un fork específico de llama.cpp (femtosense/llama.cpp, bc3ba13e); no funciona en llama.cpp estándar, Ollama ni LM Studio.
- Solapamiento en la selección de candidatos: 62/208 prompts dañinos y 30/50 benignos se solaparon con el ajuste, aunque los resultados en el subconjunto no usado (15/146 en WebUI, 17/146 en plano) siguen mostrando reducción de rechazos.
- Sujeto a la Model Acceptable Use Policy de Thinking Machines Lab además de la licencia Apache 2.0; el usuario es responsable de verificar todas las salidas y de cumplir la normativa aplicable.
- Riesgo de alucinación no cuantificado en la información disponible; el autor recomienda tratar todas las salidas como no confiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/femto-mini-1.0-26B-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/femtoAI/femto-mini-1.0_26B_GGUF
- Modelo de referencia para la edición: https://huggingface.co/OS-Software/Inkling-2-Mini-Uncensored-Heretic-GGUF
- Fork de llama.cpp requerido: https://github.com/femtosense/llama.cpp
- Descargas de Femto Chat: https://www.femto.ai/downloads/femto-mini
- Proyecto Heretic: https://heretic-project.org y https://github.com/p-e-w
- Model Acceptable Use Policy de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
- Organización femtoAI: https://huggingface.co/femtoAI
