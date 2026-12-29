# Rupert-Griffin12/Naidan-Co-op-Split-Screen-Puzzle

## Resumen

Naidan-Co-op-Split-Screen-Puzzle es un LoRA de un solo archivo (formato safetensors, 234,7 MB) para generacion de imagenes texto-a-imagen, publicado por el usuario Rupert-Griffin12 dentro de su coleccion de arte Naidan/Krea 2. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador que se aplica sobre checkpoints de la familia Krea 2 (el ejemplo documentado usa `darkbeast5c_fp8`) para producir escenas de videojuego cooperativo a pantalla partida.

El adaptador esta especializado en un motivo visual muy concreto: una pantalla dividida verticalmente por una linea oscura fina, con dos vistas de jugador, un pequeno icono de jugador en cada esquina superior y dos hombres adultos operando mecanismos distintos del mismo nivel (placas de presion, palancas, tornos, piedras de paso, cajas). El estilo es render 3D de videojuego semirrealista con escenarios como castillos en ruinas, laboratorios, cumbres nevadas, templos en la jungla y torres de reloj.

Es relevante ahora por su nicho: permite a disenadores de niveles y equipos de prototipado generar conceptos coherentes de juego cooperativo de forma repetible mediante un trigger especifico, algo que los modelos generales texto-a-imagen resuelven de forma inconsistente. El repo tiene 0 descargas y 0 likes, y la licencia no esta declarada en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen de la familia Krea 2 |
| Parametros totales | no disponible (archivo de 234,7 MB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; la ventana depende del pipeline de difusion) |
| Tipos de cuantizacion | no disponible (pesos FP8 en el checkpoint de ejemplo, `darkbeast5c_fp8`; la precision del LoRA no se documenta) |
| Idiomas soportados | zh, en (prompts y documentacion) |
| Licencia | no disponible en Hugging Face; el autor remite a los terminos de uso de Civitai (modelo 2999875) |
| Formato de pesos | safetensors (diffusion-single-file), compatible con ComfyUI |

## Arquitectura y entrenamiento

La ficha tecnica disponible describe un LoRA de archivo unico (`dst` de 234,7 MB) preparado para cargarse en ComfyUI y aplicarse sobre un checkpoint Krea 2. La documentacion no detalla rango, dimensiones de la matriz LoRA, learning rate, numero de pasos de entrenamiento ni composicion del dataset; solo se indica el trigger `coopsplitpuzzlemale` y el ajuste de inferencia recomendado en los ejemplos publicados.

Los datos de entrenamiento no se publican. La model card indica que los ejemplos de referencia estan generados con el checkpoint `darkbeast5c_fp8`, LoRA a fuerza 0,85, 8 pasos, CFG 1 y sampler Euler con schedule simple, y que algunos ejemplos del autor anaden otros LoRA adicionales ademas de este archivo (intensidad documentada solo para este LoRA). No hay evidencia de RLHF, DPO ni tecnicas de alineacion, ya que el objeto es un adaptador de estilo para difusion, no un modelo conversacional.

## Capacidades

- Generacion texto-a-imagen especializada en pantallas partidas de juego cooperativo de dos jugadores.
- Codificacion del encuadre dividido verticalmente con linea divisoria oscura y iconos de jugador en las esquinas superiores.
- Coherencia entre las dos mitades: ambos jugadores interactuan con mecanismos distintos pero relacionados del mismo nivel.
- Representacion de mecanismos concretos: placas de presion, palancas, tornos, piedras de paso y cajas.
- Estilo visual semirrealista de render 3D de videojuego, con escenarios variados (ruinas, laboratorios, nieve, jungla, torres de reloj).
- Trigger de activacion: `coopsplitpuzzlemale`.
- Idiomas de prompt: chino y ingles.
- No dispone de tool calling, capacidad de agente, razonamiento multi-paso, modo thinking, vision ni audio: es un adaptador de difusion.

## Casos de uso

- Concept art para diseno de niveles: generar ideas de pantallas cooperativas partidas con mecanismos complementarios para rapidamente visualizar propuestas de nivel antes de modelar en 3D.
- Prototipado de juegos indie cooperativos: producir mockups de interfaz y escena para presentaciones a inversores o para estudios de ambientacion.
- Creacion de guias y tutoriales: ilustrar articulos sobre diseno de mecanismos cooperativos con imagenes que respeten la logica de la pantalla partida.
- Documentacion de diseno (GDD): poblar documentos de diseno de juego con imagenes de referencia coherentes con niveles concretos (castillo, torre, templo).
- Sprints de conceptualizacion: iterar variantes de un mismo nivel en minutos usando el mismo trigger y cambiando solo la descripcion del escenario.
- Marketing de juego cooperativo: generar materiales visuales para anuncios y fichas de tienda que muestren el modo de dos jugadores.
- Ilustracion de escenarios para juegos de mesa o RPG: imagenes de referencia para ambientar narrativas cooperativas con escenarios de ruinas y laberintos.
- Exploracion artistica con ComfyUI: generar variantes con distintos checkpoints y LoRAs adicionales, como documenta el autor en sus ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un LoRA de estilo para difusion de imagenes, no aplican benchmarks estandar de modelos de lenguaje (MMLU, HumanEval, GSM8K) ni existen metricas de evaluacion (FID, CLIP score) en la ficha.

