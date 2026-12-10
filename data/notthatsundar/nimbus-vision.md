# notthatsundar/nimbus-vision

## Resumen
Nimbus Vision es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario independiente notthatsundar, obtenido por destilación de conocimiento a partir de un modelo profesor Qwen4 35B-A3B sobre el modelo base google/gemma-4-E2B. Está especializado en automatización de navegador y escritorio: recibe capturas de pantalla y esquemas de herramientas y devuelve acciones estructuradas en JSON (clics, llamadas a funciones, comandos de shell y fragmentos de AppleScript). El modelo resuelve el problema de ejecutar tareas de automatización en macOS y Unix con un modelo pequeño que puede correr en local, sacrificando amplitud generalista a cambio de precisión en dominios concretos de agentes.

Técnicamente es un transformer multimodal de la familia Gemma 4, con 5.104.297.504 parámetros totales (incluyendo embeddings y codificadores multimodales) y aproximadamente 2.300 millones de parámetros efectivos en el estudiante. La destilación se realizó con Truncated-KL entre tokenizadores distintos más SFT, con filtrado de datos del profesor por rejection sampling, usando un fork multimodal de la herramienta Titrate. El resultado es un modelo de 10,5 GB en bfloat16 que, según el autor, mejora al estudiante nativo en 26,13 puntos en una métrica compuesta de cinco dominios y supera al profesor de 35B en varias tareas específicas.

Es relevante ahora porque demuestra que un modelo pequeño destilado y especializado puede superar a un profesor mucho mayor en tareas acotadas de computer use y function calling, con latencias de 0,52 segundos por tarea en un Apple M4 Max y licencia Apache 2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4 E2B), image-text-to-text |
| Parametros totales | 5.104.297.504 |
| Parametros activos | No disponible (no se declara como MoE; ~2,3B efectivos segun el autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), con adaptador LoRA r=32 archivado en lora_adapter/ |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-E2B, un transformer multimodal con codificadores de imagen y embeddings multimodales que elevan el total a 5,1B de parámetros, aunque el autor indica unos 2,3B efectivos para el estudiante. Sobre esa base se aplicó destilación de conocimiento desde un profesor Qwen4 35B-A3B (MoE de 35B con 3B activos) mediante una combinación de Truncated-KL entre tokenizadores distintos y SFT, con filtrado de las salidas del profesor por rejection sampling. El pipeline se ejecutó en un fork multimodal de Titrate, la herramienta de destilación del propio autor.

Los datos de entrenamiento provienen de seis conjuntos públicos y uno propio: GumbiiDigital/macos-gui-agent-train, agentsea/wave-ui-25k, osunlp/Multimodal-Mind2Web, lockon/xlam-function-calling-60k, westenfelder/NL2SH-ALFA y HelloImSteven/applescript-lines-annotated. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset. El repositorio incluye el chat_template integrado que replica el formato exacto de destilación, el adaptador LoRA r=32 archivado, la configuración de destilación saneada (distillation_config.json) y los resúmenes completos de evaluación (eval_results/benchmark_comparison.json).

## Capacidades
- Automatización de navegador multimodal: a partir de una captura de pantalla más candidatos del DOM, genera acciones estructuradas en JSON.
- Llamada a funciones y herramientas (function calling): convierte esquemas de herramientas en arrays JSON estrictos de llamadas.
- Generación de comandos de terminal Unix y macOS: traduce lenguaje natural a comandos bash/zsh y utilidades CLI de macOS.
- Automatización con AppleScript: genera fragmentos de osascript/AppleScript a partir de instrucciones en lenguaje natural.
- GUI grounding multimodal: dado un screenshot y una tarea, produce acciones de clic con coordenadas enteras en el rango [0..1000] en JSON.
- Razonamiento multi-paso orientado a agentes de escritorio y navegador.
- Soporte de conversación multi-turno mediante su chat_template integrado.
- Capacidades multilingües limitadas al inglés.

## Casos de uso
- Automatización de pruebas de interfaz web: el modelo puede seleccionar elementos de una página a partir de capturas y del DOM y emitir clics y entradas en JSON, integrándose en pipelines de QA que necesitan un agente ligero y local en lugar de un modelo grande en la nube.
- Asistente de escritorio en macOS: con una captura de pantalla y una instrucción, genera clics y comandos AppleScript para automatizar aplicaciones nativas, útil para scripts de accesibilidad o tareas repetitivas de oficina.
- Generación de comandos de shell asistida: un plugin de terminal puede traducir "busca los archivos modificados en las últimas 24 horas y comprímelos" a un comando bash válido, con una tasa de validez sintáctica declarada del 99,56 %.
- Orquestación de agentes con tool calling: el modelo encaja como planificador de llamadas a funciones en un agente que necesita decidir qué herramienta invocar y con qué argumentos, con un 99,33 % de acierto en el nombre de la función según sus benchmarks.
- Automatización de flujos RPA en local: al ser un modelo pequeño con licencia Apache 2.0, se puede desplegar en estaciones de trabajo sin enviar datos de pantalla a servicios externos, algo crítico en entornos con información sensible.
- Asistente de automatización para soporte técnico: puede interpretar capturas de pantalla de un usuario y proponer acciones concretas o comandos para resolver incidencias, reduciendo el tiempo de diagnóstico en mesas de ayuda.
- Prototipado de agentes de computer use: sirve como estudiante barato para experimentar con pipelines de destilación y evaluación de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados), con decodificación greedy determinista sobre 755 tareas estrictamente reservadas:

