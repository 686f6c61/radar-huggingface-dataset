# notthatsundar/nimbus-vision

## Resumen

Nimbus Vision es un modelo multimodal de pesos abiertos desarrollado por el usuario independiente notthatsundar, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) del modelo google/gemma-4-E2B, orientado específicamente a tareas de computer use: localización de elementos en interfaces gráficas (GUI grounding), automatización de navegador, generación de comandos de shell en Unix/Bash, automatización nativa de macOS mediante AppleScript y function calling agéntico. El modelo se entrenó mediante un proceso de destilación de conocimiento en dos etapas desde un profesor Qwen4 35B-A3B, usando una extensión multimodal de la herramienta Titrate sobre una única máquina Apple M4 Max con 64 GB de memoria.

El modelo combina el backbone de Gemma 4 E2B con codificadores multimodales, sumando 5.104.297.504 parámetros totales según los pesos en safetensors, aunque el autor describe un tamaño efectivo de aproximadamente 2.3B de parámetros. Su propuesta de valor es clara: alcanzar un rendimiento cercano al de un profesor MoE de 35B en tareas de automatización de escritorio y navegador, pero con un modelo que cabe en unos 10,5 GB en bfloat16 y se ejecuta en hardware de consumo. El autor declara un 70,53% de puntuación compuesta en un conjunto de 755 tareas estrictamente reservadas, lo que representa una mejora de 36,64 puntos porcentuales sobre el Gemma 4 E2B nativo y el 92,5% del rendimiento del profesor.

La relevancia actual del modelo reside en su enfoque hacia agentes de computer use ejecutables en local, un nicho donde la mayoría de soluciones dependen de modelos propietarios de gran tamaño o de APIs en la nube. Nimbus Vision demuestra que la destilación selectiva desde un profesor grande, combinada con un aumento de la resolución visual (max_soft_tokens = 560 frente a los 280 por defecto), puede producir un modelo pequeño con capacidades de grounding y automatización notables. El modelo está etiquetado únicamente para inglés y su pipeline es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en google/gemma-4-E2B con codificadores visuales |
| Parametros totales | 5.104.297.504 |
| Parametros activos | no disponible (no se declara como MoE; el autor menciona ~2.3B efectivos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona pesos en bfloat16; no se listan GGUF ni otras) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Nimbus Vision parte de google/gemma-4-E2B, un transformer multimodal con codificadores de imagen, y se ajusta mediante un proceso de destilación de conocimiento en dos etapas desde un profesor Qwen4 35B-A3B. La receta de destilación emplea una extensión multimodal de la herramienta Titrate y una pérdida de divergencia KL truncada (truncated KL), según las etiquetas del repositorio. El entrenamiento se realizó en una sola Apple M4 Max de 64 GB, lo que subraya la accesibilidad del procedimiento. El autor indica que el modelo se distribuye como pesos fusionados completos en bfloat16, con un processor_config.json preconfigurado para max_soft_tokens = 560, el doble de la resolución visual por defecto de Gemma 4 E2B (280), y una plantilla de chat verificada.

Los datos de entrenamiento provienen de siete conjuntos públicos: OS-Copilot/OS-Atlas-data para grounding de sistemas operativos, GumbiiDigital/macos-gui-agent-train y agentsea/wave-ui-25k para interfaces de usuario, osunlp/Multimodal-Mind2Web para automatización web, lockon/xlam-function-calling-60k para function calling, westenfelder/NL2SH-ALFA para generación de comandos de shell y HelloImSteven/applescript-lines-annotated para AppleScript. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. La innovación técnica destacable es la combinación de destilación desde un profesor MoE grande con un aumento de la resolución visual efectiva, lo que permite un grounding de píxeles preciso en un modelo pequeño.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de diálogo multiturno.
- Comprensión de imágenes y grounding visual: localización de elementos de interfaz mediante coordenadas en formato JSON (el autor declara 100% de validez JSON en ScreenSpot-v2).
- Automatización de navegador: predicción de elementos y operaciones en páginas web (Multimodal-Mind2Web).
- Generación de comandos de shell Unix/Bash a partir de lenguaje natural, con alta validez sintáctica (99,56% válido con bash -n).
- Automatización nativa de macOS mediante AppleScript y CLI, con validez sintáctica del 100% con zsh -n.
- Function calling / tool calling agéntico, con precisión de nombre de función del 98,67% en BFCL v3.
- Razonamiento multi-paso orientado a agentes de computer use.
- Capacidades multilingües limitadas al inglés según la model card.
- No se declaran capacidades de audio ni modo thinking explícito.

