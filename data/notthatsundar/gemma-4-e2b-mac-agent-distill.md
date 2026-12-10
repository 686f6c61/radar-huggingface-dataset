# notthatsundar/gemma-4-E2B-mac-agent-distill

## Resumen

`notthatsundar/gemma-4-E2B-mac-agent-distill` es un ajuste fino multimodal de `google/gemma-4-E2B` orientado a la automatización de agentes en entornos de escritorio, terminal y navegador. Lo desarrolla el usuario independiente notthatsundar y se distribuye con licencia Apache 2.0. El modelo parte de un estudiante Gemma 4 E2B de aproximadamente 2,3B de parámetros efectivos (5,1B totales contando embeddings y encoders multimodales) y se ha destilado desde un profesor `Qwen4-35B-A3B` mediante una combinación de SFT y KL truncada entre tokenizadores distintos, con filtrado por rejection sampling.

El objetivo es claro: convertir un modelo pequeño apto para ejecución local en un agente capaz de interpretar capturas de pantalla, seleccionar elementos de una página, emitir llamadas a herramientas en JSON estricto, generar comandos de shell y producir fragmentos de AppleScript. Es relevante ahora porque la mayoría de agentes de navegador y de escritorio dependen de modelos de decenas de miles de millones de parámetros servidos en la nube; este modelo demuestra que un estudiante de ~5B totales puede alcanzar un 60,02 % en un compuesto de cinco dominios, frente al 33,89 % del estudiante nativo y al 76,29 % del profesor.

La ficha se basa exclusivamente en la model card y en el model-index publicados por el autor. Los benchmarks son datos declarados por el autor, no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B) con encoder de imagen; pesos fusionados en bfloat16 |
| Parametros totales | 5.104.297.504 (5,1B, incluye embeddings y encoders multimodales) |
| Parametros activos | no disponible (el modelo base se describe como ~2,3B efectivos, pero no se detalla si es MoE ni el reparto exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en bfloat16; el repo no lista GGUF ni otras variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados completos) + adaptador LoRA r=32 archivado en `lora_adapter/` |
| Tamano del repo | 10,5 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Gemma 4 E2B multimodal de Google, con pesos fusionados en bfloat16 listos para cargar en `transformers` con una sola línea. Incluye una `chat_template` integrada que replica exactamente el formato usado durante la destilación, lo que es importante para reproducir el comportamiento esperado en producción. El repositorio conserva además el adaptador LoRA con rango 32 y un `distillation_config.json` saneado.

El entrenamiento combina SFT con destilación de conocimiento mediante KL truncada entre tokenizadores distintos (cross-tokenizer Truncated-KL), usando como profesor `Qwen4-35B-A3B` y aplicando rejection sampling para filtrar las muestras del profesor. El pipeline se ejecutó sobre un fork multimodal de Titrate. Los datos de entrenamiento provienen de seis conjuntos: `GumbiiDigital/macos-gui-agent-train`, `agentsea/wave-ui-25k`, `osunlp/Multimodal-Mind2Web`, `lockon/xlam-function-calling-60k`, `westenfelder/NL2SH-ALFA` y `HelloImSteven/applescript-lines-annotated`. No se especifica el número total de tokens de entrenamiento ni la composición exacta por dominio.

La innovación técnica principal es la destilación cross-tokenizer con filtrado del profesor, que según el autor corrige el colapso observado en la v1 sin filtrar (por ejemplo, AST Accuracy del 0 % en BFCL v3 en la v1 frente al 89,33 % de la v2). También destaca la evaluación con decodificación greedy determinista (`do_sample=False`, `temperature=0.0`) sobre 755 tareas estrictamente held-out, sin solapamiento train/test.

## Capacidades

