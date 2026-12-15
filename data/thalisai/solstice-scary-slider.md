# ThalisAI/solstice-scary-slider

## Resumen

Solstice Scary Slider es un adaptador LoRA de doble direccion para el modelo generativo de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es actuar como un control continuo de "ternura frente a terror": con intensidades negativas el modelo produce versiones mas adorables de un sprite (formas mas redondeadas, colores mas claros, ojos grandes y sonrisa), mientras que con intensidades positivas genera versiones mas siniestras (colores oscuros, ojos brillantes, colmillos y contornos mas irregulares), manteniendo el sujeto, la pose y el contorno originales.

El adaptador tiene rango 16 y 2,5 millones de parametros en fp32, y se aplica sobre el modelo base Solstice 62M (release d62-1211, modelo Regular o teacher). No requiere palabra de activacion: la intensidad del LoRA es el unico control, y con intensidad 0 el resultado es identico al modelo base. Es relevante porque demuestra un caso de uso poco comun en LoRA: un adaptador bidireccional con dos polos semanticos entrenados de forma conjunta y emparejada por sujeto.

El modelo esta orientado a la generacion de sprites de pixel art de 32 px, principalmente criaturas, animales y monstruos, con un estilo cartoon spooky no gore. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Solstice 62M |
| Parametros totales | 2,5 M (adaptador LoRA, rango 16, fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp32; el modelo base no especifica cuantizaciones en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`scary-slider.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP, ademas de las capas de pixel del modelo base Solstice 62M. Se entreno con AdamW a tasa de aprendizaje 2e-4, batch de 16 (8 ejemplos "scary" y 8 "cute" por lote), 1.500 pasos y mirroring activado. No se uso prior set, de modo que la intensidad 0 reproduce el modelo base por construccion. La configuracion completa esta en `train-config.json`.

Los datos de entrenamiento consisten en 220 sujetos (mayoritariamente animales y monstruos, con algunos objetos) generados por el modelo base o para el proyecto. Cada sprite se redibujo dos veces con Krea 2 y un LoRA de pixel art propio, mediante image-to-image a fuerza 0,7 con la misma semilla: una vez con prompt "cute" y otra con prompt "scary", de forma que ambas versiones comparten sujeto, pose y composicion. Las palabras "cute" y "scary" solo aparecian en los prompts de redibujado, no en las descripciones de entrenamiento. Se reservaron 22 sujetos para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo pertenece al conjunto de entrenamiento.

El resultado es un unico adaptador entrenado simultaneamente en ambos extremos: los sprites "scary" con el adaptador a +1 y los "cute" con el adaptador a -1, emparejados por sujeto y con el mismo ruido. La perdida de validacion en los sprites "scary" reservados a +1 bajo de 0,1337 (modelo base) a 0,1224, y en los "cute" a -1 de 0,1385 a 0,1199, con tendencia aun descendente en el paso 1.500.

## Capacidades

- Generacion de sprites de pixel art de 32 px a partir de texto, sobre el modelo base Solstice 62M.
- Control continuo y bidireccional del estilo mediante la intensidad del LoRA, en rango -1,5 a +1,5 (negativo para "cute", positivo para "scary").
- Preservacion del sujeto, la pose y los colores principales en el rango -1 a +1.
- Funciona sin palabra de activacion: cualquier intensidad distinta de cero modifica todos los prompts.
- Especializado en criaturas, animales y monstruos; los objetos reciben una cara en el extremo "cute" y dientes u ojos brillantes en el extremo "scary".
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes, que admite intensidades de -8 a 8.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni soporte multilingue documentado (es un adaptador de generacion de imagen).

## Casos de uso

- Generacion de variantes de personajes para videojuegos: con la misma semilla y prompt se obtiene el mismo sprite en distintos grados de ternura o terror, lo que permite crear conjuntos de enemigos o mascotas coherentes a partir de un diseno base.
- Diseno de sprites para juegos de terror o Halloween: aplicar intensidades de +0,5 a +1,5 sobre criaturas existentes para obtener versiones siniestras con ojos brillantes, colmillos y contornos mas rugosos sin redibujar el sujeto.
- Creacion de assets para juegos familiares o infantiles: usar intensidades negativas (-0,5 a -1,5) para convertir un monstruo base en una criatura adorable con formas redondeadas y colores pastel.
- Iteracion rapida de arte conceptual en pipelines de pixel art: mantener la misma semilla y variar la intensidad permite explorar el espectro estetico de un personaje sin cambiar la composicion.
- Control de tono en produccion de contenido generado: combinar el slider con el Light Slider del mismo autor para ajustar brillo y tono de forma independiente en un flujo de generacion automatizado.
- Prototipado en ComfyUI: integrar el nodo LoRA de Pixel Art Nodes entre el cargador de modelo y el sampler para previsualizar variantes en tiempo real dentro de un grafo de generacion.
- Generacion de sprites para prototipos de juegos indie: el modelo base de 62M y el adaptador de 2,5M permiten iterar rapidamente en equipos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica proporcionada es la perdida de validacion durante el entrenamiento:

| Metrica | Modelo base | Adaptador | Mejora |
|---|---|---|---|
| Perdida de validacion en sprites "scary" a +1 | 0,1337 | 0,1224 | -0,0113 |
| Perdida de validacion en sprites "cute" a -1 | 0,1385 | 0,1199 | -0,0186 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 2,5 M de parametros en fp32 (unos 10 MB), pero el consumo depende del modelo base Solstice 62M y del codificador de texto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 62M sugiere que puede ejecutarse en GPU de consumo, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput estimados: no disponible.
- Nota: el codificador de texto por defecto esta restringido (gated); puede evitarse con `--text-encoder prism-60m` usando Solstice Prism 60M.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA bidireccionales para pixel art). El unico modelo relacionado mencionado es el Light Slider del mismo autor, que controla brillo de forma independiente y es complementario, no alternativo.

## Limitaciones y advertencias

- El adaptador solo es compatible con los pesos de Solstice 62M release d62-1211 (modelo Regular); no se ha probado con los modelos Turbo (2, 5, 10 y 20 pasos), por lo que conviene verificar los extremos (aproximadamente ±1,5) antes de confiar en ellos.
- No tiene palabra de activacion: cualquier intensidad distinta de cero modifica todos los prompts, por lo que debe cargarse solo cuando se desee el cambio.
- En ±1,5 se redibuja mas contenido (por ejemplo, una calabaza recibe una cara tallada o un slime desarrolla pinchos); para ediciones que deban mantenerse cerca del sprite base se recomienda ±1.
- El extremo "scary" oscurece el sprite y el "cute" lo aclara y lo vuelve mas rosado; el brillo esta acoplado al estilo y debe ajustarse por separado con el Light Slider si se necesita control independiente.
- El estilo es cartoon spooky, no gore; no esta disenado para contenido explicito.
- Funciona mejor en animales, monstruos y criaturas; en objetos el efecto es menos natural (cara en el extremo "cute", dientes u ojos brillantes en el "scary").
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma en la documentacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codificador de texto por defecto tienen sus propias condiciones (el codificador por defecto esta gated).

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-scary-slider
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M (codificador de texto alternativo): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Light Slider (control de brillo complementario): https://huggingface.co/ThalisAI/solstice-light-slider
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
