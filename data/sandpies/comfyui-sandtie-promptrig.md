# sandpies/ComfyUI-SandTie-PromptRig

## Resumen

SandTie PromptRig (H3) es un nodo personalizado para ComfyUI desarrollado por sandpies que automatiza la generacion de prompts estructurados para los modelos de video MiniMax H3 (tambien conocidos como Hailuo H3). No es un modelo de lenguaje ni un modelo de difusion en si mismo, sino una herramienta de ingenieria de prompts que construye los seis campos estrictos que MiniMax H3 exige (`subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape` y `non_diegetic_music`), junto con el enlazado limpio de etiquetas de referencia y el ritmo temporal exacto en formato `MM:SS.mmm`.

El nodo resuelve un problema operativo concreto: escribir a mano prompts de seis campos para H3, gestionar cadenas de `LoadImage` y mantener la coherencia de reparto entre flujos de trabajo resulta tedioso y propenso a errores. PromptRig empaqueta el motor de autoria de H3 del proyecto hermano ComfyUI-Hand-Tie-Clips en un unico nodo ComfyUI V3, con sockets dinamicos `Autogrow`, una "Reference Bible" persistente de hasta nueve referencias y dos modos de conexion (salida de `prompt` como cadena o salida directa de condicionamiento `positive` + `latent`).

