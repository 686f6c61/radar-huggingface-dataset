# ThalisAI/solstice-queen-marika-lora

## Resumen

Solstice Queen Marika LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes en estilo pixel art, desarrollado por ThalisAI sobre su modelo base `Solstice 62M` (especializado en sprites de 32x32). El adaptador incorpora el personaje "Queen Marika": una figura femenina con trenza dorada larga disponible en seis conjuntos de vestuario distintos (vestidos, armaduras y ropas), con vistas de cuerpo completo frontales, traseras, de espaldas y retratos.

El modelo resuelve el problema de la consistencia de personaje en pixel art de baja resolucion: permite generar el mismo personaje en multiples poses, angulos y atuendos manteniendo coherencia visual dentro de sprites de 32x32 pixeles. Es relevante porque demuestra que un adaptador de rango 16 entrenado sobre un modelo de solo 62M de parametros puede capturar identidad de personaje con fidelidad suficiente para videojuegos y prototipado.

El adaptador es compatible tanto con la variante Regular como con Turbo del modelo base, y funciona con tres codificadores de texto distintos: Prism 60M, Prism 140M y T5Gemma 2B. El repositorio ocupa 0,1 GB e incluye pesos en safetensors en fp32 y bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible (el adaptador usa rango y alpha 16 sobre capas de atencion y MLP del modelo base de 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (archivos `queen-marika.safetensors` y `queen-marika.bf16.safetensors`) |
| Idiomas soportados | No disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion text-to-image para pixel art. Se entreno con preservacion previa del 50% (sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje) para reducir el olvido de capacidades del modelo base. El optimizador fue AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), batch de 16 y augmentacion mediante espejado horizontal.

Los datos de entrenamiento proceden de sprites sinteticos de Krea 2 (cuerpo completo y retratos), con aproximadamente un octavo reservado para validacion. Cada leyenda de entrenamiento se codifico con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. El entrenamiento se detuvo en el paso 5.000 de 5.000, con una perdida de validacion que bajo de 0,1564 a 0,1073 (minimo de 0,1036 en el paso 3.750). Sobre 156 sprites ordinarios reservados generados por el modelo base 1.0 sin el nombre del personaje, la perdida cambio un +1,3% frente al base, lo que indica una deriva baja (el umbral considerado bueno es inferior al 3%).

## Capacidades

- Generacion de sprites pixel art de 32x32 pixeles con el personaje Queen Marika en seis conjuntos de vestuario.
- Vistas multiples: cuerpo completo frontal, cuerpo completo trasero, vista frontal de pelicula, vista trasera de pelicula y retrato.
- Control de proporciones mediante tokens de prompt: `game proportions` (cabeza mas grande y cuerpo mas corto) y `film proportions` (figura mas alta).
- Consistencia de personaje en todos los atuendos, incluida la trenza dorada larga, que se lee mejor en vistas traseras.
- Compatibilidad con las variantes Regular y Turbo del modelo base, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Funciona mejor situando `Queen Marika` al principio del prompt.
- Fuerza de adaptador recomendada de inicio: 1.0.

## Casos de uso

- Creacion de sprites para videojuegos indie: el adaptador genera en una sola pasada las vistas frontal, trasera y de retrato del personaje en cada atuendo, listas para integrarse en hojas de sprites de 32x32 y reducir el trabajo de pixelado manual.
- Prototipado rapido de personajes: los seis atuendos permiten explorar variantes visuales (vestido negro con ribete dorado, ropas azul marino con manto dorado, vestido blanco con faja dorada, armadura dorada con capa oscura, vestido dorado con abertura y brazaletes, vestido negro con corsé y botas doradas) antes de comprometerse a un diseno final.
- Direccion de arte y moodboards: la comparativa entre proporciones de juego y de pelicula permite validar estilos de proporcion de personaje en documentacion de arte.
- Generacion de retratos para dialogos y fichas de personaje: los tokens de retrato (por ejemplo `black gown and gold collar, head-and-shoulders portrait, three-quarter view facing left`) producen bustos consistentes con el cuerpo completo.
- Pipeline de generacion con ComfyUI: el adaptador se integra mediante el nodo LoRA de Pixel Art Nodes, lo que permite encadenarlo con otros nodos de postprocesado y automatizar lotes de sprites.
- Evaluacion de tecnicas LoRA en modelos pequenos: sirve como caso de estudio reproducible de entrenamiento de adaptadores de rango 16 sobre un modelo de difusion de 62M con tres codificadores de texto mezclados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. La model card solo reporta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion inicial | 0,1564 |
| Perdida de validacion final (paso 5.000) | 0,1073 |
| Perdida de validacion minima (paso 3.750) | 0,1036 |
| Deriva sobre 156 sprites reservados (sin nombre) | +1,3% frente al base |
| Pasos de entrenamiento | 5.000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un adaptador LoRA de rango 16 sobre un modelo base de 62M de parametros, la huella adicional respecto al modelo base es minima; los pesos del adaptador se distribuyen en un repositorio de 0,1 GB en fp32 y aproximadamente la mitad en bf16.
- GPU recomendadas: no disponible. El modelo base de 62M de parametros es lo suficientemente pequeno para ejecutarse en GPU de consumo (RTX 4090 y gamas inferiores), aunque la model card no especifica requisitos concretos.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI, y carga manual de safetensors en flujos de difusion personalizados.
- Latencia y throughput estimados: no disponibles. La model card menciona que la configuracion Turbo de 20 pasos con Prism 60M es la configuracion por defecto y que la variante Regular con T5Gemma 2B es mas lenta y de mayor calidad.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo describe este adaptador y su modelo base; no se han encontrado LoRAs comparables de personaje para pixel art en los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido textual; no obstante, el adaptador puede degradar ligeramente el modelo base en prompts no relacionados con el personaje (deriva medida de +1,3% en perdida sobre sprites reservados).
- Limitaciones de contexto o idioma: los prompts de ejemplo estan en ingles; no se documenta soporte para otros idiomas.
- En el vestuario dorado, el pelo y el vestido se funden en una sola forma dorada, lo que reduce la legibilidad de la trenza.
- La trenza dorada larga se lee mejor en vistas traseras; en el resto de angulos puede perder detalle a 32x32 pixeles.
- El adaptador se entreno con no mas de 5.000 pasos sobre datos sinteticos; la variacion de poses y expresiones fuera de las vistas documentadas (frontal, trasera y retrato) no esta garantizada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base `ThalisAI/solstice-62m-pixel-art` y la del codificador de texto T5Gemma 2B, que es una descarga con acceso restringido (gated).
- Variante Beta: la model card menciona una version Beta (d62-1...) con contenido truncado en la informacion disponible; para produccion se recomienda usar la version 1.0 (d62-1224).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-queen-marika-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=queen-marika
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