Unica referencia cuantitativa de uso: 8 pasos de muestreo, CFG 1, sampler Euler, schedule simple, fuerza de LoRA 0,85 sobre `darkbeast5c_fp8`.

## Requisitos de hardware

- El archivo del LoRA ocupa 234,7 MB en disco; la VRAM real depende del checkpoint base Krea 2 y del pipeline de difusion (no documentada en la ficha).
- El ejemplo de referencia usa un checkpoint `fp8`, orientado a reducir huella de memoria en GPUs de consumo.
- No se documentan GPU recomendadas ni modelo concreto (A100, H100, RTX 4090) en la informacion disponible.
- Despliegue tipico: ComfyUI (etiqueta `comfyui`) con libreria `diffusion-single-file`.
- Latencia y throughput no disponibles.
- No se documenta si cabe en GPUs de gama domestica; el formato fp8 del checkpoint de ejemplo sugiere viabilidad en GPUs de 12-16 GB o superiores, pero es una inferencia no respaldada por datos del autor.

## Comparativa con modelos similares

No disponible. El modelo card atribuye imagenes generadas con Krea 2 junto a otros LoRAs, pero no publica comparativas cuantitativas con adaptadores o checkpoints analogos. En la misma autoria existen adaptadores tematicos relacionados, que podrian servir de comparacion cualitativa:

| Adaptador | Tema | Trigger | Mismo autor |
|---|---|---|---|
| Naidan-Co-op-Split-Screen-Puzzle | Pantalla partida cooperativa | `coopsplitpuzzlemale` | Si |
| Cartoon Two-Player Co-op Rescue | Cooperativo cartoon | no disponible | Si |
| Fixed Camera Suspense | Suspense con camara fija | no disponible | Si |
| Visitor Check Male | Personajes masculinos | no disponible | Si |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables.

## Limitaciones y advertencias

- Licencia no declarada en Hugging Face; el autor remite a los terminos de uso de Civitai (modelo 2999875). Para uso comercial es obligatorio revisar dichos terminos, que no se detallan en la ficha.
- Sesgos conocidos: no documentados. El trigger describe "dos hombres adultos", lo que restringe el genero y la edad de los sujetos por defecto.
- Riesgo de alucinacion visual: no hay evaluacion cuantitativa; en adaptadores de difusion es habitual la inconsistencia entre las dos mitades de la pantalla y errores en mecanismos pequenos.
- Dependencia estricta del checkpoint base: el LoRA esta probado con `darkbeast5c_fp8`; su comportamiento con otros checkpoints Krea 2 no esta documentado.
- Idioma: prompts solo en chino e ingles; no hay documentacion de soporte para castellano.
- Contexto: el modelo no procesa texto largo ni conversacion; la precision de la escena depende de la longitud y calidad del prompt de difusion.
- El repositorio tiene 0 descargas y 0 likes; no existe comunidad ni historial de validacion.
- El archivo es un adaptador (LoRA), no un modelo autonomo: no puede ejecutarse sin el checkpoint base.
- No se documenta la precision numerica del propio LoRA, lo que puede afectar a su compatibilidad con pipelines de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Co-op-Split-Screen-Puzzle
- Descarga directa (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Co-op-Split-Screen-Puzzle/resolve/main/coopsplitpuzzlemale--v3402728.safetensors?download=true
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Series/Juegos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3402728
- Civitai: https://civitai.com/models/2999875?modelVersionId=3402728
- Terminos de uso en Civitai: https://civitai.com/models/2999875
- Coleccion Krea2-MOSS-LoRA-Collection: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection
- Relacionado — Cartoon Two-Player Co-op Rescue: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/guides/2994348.md
- Relacionado — Fixed Camera Suspense: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/guides/3005883.md
- Relacionado — Visitor Check Male: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/guides/2989539.md
- Serie Games en la coleccion: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/series/games.md
- Serie Co-op, puzzles y suspense: https://huggingface.co/Rupert-Griffin12/Krea2-MOSS-LoRA-Collection/blob/main/series/games-coop.md
