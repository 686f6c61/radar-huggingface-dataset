# netprojects/Inkling-2-Mini-pi-adapted-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-GGUF es una compilación de cuantizaciones GGUF (de 2 a 6 bits) del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, adaptado mediante un LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO de TRL) por Harness Hub para operar el agente de programación pi con esfuerzo de razonamiento alto. La cuantización la publica NetProjects (Internet Projects Ltd), que genera builds optimizados con su propia matriz de importancia (imatrix) y recetas de tipos por tensor inspiradas en los builds UD de Unsloth.

El modelo resuelve el problema de ejecutar agentes de programación autónomos en hardware local: el adaptador mejora la tasa de resolución de tareas en Terminal-Bench 2.1 y SWE-bench Pro respecto al modelo base, y además reduce el consumo de tokens de salida en torno a un 40% y las llamadas a herramientas un 33% en las tareas que ambos resuelven. Con 26.070.385.152 parámetros totales (arquitectura MoE), la versión cuantizada más pequeña ocupa 10,28 GB, lo que permite desplegarlo en GPUs de consumo.

La relevancia actual reside en que combina tres piezas poco habituales en un solo paquete: un adaptador RL específico para agentes de código, cuantizaciones GGUF de baja pérdida (KLD frente al Q8_0 de referencia entre 0,0037 y 0,0610) y soporte de entrada de imagen mediante un proyector mmproj separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `moe`, arquitectura `inkling2_loop`) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de `llama-server -c 131072`) |
| Tipos de cuantizacion | Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_XL, Q5_K_M, Q6_K; referencia Q8_0 (27,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta además a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños y fidelidad de cada build respecto al Q8_0 de referencia:

| Fichero | Tamano | KLD vs Q8_0 | Mismo token top | Receta |
|---|---|---|---|---|
| Q2_K_XL | 10,28 GB | 0,0610 | 89,0% | mix estilo UD, KLD 34% menor que Q2_K estándar |
| IQ3_XXS | 11,66 GB | 0,0299 | 92,2% | mix estilo UD, KLD 45% menor que IQ3_XXS estándar |
| Q3_K_XL | 13,63 GB | 0,0160 | 94,1% | mix estilo UD, KLD 44% menor que Q3_K_M estándar |
| Q4_K_XL | 17,63 GB | 0,0079 | 95,8% | mix estilo UD, KLD 38% menor que Q4_K_M estándar |
| Q5_K_M | 19,91 GB | 0,0059 | 96,5% | Q5_K_M estándar + imatrix propia |
| Q6_K | 23,49 GB | 0,0037 | 97,1% | Q6_K estándar + imatrix propia |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini, de Thinking Machines Lab, con arquitectura MoE identificada por el tag `inkling2_loop`. El número de parámetros activos por token no se detalla en la información disponible. Sobre ese base, Harness Hub entrenó un adaptador LoRA con aprendizaje por refuerzo (AsyncGRPO de TRL) para manejar el agente de programación pi con esfuerzo de razonamiento `high`; el adaptador se entrenó y evaluó con la API `openai-completions`, no con la Responses API, y no fue entrenado para el nivel de razonamiento `none`.

La cuantización la realiza NetProjects a partir del modelo fusionado Q8_0 publicado por Harness Hub (27,8 GB). Para cada tamaño se construyeron dos variantes —un mix de tipos por tensor estilo UD y una cuantización estándar de llama.cpp— con la misma imatrix propia calculada sobre el modelo fusionado, y se conservó la que quedaba más cerca del Q8_0 (el mix obtuvo menor KLD con un tamaño equivalente). Las métricas de fidelidad (KLD y porcentaje de mismo token top) se obtuvieron con `llama-perplexity` frente al Q8_0 fusionado sobre texto retenido en fragmentos de 512 tokens. El proyector de visión, `mmproj-Inkling-2-Mini-Q8_0.gguf`, es el de ggml-org y se incluye sin modificar.

## Capacidades

- Generación de texto conversacional y razonamiento con etiquetas think, con nivel de razonamiento por defecto `high` (no entrenado para `none`).
- Agentes de programación: resolución de tareas de edición de código en entornos reales (Terminal-Bench 2.1, SWE-bench Pro) con el harness pi.
- Llamada a herramientas (tool calling) mediante plantilla Jinja, activada con `--jinja` en llama.cpp.
- Razonamiento multi-paso y uso de herramientas en bucle dentro de tareas agénticas de larga duración (hasta 1-2 horas por tarea en las evaluaciones).
- Entrada de imagen (pipeline `image-text-to-text`) mediante el proyector mmproj separado.
- Reducción de tokens de salida y de llamadas a herramientas frente al base en tareas que ambos resuelven (38-40% menos tokens, 33% menos llamadas).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación local en terminal: ejecutar pi contra un `llama-server` local con `--jinja` y el modelo en Q4_K_XL para que resuelva tareas de reparación de bugs o cambios en repositorios sin enviar código a la nube; el adaptador está entrenado específicamente para ese harness y reduce las llamadas a herramientas.
- Integración en pipelines de CI/CD con revisión automática de parches: el modelo cabe en 10-18 GB según cuantización y puede procesar contexto de 131.072 tokens para leer repositorios parciales o diffs extensos.
- Asistente de refactorización sobre ficheros largos: la ventana de 131.072 tokens permite mantener varios ficheros y el historial de conversación en el mismo contexto, útil para cambios coordinados entre módulos.
- Análisis de capturas o diagramas en flujos de soporte técnico: con `--mmproj mmproj-Inkling-2-Mini-Q8_0.gguf` se aceptan imágenes junto al texto, por ejemplo para interpretar errores mostrados en pantalla y proponer comandos de diagnóstico.
- Evaluación de agentes en investigación: las cuantizaciones con KLD medido frente al Q8_0 (0,0037-0,0610) permiten estudiar el efecto de la cuantización en tareas agénticas comparando contra la referencia de 27,8 GB.
- Despliegue en Apple Silicon: las builds MLX publicadas (4-8 bits, LayerFit de 4 a 2 bits) permiten usar el mismo adaptador en portátiles con memoria unificada para tareas de código y visión.
- Servidor compatible con la API OpenAI: el alias `inkling-pi` expuesto por `llama-server` sirve a clientes que hablen chat-completions, lo que facilita integrarlo en herramientas existentes sin adaptadores adicionales.

## Benchmarks y rendimiento

Resultados publicados por Harness Hub (bf16 + adaptador en vLLM, pi 1.7.0, razonamiento `high`, comparación emparejada):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38% |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40% |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33% |

Fidelidad de las cuantizaciones frente al Q8_0 fusionado (medida con `llama-perplexity`, fragmentos de 512 tokens):

| Cuantizacion | KLD | Mismo token top |
|---|---|---|
| Q2_K_XL | 0,0610 | 89,0% |
| IQ3_XXS | 0,0299 | 92,2% |
| Q3_K_XL | 0,0160 | 94,1% |
| Q4_K_XL | 0,0079 | 95,8% |
| Q5_K_M | 0,0059 | 96,5% |
| Q6_K | 0,0037 | 97,1% |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni mediciones de latencia o throughput de las versiones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,3 GB (Q2_K_XL), 11,7 GB (IQ3_XXS), 13,6 GB (Q3_K_XL), 17,6 GB (Q4_K_XL), 19,9 GB (Q5_K_M) y 23,5 GB (Q6_K), más overhead de contexto KV; el proyector de visión añade el tamaño de `mmproj-Inkling-2-Mini-Q8_0.gguf`.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, Q4_K_XL encaja en GPUs de 24 GB (por ejemplo RTX 4090) y Q2_K_XL/Q3_K_XL en GPUs de 12-16 GB.
- Cabe en GPU de consumo: sí, desde Q2_K_XL (10,28 GB) en adelante; Q6_K (23,49 GB) requiere 24 GB o más.
- Opciones de despliegue: llama.cpp con `llama-server` (requiere una versión reciente con soporte de Inkling 2 Mini), builds MLX para Apple Silicon (4-8 bits y LayerFit de 4 a 2 bits), y vLLM para el modelo fusionado en bf16 con el adaptador.
- Ejemplo de despliegue: `llama-server -hf netprojects/Inkling-2-Mini-pi-adapted-GGUF:Q4_K_XL -c 131072 --jinja --alias inkling-pi --port 8000`; para imagen, añadir `--mmproj mmproj-Inkling-2-Mini-Q8_0.gguf` junto con `-m` y un fichero local.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agéntico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted (este, GGUF) | 26,07B totales (MoE) | 131.072 | Terminal-Bench 2.1 avg@3 56,9%; SWE-bench Pro 70,6% | Apache-2.0 + política de uso de Thinking Machines | GGUF 2-6 bits y MLX |
| Inkling 2 Mini (base) | 26,07B totales (MoE) | no disponible | Terminal-Bench 2.1 avg@3 44,2%; SWE-bench Pro 66,7% | Apache-2.0 + política de uso de Thinking Machines | GGUF, Q8_0 fusionado en Harness Hub |
| Inkling-2-Mini-pi-adapted Q8_0 (Harness Hub) | 26,07B totales (MoE) | no disponible | referencia de fidelidad para las cuantizaciones | Apache-2.0 + política de uso de Thinking Machines | 27,8 GB |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador se entrenó con esfuerzo de razonamiento `high` y no con `none`; usarlo con razonamiento desactivado puede degradar el comportamiento para el que fue entrenado.
- El adaptador se entrenó y evaluó con la API `openai-completions`; no se ha validado con la Responses API.
- Las cuantizaciones bajas (Q2_K_XL, IQ3_XXS) pierden fidelidad respecto al Q8_0 (KLD 0,0610 y 0,0299; 89,0% y 92,2% de mismo token top), lo que puede afectar a tareas agénticas largas.
- Las cifras de benchmarks provienen del adaptador en bf16 con vLLM; no hay mediciones publicadas de esas tareas con las versiones GGUF cuantizadas.
- Las diferencias en SWE-bench Pro tienen un intervalo amplio (±14,5), por lo que la mejora de +3,9 puntos no es concluyente por sí sola.
- La licencia Apache-2.0 se complementa con la Model Acceptable Use Policy de Thinking Machines, que condiciona el uso comercial y los casos de uso permitidos.
- No hay datos de idiomas soportados ni de sesgos conocidos en la información disponible; el riesgo de alucinación no está cuantificado.
- Requiere una versión reciente de llama.cpp con soporte de Inkling 2 Mini; las versiones antiguas no cargarán el modelo.
- El paquete lo publica NetProjects (Internet Projects Ltd) y no está afiliado a Thinking Machines.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-GGUF
- Modelo base con adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- Builds MLX: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit, https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit, https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit, https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Builds UD de referencia: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Local LLM Leaderboard: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
- Publicador: https://netprojects.com