- Automatización de navegador multimodal: interpreta capturas de pantalla más candidatos del DOM y emite acciones estructuradas en JSON.
- Llamada a funciones y herramientas (tool calling): convierte esquemas de herramientas en arrays JSON estrictos de llamadas.
- Generación de comandos de terminal: traduce lenguaje natural a `bash`/`zsh` y utilidades CLI de macOS.
- Automatización de macOS con AppleScript: genera fragmentos de `osascript`/AppleScript.
- GUI grounding multimodal: dada una captura y una tarea, produce acciones de clic en coordenadas enteras en el rango `[0..1000]` en JSON.
- Razonamiento multi-paso orientado a agentes: encadenamiento de observación, selección de elemento y operación.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.
- Visión: sí, mediante pipeline image-text-to-text.

## Casos de uso

- Agentes de navegador locales: el modelo recibe una captura de la página y la lista de candidatos del DOM y devuelve la acción JSON (clic, escritura, selección). Su Step Success Rate del 80 % en Mind2Web lo hace viable para automatizaciones de back-office que no pueden enviar pantallas a la nube.
- Asistentes de operaciones en macOS: genera AppleScript y comandos nativos para tareas como renombrar archivos por lotes, gestionar ventanas o consultar el estado del sistema, con una precisión de coincidencia del comando principal del 76,67 % en el conjunto held-out.
- Automatización de terminal en pipelines de CI/CD: traduce instrucciones en lenguaje natural a comandos de shell con una validez sintáctica del 99,56 %, lo que permite insertar una capa de validación antes de ejecutar.
- Integración en frameworks de function calling: con un 89,33 % de AST Accuracy y un 99,33 % de acierto en el nombre de la función en BFCL v3, es adecuado como motor de enrutamiento de herramientas en asistentes conversacionales.
- Agentes de escritorio para soporte técnico: el grounding sobre capturas permite guiar al usuario paso a paso señalando coordenadas de clic, útil en herramientas de remote assistance.
- Prototipado de agentes en hardware de consumo: al ser un estudiante de ~5B totales con pesos bfloat16 y un tiempo de evaluación de 0,52 s por tarea en un M4 Max, permite iterar localmente sin coste de API.
- Automatización de pruebas E2E: combinado con Playwright o Selenium, puede generar y validar acciones sobre la interfaz a partir de descripciones en lenguaje natural.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index. Evaluación con decodificación greedy determinista sobre 755 tareas held-out. La columna "vs estudiante nativo" se calcula a partir de los valores publicados.

| Benchmark y metrica | Estudiante nativo (Gemma 4 E2B) | Profesor (Qwen4-35B-A3B) | Destilado v2 (este modelo) |
|---|---:|---:|---:|
| Compuesto 5 dominios | 33,89 % | 76,29 % | 60,02 % |
| Mind2Web, Step Success Rate (n=120) | 0,00 % | 70,00 % | 80,00 % |
| Mind2Web, Element Accuracy | 0,00 % | 75,83 % | 85,83 % |
| Mind2Web, Operation + Value Accuracy | 10,83 % | 88,33 % | 90,83 % |
| BFCL v3, AST Accuracy (n=150) | 72,00 % | 72,67 % | 89,33 % |
| BFCL v3, Function Name Accuracy | no disponible | no disponible | 99,33 % |
| NL2SH-ALFA, Token F1 (n=225) | no disponible | no disponible | 59,33 % |
| NL2SH-ALFA, Primary Command Match | no disponible | no disponible | 67,11 % |
| NL2SH-ALFA, Bash Syntax Validity | no disponible | no disponible | 99,56 % |
| macOS Automation, Token F1 (n=60) | no disponible | no disponible | 64,43 % |
| macOS Automation, AppleScript Token F1 | no disponible | no disponible | 63,87 % |
| macOS Automation, Primary Command Match | no disponible | no disponible | 76,67 % |
| ScreenSpot-v2, Point-in-BBox (n=200) | no disponible | no disponible | 7,00 % |
| ScreenSpot-v2, Point-in-BBox macOS (n=100) | no disponible | no disponible | 8,00 % |

