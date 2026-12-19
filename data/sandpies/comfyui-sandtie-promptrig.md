# sandpies/ComfyUI-SandTie-PromptRig

## Resumen

ComfyUI SandTie PromptRig (H3) es un nodo personalizado para ComfyUI, desarrollado por el usuario sandpies, que automatiza la generacion de prompts estructurados para los modelos de video MiniMax H3 (Hailuo). El problema que resuelve es la complejidad de escribir a mano prompts de seis campos obligatorios (`subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape`, `non_diegetic_music`) con enlaces limpios de tipo `<Picture N>`, `<Subject N>` y `<Audio N>`, sin negaciones fuera de las etiquetas de dialogo `<d>`, y con una cadencia de beats en formato `MM:SS.mmm`.

Tecnicamente, no es un modelo de pesos sino una herramienta de autoria que se integra en flujos de trabajo de MiniMax H3 (`Ref2VA`, `T2VA`, `I2VA`, `FL2VA`, `L2VA`, `p-h3-image`) mediante dos modos: inyeccion de un `prompt` en formato `STRING` con 0 VRAM, o generacion directa de `positive` (`CONDITIONING`) y `latent` (`LATENT`) para `BasicGuider` y `SamplerCustomAdvanced`. Su relevancia actual radica en que reduce el trabajo manual de casting y direccion mediante 19 diales de director, una "Reference Bible" persistente con hasta 9 imagenes de referencia, y tres modos de autoria que van desde un ensamblador determinista en CPU hasta la llamada a un LLM local compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (nodo de ComfyUI para autoria de prompts; el modelo objetivo es MiniMax H3) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica (paquete de nodo ComfyUI; flujos de ejemplo en JSON) |

## Arquitectura y entrenamiento

El componente no es un modelo entrenado con pesos, sino un nodo de ComfyUI V3 que envuelve el motor de autoria H3 del proyecto ComfyUI-Hand-Tie-Clips. Su logica se organiza en tres modos de generacion de prompts: un ensamblador determinista en CPU denominado CPU Tie (0 VRAM), que combina diales activos, continuidad de camara, vestuario y orientacion por plano, lineas de tiempo de micro-beats ponderadas de 5 a 15 segundos y descripciones de la Reference Bible; un modo Quick Tie de una pasada o Plan -> Write que invoca cualquier servidor local compatible con OpenAI (LM Studio, nInfer, llama.cpp, vLLM) con salida estructurada `<shot_blueprint>` y `<state_ledger_invariants>`, contexto visual de 2,5 MP mediante Eye Scan y una segunda pasada de verificacion de continuidad llamada Double-Knot; y un extractor Video -> Beats basado en OpenCV a 24 FPS que analiza un `.mp4` de referencia para obtener cadencia de movimiento, trayectoria de camara y cortes directos en beats `[Shot N]`.

El nodo expone sockets dinamicos `Autogrow` que parten de un pin `ref_image_1` y se expanden hasta `ref_image_9`, `ref_video_1..3` y `ref_audio_1..3`, replicando el comportamiento de `MiniMaxH3ReferenceToVideo`. La interfaz SandTie Studio incorpora 19 diales de director en dos niveles: ocho primarios (Cam con 177 opciones, Light con 71, Style con 94, Place con 127, Wear con 149, Action con 194, Stage con 384 y Speech con 60) y once secundarios de optica, grade, danza y audio (Optics 94, Grade 44, FX 106, Dance/Pose 216, Playbook 49, Cast Type 40, Genre 8, Era 17, Accent 30, Ambience 45 y Music 52). Ademas incluye chips de rendimiento y audio (MOTION, ENERGY, EXPRESSION, LIFE, TALK, SOUND y POV), 168 combos predefinidos, un Surprise Roll consciente del reparto y del aspecto (16:9, 4:3, 9:16), 54 guiones de demostracion y reescritura de dialogo.

## Capacidades

- Generacion de prompts estructurados de seis campos para MiniMax H3 con enlaces limpios `<Picture N>`, `<Subject N>` y `<Audio N>`.
- Ensamblador determinista en CPU con 0 VRAM (CPU Tie) sin necesidad de LLM.
- Modo Quick Tie de una pasada y Plan -> Write con LLM local compatible con OpenAI (LM Studio, nInfer, llama.cpp, vLLM).
- Salida estructurada con `<shot_blueprint>` y `<state_ledger_invariants>` y verificacion de continuidad Double-Knot en segunda pasada.
- Eye Scan de 2,5 MP para contexto visual a partir de imagenes de referencia.
- Extractor Video -> Beats con OpenCV a 24 FPS: cadencia de movimiento, trayectoria de camara y deteccion de cortes directos.
- Reference Bible persistente con hasta 9 imagenes (`S1..S9`), asignacion de voces `.wav` y reutilizacion del reparto entre flujos.
- Dos modos de cableado: `prompt` en `STRING` hacia nodos H3 estandar, o `positive` (`CONDITIONING`) y `latent` (`LATENT`) directos hacia `BasicGuider` y `SamplerCustomAdvanced`.
- 19 diales de director en dos niveles con mas de 1.700 opciones combinadas.
- 168 combos integrados, Surprise Roll consciente del reparto y del aspecto, Match Dials, Compose Brief, 54 guiones y reescritura de dialogo.
- Reglas H3 integradas: cero negaciones fuera de etiquetas `<d>`, limpieza automatica de TTS con `<d>[voice] "..."</d>` y eliminacion de punto y coma en el habla.

