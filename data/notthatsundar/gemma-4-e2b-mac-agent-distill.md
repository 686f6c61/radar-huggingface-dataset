# notthatsundar/gemma-4-E2B-mac-agent-distill

## Resumen

Nimbus Vision v3 (publicado como `notthatsundar/gemma-4-E2B-mac-agent-distill`) es un modelo multimodal de pesos abiertos derivado de `google/gemma-4-E2B` mediante un proceso de destilacion en dos etapas y un ajuste especifico de grounding visual de alta resolucion. Lo desarrolla el usuario notthatsundar y esta orientado a tareas de computer-use: grounding de interfaz grafica, automatizacion de navegador, generacion de comandos Unix/Bash, automatizacion nativa de macOS (AppleScript y CLI) y function calling agentico. El profesor de destilacion es un Qwen4 35B-A3B, y todo el proceso se ejecuto en un Apple M4 Max de 64 GB con una extension multimodal de la herramienta Titrate.

El modelo combina un backbone de aproximadamente 2,3B de parametros efectivos (5,1B totales contando los codificadores multimodales) con una configuracion de vision que eleva `max_soft_tokens` a 560, el doble del valor por defecto de Gemma 4 E2B (280). Segun el autor, alcanza un 70,53 % de puntuacion compuesta en una suite estrictamente held-out de 755 tareas y 5 dominios, lo que supone +36,64 puntos porcentuales respecto al Gemma 4 E2B nativo y el 92,5 % del rendimiento del profesor de 35B, con una velocidad aproximadamente 2,9 veces mayor (0,60 s por tarea) y un consumo de unos 10,5 GB en `bfloat16`.

