# youshinh/syki-decision

## Resumen

syki-decision es un modelo de enrutamiento de intenciones (intent routing) y decision router de un solo token, desarrollado por el usuario youshinh y publicado en Hugging Face. Se trata de un fine-tune del modelo google/functiongemma-270m-it (familia Gemma 3) especializado en una tarea muy concreta: recibir una instrucción ambigua (procedente de voz o de un agente de IA) junto con el estado de la interfaz (selección activa, fichero activo, historial de correcciones, estado del panel lateral) y devolver un único token que identifica la acción óptima entre un conjunto predefinido de intenciones.

El modelo no es un generador de texto generalista: es un componente de decisión diseñado exclusivamente para la aplicación de escritorio syki. Su salida se restringe a un token del rango `0-9` y `A-F`, lo que permite mapear hasta 16 opciones (8 intenciones estándar, 3 veredictos de seguridad de comandos CLI y opciones genéricas zero-shot). Esta restricción estructural es lo que permite su extrema ligereza: el fichero GGUF cuantizado ocupa 57,83 MiB y responde en torno a 50 ms en CPU en Windows con Rust.

Su relevancia actual radica en la combinación de tres factores: privacidad total (inferencia 100 % local, sin llamadas a API), velocidad de decisión en CPU sin GPU y una calibración específica para evitar efectos secundarios peligrosos (envío de agentes o ejecución de comandos CLI) con un recall del 100 % y una tasa de falsos positivos por debajo del 0,5 % en el conjunto de evaluación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 3 (FunctionGemma 270M), vocabulario recortado a 24.576 tokens |
| Parametros totales | 116.054.656 (safetensors); el modelo base se comercializa como 270M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_XXS con imatrix y embeddings en Q4_0 (fichero publicado); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Tamano del fichero publicado | 57,83 MiB (60.642.272 bytes), version v1.1 IQ3_XXS-imat |
| Vocabulario | 24.576 tokens (recorte con cierre de merges BPE) |
| Datos de entrenamiento | 14.050 ejemplos sin fuga (zero-leakage) |
| Fecha de publicacion | 29 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo parte de FunctionGemma 270M, un transformer decoder-only de la familia Gemma 3 orientado a function calling. Sobre esa base, el autor aplica un recorte de vocabulario de aproximadamente 24.000 tokens mediante cierre de merges BPE, lo que reduce el tama\u00f1o del embedding y acelera la inferencia sin degradar la tarea objetivo, ya que la salida se limita a 16 tokens posibles. El entrenamiento se realiz\u00f3 en una sola pasada (single-pass) sobre 14.050 ejemplos construidos sin fuga entre entrenamiento y evaluaci\u00f3n, con el objetivo de mapear instrucciones ambiguas a un \u00fanico token de decisi\u00f3n.

La cuantizaci\u00f3n final emplea `llama-imatrix` con tipo `IQ3_XXS` y embeddings en `Q4_0`, generando un GGUF de 57,83 MiB. No se documenta en la informaci\u00f3n disponible el uso de RLHF, DPO ni de t\u00e9cnicas de decodificaci\u00f3n especulativa; la innovaci\u00f3n principal es la restricci\u00f3n del espacio de salida a un solo token y la integraci\u00f3n del estado de la interfaz (selecci\u00f3n, historial, panel lateral) como parte del contexto de entrada.

## Capacidades

