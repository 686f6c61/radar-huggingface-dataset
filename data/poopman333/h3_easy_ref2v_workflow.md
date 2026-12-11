# PoopMan333/H3_Easy_Ref2V_Workflow

## Resumen

H3_Easy_Ref2V_Workflow no es un modelo de IA en sentido estricto, sino un paquete de workflows para ComfyUI publicado por el usuario PoopMan333 que automatiza la generacion de prompts para el modelo de video MiniMax H3 en su variante Ref2V (referencia a video). El repositorio contiene dos ficheros JSON de workflow que orquestan un LLM auxiliar (Qwen3-VL 8B por defecto) para transcribir audio, describir imagenes de referencia y redactar el prompt final en el formato que espera H3, evitando que el usuario tenga que escribirlo a mano.

El problema que resuelve es practico: segun el autor, un buen prompt determina entre el 80 y el 90 por ciento del exito en H3 Ref2V, y los usuarios noveles suelen fallar al formatear la intencion. El workflow escanea el video de entrada, transcribe el audio con faster-whisper, captiona las imagenes de referencia y construye el prompt. La version "Full" ademas lanza la generacion del video; la version "Prompter Only" solo produce el prompt para integrarlo en un grafo propio.

Es relevante ahora porque MiniMax H3 es un modelo reciente de generacion y edicion de video, y la comunidad esta construyendo capas de tooling alrededor de el. El repositorio tiene 27 likes y 0 descargas, sin pesos propios (0.0 GB): es infraestructura de orquestacion, no un checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (workflow de ComfyUI; el modelo subyacente es MiniMax H3) |
| Parametros totales | no disponible (no contiene pesos; el LLM auxiliar sugerido es Qwen3-VL 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona una "ventana de contexto arbitraria" de H3 ligada a los recursos del sistema, sin cifra) |
| Tipos de cuantizacion | fp8_scaled y nvfp4 para el LLM auxiliar (Qwen3-VL 8B) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license |
| Formato de pesos | no disponible (el repositorio contiene ficheros JSON de workflow, no pesos) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su "arquitectura" es un grafo de nodos de ComfyUI que encadena varias etapas: captura y muestreo de frames del video de entrada, transcripcion de audio con faster-whisper instalado en el interprete Python de ComfyUI, captioning de las imagenes de referencia mediante un modelo vision-lenguaje, y generacion del prompt final con un LLM pequeno (Qwen3-VL 8B fp8_scaled por defecto, con opcion nvfp4 para GPUs de 12 GB). El resultado se inyecta en el nodo de MiniMax H3 para Ref2V.

El workflow incluye logica de cache basada en semilla fija: si el video, las imagenes y el prompt de usuario no cambian, no se repite la transcripcion ni la generacion del prompt, de modo que se puede iterar sobre la semilla del video sin pagar el coste del LLM en cada ejecucion. Depende de los paquetes de nodos ComfyUI-Nugget, ComfyUI-KJNodes y, en la version Full, ComfyUI-PlagueKind-Nodes. Los modelos H3 se descargan de Comfy-Org/MiniMax-H3.

## Capacidades

- Generacion de prompts en el formato nativo de MiniMax H3 Ref2V a partir de la intencion del usuario.
- Transcripcion de audio del video de entrada mediante faster-whisper.
- Captioning automatico de imagenes de referencia, lo que habilita tambien un flujo puro de imagen a video.
- Reemplazo de personaje en un clip usando imagenes de referencia.
- Reemplazo simultaneo de fondo y personaje.
- Reemplazo de personaje con nueva linea de dialogo (voz nueva).
- Cache por semilla fija para evitar recalcular transcripcion y prompt.
- Dos modos de uso: workflow completo (prompt + generacion) y solo generador de prompts.
- No genera ideas creativas por si mismo: solo formatea y estructura la intencion declarada por el usuario.

## Casos de uso

