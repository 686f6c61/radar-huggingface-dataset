# ThalisAI/solstice-yae-miko-lora

## Resumen

Solstice Yae Miko LoRA v2 es un adaptador LoRA de tipo text-to-image para el modelo base ThalisAI/solstice-62m-pixel-art, un difusor de 62 millones de parametros orientado a sprites y retratos en pixel art a 32×32. Lo desarrolla ThalisAI y se distribuye en Hugging Face bajo licencia Apache 2.0, con un tamaño de repositorio de 0,1 GB.

El adaptador introduce el personaje Yae Miko en cinco conjuntos de ropa distintos (ropa de santuario, kimono lila, blazer negro, vestido de gala burdeos y traje de santuario en bikini) y los genera en varias vistas: cuerpo completo de juego, cuerpo completo cinematografico, vistas frontales y traseras, y retratos. Su relevancia practica radica en que permite controlar consistencia de personaje sobre un modelo base muy ligero de 62M de parametros, apto para pipelines de generacion de sprites en consumer GPU.

El entrenamiento se realizo con sprites sinteticos de Krea 2, un rango de LoRA de 16 reducido a 6, preservacion previa del 50 % y una deriva medida del +0,0 % sobre sprites ordinarios sin el disparador. La documentacion no publica datos sobre idiomas ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo base text-to-image (ThalisAI/solstice-62m-pixel-art) |
| Parametros totales | No disponible; el modelo base tiene 62M de parametros y el adaptador es un LoRA reducido a rank 6 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`yae-miko.safetensors` en fp32 y `yae-miko.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA que se aplica sobre el modelo base Solstice 62M, un generador text-to-image de 62 millones de parametros especializado en pixel art. El LoRA afecta a las capas de atencion y MLP del modelo base. Se entreno a rank y alpha 16 y posteriormente se redujo a rank 6 mediante el comando `reduce` del entrenador de la version de publicacion; las hojas de muestra a semilla fija coinciden visualmente con el archivo de rank 16.

El conjunto de datos consistia en sprites sinteticos de Krea 2, con aproximadamente un octavo reservado para validacion. El entrenamiento se realizo con AdamW a 2e-4 (100 pasos de calentamiento y tasa constante), batch de 16, espejado y preservacion previa del 50 % (es decir, la mitad de cada lote contenía sprites ordinarios generados por el modelo base sin el nombre del personaje). Se publico el paso 5.000 de 5.000, seleccionado visualmente sobre hojas de semilla fija. La perdida de validacion paso de 0,1509 en el modelo base a 0,0878 con el guardado publicado (minimo de 0,0849 al paso 4.500), y la deriva sin disparador sobre 156 sprites ordinarios del modelo base fue del +0,0 %. Existe tambien una version beta (d62-1211) de 2.000 pasos.

## Capacidades

- Generacion text-to-image de sprites pixel art a 32×32 y retratos del personaje Yae Miko.
- Cinco conjuntos de ropa definidos: ropa de santuario blanca y carmesi, kimono floral lila, blazer negro, vestido de gala burdeos y traje de santuario en bikini.
- Control de proporciones mediante indicaciones de texto (`game proportions`, `film proportions` y retratos sin proporciones).
- Multiples vistas: cuerpo completo frontal y trasero, vistas de juego y de cine, y retrato de cabeza y hombros en tres cuartos.
- Funciona con las variantes Regular y Turbo del modelo base, con intensidad recomendada de 1.0.
- Disparador de personaje mediante el texto `Yae Miko`, que debe colocarse al principio del prompt.
- Compatible con el nodo LoRA de Pixel Art Nodes en ComfyUI.
- Sin capacidades documentadas de razonamiento, codigo, tool calling, agentes, vision o audio; es un adaptador solo de generacion de imagenes.

## Casos de uso

- Generacion de hojas de sprites para un juego: el adaptador produce sprites frontales y traseros en proporciones de juego para integrarlos como assets de un personaje consistente en un juego 2D.
- Retratos para dialogos o interfaz: con el prompt de retrato se obtienen imagenes de cabeza y hombros en vistas de tres cuartos usables como avatares o retratos de RPG.
- Variaciones de vestuario en un pipeline de assets: los cinco conjuntos de ropa permiten generar un catalogo de apariencias del mismo personaje sin reentrenar.
- Prototipado rapido de personajes en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador en flujos visuales de iteracion de sprites.
- Generacion en consumer GPU: al apoyarse en un modelo base de 62M de parametros con pesos bf16, es viable para prototipado local en GPU de gama de consumo, aunque la VRAM exacta no esta documentada.
- Preservacion de estilo en prompts relacionados: con el 50 % de preservacion previa y deriva del +0,0 %, el adaptador no degrada sprites ordinarios del modelo base, lo que permite compartir el modelo para otros sprites.
- Evaluacion de tecnicas de personalizacion: el repositorio documenta configuracion de entrenamiento, metricas de perdida y deriva, por lo que sirve como caso de referencia reproducible para LoRA sobre difusores pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos valores de rendimiento documentados son metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Guardado publicado | 5.000 pasos de una ejecucion de 5.000 |
| Tamano del LoRA | rank 6 (entrenado a rank 16, alpha 16, y reducido) |
| Tasa de aprendizaje y batch | 2e-4, batch 16 |
| Imagenes previas | 0,5 de cada lote (sprites ordinarios del mismo modelo base) |
| Perdida de validacion | 0,1509 en el modelo base y 0,0878 con el guardado publicado (minimo de 0,0849 al paso 4.500) |
| Deriva sin disparador | +0,0 % sobre 156 sprites ordinarios del modelo base, semilla 1234 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al operar sobre un modelo base de 62M de parametros con pesos bf16 o fp32, las necesidades son reducidas, pero no se han publicado cifras.
- GPU recomendadas: no disponible; ningun modelo concreto se cita en la documentacion.
- Encaje en GPU de consumo: previsiblemente si, dado el tamano de 62M de parametros del modelo base, aunque la documentacion no lo confirma.
- Opciones de despliegue: script `generate.py` del checkout del modelo base con argumento `--lora`, y el nodo LoRA de Pixel Art Nodes en ComfyUI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA ni modelos comparables de pixel art con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Algunas poses pueden fallar: la documentacion advierte de que caminar y correr pueden parecer estar de pie, y que ciertas vistas de tres cuartos se resuelven de frente; recomienda probar otra semilla o usar el prompt de retrato.
- Sin el nombre `Yae Miko`, una ropa de santuario puede recoger el pelo largo y la forma de orejas de zorro del personaje, en rojo en lugar de rosa.
- El personaje deriva de Yae Miko, propiedad intelectual de terceros; la licencia Apache 2.0 se aplica segun la model card a los pesos del adaptador, pero no se documenta el estado de los derechos sobre el personaje ni sobre los datos de entrenamiento sintetico.
- Los datos de entrenamiento son sprites sinteticos generados por Krea 2, no imagenes originales; esto puede introducir sesgos de estilo del generador sintetico.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la generacion puede producir siluetas inconsistentes o detalles de ropa incorrectos en prompts fuera de las cinco configuraciones documentadas.
- Licencia comercial: Apache 2.0 permite uso comercial de los pesos del adaptador; sin embargo, no hay informacion sobre restricciones del modelo base ni sobre el personaje, por lo que conviene revisar ambos antes de un uso en produccion.
- El repositorio tiene 0 descargas y 6 likes en el momento de la consulta, por lo que no hay evidencia externa de robustez en produccion.
- Idiomas soportados no documentados: los prompts de ejemplo estan en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-yae-miko-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=yae-miko
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Prompts de ejemplo: prompts.txt (en el repositorio del modelo)
- Configuracion de entrenamiento: train-config.json (en el repositorio del modelo)
- Version beta: carpeta `d62-1211/` y `d62-1211/train-config.json` (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