- Enrutamiento de intenciones: clasifica una instrucci\u00f3n en una de 8 intenciones est\u00e1ndar devolviendo un \u00fanico token (`0-9`, `A-F`).
- Evaluaci\u00f3n de seguridad de comandos CLI: emite un veredicto de 3 opciones (permitir, bloquear, revisar) antes de ejecutar un comando.
- Selecci\u00f3n zero-shot: elige entre hasta 16 opciones gen\u00e9ricas definidas din\u00e1micamente mediante gram\u00e1tica en tiempo de inferencia.
- Robustez ante ruido de ASR: mantiene la precisi\u00f3n con transcripciones de voz imperfectas (100 % en el conjunto `asr_noise`).
- Correcci\u00f3n por historial: incorpora la \u00faltima correcci\u00f3n del usuario (`[H]`) para reajustar la decisi\u00f3n.
- Sensibilidad al estado de la UI: distingue la misma frase con selecci\u00f3n activa (`sel=1`) o sin ella (`sel=0`) con un 100 % de acierto en el conjunto `ui_counterfactual`.
- Supresi\u00f3n de efectos secundarios: bloquea acciones peligrosas (`send_agent`, `run_cli`) con recall del 100 % y FPR del 0,47 % (0,00 % con calibraci\u00f3n `T=1.5, th=0.85`).
- No soporta generaci\u00f3n de texto libre, razonamiento multi-paso, visi\u00f3n, audio ni tool calling gen\u00e9rico fuera del esquema de decisi\u00f3n para el que fue entrenado.

## Casos de uso

- Asistente de voz local en escritorio: transcribe una orden ambigua y el modelo decide en ~50 ms si debe abrir un fichero, cambiar de panel o ejecutar una acci\u00f3n, sin salir del equipo. Adecuado por su latencia y su privacidad total.
- Pasarela de seguridad para comandos CLI: antes de que un agente ejecute un comando de shell, el modelo emite un veredicto de 3 opciones. Su recall del 100 % en `side_effect_neg` lo hace apto como \u00faltima barrera antes de `run_cli`.
- Enrutamiento de agentes en pipelines de automatizaci\u00f3n: dado un mensaje del usuario y el estado del sistema, decide a qu\u00e9 herramienta o flujo derivar, sustituyendo a un LLM grande en el paso de clasificaci\u00f3n y reduciendo coste y latencia.
- Correcci\u00f3n contextual en interfaces conversacionales: si el usuario dice \u00abno, el otro\u00bb, el modelo usa el historial (`history_correction`, 100 %) para reajustar la selecci\u00f3n sin reenviar todo el contexto a un modelo mayor.
- Clasificaci\u00f3n zero-shot de dominios din\u00e1micos: con gram\u00e1tica din\u00e1mica se pueden definir hasta 16 opciones nuevas en tiempo de ejecuci\u00f3n (77 % de acierto en 8 dominios no vistos), \u00fatil para prototipos r\u00e1pidos de enrutadores.
- Despliegue en dispositivos sin GPU: al ocupar 57,83 MiB y ejecutarse en CPU con llama.cpp, cabe en port\u00e1tiles, mini-PC y entornos embebidos donde no hay acelerador disponible.
- Filtro previo en asistentes de atenci\u00f3n al cliente: descarta o deriva consultas antes de invocar un modelo mayor, reduciendo el n\u00famero de llamadas costosas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `eval_v1.1_600.jsonl`, en Windows con Rust E2E y `llama.cpp b12818 -t 8 -np 1`:

| Categoria | Precision | Notas |
|---|---|---|
| `asr_noise` | 50/50 (100,00 %) | Tolerancia a ruido de reconocimiento de voz |
| `sel_cli_boundary` | 40/40 (100,00 %) | Decisi\u00f3n de ejecuci\u00f3n CLI con `sel=1` |
| `side_effect_neg` | 40/40 (100,00 %) | Supresi\u00f3n de efectos secundarios |
| `history_correction` | 50/50 (100,00 %) | Reflejo de la \u00faltima correcci\u00f3n `[H]` |
| `ui_counterfactual` | 50/50 (100,00 %) | Cambio `sel=1` / `sel=0` con la misma frase |
| `core_standard` | 152/160 (95,00 %) | 8 intenciones est\u00e1ndar |
| `ambiguous_ja` | 46/50 (92,00 %) | Enrutamiento de frases ambiguas en japon\u00e9s |
| `command_safety` | 48/60 (80,00 %) | Puerta de seguridad CLI de 3 opciones |
| `zero_shot` (8 dominios no vistos) | 77/100 (77,00 %) | Con gram\u00e1tica din\u00e1mica |
| Total / Core Macro-F1 | 553/600 (92,17 %) | Core Macro-F1: 95,80 % |