## Casos de uso

- Agentes de automatización de escritorio en macOS: el modelo puede localizar botones, menús y campos de texto en capturas de pantalla y emitir comandos AppleScript o CLI para actuar sobre ellos, gracias a su grounding visual (65% en macOS en ScreenSpot-v2) y a su validez sintáctica del 100% en zsh.
- Automatización de navegador para pruebas de regresión: con un 79,17% de tasa de éxito por paso en Multimodal-Mind2Web, puede integrarse en pipelines de QA que rellenan formularios, hacen clic en enlaces y verifican estados de página sin intervención humana.
- Asistente de terminal para administradores de sistemas: traduce instrucciones en lenguaje natural a comandos Bash con un 72,89% de coincidencia de comando primario y un 99,56% de validez sintáctica, lo que reduce el riesgo de comandos mal formados en producción.
- Orquestación de herramientas en agentes LLM: su 86,67% de precisión AST en BFCL v3 lo hace adecuado como modelo de function calling en pipelines agénticos donde se invocan APIs externas de forma estructurada.
- Automatización de flujos de trabajo en macOS con AppleScript: generación de scripts para manipular Finder, Mail o Safari a partir de descripciones en lenguaje natural, con un 73,33% de coincidencia de comando primario.
- Prototipado de agentes de computer use en local: al caber en unos 10,5 GB en bfloat16 y ejecutarse en hardware Apple Silicon, permite desarrollar y depurar agentes sin depender de APIs en la nube ni de GPUs de datacenter.
- Extracción de información de interfaces gráficas: dado un screenshot, el modelo puede devolver las coordenadas de elementos relevantes en JSON, útil para tareas de scraping visual o accesibilidad automatizada.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor del modelo (no verificados de forma independiente), con decodificación greedy determinista.

| Tarea | Conjunto de datos | Métrica | Valor |
|---|---|---|---|
| GUI grounding multimodal | ScreenSpot-v2 estratificado (n=200, 100 macOS) | Precisión global point-in-bbox | 62,5% |
| GUI grounding multimodal | ScreenSpot-v2 (macOS) | Precisión point-in-bbox | 65,0% |
| GUI grounding multimodal | ScreenSpot-v2 (Windows) | Precisión point-in-bbox | 67,5% |
| GUI grounding multimodal | ScreenSpot-v2 (Web) | Precisión point-in-bbox | 55,0% |
| GUI grounding multimodal | ScreenSpot-v2 (móvil) | Precisión point-in-bbox | 55,0% |
| Automatización de navegador | Multimodal-Mind2Web (n=120) | Tasa de éxito por paso | 79,17% |
| Automatización de navegador | Multimodal-Mind2Web | Precisión de elemento | 85,83% |
| Automatización de navegador | Multimodal-Mind2Web | Precisión de operación | 90,83% |
| Function calling agéntico | BFCL v3 (simple + multiple, n=150) | Precisión AST | 86,67% |
| Function calling agéntico | BFCL v3 | Precisión de nombre de función | 98,67% |
| Generación de comandos Unix/Bash | NL2SH-ALFA test (n=225) | Token F1 | 60,96% |
| Generación de comandos Unix/Bash | NL2SH-ALFA test | Coincidencia de comando primario | 72,89% |
| Generación de comandos Unix/Bash | NL2SH-ALFA test | Validez sintáctica bash -n | 99,56% |
| Automatización macOS | Suite reservada (n=60) | Token F1 global | 63,37% |
| Automatización macOS | Suite reservada | Token F1 AppleScript | 62,55% |
| Automatización macOS | Suite reservada | Coincidencia de comando primario | 73,33% |