## Casos de uso

- Produccion de video de referencia a video (Ref2VA): el nodo genera el `prompt` de seis campos con enlaces `<Picture N>` y `<Subject N>` para cualquier plantilla estandar de MiniMax H3, evitando la escritura manual y los errores de sintaxis.
- Flujos de imagen a video (I2VA) y texto a video (T2VA): mediante el modo Prompt Only -> Stock H3 Node, el nodo inyecta el `prompt` en `MiniMaxH3ReferenceToVideo.prompt` o `ImageToVideo.prompt` con 0 VRAM, ideal para entornos con GPU limitada.
- Casting persistente entre proyectos: la Reference Bible permite subir una vez hasta 9 imagenes (`S1..S9`), ejecutar el Eye Scan de 2,5 MP y asignar voces `.wav`, reutilizando el reparto en multiples flujos sin reconstruir arboles de `LoadImage`.
- Direccion artistica asistida por LLM local: con Quick Tie o Plan -> Write sobre LM Studio, nInfer, llama.cpp o vLLM, el nodo produce `<shot_blueprint>` y `<state_ledger_invariants>` y verifica la continuidad en una segunda pasada Double-Knot.
- Extraccion de ritmo desde video de referencia: el modo Video -> Beats (OpenCV a 24 FPS) permite recortar un `.mp4` con IN/OUT y convertir su cadencia, trayectoria de camara y cortes en beats `[Shot N]` con marcas de tiempo.
- Coreografias y danza: los diales Dance/Pose (216 opciones, con TikTok, K-Pop idol fingertip tutting, waacking, crunk y flujos de dueto y ensemble) permiten describir secuencias de baile complejas sin redactar manualmente cada beat.
- Flujos de audio y dialogo: los diales Ambience (45), Music (52), Accent (30) y Speech (60), junto con los chips TALK y SOUND y la limpieza automatica de TTS, facilitan la generacion de dialogos con etiquetas `<d>` correctas y foley sincronizado.
- Integracion directa en grafos avanzados: el modo Direct H3 Conditioning (+ CLIP/VAE) emite `positive` y `latent` listos para `BasicGuider` y `SamplerCustomAdvanced`, eliminando el cableado manual de `LoadImage` en flujos personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en modo CPU Tie: 0 VRAM (ensamblador determinista en CPU).
- VRAM en modo Prompt Only -> Stock H3 Node: 0 VRAM adicional por parte del nodo; el consumo lo determina el modelo MiniMax H3 que ejecute el flujo.
- VRAM en modo Direct H3 Conditioning: requiere cargar `clip`, `vae` y, opcionalmente, `audio_vae` en el grafo, con el consumo asociado a esos componentes.
- GPU recomendadas: no disponible en la informacion proporcionada; el nodo no impone requisitos de GPU propios.
- Compatibilidad con GPU de consumo: si, en los modos CPU Tie y Prompt Only, al no consumir VRAM por si mismos.
- Opciones de despliegue: ComfyUI >= 0.38.0; el modo LLM local requiere un servidor compatible con OpenAI (LM Studio, nInfer, llama.cpp o vLLM) configurable desde SandTie Studio.
- Latencia y throughput: no disponibles; el modo CPU Tie se describe como instantaneo, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion recibida. El elemento mas cercano mencionado es el proyecto ComfyUI-Hand-Tie-Clips, del que este nodo envuelve el motor de autoria H3, pero no se ofrecen datos comparativos de parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- El nodo no es un modelo de lenguaje ni de video: no genera texto ni video por si mismo, sino prompts y condicionamientos para MiniMax H3.
- Los modos Quick Tie y Plan -> Write dependen de un servidor LLM local compatible con OpenAI; sin el, solo esta disponible el modo CPU Tie.
- El modo Video -> Beats requiere OpenCV y un archivo `.mp4` de referencia; no se documentan limites de duracion o resolucion.
- La calidad del prompt resultante depende de la correccion de los diales y de la Reference Bible; no se documentan garantias de fidelidad visual.
- El modelo base MiniMax H3 tiene su propia licencia y condiciones de uso, no cubiertas por la licencia MIT del nodo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base en la documentacion proporcionada.
- El nodo se declara libre de dependencias de HTC y sin colisiones de nodos, CSS ni rutas HTTP con ComfyUI-Hand-Tie-Clips, pero no se aportan pruebas de compatibilidad con versiones concretas de ComfyUI mas alla de la 0.38.0.
- La informacion de la model card aparece truncada en la seccion de reglas H3 (eliminacion de punto y coma en el habla), por lo que pueden existir reglas adicionales no recogidas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/ComfyUI-SandTie-PromptRig
- Repositorio ComfyUI-Hand-Tie-Clips: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
- Modelo base MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Flujo de ejemplo Ref2VA: ./example_workflows/SandTie_Stock_Ref2VA_PromptDropIn.json
- Flujo de ejemplo Direct H3 Conditioning: ./example_workflows/SandTie_Direct_H3_Conditioning.json
