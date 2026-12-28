# YiMu-VidGen/YiMu-v1

## Resumen
YiMu v1 es un adaptador LoRA de generacion de video y audio sincronizados para avatares parlantes, desarrollado por el equipo YiMu-VidGen sobre el modelo base MiniMax-H3 (variante Ref2VA) de MiniMaxAI. Resuelve un problema concreto: dirigir en tiempo real lo que dice un avatar, cuando pausa, como se mueve e interactua con objetos y como cambia la escena, a partir de una imagen de referencia, una muestra de voz y una secuencia de instrucciones de texto.

Tecnicamente no es un modelo completo, sino un LoRA de 4,15 GB (repositorio de 4,2 GB) que se carga junto al LoRA Pika H3 Flex Ref2VA y genera cada fragmento de audio-video en cuatro pasos de inferencia. La relevancia actual reside en que permite control multiplano (dialogo, gesticulacion, edicion de escena en vivo y estilo visual) sobre un avatar fotorrealista o estilizado en un unico pipeline, con una ventana de instrucciones por fragmento de 17 fotogramas.

El proyecto esta recien publicado (creado el 18 de diciembre de 2026) y aun tiene traccion muy limitada en Hugging Face (0 descargas, 1 like), pero viene acompanado de codigo de inferencia en GitHub y una galeria de demos con casos de uso variados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion (MiniMax-H3 Ref2VA, componente `transformer_ref`); relacion `base_model_relation: adapter` |
| Parametros totales | No disponible (el LoRA pesa 4,15 GB; los parametros del modelo base no se detallan en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica: generacion por fragmentos de 17 fotogramas con una instruccion de texto por fragmento |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los ejemplos de la model card incluyen dialogo en mandarin, pero no se publica lista de idiomas) |
| Licencia | MiniMax H3 Community License Agreement (`minimax-h3-community-license-agreement`) |
| Formato de pesos | `adapter.safetensors` (safetensors); salida en MP4 |

## Arquitectura y entrenamiento
YiMu v1 es un adaptador LoRA (siglas de low-rank adaptation) que se aplica sobre MiniMax-H3 Ref2VA, un modelo de difusion para generacion de audio-video a partir de imagen de referencia. El pipeline combina tres piezas: el modelo base MiniMax-H3, el LoRA Pika H3 Flex Ref2VA (de Pika Labs) y el LoRA YiMu v1 (4,15 GB). La inferencia se resuelve en cuatro pasos por fragmento de 17 fotogramas, lo que indica un esquema de destilacion o muestreo acelerado, aunque no se detalla la tecnica exacta.

El condicionamiento de entrada consta de tres flujos: una imagen PNG de referencia con relacion de aspecto entre 1:4 y 4:1, una muestra de voz WAV (mono o estereo) de la que se usan como maximo los primeros 15 segundos para fijar el timbre del hablante, y una secuencia de prompts de texto (uno por fragmento de 17 fotogramas, incluida la pausa) que especifican dialogo, gestos y cambios de escena en orden de reproduccion.

Los creditos de la model card mencionan que el sistema se apoya asimismo en FastVideo y Qwen3-VL para componentes de infraestructura y comprension multimodal, respectivamente. No se publican datos sobre el volumen, composicion o metodo de entrenamiento del LoRA (sin informacion sobre tokens, dataset, RLHF ni DPO).

## Capacidades
- Generacion de video con audio sincronizado (labial y voz) a 1344 x 768, 24 fps y audio estereo a 32 kHz en formato MP4.
- Clonacion de voz a partir de una muestra WAV (primeros 15 segundos).
- Dialogo controlado por texto: que dice el avatar, cuando pausa y en que orden.
- Movimiento corporal completo, incluida la transicion de estar sentado a levantarse.
- Interaccion con objetos de la escena (por ejemplo, coger una taza, beber y dejarla; usar el trackpad de un portatil).
- Edicion de escena en tiempo real durante la generacion (cambio de color de una prenda manteniendo camara y fondo).
- Control de multiples voces alternando entre genero masculino y femenino en una misma secuencia.
- Estilos visuales foto-realista y pictorico (textura de pintura al oleo/calligrafia).
- Generacion de formato largo mediante fragmentos encadenados de 17 fotogramas.
- No dispone de tool calling, function calling ni modo de razonamiento explicito (etiquetas think no aplicables).