- Reemplazo de personaje en metraje existente: se aporta un clip y una o varias imagenes de referencia; el workflow transcribe el audio, describe las imagenes y redacta el prompt que H3 necesita para sustituir a la persona del clip por la de la referencia.
- Reemplazo de fondo y personaje en una sola pasada: util para reambientar una escena ya rodada sin volver a grabar, manteniendo la actuacion original.
- Doblaje con cambio de interprete: se sustituye al hablante y se introduce una nueva linea de dialogo, aprovechando la transcripcion automatica del audio original para conservar el contenido.
- Imagen a video: como el workflow captiona todas las imagenes, funciona sin video de entrada para animar una referencia estatica con la intencion del usuario.
- Iteracion rapida de prompts en produccion: con semilla fija, el equipo puede probar varias semillas de video sin regenerar el prompt ni pagar el coste del LLM, lo que abarata el ajuste fino de una toma.
- Integracion en un pipeline propio de H3: la version Prompter Only produce el prompt como salida aislada, de modo que un estudio con su propio grafo H3 puede enchufarlo sin rehacer su setup.
- Previsualizacion de casting: generar variantes de un mismo clip con distintos actores de referencia para elegir antes de rodar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no contiene pesos; el consumo depende de MiniMax H3 y del LLM auxiliar.
- LLM auxiliar recomendado: Qwen3-VL 8B en fp8_scaled; el autor indica bajar a nvfp4 en tarjetas de 12 GB de VRAM.
- GPU de 12 GB: viable con el LLM en nvfp4, sujeto a los requisitos de H3.
- GPU de 24 GB o mas (RTX 4090, A100, H100): margen para fp8_scaled y para resoluciones o duraciones mayores.
- El autor advierte que la resolucion y la duracion elevadas degradan la tasa de exito por una supuesta ventana de contexto de H3 ligada a las especificaciones del equipo; recomienda mantener ambos parametros bajos.
- Despliegue: ComfyUI con ComfyUI-Nugget, ComfyUI-KJNodes y ComfyUI-PlagueKind-Nodes (este ultimo solo en el workflow Full).
- faster-whisper debe instalarse en el interprete Python propio de ComfyUI; un pip install en el interprete del sistema no lo detecta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Modelo subyacente | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H3_Easy_Ref2V_Workflow | Workflow ComfyUI + prompt enhancer | MiniMax H3 | no disponible | minimax-h3-community-license | Hugging Face, 0 descargas, 27 likes |
| Workflows ComfyUI nativos de MiniMax H3 | Grafo manual | MiniMax H3 | no disponible | minimax-h3-community-license | Comfy-Org/MiniMax-H3 |
| Alternativas de reemplazo de personaje (p. ej. metodo Sam3 citado por el autor) | Pipeline alternativo | no disponible | no disponible | no disponible | mencionado sin enlace |

## Limitaciones y advertencias

- No es un modelo: no aporta capacidades nuevas, solo formatea prompts. La calidad final la marca MiniMax H3.
- No genera ideas: el workflow no propone conceptos creativos, solo estructura la intencion del usuario. Entrada pobre, salida pobre.
- Escenas complejas siguen siendo dificiles incluso con prompt correcto.
- Si el sujeto original y el de referencia se parecen demasiado, H3 converge al original; el autor sugiere un paso intermedio con una figura neutra sin rostro.
- Con varias personas en escena hay que describirlas de forma explicita; descripciones genericas fallan.
- Resolucion y duracion altas reducen la tasa de exito por la ventana de contexto efectiva de H3.
- El propio autor califica al modelo H3 de temperamental: conviene revisar el prompt generado y repetir la tirada si no cuadra.
- Dependencia fragil de paquetes de nodos: si falta uno, el JSON no abre y el bypass no lo soluciona.
- Licencia minimax-h3-community-license: hay que revisar sus terminos antes de uso comercial, ya que no es una licencia open source estandar.
- Sin datos de benchmarks, idiomas ni sesgos publicados; no apto para evaluaciones de rendimiento sin medir por cuenta propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PoopMan333/H3_Easy_Ref2V_Workflow
- Modelo base MiniMax H3 en Hugging Face: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Pesos H3 para ComfyUI: https://huggingface.co/Comfy-Org/MiniMax-H3
- Ejemplos (imagenes y videos): https://huggingface.co/datasets/PoopMan333/Examples