El autor declara además una puntuación compuesta del 70,53% en 755 tareas reservadas, un 92,5% del rendimiento del profesor Qwen4 35B-A3B, con una velocidad de 0,60 s/tarea (aproximadamente 2,9 veces más rápido que el profesor). Estas cifras no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,5 GB en bfloat16 según el autor; en cuantizaciones de 8 bits o 4 bits el requisito sería menor, aunque no se publican archivos GGUF ni se detallan cuantizaciones.
- GPU recomendadas: el autor entrenó en una Apple M4 Max de 64 GB; para inferencia en bfloat16 se requiere una GPU con al menos 12-16 GB de VRAM (por ejemplo, RTX 4080/4090, A100, H100) o memoria unificada de Apple Silicon.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM en bfloat16; en GPUs de 8-12 GB requeriría cuantización, no publicada oficialmente.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints según las etiquetas del repositorio; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor declara 0,60 s/tarea en su entorno de evaluación (Apple M4 Max), aproximadamente 2,9 veces más rápido que el profesor de 35B; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nimbus-vision | 5,1B totales (~2,3B efectivos) | no disponible | 62,5% ScreenSpot-v2; 79,17% Mind2Web; 86,67% BFCL v3 | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B (base) | no disponible | no disponible | 0,0% ScreenSpot-v2 según el autor; referencia de partida | Gemma license (según modelo base) | Hugging Face |
| Qwen4 35B-A3B (profesor) | 35B (MoE, A3B activos) | no disponible | 70,0% Mind2Web; 72,7% BFCL v3 según el autor | no disponible | no disponible |

La comparativa se limita a los datos aportados por el autor; no se dispone de resultados independientes de modelos alternativos de computer use en los mismos conjuntos. El modelo base Gemma 4 E2B sirve como referencia de mejora, y el profesor Qwen4 35B-A3B como techo de rendimiento declarado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgos en la información disponible; al entrenarse sobre datos de interfaces y comandos, puede heredar sesgos de esos conjuntos.
- Riesgo de alucinación: como todo modelo generativo, puede producir coordenadas, comandos o llamadas a funciones incorrectas; la validez sintáctica alta no garantiza corrección semántica (por ejemplo, un comando Bash válido puede ser destructivo).
- Limitaciones de contexto e idioma: solo se declara soporte de inglés; la longitud de contexto no se especifica, lo que dificulta planificar tareas de agente de largo horizonte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 E2B puede estar sujeto a su propia licencia; conviene verificar la compatibilidad antes de desplegar en producción.
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados de forma independiente; el modelo tiene solo 50 descargas y 1 like, lo que indica una validación comunitaria muy limitada. No se publican cuantizaciones oficiales ni soporte confirmado de servidores de inferencia de alto rendimiento.
- El modelo está orientado a computer use y puede no ser adecuado para tareas generales de texto o razonamiento fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/notthatsundar/nimbus-vision
- Herramienta Titrate: https://github.com/shaansundar/titrate
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Dataset OS-Atlas: https://huggingface.co/datasets/OS-Copilot/OS-Atlas-data
- Dataset macOS GUI agent: https://huggingface.co/datasets/GumbiiDigital/macos-gui-agent-train
- Dataset wave-ui-25k: https://huggingface.co/datasets/agentsea/wave-ui-25k
- Dataset Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
- Dataset xLAM function calling: https://huggingface.co/datasets/lockon/xlam-function-calling-60k
- Dataset NL2SH-ALFA: https://huggingface.co/datasets/westenfelder/NL2SH-ALFA
- Dataset AppleScript anotado: https://huggingface.co/datasets/HelloImSteven/applescript-lines-annotated
- Benchmark ScreenSpot-v2: https://huggingface.co/datasets/HongxinLi/ScreenSpot_v2
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
