# ToxGl/ToxSB-Gen4-v1.0

## Resumen

ToxSB Gen 4 v1.0 es un modelo multimodal de código abierto orientado a generación de código, interfaz visual y agentes de reparación de repositorios (SWE-agent). Lo desarrolla el usuario ToxGl y es el modelo más grande de la familia ToxSB v1.0 (rango de 5,34B a 9,08B de parámetros), derivado por fine-tune de Qwen/Qwen3.5-4B con licencia Apache 2.0. Su pipeline es image-text-to-text, por lo que acepta imágenes y texto como entrada y genera texto.

Según los metadatos del Hub, el checkpoint almacena 9.082.400.576 parámetros y ocupa 18,2 GB en el repositorio, en formato safetensors y ejecutable con transformers mediante código personalizado. Soporta inglés y ruso, e incluye funcionalidades específicas para agentes multi-turno, tool calling y tareas de reparación de código en repositorios.

Su relevancia actual radica en que propone un flujo de cuantización automática según la VRAM disponible (de 6 GB a 24+ GB) y publica métricas propias de benchmarks de código, visión de interfaz y SWE-agent, lo que permite desplegarlo en GPUs de consumo (RTX 3080, 4060, 4070, 4090) y compararlo contra Qwen3.5-4B y Qwen3.5-9B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `qwen3_5`), código personalizado; arquitectura interna detallada no disponible |
| Parámetros totales | 9.082.400.576 (metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se mencionan pruebas con 4K, 10K y 16K de contexto en los datos de rendimiento) |
| Tipos de cuantización | int4 (INT4 g64 + INT8 lm_head), int4_g32, int4_mixed, int8 (W8A16), bf16, nf4 (GPUs legacy) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Base model | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Librería | transformers (con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-4B y se presenta como un fine-tune con adaptaciones para tareas de código, visión y agentes. La etiqueta `custom_code` indica que requiere `trust_remote_code=True` para cargarse en transformers. Los metadatos del Hub reflejan 9.082.400.576 parámetros totales, aunque el modelo base es un Qwen3.5-4B; la model card denomina al modelo "9.08B Parameters", sin detallar la composición interna ni si hay parámetros adicionales de visión o cabezales de salida.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones de arquitectura como atención lineal o decodificación especulativa. Las evaluaciones citadas se realizaron en BF16 con decodificación greedy (`temp=0.0`, `enable_thinking=True`), lo que indica la existencia de un modo de razonamiento ("thinking") mediante etiquetas think. El runtime propio, `toxsb`, implementa cuantización nativa INT4/INT8 y selección automática de la precisión según la VRAM de la GPU.

## Capacidades

- Generación de texto y razonamiento general, con preservación declarada de "strong general benchmark performance" respecto al modelo base.
- Generación de código en C (normas ISO C17/C23), Python, TypeScript y SQL/SQLite.
- Capacidades de visión: interpretación de capturas de pantalla para generar interfaces (Screenshot-to-UI) y VQA general.
- Generación de interfaces frontend con HTML/CSS/Tailwind y React TSX, con auditoría de accesibilidad WCAG y de calidad visual ("Anti-Slop").
- Soporte de tool calling / function calling y uso con frameworks de agentes basados en API OpenAI-compatible (Hermes, OpenCode, Cline, Roo Code, Continue, Aider).
- Razonamiento multi-paso y modo agente de reparación de repositorios con múltiples turnos (SWE-agent y tareas CLI).
- Modo "thinking" activable (`enable_thinking=True`).
- Multilingüe en inglés y ruso.

## Casos de uso

- Generación de código C en sistemas embebidos: el modelo reporta 64,0% en McEval-C (ISO C17) y 37,5% en xCodeEval-C, por lo que puede asistir en funciones de algoritmia y APIs de bajo nivel con evaluación automática contra compiladores.
- Reparación automática de repositorios en producción: con 29,2% en SWE-Verified-Real-48 en modo 10 turnos, es viable como agente de triaje de issues en Django o SymPy y propuesta de parches revisables por humanos.
- Generación de interfaz a partir de capturas: con 95,8% en Screenshot-to-UI (24) y 51,0% en WCAG, puede convertir maquetas o screenshots en código React/HTML y comprobar accesibilidad con Playwright en el pipeline.
- Asistente de codificación en IDE: integrable con Continue, Cline, Roo Code o Aider vía servidor local OpenAI-compatible (`toxsb serve gen4`), para autocompletado, refactorización y explicación de código en Python y TypeScript.
- Agente de comandos de terminal (CLI): con 54,2% en RepoCLI-48, puede interpretar instrucciones en lenguaje natural y ejecutar comandos de descubrimiento y manipulación de ficheros en repositorios.
- Generación de consultas y esquemas SQLite: en el dominio backend y SQL, puede crear consultas parametrizadas y migraciones a partir de descripciones, así como revisar código de acceso a datos.
- Despliegue en portátiles o estaciones con GPU de consumo: gracias a la cuantización automática (int4 en 6 GB con 86,5-97,8 tok/s), puede servir como copiloto local sin depender de API externas.
- Validación de accesibilidad y calidad de frontend: usable como auditor en CI para detectar problemas WCAG y patrones de "UI slop" mediante Playwright.

## Benchmarks y rendimiento

Los datos proceden de la model card, medidos en BF16 con greedy decoding y `enable_thinking=True`, comparando con Qwen3.5-4B (base) y Qwen3.5-9B dense.

| Benchmark | Qwen3.5-4B (base) | Qwen3.5-9B (BF16) | ToxSB Gen 4 v1.0 |
|---|---:|---:|---:|
| SWE-Verified-Real-48 (10 turnos, Django+SymPy) | 5/48 (10,4%) | 10/48 (20,8%) | 14/48 (29,2%) |
| RepoCLI-48 (10 turnos, Py/TS/C/CLI) | 25/48 (52,1%) | 29/48 (60,4%) | 26/48 (54,2%) |
| Screenshot-to-UI (24) | 14/24 (58,3%) | 7/24 (29,2%) | 23/24 (95,8%) |
| Frontend Anti-Slop (auditoría Playwright) | 51,0% | 37,5% | 62,5% |
| WCAG Accessibility (auditoría DOM Playwright) | 36,5% | 36,5% | 51,0% |
| General Vision 40 (VQA guard) | 40/40 (100%) | 40/40 (100%) | 40/40 (100%) |
| McEval-C (50, ISO C17, BF16) | 22/50 (44,0%) | 31/50 (62,0%) | 32/50 (64,0%) |
| xCodeEval-C (120, algorítmico C, 2304t) | 35/120 (29,2%) | 12/120 (10,0%) | 45/120 (37,5%) |
| HumanEval+ (164, EvalPlus) | 136/164 (82,9%) | 144/164 (87,8%) | 142/164 (86,6%) BF16; 87,8% int4_mixed |
| MultiPL-E TS (159) | 130/159 (81,8%) | 142/159 (89,3%) | 133/159 (83,6%) |
| BigCodeBench-Hard (148, instruct) | 25/148 (16,9%) | 35/148 (23,6%) | 32/148 (21,6%) |

Además, la model card indica una degradación de MMLU-Pro de -0,15 pp respecto al modelo base en el dominio C (Gen 1 v1.3), y que en McEval-C con int4_g32 obtiene 62,0% frente a 60,0% de Qwen3.5-9B Q4.

## Requisitos de hardware

- VRAM estimada y huella del modelo (datos de la model card):
  - 6 GB (`< 7,5 GB`, p. ej. RTX 3060 / 4050 Laptop): cuantización `int4`, huella ~6,1 / 6,27 GB en reposo, 86,5-97,8 tok/s (97,8 en general, 86,5 con 4K de contexto en caché, 78,2 con 10K).
  - 8 GB (`7,5-9,5 GB`, RTX 3070 / 4060 8G): `int4_g32`, ~6,6 / 6,8 GB, ~80-90 tok/s.
  - 10-12 GB (`9,5-14,5 GB`, RTX 3080 10G / 3060 12G / 4070 12G): `int4_mixed`, 7,32 / 7,61 GB (pico de 8,92 GB con escritorio de Windows y 16K de contexto), 70,3-75,2 tok/s, +25% frente a Qwen3.5-9B Q4_K_M con 4K en caché.
  - 16 GB (`14,5-22 GB`, RTX 4060 Ti 16G / 4080 / 5080): `int8` (W8A16 nativo + lm_head y visión en BF16), ~10,4 / 10,6 GB, ~55-75 tok/s.
  - 24+ GB (`>= 22 GB`, RTX 3090 / 4090 / 5090, A100): `bf16` puro, ~18,2 / 18,5 GB.
- GPUs legacy (`sm < 8,0`, RTX 20xx): soporte mediante `pip install 'toxsb[legacy-gpu]'` y cuantización `nf4` (~6,6 GB).
- Caben en GPUs de consumo: sí, desde 6 GB en int4; la calidad BF16 requiere 24+ GB.
- Opciones de despliegue: servidor local OpenAI-compatible mediante `toxsb serve gen4`; carga directa en transformers con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Plataformas: verificado en NVIDIA CUDA (Windows nativo sin WSL y Linux); AMD ROCm y Apple Silicon MPS marcados como experimentales.
- Throughput estimado: entre ~55-75 tok/s en int8 y hasta 97,8 tok/s en int4 sobre RTX 3080 10GB bajo HTTP SSE.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| ToxSB Gen 4 v1.0 | 9,08B (metadatos) | No disponible | Apache 2.0 | SWE-Verified-Real 29,2%; Screenshot-to-UI 95,8%; McEval-C 64,0% | Hugging Face (ToxGl), runtime `toxsb` |
| Qwen3.5-4B (base) | ~4B | No disponible | Apache 2.0 | SWE-Verified-Real 10,4%; Screenshot-to-UI 58,3%; HumanEval+ 82,9% | Hugging Face (Qwen) |
| Qwen3.5-9B (dense) | ~9B | No disponible | No disponible en la información | SWE-Verified-Real 20,8%; Screenshot-to-UI 29,2%; HumanEval+ 87,8% | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta, pero en tareas de generación de código conviene validar con compiladores y tests; los benchmarks muestran que BigCodeBench-Hard se queda en 21,6%.
- Idioma: solo inglés y ruso; no hay soporte declarado de castellano.
- Contexto: la longitud máxima no está publicada; los datos de rendimiento solo cubren hasta 16K con pico de memoria en Windows.
- Licencia: Apache 2.0 para el modelo, pero deriva de Qwen/Qwen3.5-4B (Apache 2.0); el código base del modelo se publica con Qwen3.5-4B (Apache 2.0), por lo que no hay restricción comercial adicional declarada.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código no auditado del repositorio.
- AMD ROCm y Apple Silicon MPS son experimentales.
- El rendimiento en tareas SWE-agent es bajo en términos absolutos (29,2%), por lo que no debería delegarse la reparación de repositorios sin supervisión humana.
- El modelo base es de 4B y el checkpoint declara 9,08B de parámetros; no se detalla la razón de esa diferencia, lo que dificulta estimar la arquitectura real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen4-v1.0
- Repositorio de inferencia y logs de evaluación: https://github.com/ToxGL/toxsb
- Directorio de benchmarks: https://github.com/ToxGL/toxsb/tree/main/benchmarks
- Familia de modelos: https://huggingface.co/ToxGl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Activos de gráficos y tablas de evaluación: `./assets/toxsb_benchmarks_table.png` y `./assets/toxsb_capability_charts.png` (relativos a la model card)
