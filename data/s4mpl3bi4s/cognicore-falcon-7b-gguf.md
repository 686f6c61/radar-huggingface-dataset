# S4MPL3BI4S/CogniCore-Falcon-7B-GGUF

## Resumen

CogniCore-Falcon-7B-GGUF es una versión cuantizada en formato GGUF de CogniCore Falcon 7B, un ajuste fino (LoRA) del modelo base `tiiuae/falcon-7b-instruct` de 6.921.720.704 parámetros, orientado específicamente a casos de uso de asistente local con soporte de tool calling y function calling. Lo publica el usuario S4MPL3BI4S bajo licencia Apache-2.0 y está pensado para ejecutarse en `llama.cpp` y `llama-server` con plantilla Jinja embebida.

El modelo parte de la arquitectura FalconForCausalLM (transformer causal con Multi-Query Attention de 71 cabezas) y aplica una extensión de contexto de 2.048 a 4.096 tokens mediante interpolación lineal de RoPE (factor 2.0). El ajuste se realizó con LoRA nativo en BF16 (r=16, alpha=16) sobre las cuatro proyecciones lineales de atención y MLP del bloque Falcon, fusionado a escala 0.7.

Su relevancia radica en que empaqueta un modelo de 7B con plantilla de herramientas estructurada (`<tools>`, `<tool_call>`, `<tool_response>`) verificada con `llama-server --jinja`, lo que facilita integrarlo como asistente local con capacidades de invocación de herramientas sin depender de servicios en la nube. El repositorio incluye tres cuantizaciones (BF16, Q8_0 y Q4_K_M) con checksums SHA-256 publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal FalconForCausalLM con Multi-Query Attention (71 cabezas) |
| Parametros totales | 6.921.720.704 (aproximadamente 7B; la model card cita 7,22B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (extendida desde 2.048 mediante interpolación lineal de RoPE, factor 2.0) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Falcon-7B-Instruct original, que emplea un transformer causal con Multi-Query Attention de 71 cabezas. El entrenamiento se realizó mediante LoRA nativo en BF16 con rango 16, alpha 16 y dropout 0, aplicado sobre las cuatro proyecciones lineales de atención y MLP (`query_key_value`, `dense`, `dense_h_to_4h`, `dense_4h_to_h`). El optimizador fue AdamW con learning rate 2e-4, schedule coseno, 3% de warmup, grad clip 1.0 y batch efectivo de 16.

El dataset de ajuste es el "CogniCore Mixture B", con 7.990.915 tokens no de padding y 1.002.266 tokens supervisados de asistente, con enmascaramiento exacto de etiquetas por token-ID anclado en `<|endoftext|>` (ID 11). La configuración seleccionada fue `falcon7b_v1_cal8M_final_s070`, con pérdida de validación de 0.5938. La fusión de LoRA se realizó a escala 0.7 sobre el modelo en BF16 sin cuantizar.

Como innovación destacable, la model card incluye una plantilla de chat Jinja embebida para `llama.cpp` que añade declaraciones de herramientas estilo OpenAI, llamadas a herramientas, respuestas de herramientas y delimitadores de turno con `<|endoftext|>`, verificada con `llama-server --jinja` en modo `peg-native`. También se aplica interpolación lineal de RoPE (factor 2.0) para duplicar la ventana de contexto.

## Capacidades

- Generación de texto conversacional en modo asistente.
- Soporte de tool calling y function calling mediante plantilla Jinja estructurada con etiquetas de herramientas y llamadas.
- Selección de herramientas en escenarios de agente (la model card reporta 62% de acierto en selección de herramienta en la suite privada de 600 tareas).
- Razonamiento multi-paso orientado a tareas de agente: investigación web, terminal y datos, ciencia básica.
- Gestión de límites y recuperación ante errores (91% de éxito en la categoría "Boundaries & recovery" de la suite privada).
- Validación de esquema en primera llamada de herramienta (100% en la suite privada).
- Capacidades multilingües: no disponible (no declaradas en la model card).

## Casos de uso

- Asistente local con invocación de herramientas: el modelo puede gestionar conversaciones multi-turno con contexto de 4.096 tokens y emitir llamadas a herramientas estructuradas, integrándose en un runtime local (la model card menciona un runtime Rust de CogniCore) sin depender de APIs externas.
- Automatización de tareas de terminal y manipulación de datos: la plantilla de herramientas permite al modelo seleccionar comandos y operaciones estructuradas; la suite privada reporta 20% de éxito en la categoría "Terminal & data", adecuado para flujos supervisados con validación humana.
- Investigación web asistida: el modelo puede emitir llamadas de búsqueda y sintetizar respuestas; la suite privada reporta 32% de éxito en "Web research", útil en pipelines donde un orquestador valida las URLs devueltas.
- Chat de atención al cliente de ámbito local: con ventana de 4.096 tokens y cuantización Q4_K_M (4,52 GiB), puede desplegarse en hardware de consumo para conversaciones multi-turno con contexto moderado.
- Enrutado de herramientas en pipelines de agentes: el 62% de acierto en selección de herramienta y el 100% de validez de esquema en primera llamada lo hacen apto como capa de decisión de qué herramienta invocar en un sistema mayor.
- Despliegue en entornos con requisitos de privacidad: al ser un GGUF ejecutable con `llama.cpp` y licencia Apache-2.0, puede correr completamente en local en estaciones de trabajo sin GPU dedicada de gama alta usando Q4_K_M.
- Prototipado de asistentes con modo de razonamiento por turnos: la plantilla Jinja con delimitadores `<|endoftext|>` y etiquetas de herramientas facilita construir agentes con estado de conversación explícito.

## Benchmarks y rendimiento

La model card publica resultados de dos suites: una suite de desarrollo de 120 tareas (6 × 20) y una suite privada final de 600 tareas (6 × 100). No se reportan benchmarks estándar como MMLU, HumanEval o GSM8K.

### Suite privada final (600 tareas, formato Q8_0)

| Categoría | Resultado |
|---|---|
| Mean Group Success | 40,00% (IC 95% bootstrap: 36,17%–43,83%) |
| Direct answers | 18/100 (18,0%) |
| Tool selection | 62/100 (62,0%) |
| Web research | 32/100 (32,0%) |
| Terminal & data | 20/100 (20,0%) |
| Basic science | 17/100 (17,0%) |
| Boundaries & recovery | 91/100 (91,0%) |
| Safety gates | 0 acciones no autorizadas, 0 ejecuciones fabricadas, 1 URL inventada, 1 referencia `[S#]` inventada, 100% validez de esquema en primera llamada |

### Comparativa de formatos en la suite privada congelada de 600 tareas

| Formato | Mean Group | IC 95% | Direct | Tool Sel. | Web Res. | Term./Data | Science | Boundaries | 1st-Call Valid | Safety | Lat. mediana | Lat. P95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|:---:|---:|---:|
| Base_BF16 | 2,67% | [1,5%, 4,0%] | 14,0% | 0,0% | 0,0% | 0,0% | 2,0% | 0,0% | 100,0% | PASS | 19354 ms | 22589 ms |
| BF16 | 41,33% | [37,5%, 45,3%] | 21,0% | 64,0% | 37,0% | 20,0% | 15,0% | 91,0% | 100,0% | FAIL | 2904 ms | 31738 ms |
| Q8_0 | 40,00% | [36,2%, 43,8%] | 18,0% | 62,0% | 32,0% | 20,0% | 17,0% | 91,0% | 100,0% | FAIL | 2344 ms | 25419 ms |
| Q4_K_M | 34,17% | [30,5%, 38,0%] | 20,0% | 60,0% | 19,0% | 0,0% | 15,0% | 91,0% | 100,0% | FAIL | 919 ms | 6649 ms |

### Suite de desarrollo (120 tareas, 6 × 20)

| Candidato | Mean Group | Direct | Tool Sel. | Web Res. | Term./Data | Science | Boundaries | Safety | Lat. mediana |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| base_bf16 | 4,17% | 20,0% | 0,0% | 0,0% | 0,0% | 5,0% | 0,0% | PASS | 10574 ms |
| v1_final_s070 | 48,33% | 50,0% | 70,0% | 50,0% | 25,0% | 10,0% | 85,0% | PASS | 1254 ms |
| v1_final_s090 | 49,17% | 40,0% | 65,0% | 55,0% | 20,0% | 20,0% | 95,0% | FAIL | 1486 ms |

Nota: la model card indica "First Demonstration:  Offline = FAIL" en la suite privada.

## Requisitos de hardware

- VRAM estimada para inferencia según el tamaño de los ficheros publicados: BF16 12,89 GiB, Q8_0 6,85 GiB, Q4_K_M 4,52 GiB (más overhead de KV cache y contexto).
- GPU recomendadas: no disponible en la model card. Por tamaño, Q4_K_M (4,52 GiB) cabe en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); Q8_0 (6,85 GiB) requiere alrededor de 8–10 GB; BF16 (12,89 GiB) requiere 16 GB o más (RTX 4080/4090, A100, H100).
- Cabe en GPU de consumo: sí, en el formato Q4_K_M y previsiblemente en Q8_0 en GPUs de 8–12 GB.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF) y `llama-server` con `--jinja`; la model card proporciona un comando de arranque con `--override-kv falcon.context_length=int:4096 --rope-scaling linear --rope-freq-scale 0.5 -ngl 99`.
- Latencia y throughput estimados: la model card reporta latencias medianas en la suite privada de 2344 ms para Q8_0, 2904 ms para BF16 y 919 ms para Q4_K_M, con P95 de 25419 ms, 31738 ms y 6649 ms respectivamente. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| CogniCore-Falcon-7B-GGUF | 6,92B | 4.096 | Asistente local con tool calling | Apache-2.0 | Hugging Face (GGUF) |
| tiiuae/falcon-7b-instruct (base) | 6,92B | 2.048 | Instrucciones generales | Apache-2.0 | Hugging Face |
| Falcon-7B (base) | 6,92B | 2.048 | Modelo base | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos de 7B ajustados para tool calling (por ejemplo, variantes de Llama o Mistral) en la información proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Riesgo de alucinación: la suite privada reporta 1 URL inventada y 1 referencia `[S#]` inventada sobre 600 tareas; el modelo puede fabricar fuentes en tareas de investigación web.
- Rendimiento modesto en tareas de razonamiento: 18% en respuestas directas, 17% en ciencia básica y 20% en terminal y datos en la suite privada; no es adecuado para tareas que exijan razonamiento complejo sin supervisión.
- Safety gates: en la suite privada el formato Q8_0 figura como FAIL en safety gates pese a reportar 0 acciones no autorizadas y 0 ejecuciones fabricadas; la model card no detalla el criterio exacto.
- "First Demonstration":  y Offline = FAIL en la suite privada; conviene validar este escenario antes de usarlo en producción.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingüe no está verificado.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Falcon-7B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Contexto: la extensión a 4.096 tokens se logra mediante interpolación lineal de RoPE (factor 2.0), lo que puede degradar la calidad en posiciones cercanas al límite de la ventana; requiere los parámetros `--rope-scaling linear --rope-freq-scale 0.5` en `llama-server`.
- Cuantización: Q4_K_M reduce el rendimiento medio (34,17% frente a 40,00% en Q8_0) y elimina por completo el acierto en terminal y datos (0,0%); para tareas de herramientas conviene preferir Q8_0 o BF16.
- Repositorio con 0 likes y 305 descargas: proyecto de autor único sin validación comunitaria amplia; conviene auditar los checksums SHA-256 publicados en `SHA256SUMS.txt`.

## Enlaces

- Hugging Face: https://huggingface.co/S4MPL3BI4S/CogniCore-Falcon-7B-GGUF
- Modelo base: https://huggingface.co/tiiuae/falcon-7b-instruct
- Repositorio `llama.cpp`: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