| Benchmark y metrica | Gemma-4-E2B nativo | Qwen4-35B-A3B (profesor) | Destilado v1 | **Nimbus Vision v2** |
|---|---:|---:|---:|---:|
| Puntuacion compuesta 5 dominios | 33,89 % | 76,29 % | 40,72 % | **60,02 %** |
| Tiempo total de evaluacion (755 tareas, M4 Max) | 22m 18s | 20m 55s | 5m 24s | **6m 31s** |
| **Mind2Web (n=120)** | | | | |
| Step Success Rate | 0,00 % | 70,00 % | 75,83 % | **80,00 %** |
| Element Accuracy | 0,00 % | 75,83 % | 85,00 % | **85,83 %** |
| Operation + Value Accuracy | 10,83 % | 88,33 % | 87,50 % | **90,83 %** |
| **BFCL v3 (n=150)** | | | | |
| AST Accuracy | 72,00 % | 72,67 % | 0,00 % | **89,33 %** |
| Function Name Accuracy | no disponible | no disponible | no disponible | **99,33 %** |
| **NL2SH-ALFA (n=225)** | | | | |
| Token F1 | no disponible | no disponible | no disponible | **59,33 %** |
| Primary Command Match | no disponible | no disponible | no disponible | **67,11 %** |
| Bash Syntax Validity | no disponible | no disponible | no disponible | **99,56 %** |
| **macOS Automation held-out (n=60)** | | | | |
| Overall Token F1 | no disponible | no disponible | no disponible | **64,43 %** |
| AppleScript Token F1 | no disponible | no disponible | no disponible | **63,87 %** |
| Primary Command Match | no disponible | no disponible | no disponible | **76,67 %** |
| **ScreenSpot-v2 estratificado (n=200)** | | | | |
| Overall Point-in-BBox Accuracy | no disponible | no disponible | no disponible | **7,00 %** |
| macOS Point-in-BBox Accuracy | no disponible | no disponible | no disponible | **8,00 %** |

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: en torno a 10-11 GB solo para pesos, más overhead de activaciones y caché KV; con cuantización a 8 bits podría rondar los 6 GB y a 4 bits unos 3-4 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; en consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten inferencia en bfloat16 con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en bfloat16; en 8 GB requeriría cuantización.
- Opciones de despliegue: transformers (carga directa en una línea), vLLM o TGI para servir en producción, llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor), y el adaptador LoRA para ajustes posteriores.
- Latencia y throughput declarados: 0,52 segundos por tarea en un Apple M4 Max, unas 3,4 veces más rápido que el estudiante nativo y comparable al profesor de 35B (1,66 s/tarea).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en agentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nimbus Vision (este) | 5,1B totales (~2,3B efectivos) | no disponible | 60,02 % compuesto; 80 % Step SR en Mind2Web; 89,33 % AST en BFCL | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B | 5,1B totales | no disponible | 33,89 % compuesto; 0 % Step SR en Mind2Web | Gemma (terminos propios) | Hugging Face |
| Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | 76,29 % compuesto; 70 % Step SR en Mind2Web | no disponible | Hugging Face |

## Limitaciones y advertencias
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- El GUI grounding es muy débil: 7 % de precisión point-in-bbox global y 8 % en macOS en ScreenSpot-v2, lo que limita su uso como localizador visual genérico.
- Riesgo de alucinación en comandos y scripts: aunque la validez sintáctica de bash es del 99,56 %, el acierto del comando principal es del 67,11 %, por lo que requiere validación antes de ejecutar acciones destructivas.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; además, algunas celdas de la comparativa no están publicadas.
- El modelo está especializado en dominios concretos (navegador, macOS, shell, function calling) y probablemente rinda peor en tareas generales de conversación o conocimiento.
- No se publican cuantizaciones oficiales ni la longitud de contexto, lo que complica planificar despliegues de producción.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base Gemma 4 y de los datasets de destilación antes de un uso comercial a gran escala.

## Enlaces
- Hugging Face: https://huggingface.co/notthatsundar/nimbus-vision
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de Titrate (herramienta de destilación): https://github.com/shaansundar/titrate
- Dataset GumbiiDigital/macos-gui-agent-train: https://huggingface.co/datasets/GumbiiDigital/macos-gui-agent-train
- Dataset agentsea/wave-ui-25k: https://huggingface.co/datasets/agentsea/wave-ui-25k
- Dataset osunlp/Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
- Dataset lockon/xlam-function-calling-60k: https://huggingface.co/datasets/lockon/xlam-function-calling-60k
- Dataset westenfelder/NL2SH-ALFA: https://huggingface.co/datasets/westenfelder/NL2SH-ALFA
- Dataset HelloImSteven/applescript-lines-annotated: https://huggingface.co/datasets/HelloImSteven/applescript-lines-annotated
- Benchmark BFCL: https://gorilla.cs.berkeley.edu/leaderboard.html
- Benchmark ScreenSpot-v2: https://huggingface.co/datasets/HongxinLi/ScreenSpot_v2