Tiempo total de evaluación en un M4 Max: 6 min 31 s para 755 tareas (0,52 s por tarea), frente a 1,77 s por tarea del estudiante nativo y 1,66 s del profesor.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 10-11 GB solo para pesos, más el coste de activaciones y caché KV; con contexto largo puede superar los 12-14 GB.
- Cuantización a 8 bits: aproximadamente 5-6 GB de pesos; a 4 bits, en torno a 3 GB, aunque el autor no publica variantes GGUF ni cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue concurrente; RTX 4090 (24 GB) para bfloat16 con margen; RTX 3090/4080 (16-24 GB) para fp16/bf16 ajustado o 8 bits.
- GPU de consumo: cabe en tarjetas de 16 GB o más en bfloat16; en 8-12 GB requeriría cuantización, no publicada oficialmente.
- Opciones de despliegue: `transformers` (soporte nativo por la `chat_template` incluida); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: 0,52 s por tarea en un Apple M4 Max con decodificación greedy, según el autor; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento compuesto (5 dominios) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `notthatsundar/gemma-4-E2B-mac-agent-distill` (este) | 5,1B totales (~2,3B efectivos) | no disponible | 60,02 % | Apache 2.0 | Hugging Face, pesos safetensors |
| `google/gemma-4-E2B` (estudiante nativo) | 5,1B totales (~2,3B efectivos) | no disponible | 33,89 % | Apache 2.0 (según este repo) | Hugging Face |
| `Qwen4-35B-A3B` (profesor) | 35B totales, 3B activos (MoE) | no disponible | 76,29 % | no disponible | no disponible en la información proporcionada |
| Destilado v1 sin filtrar | 5,1B totales | no disponible | 40,72 % | Apache 2.0 | no disponible |

El modelo se sitúa entre el estudiante nativo y el profesor: recupera más de la mitad de la brecha de rendimiento con un coste de inferencia mucho menor que el profesor (0,52 s frente a 1,66 s por tarea en M4 Max).

## Limitaciones y advertencias

- Los benchmarks son datos declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El grounding visual en ScreenSpot-v2 es muy bajo: 7,00 % global y 8,00 % en macOS. No es fiable como localizador de elementos por coordenadas en producción sin un pipeline auxiliar.
- La generación de comandos de shell tiene una coincidencia exacta del comando principal del 67,11 %: la validez sintáctica es alta (99,56 %), pero la semántica puede desviarse. Requiere validación y sandbox antes de ejecutar.
- El modelo solo declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación en la selección de elementos del DOM y en la generación de AppleScript, especialmente en interfaces no vistas durante el entrenamiento.
- La ventana de contexto no se especifica, lo que impide planificar el truncado en tareas con capturas y DOM extensos.
- No se publican sesgos conocidos ni evaluaciones de seguridad; al ser un modelo orientado a agentes con acceso a shell y escritorio, el riesgo de ejecución de acciones no deseadas es alto si no se aplican permisos mínimos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/gemma-4-E2B` por si imponen restricciones adicionales.
- No hay variantes cuantizadas oficiales, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notthatsundar/gemma-4-E2B-mac-agent-distill
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Fork de Titrate usado en la destilación: https://github.com/shaansundar/titrate
- Dataset macOS GUI agent: https://huggingface.co/datasets/GumbiiDigital/macos-gui-agent-train
- Dataset wave-ui-25k: https://huggingface.co/datasets/agentsea/wave-ui-25k
- Dataset Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
- Dataset xLAM function calling: https://huggingface.co/datasets/lockon/xlam-function-calling-60k
- Dataset NL2SH-ALFA: https://huggingface.co/datasets/westenfelder/NL2SH-ALFA
- Dataset AppleScript lines annotated: https://huggingface.co/datasets/HelloImSteven/applescript-lines-annotated
- Repositorio de evaluación BFCL: https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Dataset ScreenSpot-v2: https://huggingface.co/datasets/HongxinLi/ScreenSpot_v2
