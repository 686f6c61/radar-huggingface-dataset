# ThalisAI/nyx-36m-loras

## Resumen

Nyx-36M LoRAs es una coleccion de seis adaptadores LoRA publicados por ThalisAI para el modelo base Nyx-36M de Bhoidy, un generador de texto a imagen de 36 millones de parametros especializado en producir sprites de pixel art nativos de 32x32 en formato RGBA. Los adaptadores anaden estilos e identidades concretas (textura fantasmal, monocromo, cyberpunk, un caballero llamado sir aldric, un slime y una princesa) sobre el modelo base sin reentrenarlo.

La relevancia de esta publicacion es metodologica: los seis LoRA emplean exactamente la misma receta, los mismos 250 sprites de entrenamiento y los mismos disparadores que la version equivalente para Solstice 80M, tambien de ThalisAI. Esto permite una comparacion controlada entre ambos modelos base, aislando el efecto del tamano y del diseno del modelo en la calidad de la adaptacion de estilo.

El modelo base Nyx-36M es un transformer de difusion con formulacion rectified flow, condicionado por codificadores de texto SigLIP y T5Gemma, que genera pixel art nativo sin postprocesado de reescalado. Los LoRA ocupan un espacio minimo (el repositorio completo mide 0.0 GB) y se fusionan en los pesos antes del muestreo, por lo que no anaden coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion rectified flow (Nyx-36M, 12 bloques DiT) |
| Parametros totales | 1,6 M parametros entrenables por LoRA (96 capas adaptadas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (condicionamiento de texto en ingles segun los prompts de ejemplo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); el modelo base en `nyx-image-36m.safetensors` |

## Arquitectura y entrenamiento

Cada LoRA tiene rango 16 y alpha 16, con adaptadores insertados en las capas lineales de atencion y MLP de los 12 bloques DiT del modelo base, lo que suma 96 capas y 1,6 millones de parametros entrenables. Nyx-36M y el codificador SigLIP permanecen congelados durante el entrenamiento. El entrenamiento usa AdamW con tasa de aprendizaje 3e-4, tamano de lote 16, 2000 pasos y 100 pasos de calentamiento, con una duracion de aproximadamente 4 minutos en una RTX A6000.

La receta incorpora varios detalles tecnicos: perdida rectified flow con la ponderacion de contornos alpha-aware propia de Nyx, un 10 % de prompts vacios para preservar el funcionamiento de CFG, y entrenamiento con espejado horizontal en el que las leyendas intercambian izquierda y derecha. Ademas aplica preservacion de prior: la mitad de cada lote son 400 sprites generados por el propio Nyx-36M a partir de `prior_prompts.txt`, entrenados con sus prompts originales y sin disparador, de modo que los prompts sin trigger se mantienen fieles al modelo base. La unica diferencia respecto a la receta de Solstice 80M es la tasa de aprendizaje (3e-4 frente a 1e-4), necesaria porque con 1e-4 el LoRA fantasmal solo aprendia el estilo parcialmente.

## Capacidades

- Aplicacion de estilo pixel art sobre el modelo base Nyx-36M mediante un disparador textual (por ejemplo `spectral style`, `monochrome`, `neon city style`).
- Transferencia de identidad de personaje con un disparador nominal (`sir aldric` para el caballero, `princess style`, `slime style`).
- Generacion de sprites nativos de 32x32 en RGBA, sin reescalado posterior.
- Control de intensidad del estilo mediante el parametro `--strength` (1.0 es la fuerza entrenada; 0.5 produce un efecto mas debil).
- Preservacion del comportamiento base en prompts sin disparador gracias al entrenamiento con prior preservation.
- Composicion de prompts mediante plantilla propia del modelo: `<trigger> pixel art icon of a <description>`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de generacion de imagen.

## Casos de uso

- Produccion de assets para videojuegos 2D: generacion por lotes de iconos de objetos (pociones, cofres, manzanas, armas) en 32x32 RGBA listos para importar en motores como Godot o Unity, con el LoRA monocromo para sets de interfaz coherentes.
- Prototipado rapido de direccion artistica: comparar el mismo prompt bajo distintos LoRA (fantasmal, cyberpunk, monocromo) para decidir la paleta y el tono visual de un proyecto antes de encargar arte final.
- Creacion de variantes de personaje: el LoRA `sir aldric` mantiene la identidad del caballero en poses nuevas, util para generar hojas de animacion o retratos de personaje consistentes.
- Sets tematicos para game jams: con entrenamientos de 4 minutos en una A6000, un equipo puede entrenar un LoRA propio sobre 250 sprites y generar un set completo coherente en una sola sesion.
- Generacion de iconografia para interfaces y menus: los sprites de 32x32 encajan directamente en rejillas de inventario, barras de habilidad o mapas de tiles sin trabajo de reduccion.
- Investigacion comparativa de adaptacion de estilo: al compartir receta con los LoRA de Solstice 80M, sirven como banco de pruebas controlado para estudiar como el tamano del modelo base afecta a la fuerza y fidelidad de un LoRA.
- Contenido para prototipos de bajo coste: el modelo base de 36 M de parametros y adaptadores de 1,6 M permiten iterar en hardware modesto alli donde un modelo de difusion grande seria inviable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. La model card ofrece unicamente observaciones cualitativas de la comparacion con Solstice 80M:

| Observacion | Nyx-36M + LoRA | Solstice 80M + LoRA |
|---|---|---|
| Estilo a fuerza 1.0 | Estilos visibles (fantasmal, monocromo, cyberpunk, sir aldric) | Estilos visibles |
| Estilo a fuerza 0.5 | Efecto debil | Efecto mas marcado |
| Sujetos muy coloreados (manzana roja) | Resisten el estilo fantasmal; se quedan rojos o viran a magenta | Viran a purpura fantasmal |
| Prompts sin disparador | Sin cambios respecto al base | Sin cambios respecto al base |
| Parametros entrenables del adaptador | 1,6 M | 3,0 M |
| Tiempo de entrenamiento | ~4 minutos (RTX A6000) | ~9 minutos |

## Requisitos de hardware

- El repositorio de LoRA no incluye pesos del modelo base; para inferencia hay que clonar `Bhoidy/nyx-image-36m` y cargar `nyx-image-36m.safetensors` junto con el adaptador.
- VRAM estimada: no disponible en la informacion proporcionada. Al tratarse de un modelo base de 36 M de parametros, la huella deberia ser muy reducida, pero no se publica una cifra concreta.
- GPU recomendadas: el autor cita una RTX A6000 para el entrenamiento (4 minutos por LoRA); no se especifican requisitos de inferencia ni GPUs de consumo validadas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base, aunque no se confirma en la documentacion.
- Opciones de despliegue: el autor proporciona `train_nyx_lora.py`, que usa el paquete `nyx_v2` y el sampler propios del modelo base (30 pasos Heun, CFG 4 con t <= 0.75). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: no disponibles; solo se documenta el tiempo de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Adaptadores comparables |
|---|---|---|---|---|---|
| Nyx-36M (Bhoidy) | 36 M | Difusion rectified flow, texto a sprite 32x32 | no disponible | Apache 2.0 | Si (esta publicacion) |
| Solstice 80M (ThalisAI) | 80 M | Difusion, texto a sprite | no disponible | no disponible en la informacion | Si (misma receta, 3,0 M parametros por LoRA) |
| Modelos de difusion generalistas (p. ej. Stable Diffusion) | cientos de millones a miles de millones | Difusion latente texto a imagen | no disponible | variable | Si, pero no especializados en pixel art nativo |

La comparacion directa mas relevante es con Solstice 80M: misma receta, mismos datos y mismos disparadores. Nyx-36M aprende estilos mas debiles a media fuerza y resiste peor la reestilizacion de sujetos muy coloreados, pero entrena en la mitad de tiempo y produce adaptadores de menor tamano. No se dispone de datos de benchmarks objetivos para ninguno de los dos.

## Limitaciones y advertencias

- A fuerza 0.5 el efecto del estilo es debil en Nyx-36M; en la practica hay que usar strength 1.0 para que el LoRA se note.
- Los sujetos con coloracion fuerte resisten el cambio de estilo: una manzana roja puede quedarse roja o virar a magenta bajo el LoRA fantasmal, en lugar de volverse purpura.
- Los LoRA de slime y princesa son sutiles porque el modelo base ya dibuja bien esos sujetos; el margen de mejora es limitado.
- El adaptador es pequeno (1,6 M parametros frente a 3,0 M de Solstice), lo que el autor senala como posible causa de la menor fuerza del estilo.
- El modelo base esta entrenado para sprites de 32x32 RGBA; no se documenta soporte para otras resoluciones ni para imagenes fotograficas.
- No hay informacion sobre sesgos, tasas de alucinacion visual ni evaluacion de seguridad del modelo base.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar las condiciones del repositorio de Nyx-36M antes de un uso comercial a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- La fecha de creacion indicada (2026-12-03) es posterior a la redaccion de esta ficha; conviene contrastar la disponibilidad real de los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/nyx-36m-loras
- Modelo base Nyx-36M: https://huggingface.co/Bhoidy/nyx-image-36m
- LoRA de referencia Solstice 80M: https://huggingface.co/ThalisAI/solstice-80m#loras
- Script de entrenamiento: `train_nyx_lora.py` (incluido en el repositorio)
- Prompts de preservacion de prior: `prior_prompts.txt` (incluido en el repositorio)
- Hojas de ejemplo por LoRA: `loras/ghost/sheet.png`, `loras/monochrome/sheet.png`, `loras/cyberpunk/sheet.png`, `loras/knight/sheet.png`, `loras/slime/sheet.png`, `loras/princess/sheet.png`