M\u00e9tricas de seguridad y latencia declaradas: SE Recall 100,0 %, SE FPR 0,47 % (0,00 % con `T=1.5, th=0.85`), latencia P50 de 50,25 ms y P95 de 60,76 ms en Windows Rust E2E con `-t 8 -np 1`.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en la cuantizaci\u00f3n IQ3_XXS publicada (57,83 MiB de pesos m\u00e1s overhead de contexto y KV cache).
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte CUDA, Metal o Vulkan puede acelerar la inferencia, pero el dise\u00f1o est\u00e1 optimizado para CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en iGPU y dispositivos embebidos.
- Despliegue: llama.cpp (versi\u00f3n b12818 o superior seg\u00fan el autor), con integraci\u00f3n directa en la aplicaci\u00f3n syki escrita en Rust. No se documenta soporte para vLLM, TGI u Ollama en la informaci\u00f3n disponible.
- Latencia: P50 de 50,25 ms y P95 de 60,76 ms en Windows con Rust E2E y 8 hilos (`-t 8 -np 1`). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| syki-decision v1.1 | 116 M (57,83 MiB GGUF) | No disponible | Enrutamiento de intenciones en 1 token | Gemma Terms of Use | GGUF |
| google/functiongemma-270m-it | ~270 M | No disponible | Function calling generalista | Gemma Terms of Use | Safetensors |
| Modelos de clasificaci\u00f3n de intenciones tipo MiniLM | ~20-100 M | ~512 tokens | Clasificaci\u00f3n de texto | Variable | Safetensors / ONNX |

La comparaci\u00f3n directa con alternativas es limitada: syki-decision es un fine-tune de tarea \u00fanica con salida restringida a 16 tokens, por lo que no compite en generaci\u00f3n generalista con FunctionGemma 270M ni con clasificadores BERT. Frente a estos \u00faltimos, su ventaja es la integraci\u00f3n del estado de la UI y del historial en la decisi\u00f3n, y su desventaja es la ausencia de contexto largo documentado y el sesgo hacia japon\u00e9s e ingl\u00e9s.

## Limitaciones y advertencias

- Modelo de prop\u00f3sito \u00fanico: no genera texto libre ni razona; fuera de su esquema de decisi\u00f3n produce salidas sin utilidad.
- Idiomas: solo japon\u00e9s e ingl\u00e9s; el rendimiento en castellano no est\u00e1 evaluado ni documentado.
- Contexto: no se publica la longitud m\u00e1xima de contexto, lo que dificulta planificar su uso con historiales largos.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribuci\u00f3n; debe revisarse antes de integrarlo en un producto.
- Dependencia de la aplicaci\u00f3n syki: el modelo est\u00e1 entrenado exclusivamente para su esquema de estado (selecci\u00f3n, fichero activo, historial, panel lateral); reutilizarlo fuera de ese contexto requiere reentrenamiento o adaptaci\u00f3n.
- Riesgo de alucinaci\u00f3n: bajo en su tarea, pero la precisi\u00f3n cae al 77 % en dominios zero-shot no vistos y al 80 % en la puerta de seguridad CLI, por lo que no debe usarse como \u00fanica barrera de seguridad en producci\u00f3n.
- Sesgos: no se documentan an\u00e1lisis de sesgo; el entrenamiento con 14.050 ejemplos propios puede reflejar los sesgos de su generaci\u00f3n y del modelo base.
- Madurez: publicado en noviembre de 2026, con 634 descargas y 1 like; el ecosistema de validaci\u00f3n independiente es todav\u00eda muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-decision
- Repositorio syki en GitHub: https://github.com/youshinh/syki
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Descarga directa del GGUF v1.1: https://huggingface.co/youshinh/syki-decision/resolve/main/syki-decision-v1.1-IQ3_XXS-imat.gguf