Es relevante para quienes trabajan con generacion de video en ComfyUI porque permite tres vias de autoria: un ensamblador determinista en CPU (0 VRAM), llamadas a un LLM local compatible con OpenAI para el modo `Plan -> Write`, y extraccion de beats desde un video de referencia mediante OpenCV a 24 FPS. Todo ello bajo licencia MIT y sin dependencia obligatoria de otros nodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nodo personalizado ComfyUI (V3); no es un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del LLM local opcional) |
| Tipos de cuantizacion | no disponible (no aplica al nodo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (nodo Python; sin pesos propios) |

## Arquitectura y entrenamiento

PromptRig no entrena ni ejecuta pesos propios: es un nodo de ComfyUI que actua como capa de autoria sobre el modelo base Comfy-Org/MiniMax-H3. Su motor principal es un ensamblador jerarquico determinista ("Shot-Tree & StateLedger") que combina los diales activos de direccion, la continuidad por plano de camara, vestuario y orientacion, lineas de tiempo de micro-beats ponderadas entre 5 y 15 segundos, y las descripciones de la Reference Bible. Este modo no requiere LLM y funciona en CPU con 0 VRAM.

Opcionalmente, el nodo puede invocar cualquier servidor local compatible con OpenAI (LM Studio, nInfer, llama.cpp, vLLM) para generar una salida estructurada con etiquetas de plano y estado, incluyendo contexto visual de un "Eye Scan" de 2,5 MP y una segunda pasada de verificacion de continuidad denominada Double-Knot. Tambien incorpora un extractor OpenCV a 24 FPS que analiza un `.mp4` de referencia y traduce cadencia de movimiento, trayectoria de camara y cortes en beats `[Shot N]` temporizados.

## Capacidades

- Generacion automatica de prompts H3 de seis campos con sintaxis estricta y ritmo `MM:SS.mmm`.
- Enlazado limpio de etiquetas `<Picture N>`, `<Subject N>` y `<Audio N>`.
- Sockets dinamicos `Autogrow`: de 1 a 9 imagenes de referencia, 3 videos y 3 audios.
- Dos modos de salida: `prompt` como cadena para nodos H3 estandar, o `positive` (CONDITIONING) + `latent` (LATENT) para `BasicGuider` y `SamplerCustomAdvanced`.
- Reference Bible persistente (S1..S9) con Eye Scan cacheado de 2,5 MP y asignacion de voces `.wav`.
- 19 diales de direccion en dos niveles (camara, luz, estilo, lugar, vestuario, accion, escena, habla, optica, grade, FX, danza, playbook, reparto, genero, era, acento, ambiente, musica).
- Chips de rendimiento y audio: MOTION, ENERGY, EXPRESSION, LIFE, TALK, SOUND y POV.
- 168 combos integrados, Surprise Roll consciente del reparto y del aspecto (16:9, 4:3, 9:16), Match Dials y Compose Brief.
- 54 guiones de demostracion incluidos.
- Extraccion de beats desde video de referencia con OpenCV a 24 FPS.
- Integracion opcional con LLM local via API compatible con OpenAI.

## Casos de uso

- Produccion de video con MiniMax H3 en ComfyUI: el nodo genera el prompt de seis campos completo y lo inyecta directamente en `MiniMaxH3ReferenceToVideo.prompt` o `ImageToVideo.prompt`, eliminando la escritura manual y los errores de sintaxis.
- Series con reparto recurrente: la Reference Bible permite subir una vez las referencias S1..S9, asignar voces y reutilizar el mismo elenco en multiples flujos de trabajo sin reconstruir arboles de `LoadImage`.
- Iteracion rapida de storyboards: el modo CPU Tie ensambla prompts deterministas al instante sin consumir VRAM, adecuado para probar combinaciones de diales antes de lanzar la generacion.
- Reproduccion de cadencia a partir de material existente: el extractor Video -> Beats convierte un `.mp4` de referencia en beats temporizados, util para replicar el ritmo de un anuncio o un videoclip.
- Automatizacion con LLM local: en modo Plan -> Write, un servidor LM Studio o vLLM recibe el brief y devuelve el blueprint estructurado, integrable en pipelines por lotes.
- Control fino de estilo y continuidad: los 19 diales y los chips de rendimiento permiten fijar luz, optica, grade y energia de forma reproducible entre planos de una misma secuencia.
- Integracion en plantillas existentes: al no depender de Hand-Tie-Clips y no colisionar con rutas HTTP ni CSS, se puede anadir a flujos FastH3 o plantillas H3 estandar sin refactorizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en modo CPU Tie: 0 VRAM (ensamblador determinista en CPU).
- VRAM en modo Direct H3 Conditioning: la del modelo MiniMax H3 subyacente mas el coste del CLIP y VAE cargados; no se especifica cifra en la informacion disponible.
- VRAM en modo Plan -> Write: la del servidor LLM local elegido (LM Studio, nInfer, llama.cpp o vLLM), externo al nodo.
- GPU recomendadas: no disponible para el nodo; dependera del modelo H3 y del LLM local.
- Compatibilidad con GPU de consumo: el nodo en si no requiere GPU; la generacion H3 dependera del modelo base.
- Despliegue: ComfyUI version 0.38.0 o superior; servidores LLM locales compatibles con OpenAI para el modo Plan -> Write.
- Latencia y throughput: no disponibles; el modo CPU Tie se describe como instantaneo, sin cifras concretas.

## Comparativa con modelos similares

| Herramienta | Tipo | Parametros | Contexto | Licencia | Dependencias |
|---|---|---|---|---|---|
| SandTie PromptRig (H3) | Nodo ComfyUI de autoria de prompts | no aplica | no disponible | MIT | Ninguna obligatoria |
| ComfyUI-Hand-Tie-Clips | Motor completo de cadena multi-hop | no aplica | no disponible | no disponible | Motor HTC |
| Nodos H3 estandar de ComfyUI | Nodos nativos de inferencia | no aplica | no disponible | segun ComfyUI | Modelo H3 |

La comparativa se limita a herramientas de la misma categoria (autoria e integracion en ComfyUI); no se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- No es un modelo generativo: no produce video ni texto por si mismo; depende de MiniMax H3 y, opcionalmente, de un LLM local.
- La calidad del prompt depende de la correccion de los diales y de la Reference Bible; una configuracion incoherente produce prompts incoherentes.
- El modo Plan -> Write requiere un servidor LLM local compatible con OpenAI correctamente configurado (URL, modelo y ruta); sin el, solo estan disponibles CPU Tie y Video -> Beats.
- El extractor Video -> Beats usa OpenCV a 24 FPS; la fidelidad en videos con framerate distinto o cortes atipicos no esta documentada.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica del nodo; los prompts generados estan en el formato que exige H3.
- Licencia MIT: permite uso comercial, pero el modelo base MiniMax H3 y los LLM locales tienen sus propias licencias que deben verificarse por separado.
- Requiere ComfyUI 0.38.0 o superior; versiones anteriores pueden no soportar los sockets `Autogrow`.
- El proyecto tiene 0 descargas y 7 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/ComfyUI-SandTie-PromptRig
- Repositorio GitHub: https://github.com/sandpies/ComfyUI-SandTie-PromptRig
- Motor completo Hand-Tie-Clips: https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
- Modelo base MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