Su relevancia actual radica en que demuestra que un modelo pequeno de ~2,3B efectivos puede igualar o superar en tareas de agente de escritorio y navegador a profesores mucho mayores, lo que lo hace viable para ejecucion local en portatiles de gama alta y estaciones de trabajo con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 E2B, con codificadores visuales y `max_soft_tokens = 560` |
| Parametros totales | 5,1B (incluyendo codificadores multimodales) |
| Parametros activos | ~2,3B efectivos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B` y se ajusta mediante un pipeline de destilacion en dos etapas con un profesor Qwen4 35B-A3B. La receta emplea una extension multimodal de Titrate con perdida de divergencia KL truncada (truncated KL), tal como indican las etiquetas del repositorio (`knowledge-distillation`, `truncated-kl`, `titrate`). El ajuste se centra en cinco dominios de agente: grounding visual puro sobre pixeles, automatizacion de navegador multimodal, function calling agentico, generacion de comandos de shell y automatizacion nativa de macOS con AppleScript y CLI.

Los datos de entrenamiento provienen de siete conjuntos publicos: `OS-Copilot/OS-Atlas-data`, `GumbiiDigital/macos-gui-agent-train`, `agentsea/wave-ui-25k`, `osunlp/Multimodal-Mind2Web`, `lockon/xlam-function-calling-60k`, `westenfelder/NL2SH-ALFA` y `HelloImSteven/applescript-lines-annotated`. La innovacion tecnica destacable es la configuracion de `processor_config.json` con `max_soft_tokens = 560`, que duplica la resolucion visual efectiva respecto al modelo base y reduce el error medio de centro en grounding de 0,682 a 0,113 (un 83,4 %). El repositorio incluye pesos fusionados completos en `bfloat16`, un `chat_template.jinja` verificado y metadatos de entrenamiento saneados en `distillation_config.json`.

## Capacidades

- Grounding visual de interfaz grafica sobre pixeles puros: localizacion de elementos en pantallas macOS, Windows, web y movil.
- Automatizacion de navegador multimodal con razonamiento paso a paso (step success, element accuracy y operation accuracy).
- Function calling y tool calling agentico con generacion de AST correcta.
- Generacion de comandos Unix/Bash con validez sintactica verificada (`bash -n`).
- Automatizacion nativa de macOS mediante AppleScript y CLI, con validez sintactica verificada (`zsh -n`).
- Razonamiento multi-paso orientado a agentes de escritorio.
- Capacidad multimodal image-text-to-text (entrada de imagen y texto, salida de texto).
- Salida JSON valida en tareas de grounding (100 % segun el autor).
- Soporte de conversacion multi-turno mediante plantilla de chat verificada.
- No se documentan capacidades de audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agente de escritorio local en macOS: el modelo puede inspeccionar capturas de pantalla y emitir acciones (clics, teclas, comandos) para automatizar flujos de trabajo en aplicaciones nativas, aprovechando su grounding de 65,0 % en macOS y su generacion de AppleScript con 73,3 % de coincidencia de comando primario.
- Automatizacion de navegador para tareas web repetitivas: con un 79,2 % de step success rate en Multimodal-Mind2Web, es adecuado para rellenar formularios, extraer datos y navegar flujos multi-paso en pipelines de RPA.
- Asistente de terminal integrado en IDE o shell: la generacion de comandos Bash con 99,6 % de validez sintactica y 72,9 % de coincidencia de comando primario permite sugerir comandos seguros y ejecutables en entornos de desarrollo.
- Orquestacion de herramientas en agentes LLM: su 86,7 % de AST accuracy en BFCL v3 lo hace util como capa de function calling en agentes que necesitan invocar APIs con argumentos estructurados.
- Soporte tecnico asistido por captura de pantalla: el modelo puede interpretar la pantalla del usuario y guiarle paso a paso, gracias a su capacidad image-text-to-text y a la resolucion visual elevada (`max_soft_tokens = 560`).
- Testing automatizado de interfaces: puede generar y ejecutar secuencias de interaccion sobre GUI para pruebas de regresion, validando que los elementos esperados aparecen en las coordenadas correctas.
- Automatizacion de tareas administrativas en macOS: scripts de AppleScript generados a partir de instrucciones en lenguaje natural para gestionar archivos, aplicaciones y ajustes del sistema.
- Despliegue en portatiles de gama alta: con ~10,5 GB en `bfloat16` y 0,60 s por tarea, es viable para asistentes locales sin dependencia de la nube.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Grounding GUI multimodal | ScreenSpot-v2 Stratified (n=200, 100 macOS) | Overall Point-in-BBox Accuracy | 62,5 |
| Grounding GUI multimodal | ScreenSpot-v2 Stratified | macOS Point-in-BBox Accuracy | 65,0 |
| Grounding GUI multimodal | ScreenSpot-v2 Stratified | Windows Point-in-BBox Accuracy | 67,5 |
| Grounding GUI multimodal | ScreenSpot-v2 Stratified | Web Point-in-BBox Accuracy | 55,0 |
| Grounding GUI multimodal | ScreenSpot-v2 Stratified | Mobile Point-in-BBox Accuracy | 55,0 |
| Automatizacion de navegador multimodal | Multimodal-Mind2Web (test_task + test_website, n=120) | Step Success Rate | 79,17 |
| Automatizacion de navegador multimodal | Multimodal-Mind2Web | Element Accuracy | 85,83 |
| Automatizacion de navegador multimodal | Multimodal-Mind2Web | Operation Accuracy | 90,83 |
| Function calling agentico | BFCL v3 (simple + multiple, n=150) | AST Accuracy | 86,67 |
| Function calling agentico | BFCL v3 | Function Name Accuracy | 98,67 |
| Generacion de comandos Unix/Bash | NL2SH-ALFA Test (n=225) | Token F1 | 60,96 |
| Generacion de comandos Unix/Bash | NL2SH-ALFA Test | Primary Command Match | 72,89 |
| Generacion de comandos Unix/Bash | NL2SH-ALFA Test | Bash Syntax Validity | 99,56 |
| Automatizacion macOS (AppleScript + CLI) | macOS Automation Held-Out Suite (n=60) | Overall Token F1 | 63,37 |
| Automatizacion macOS (AppleScript + CLI) | macOS Automation Held-Out Suite | AppleScript Token F1 | 62,55 |
| Automatizacion macOS (AppleScript + CLI) | macOS Automation Held-Out Suite | Primary Command Match | 73,33 |

El autor reporta ademas una puntuacion compuesta de 70,53 % en una suite held-out de 755 tareas y 5 dominios, frente al 33,89 % del Gemma 4 E2B nativo (+36,64 puntos) y el 92,5 % del profesor Qwen4 35B-A3B. Estas cifras comparativas provienen de la model card y no de la seccion `model-index`.

## Requisitos de hardware

- VRAM estimada en `bfloat16`: aproximadamente 10,5 GB, segun el autor.
- VRAM estimada en cuantizacion de 8 bits: no disponible (no se publican pesos cuantizados).
- VRAM estimada en cuantizacion de 4 bits: no disponible.
- GPU recomendadas: no disponible de forma explicita; el autor entrena en Apple M4 Max de 64 GB. Por tamano, cabe en GPUs de consumo como RTX 4090 (24 GB) y RTX 3090 (24 GB) en `bfloat16`; en GPUs de 16 GB seria necesario cuantizar.
- Cabe en GPU de consumo: si, en modelos con al menos 12-16 GB de VRAM (RTX 4080, RTX 4090, RTX 3090) en `bfloat16` o con cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles (`endpoints_compatible`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,60 s por tarea y aproximadamente 2,9 veces mas rapido que el profesor de 35B, segun el autor; no se detalla el hardware de medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nimbus Vision v3 (este modelo) | ~2,3B efectivos / 5,1B totales | no disponible | Compuesto 70,53 % en suite held-out de 755 tareas; ScreenSpot-v2 62,5 %; Mind2Web 79,2 % step success | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B (base) | ~2,3B efectivos | no disponible | Compuesto 33,89 % en la misma suite; ScreenSpot-v2 0,0 % | no disponible en la informacion | Hugging Face |
| Qwen4 35B-A3B (profesor) | 35B totales (MoE) | no disponible | Compuesto ~76,2 % (92,5 % de relacion con Nimbus); Mind2Web 70,0 %; BFCL v3 72,7 % | no disponible en la informacion | no disponible |

La comparativa se limita a los tres modelos mencionados en la model card. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; en tareas de generacion de comandos (Token F1 de 60,96 en NL2SH-ALFA) y AppleScript (Token F1 de 62,55) existe margen de error en los argumentos, aunque la validez sintactica es alta (99,56 % en Bash, 100 % en `zsh -n`).
- Grounding: la precision en web y movil es del 55,0 %, inferior a macOS (65,0 %) y Windows (67,5 %); el modelo esta optimizado para escritorio, especialmente macOS.
- Contexto: la longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para conversaciones o documentos muy largos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base es Gemma 4 E2B y no se detallan en la informacion las condiciones adicionales que pudieran aplicar al modelo base.
- Produccion: los benchmarks son declarados por el autor y no estan verificados (`verified: false`); las cifras comparativas con el profesor y el modelo base provienen de la model card.
- Cuantizacion: no se publican pesos cuantizados, por lo que el despliegue en GPUs de menos de 12 GB requiere cuantizar manualmente.
- Metadatos: el recuento de parametros del repositorio no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/notthatsundar/gemma-4-E2B-mac-agent-distill
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Herramienta Titrate: https://github.com/shaansundar/titrate
- Dataset OS-Copilot/OS-Atlas-data: https://huggingface.co/datasets/OS-Copilot/OS-Atlas-data
- Dataset GumbiiDigital/macos-gui-agent-train: https://huggingface.co/datasets/GumbiiDigital/macos-gui-agent-train
- Dataset agentsea/wave-ui-25k: https://huggingface.co/datasets/agentsea/wave-ui-25k
- Dataset osunlp/Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
- Dataset lockon/xlam-function-calling-60k: https://huggingface.co/datasets/lockon/xlam-function-calling-60k
- Dataset westenfelder/NL2SH-ALFA: https://huggingface.co/datasets/westenfelder/NL2SH-ALFA
- Dataset HelloImSteven/applescript-lines-annotated: https://huggingface.co/datasets/HelloImSteven/applescript-lines-annotated
- Benchmark ScreenSpot-v2: https://huggingface.co/datasets/HongxinLi/ScreenSpot_v2
- Benchmark BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
