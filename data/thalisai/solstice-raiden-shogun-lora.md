# ThalisAI/solstice-raiden-shogun-lora

## Resumen

Solstice Raiden Shogun LoRA (v2, version d62-1224) es un adaptador LoRA para generacion de imagenes de pixel art que permite representar al personaje Raiden Shogun en resolucion de 32x32 pixeles, tanto en sprites de cuerpo completo como en retratos, con cinco atuendos distintos (kimono morado, kimono ceremonial blanco, armadura samurai violeta, vestido de noche ciruela y body morado ajustado). Lo desarrolla ThalisAI y se distribuye bajo licencia Apache 2.0 para los pesos del adaptador.

El adaptador se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de texto a imagen de 62 millones de parametros especializado en pixel art, y funciona tanto en modo Regular como en modo Turbo. Su relevancia practica radica en que demuestra como un adaptador de rango bajo (rango 6 tras reduccion desde rango 16) puede fijar la identidad visual de un personaje concreto con un coste de entrenamiento minimo (5.000 pasos, batch 16) y sin degradar apreciablemente el comportamiento del modelo base en prompts no relacionados (deriva medida de +0,2 % en la funcion de perdida sobre sprites ordinarios sin la palabra activadora).

El modelo esta pensado para flujos de generacion de assets de videojuego retro: sprites de 32x32 con proporciones de juego o de pelicula, vistas frontales y traseras y retratos de busto, todo controlable mediante prompts en texto con ingredientes de atuendo y una palabra activadora obligatoria ("Raiden Shogun").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base ThalisAI/solstice-62m-pixel-art; arquitectura del base: no disponible |
| Parametros totales | Base de 62M parametros; adaptador de rango 6 (entrenado a rango 16, alpha 16, luego reducido) sobre capas de atencion y MLP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de texto a imagen) |
| Tipos de cuantizacion | Pesos en fp32 y bf16 (bf16 ocupa la mitad) |
| Idiomas soportados | No disponible (prompts en ingles en la documentacion) |
| Licencia | Apache 2.0 (pesos del adaptador); la licencia no concede derechos sobre el personaje, nombre o imagen |
| Formato de pesos | safetensors (raiden-shogun.safetensors en fp32 y raiden-shogun.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado a rango y alpha 16 sobre las capas de atencion y MLP del modelo base, con un 50 % de preservacion previa (prior preservation) usando sprites ordinarios generados por el propio modelo base sin la palabra activadora. El optimizador empleado fue AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), batch de 16 y espejado (mirroring) activado. Posteriormente, mediante el comando `reduce` del trainer de la publicacion, se redujo a rango 6; las hojas de comparacion con semilla fija coinciden visualmente con el archivo de rango 16.

El conjunto de datos consistio en sprites sinteticos generados con Krea 2, con aproximadamente una octava parte reservada para validacion. El entrenamiento se detuvo en el paso 5.000 de un total de 5.000, seleccionado por inspeccion visual sobre hojas con semilla fija. La perdida de validacion paso de 0,1796 (0,1798 para el modelo base) a 0,1083, con un minimo de 0,1066 en el paso 4.500. En sprites ordinarios fuera del conjunto, generados por el base 1.0 y sin la palabra activadora, la perdida vario un +0,2 % frente al base (156 sprites, semilla 1234), lo que mide deriva y no parecido.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles con cuerpo completo (vista frontal y trasera) y retratos de cabeza y hombros.
- Control de proporciones mediante prompt: "game proportions" (cabeza mas grande y cuerpo mas corto), "film proportions" (figura mas alta) y sin modificador para retratos.
- Representacion de cinco atuendos definidos: kimono morado, kimono ceremonial blanco, armadura samurai violeta, vestido de noche ciruela y body morado ajustado.
- Compatibilidad con los modos Regular y Turbo del modelo base.
- Palabra activadora "Raiden Shogun", que debe colocarse al principio del prompt.
- Integracion mediante el nodo LoRA de ComfyUI Pixel Art Nodes o mediante la linea de comandos `generate.py` del modelo base.
- Pesos en dos precisiones (fp32 y bf16) seleccionables segun requisitos de memoria.
- No se documenta soporte de tool calling, capacidades de agente, audio ni vision.

## Casos de uso

