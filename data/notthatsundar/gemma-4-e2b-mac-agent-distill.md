# notthatsundar/gemma-4-E2B-mac-agent-distill

## Resumen

Nimbus Vision (gemma-4-E2B-mac-agent-distill) es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario independiente notthatsundar, obtenido por ajuste fino del modelo base google/gemma-4-E2B. Su objetivo es especializarse en automatizacion de escritorio y navegador: localizacion de elementos de interfaz grafica (GUI grounding), generacion de comandos de shell Unix/Bash, automatizacion nativa de macOS mediante AppleScript y CLI, y function calling para agentes. Se distribuye con licencia Apache 2.0 y pesos en safetensors dentro del ecosistema transformers.

El modelo se entrena mediante un proceso de destilacion de conocimiento en dos etapas desde un profesor de mayor tamano (descrito en la model card como Qwen4 35B-A3B), utilizando una extension multimodal de la herramienta Titrate sobre una unica maquina Apple M4 Max con 64 GB de memoria. El resultado es un modelo de aproximadamente 2,3 mil millones de parametros efectivos (5.104.297.504 parametros totales contando los codificadores multimodales) que, segun el autor, alcanza el 92,5 por ciento del rendimiento global de su profesor de 35B en un conjunto de 755 tareas estrictamente reservadas.

