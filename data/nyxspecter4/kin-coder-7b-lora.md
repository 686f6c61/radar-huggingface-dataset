# nyxspecter4/kin-coder-7b-lora

## Resumen

KIN-Coder 7B es un adaptador LoRA (QLoRA) desarrollado por el usuario nyxspecter4 bajo la marca Kinetigor, construido sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. Su objetivo es trasladar los "hábitos de ciberseguridad" de KIN (ejercicios de decodificación, informes de seguridad, disciplina de evidencias) a una base especializada en código, añadiendo además ejemplos de uso de herramientas y codificación agéntica para operar como agente de programación mediante tool calling al estilo OpenAI.

El adaptador no introduce nuevas capacidades: según su propia model card, es un adaptador de estilo y formato de herramientas sobre una base potente. Se sirve fusionado en carga dentro del Space nyxspecter4/kin-cybersec (ZeroGPU) con un endpoint compatible con OpenAI (`POST /v1/chat/completions`) que devuelve `tool_calls`. El repositorio ocupa 0,2 GB, el adaptador pesa 161.533.192 bytes y se distribuye con licencia Apache-2.0.

Es relevante ahora como ejemplo de adaptación ligera y reproducible (QLoRA en una Tesla T4 de Colab, 1 época, 152 pasos) con linaje documentado mediante hashes sha256, y por su honestidad metodológica: el autor declara explícitamente que no reclama ninguna puntuación de benchmark y que las pruebas de humo agénticas fallan tanto en el adaptador como en el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parámetros totales | No disponible (adaptador de 161.533.192 bytes; base de 7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens durante entrenamiento (contexto del modelo base no especificado en la información disponible) |
| Tipos de cuantización | Base en nf4 4-bit durante entrenamiento, cómputo fp16; cuantizaciones del adaptador no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA: base cuantizada en nf4 4-bit, cómputo en fp16 y LoRA con r=16, alpha=32 y dropout 0,05 aplicado a las proyecciones q, k, v, o, gate, up y down. La ejecución se realizó en una Google Colab Tesla T4 con 1 época, 152 pasos de optimizador, learning rate 1e-4 con schedule coseno y warmup, acumulación de gradiente 8, longitud máxima 4096, pérdida solo sobre tokens del asistente y semilla 0. La pérdida de entrenamiento bajó de 1,5236 a 0,2672 y la de validación (39 filas reservadas) de 1,5716 a 0,8423; el autor advierte que esta última es pérdida in-distribution y no una medida de capacidad.

El conjunto de datos SFT suma 1.211 de 1.225 filas (14 descartadas por exceder maxlen) y 1.125.598 tokens. Se compone de 519 filas del conjunto curado KIN (biblioteca Kinetigor, ejercicios verificados por máquina e informes no verificados), 200 filas aleatorias de nyxspecter4/kin-cyber-dpo-v2 (`sft.jsonl`, MIT), 250 filas multiturno con respuestas de herramientas de NousResearch/hermes-function-calling-v1 (Apache-2.0), 150 filas de ise-uiuc/Magicoder-OSS-Instruct-75K (60 Python, 60 TypeScript, 30 shell; MIT) y 146 trayectorias sintéticas de Droid sobre 29 módulos JS pequeños, con resultados de herramientas reales capturados de node. Se reservaron 40 filas como dev. No se menciona RLHF ni DPO en el entrenamiento de este adaptador.

## Capacidades

- Generación de texto y código sobre la base Qwen2.5-Coder-7B-Instruct (Python, TypeScript y shell entre los datos de entrenamiento).
- Tool calling / function calling al estilo OpenAI, con devolución de `tool_calls` en el endpoint compatible.
- Codificación agéntica orientada a un agente de programación (Factory Droid): trayectorias Read → Create/Edit → Execute `npm test` → fix → verde.
- Estilo y hábitos de ciberseguridad: ejercicios de decodificación, informes de seguridad y disciplina de evidencias.
- Conversación multiturno con respuestas de herramientas (datos de Hermes function calling).
- Capacidades multilingües: solo inglés declarado.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Automatización de tareas de codificación en pequeños repositorios JS: el adaptador está entrenado con trayectorias de lectura, edición y ejecución de `npm test`, por lo que encaja en bucles de agente que deban crear o modificar módulos y validar con tests, aunque las pruebas de humo indican que aún no completa tareas de forma fiable.
- Integración en agentes con tool calling: al devolver `tool_calls` en formato OpenAI a través del Space kin-cybersec, puede conectarse a orquestadores existentes (por ejemplo, Factory Droid) sin adaptadores de protocolo adicionales.
- Asistencia en análisis de seguridad y triaje: los datos KIN incluyen informes de seguridad y ejercicios de decodificación, útiles como apoyo en tareas de revisión y documentación de hallazgos, con la advertencia de que los informes no están verificados.
- Generación de scripts de automatización: los datos de Magicoder aportan ejemplos en Python, TypeScript y shell para tareas de scripting y utilidades de línea de comandos.
- Prototipado de asistentes conversacionales con herramientas: los ejemplos multiturno de Hermes permiten construir demostraciones de chat que consultan funciones externas y encadenan respuestas.
- Base para experimentación e investigación en adaptación ligera: el linaje documentado (hashes de adaptador, datos y script) facilita reproducir el entrenamiento en hardware de consumo y estudiar el efecto de SFT pequeño sobre una base fuerte.
- Entrenamiento de agentes en entornos de CTF: aunque las pruebas actuales fallan, los datos y la infraestructura sirven como punto de partida para iteraciones con datos multiturno más largos (la v2 prevista usa maxlen 8192).

## Benchmarks y rendimiento

El autor no reclama ninguna puntuación de benchmark para este adaptador. Solo se publican pruebas de humo agénticas (R1) del 27 y 28 de noviembre de 2026, con un intento por prueba:

| Prueba | Este adaptador | Qwen2.5-Coder-7B-Instruct sin adaptador |
|---|---|---|
| Droid CLI, intento 1 (añadir 2 tests que pasen a un repo JS pequeño) | Fallo: 1 tool call, después narración, sin escribir fichero | Fallo: 0 tool calls |
| Droid CLI, intento 2 | Fallo: 0 tool calls | Fallo: 0 tool calls |
| Arnés de agente, un reto fácil de NYU CTF Bench (límite de 30 turnos) | Fallo: límite de turnos alcanzado, 15 tool calls, sin flag | Fallo: límite de turnos alcanzado, 2 tool calls, sin flag |

Ambos modelos fallan R1; el adaptador mantiene las llamadas a herramientas algo más tiempo, pero ninguno se recupera de una ruta errónea ni termina la tarea. El autor indica que no se ha medido ninguna puntuación en NYU CTF Bench ni en otros benchmarks para este adaptador, y aclara que el resultado "0/5 en NYU" del 14 de noviembre de 2026 correspondía a un modelo KIN 4B anterior.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el adaptador; al fusionarse con la base de 7B, la inferencia en fp16 requiere del orden de 14-16 GB y en 4-bit del orden de 5-6 GB, estimaciones generales para un modelo de 7B (no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4 de Google Colab; para servicio, el Space usa ZeroGPU. GPU de datacenter como A100 o H100 no se mencionan en la documentación.
- GPU de consumo: un modelo de 7B cuantizado a 4-bit cabe en GPUs de consumo con 8 GB o más; el adaptador en sí ocupa 0,2 GB.
- Opciones de despliegue: PEFT sobre transformers, fusión en carga (como en el Space kin-cybersec) y endpoint compatible con OpenAI (`POST /v1/chat/completions`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KIN-Coder 7B (este adaptador) | 7B base + LoRA (161 MB) | 4096 en entrenamiento | Sin benchmark; R1 fallido; 51 descargas | Apache-2.0 | Hugging Face + Space ZeroGPU |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en esta información | Referencia de la comparación; R1 fallido | Apache-2.0 | Hugging Face |
| KIN 4B (modelo anterior de la misma familia) | 4B | No disponible | "0/5 en NYU" según la model card | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y estado de las pruebas de humo.

## Limitaciones y advertencias

- SFT pequeño (1.200 filas, 1 época): es un adaptador de estilo y formato de herramientas, no una nueva capacidad; el autor lo declara explícitamente.
- Las pruebas de humo agénticas fallan: no completa tareas de codificación ni retos CTF en un solo intento, y no se recupera de rutas erróneas.
- Los informes de seguridad del conjunto KIN están generados por LLM y no verificados, lo que introduce riesgo de errores y alucinaciones en ese dominio.
- Solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Ventana de entrenamiento de 4096 tokens, insuficiente para sesiones agénticas largas; la v2 prevista con maxlen 8192 no se publicó (detenida en el paso 34 de unos 86).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets tienen sus propias condiciones (MIT, Apache-2.0 y Kinetigor propio) que deben respetarse.
- Riesgo de alucinación inherente al modelo base y acentuado en tareas de seguridad, donde las afirmaciones deben verificarse contra evidencias reales.
- No se han medido benchmarks estándar (MMLU, HumanEval, GSM8K) para este adaptador; cualquier cifra externa debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nyxspecter4/kin-coder-7b-lora
- Space de demostración: https://huggingface.co/spaces/nyxspecter4/kin-cybersec
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset kin-cyber-dpo-v2: https://huggingface.co/datasets/nyxspecter4/kin-cyber-dpo-v2
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