- Generacion de assets para videojuegos retro: se pueden producir sprites de 32x32 con vista frontal y trasera en un solo flujo para integrarlos directamente en tilesets o atlas de personajes, usando "game proportions" para mantener coherencia proporcional con personajes de pantalla de 8 o 16 bits.
- Creacion de retratos de dialogo: con prompts de tipo "head-and-shoulders portrait, three-quarter view" se obtienen bustos consistentes para cajas de dialogo o fichas de personaje, utiles en juegos de rol con interfaz de conversacion.
- Produccion de hojas de personaje (turnaround): combinando semillas y vistas frontal y trasera se generan hojas de referencia con varias vistas del mismo atuendo para revisar coherencia visual antes de pasar a produccion.
- Generacion de variantes de vestuario para mods o skins: el adaptador permite cambiar entre los cinco atuendos mediante ingredientes de texto, lo que facilita crear conjuntos alternativos de un mismo personaje sin reentrenar.
- Prototipado rapido de personajes licenciados en proyectos fan: dado que se distribuye con Apache 2.0 y el modelo base es pequeno (62M), el coste de iteracion es bajo, aunque la licencia no ampara derechos sobre el personaje.
- Demostracion tecnica de LoRA con preservacion previa: el repositorio documenta configuracion, metricas y deriva, lo que lo convierte en ejemplo practico reproducible de como fijar un concepto visual en un modelo de difusion pequeno.
- Uso en ComfyUI dentro de pipelines de generacion por lotes: mediante el nodo LoRA de Pixel Art Nodes se pueden encolar prompts con semillas fijas y distintas combinaciones de atuendo y proporciones para generar catalogos de sprites automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K o imagenes tipo FID) en la informacion disponible. Las metricas reportadas en la model card son de entrenamiento y deriva:

| Metrica | Valor |
|---|---|
| Guardado publicado | 5.000 pasos de una ejecucion de 5.000 |
| Tamano del LoRA | Rango 6 (entrenado a rango 16, alpha 16, luego reducido) |
| Tasa de aprendizaje y batch | 2e-4, batch 16 |
| Imagenes de preservacion previa | 0,5 de cada batch (sprites ordinarios del mismo modelo base) |
| Perdida de validacion | 0,1798 para el modelo base; 0,1083 con el guardado publicado (minimo 0,1066 en el paso 4.500) |
| Deriva sin la palabra activadora | +0,2 % sobre sprites ordinarios retenidos del base 1.0 (semilla 1234, 156 sprites) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M parametros y el adaptador pesa una fraccion minima, por lo que debe caber en cualquier GPU consumer sin problema de memoria.
- El repositorio ocupa 0,0 GB, lo que confirma que los pesos del adaptador son muy pequenos.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en teoria, dado el tamano del base; no se documentan GPU especificas (A100, H100, RTX 4090).
- Despliegue: ComfyUI mediante Pixel Art Nodes (nodo LoRA) o ejecucion de `generate.py` con `--lora` desde el checkout del modelo base. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. La alternativa mas directa es el modelo base ThalisAI/solstice-62m-pixel-art sin adaptador, que no reproduce la identidad del personaje pero atiende prompts generales de pixel art:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Raiden Shogun LoRA (este) | Adaptador sobre base de 62M | No aplica | Apache 2.0 (pesos del adaptador) | Hugging Face, enlace en esta ficha |
| Solstice 62M Pixel Art (base) | 62M | No aplica | No disponible en la informacion | Hugging Face, enlazado desde la model card |

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre los pesos del adaptador, pero no otorga derechos sobre el personaje, el nombre ni la imagen de Raiden Shogun; un uso comercial del personaje requeriria autorizacion de los titulares de derechos, y el proyecto no esta avalado por ellos.
- La armadura samurai y el body morado tienden a parecerse al kimono caracteristico del personaje, con patron recargado y faja roja, por lo que la separacion entre atuendos no es perfecta.
- Algunas vistas frontales rotan ligeramente hacia un lado, y los retratos con atuendos poco familiares pueden perder detalle facial; se recomienda probar otra semilla antes que subir la fuerza del LoRA.
- Sin la palabra activadora "Raiden Shogun", el kimono morado del prompt de control adquiere el pelo violeta del personaje, lo que senala cierta filtracion del concepto incluso sin activador.
- La deriva medida (+0,2 % en perdida sobre sprites ordinarios) es baja pero no nula: el adaptador altera ligeramente la salida del modelo base en prompts ajenos al personaje.
- La resolucion es fija a 32x32 pixeles y las capacidades se limitan a pixel art; el modelo no es adecuado para imagenes fotorrealistas ni de alta resolucion.
- No se documenta el conjunto de idiomas soportados; los prompts de la model card estan en ingles y no hay evidencia de buen rendimiento en castellano.
- Se trata de un modelo base pequeno (62M) con datos de entrenamiento sinteticos, lo que limita la fidelidad y la diversidad de poses respecto a modelos de difusion de mayor tamano.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/ThalisAI/solstice-raiden-shogun-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-raiden-shogun-lora/blob/main/LICENSE
- Prompts de ejemplo: https://huggingface.co/ThalisAI/solstice-raiden-shogun-lora/blob/main/prompts.txt
- Configuracion de entrenamiento: https://huggingface.co/ThalisAI/solstice-raiden-shogun-lora/blob/main/train-config.json