La relevancia actual reside en su enfoque hacia agentes de computer-use ejecutables en hardware de consumo: el autor declara que el modelo cabe en unos 10,5 GB en bfloat16 y procesa tareas a 0,60 segundos por tarea, lo que lo hace candidato para automatizacion local de escritorio y navegador sin depender de la nube. La model card indica un contexto visual ampliado con max_soft_tokens = 560, el doble del valor por defecto de Gemma 4 E2B (280).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 E2B; parametros efectivos declarados ~2,3B |
| Parametros totales | 5.104.297.504 (incluye codificadores multimodales) |
| Parametros activos | no disponible (no se declara como MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B, un transformer multimodal, y se ajusta mediante un proceso de destilacion de conocimiento en dos etapas desde un profesor descrito como Qwen4 35B-A3B, usando una extension multimodal de Titrate. El entrenamiento se realizo en una unica Apple M4 Max de 64 GB, segun la model card. La receta combina destilacion con una etapa de GUI grounding de alta resolucion; el repositorio incluye un processor_config.json preconfigurado con max_soft_tokens = 560, que duplica la resolucion visual por defecto del modelo base (280).

Los datos de entrenamiento declarados en las etiquetas y la model card incluyen OS-Copilot/OS-Atlas-data, GumbiiDigital/macos-gui-agent-train, agentsea/wave-ui-25k, osunlp/Multimodal-Mind2Web, lockon/xlam-function-calling-60k, westenfelder/NL2SH-ALFA y HelloImSteven/applescript-lines-annotated. La model card menciona el uso de truncated-KL como parte de la receta de destilacion. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. El repositorio incluye metadatos de entrenamiento saneados en distillation_config.json y un chat_template.jinja verificado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y grounding de elementos de interfaz grafica a partir de capturas de pantalla (pixel puro).
- Automatizacion de navegador multimodal: prediccion de pasos, elementos y operaciones sobre paginas web.
- Function calling y tool calling para agentes (evaluado en BFCL v3).
- Generacion de comandos de shell Unix/Bash a partir de lenguaje natural.
- Automatizacion nativa de macOS mediante AppleScript y CLI.
- Razonamiento multi-paso orientado a agentes de computer-use.
- Salida estructurada en JSON para acciones de agente (el autor declara 100 por ciento de JSON valido en la evaluacion de grounding).
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Agentes de computer-use locales: el modelo puede recibir capturas de pantalla y devolver coordenadas o acciones sobre elementos de la GUI, lo que permite construir automatizaciones de escritorio que se ejecutan en local sin enviar imagenes a un servicio externo.
- Automatizacion de navegador: con un 79,17 por ciento de Step Success Rate declarado en Multimodal-Mind2Web, es adecuado para pilotar flujos web multi-paso, rellenar formularios y extraer informacion de paginas.
- Asistentes de terminal: la generacion de comandos Bash con un 99,56 por ciento de validez sintactica declarada permite integrarlo en herramientas que traduzcan instrucciones en lenguaje natural a comandos ejecutables, con validacion previa mediante bash -n.
- Automatizacion de macOS: la generacion de AppleScript y comandos nativos con un 100 por ciento de validez zsh -n declarada lo hace util para scripts de mantenimiento, gestion de aplicaciones y tareas repetitivas en equipos Apple.
- Integracion en pipelines de agentes con tool calling: su 86,67 por ciento de AST Accuracy en BFCL v3 permite usarlo como planificador de llamadas a funciones en orquestadores de agentes.
- Prototipado en hardware de consumo: al caber en unos 10,5 GB en bfloat16 y declarar 0,60 segundos por tarea, sirve para iterar rapidamente en un portatil o estacion de trabajo Apple sin GPU dedicada.
- Evaluacion e investigacion en destilacion multimodal: el repositorio incluye configuracion de destilacion y tablas de evaluacion, lo que facilita reproducir o comparar recetas de destilacion de profesor grande a alumno pequeno.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| GUI grounding multimodal | ScreenSpot-v2 Stratified (n=200, 100 macOS) | Overall Point-in-BBox Accuracy | 62,5 |
| GUI grounding multimodal | ScreenSpot-v2 Stratified | macOS Point-in-BBox Accuracy | 65,0 |
| GUI grounding multimodal | ScreenSpot-v2 Stratified | Windows Point-in-BBox Accuracy | 67,5 |
| GUI grounding multimodal | ScreenSpot-v2 Stratified | Web Point-in-BBox Accuracy | 55,0 |
| GUI grounding multimodal | ScreenSpot-v2 Stratified | Mobile Point-in-BBox Accuracy | 55,0 |
| Automatizacion de navegador | Multimodal-Mind2Web (n=120) | Step Success Rate | 79,17 |
| Automatizacion de navegador | Multimodal-Mind2Web (n=120) | Element Accuracy | 85,83 |
| Automatizacion de navegador | Multimodal-Mind2Web (n=120) | Operation Accuracy | 90,83 |
| Function calling | BFCL v3 (simple + multiple, n=150) | AST Accuracy | 86,67 |
| Function calling | BFCL v3 (simple + multiple, n=150) | Function Name Accuracy | 98,67 |
| Generacion de comandos shell | NL2SH-ALFA Test (n=225) | Token F1 | 60,96 |
| Generacion de comandos shell | NL2SH-ALFA Test (n=225) | Primary Command Match | 72,89 |
| Generacion de comandos shell | NL2SH-ALFA Test (n=225) | Bash Syntax Validity | 99,56 |
| Automatizacion macOS | Suite reservada (n=60) | Overall Token F1 | 63,37 |
| Automatizacion macOS | Suite reservada (n=60) | AppleScript Token F1 | 62,55 |
| Automatizacion macOS | Suite reservada (n=60) | Primary Command Match | 73,33 |

La model card declara ademas un 70,53 por ciento de puntuacion compuesta en una suite de 755 tareas reservadas, 36,64 puntos porcentuales por encima del modelo base google/gemma-4-E2B, y un 92,5 por ciento del rendimiento global del profesor de 35B, con 0,60 segundos por tarea. Estos datos no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM/memoria estimada: unos 10,5 GB en bfloat16 segun el autor; con cuantizacion de 8 bits o 4 bits el requisito seria menor, aunque no se publican pesos cuantizados en el repositorio.
- GPU recomendadas: el autor entreno y evaluo en una Apple M4 Max de 64 GB; para inferencia en GPU dedicada se necesitan al menos 12-16 GB de VRAM en bfloat16, por lo que encajan RTX 4090, RTX 4080, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM en bfloat16; con cuantizacion podria ajustarse a tarjetas de 8-12 GB, aunque no se ofrecen pesos GGUF oficiales.
- Opciones de despliegue: transformers (libreria declarada); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput: 0,60 segundos por tarea declarados por el autor en su hardware de evaluacion (M4 Max).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nimbus Vision (este modelo) | 5,1B totales, ~2,3B efectivos | no disponible | Computer-use multimodal, GUI grounding, shell y macOS | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B (base) | no disponible en la informacion | no disponible | Multimodal generalista | no disponible en la informacion | Hugging Face |
| Profesor Qwen4 35B-A3B (referencia del autor) | 35B MoE | no disponible | Multimodal generalista de mayor tamano | no disponible en la informacion | no disponible en la informacion |

La model card situa a este modelo por encima del profesor de 35B en automatizacion de navegador (79,2 frente a 70,0) y en function calling (86,7 frente a 72,7), y por debajo en el resto de tareas segun la puntuacion compuesta (92,5 por ciento del rendimiento del profesor). No se dispone de comparaciones con otros modelos especializados en computer-use en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo en la informacion disponible; el entrenamiento se centra en interfaces en ingles, lo que puede degradar el rendimiento en entornos localizados a otros idiomas.
- Alucinacion: en tareas de grounding y generacion de comandos, una coordenada o un comando incorrecto puede ejecutar acciones no deseadas en el sistema; se recomienda validacion previa (bash -n, zsh -n) y confirmacion humana en operaciones destructivas.
- Idioma: el modelo declara unicamente ingles, tanto en la etiqueta de idioma como en los conjuntos de evaluacion.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar conversaciones o capturas de pantalla multiples con garantias.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E2B puede tener condiciones adicionales que deben revisarse antes de un despliegue en produccion.
- Benchmarks no verificados: todos los resultados proceden del autor y estan marcados como no verificados; los tamanos de muestra son pequenos (n=60 a n=225), lo que limita la significacion estadistica.
- Madurez: el repositorio tiene 47 descargas y 1 like en el momento de la consulta, y la version v3 sustituye a una v2 con rendimiento de grounding mucho menor (7,0 por ciento), lo que indica una evolucion rapida y posible inestabilidad entre versiones.
- Pesos: solo se publican pesos completos en bfloat16; no hay GGUF ni cuantizaciones oficiales, lo que complica el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notthatsundar/gemma-4-E2B-mac-agent-distill
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio Titrate: https://github.com/shaansundar/titrate
- Dataset OS-Copilot/OS-Atlas-data: https://huggingface.co/datasets/OS-Copilot/OS-Atlas-data
- Dataset GumbiiDigital/macos-gui-agent-train: https://huggingface.co/datasets/GumbiiDigital/macos-gui-agent-train
- Dataset agentsea/wave-ui-25k: https://huggingface.co/datasets/agentsea/wave-ui-25k
- Dataset osunlp/Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
- Dataset lockon/xlam-function-calling-60k: https://huggingface.co/datasets/lockon/xlam-function-calling-60k
- Dataset westenfelder/NL2SH-ALFA: https://huggingface.co/datasets/westenfelder/NL2SH-ALFA
- Dataset HelloImSteven/applescript-lines-annotated: https://huggingface.co/datasets/HelloImSteven/applescript-lines-annotated
- Benchmark ScreenSpot-v2: https://huggingface.co/datasets/HongxinLi/ScreenSpot_v2
- Benchmark BFCL: https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