## Casos de uso
- Atendimiento al cliente con avatar virtual: se introduce una imagen de referencia del asistente y una muestra de voz de marca, y se encadenan prompts con frases de bienvenida, pausas de escucha y gestos concretos (apoyar la mano en el reposabrazos, ofrecer la palma). Es adecuado porque el control por fragmentos de 17 fotogramas permite sincronizar pausas y movimientos con el guion sin reentrenar el modelo.
- Formacion corporativa y e-learning: un instructor digital explica procesos paso a paso, con interacciones fisicas como coger un objeto o senalar un portatil. La capacidad de mezclar voz con movimientos de cuerpo completo y cambios de escena simplifica la produccion de piezas didacticas por capitulos.
- Edicion de video publicitario sin rodaje: partiendo de una fotografia fija del modelo, se cambia el color de la prenda o el objeto en el plano y se mantiene la camara estable, lo que reduce costes de rodaje y de correccion de color en variantes.
- Localizacion y doblaje de avatares: la clonacion de voz a partir de 15 segundos y el cambio de voces entre lineas permite generar versiones linguisticas o de personaje alternativo del mismo avatar sin regrabar planos.
- Museos, turismo y exposiciones: se recrea un personaje historico o un guia en un entorno pintado a mano (textura pictorica controlada) que introduce una tematica y ejecuta una accion emblematica; el estilo pictorico del ejemplo de la model card encaja con piezas artisticas de sala.
- Entrevista o demos de producto simuladas: el avatar alterna pausas de escucha, gestos de invitacion y manipula objetos de la mesa, lo que permite prototipar piezas de comunicacion sin un actor disponible.
- Generacion de contenido para redes: piezas cortas en 1344 x 768 a 24 fps con audio estereo, generadas por fragmentos y concatenadas para formatos verticales u horizontales segun la imagen de referencia (relacion de aspecto 1:4 a 4:1).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible en la model card. Como referencia del entorno, los checkpoints completos (MiniMax-H3 Ref2VA, Pika H3 Flex Ref2VA y el LoRA YiMu v1) ocupan unos 140 GiB en disco.
- GPU recomendadas: no disponible; el quickstart exige controlador NVIDIA compatible con CUDA 12.6 en Linux y Python 3.12, lo que sugiere GPU NVIDIA de gama data-center (A100, H100 o similares) por el volumen de los checkpoints.
- Ajuste en GPU de consumo: no disponible; no se indica que quepa en tarjetas como RTX 4090.
- Opciones de despliegue: codigo de inferencia propio del repositorio GitHub (script `run.sh`) con comandos como `bash run.sh example/ref.json --check` y `bash run.sh example/ref.json showcase.mp4 --seed 42`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que cada fragmento (17 fotogramas) se genera en cuatro pasos y que el audio de entrada se trunca a 15 segundos.

## Comparativa con modelos similares

| Modelo | Naturaleza | Tamano | Contexto/salida | Licencia | Notas |
|---|---|---|---|---|---|
| YiMu v1 | LoRA de audio-video para avatar sobre MiniMax-H3 | 4,15 GB (adapter) | 17 fotogramas por instruccion; salida 1344x768, 24 fps, audio 32 kHz | MiniMax H3 Community License | Requiere MiniMax-H3 y Pika H3 Flex Ref2VA |
| MiniMax-H3 (Ref2VA) | Modelo base de difusion audio-video | No disponible | No disponible en esta informacion | MiniMax H3 Community License | Dependencia obligatoria de YiMu |
| Pika H3 Flex (Ref2VA) | LoRA auxiliar | No disponible | No disponible en esta informacion | No disponible en esta informacion | Dependencia obligatoria de YiMu |
| Otros sistemas de avatar parlante | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables |

La model card no ofrece cifras de rendimiento ni comparaciones cuantitativas con otras soluciones; cualquier comparativa adicional sera solo cualitativa.

## Limitaciones y advertencias
- No es un modelo autonomo: exige descargar dos checkpoints adicionales (MiniMax-H3 Ref2VA y Pika H3 Flex Ref2VA) que suman alrededor de 140 GiB en disco y no estan incluidos en este repositorio.
- La licencia es la MiniMax H3 Community License Agreement, no Apache 2.0 ni MIT; conviene revisar sus restricciones de uso comercial antes de desplegar en produccion.
- No se publica lista de idiomas, aunque los ejemplos usan mandarin; el soporte en castellano no esta verificado.
- No hay informacion sobre sesgos, riesgos de alucinacion visual (por ejemplo, artefactos de manos u objetos manipulados) ni evaluaciones cuantitativas.
- El control se limita a una instruccion de texto por fragmento de 17 fotogramas, lo que obliga a trocear guiones largos y puede dificultar la consistencia global del personaje en generaciones extensas.
- La muestra de voz se trunca a 15 segundos, lo que puede perder matices de prosodia en voces muy expresivas.
- El proyecto esta recien publicado (0 descargas, 1 like) y presenta un repositorio de codigo y README pero sin evaluacion comunitaria publica que valide el comportamiento en produccion.
- La ejecucion requiere Linux, Python 3.12 y CUDA 12.6; no hay hoja de ruta para Windows ni para GPU de consumo en la documentacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/YiMu-VidGen/YiMu-v1
- Repositorio GitHub: https://github.com/YiMu-VidGen/YiMu
- Pagina del proyecto: https://yimu-vidgen.github.io/v1/
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- LoRA auxiliar Pika H3 Flex Ref2VA: https://huggingface.co/Pika-Labs/Pika-H3-Flex/tree/main/ref2va
- Components Diffusers de MiniMax-H3 en el commit fijado: https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/42ed227ee7df40d41602854ae760620d6eb651fe
- FastVideo: https://github.com/hao-ai-lab/FastVideo
- Qwen3-VL: https://github.com/QwenLM/Qwen3-VL
