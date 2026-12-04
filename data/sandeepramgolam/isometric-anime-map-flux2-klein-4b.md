# sandeepramgolam/isometric-anime-map-flux2-klein-4b

## Resumen

Isometric Anime Map es un LoRA de imagen a imagen (image-to-image) entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Lo desarrolla el usuario sandeepramgolam y su proposito concreto es convertir renders 3D ortograficos de mapas (whiteboxes semanticos con colores planos) en mapas isometricos con estetica anime, con acabado de tinta, aguada y acuarela. El resultado mantiene la geometria de edificios, carreteras y costas de forma pixel-locked, es decir, sin desplazar los elementos del render original.

El modelo se creo para alimentar el mapa interactivo de la isla de Mauricio del proyecto Moris 3D, que cubre 1.320 teselas sobre 1.877 km². Es un LoRA de rango 32 (88 MB en safetensors) que se aplica sobre un modelo de difusion de 4.000 millones de parametros. Su interes practico esta en la generacion de mapas con teselado sin costuras (seamless tiling) y en la preservacion estricta de la topologia del render de control, algo poco habitual en LoRAs estilisticos.

Se publica bajo licencia "other", heredada de las restricciones del modelo base FLUX.2-klein de Black Forest Labs, y el repositorio ocupa 0,1 GB. La model card esta en ingles y no declara idiomas soportados, algo coherente con un modelo de generacion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 32) sobre modelo de difusion FLUX.2-klein-base-4B |
| Parametros totales | 4B en el modelo base; el adaptador LoRA pesa 88 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; entrada de texto y control image) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a la licencia del modelo base FLUX.2-klein) |
| Formato de pesos | safetensors (`isometric-anime-map-lora.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 entrenado con `ostris/ai-toolkit` sobre la arquitectura `flux2_klein_4b`. Se trata de un LoRA pareado de control y objetivo: recibe como entrada un render semantico 3D (whitebox) y produce la version estilizada. El entrenamiento uso 224 ejemplos pareados de 1024 × 1024 derivados de 45 teselas curadas, balanceadas entre whiteboxes puros y composiciones con solapamiento de uno, dos y tres lados. Los hiperparametros incluyen 500 pasos, bucketing entre 768 y 1024 pixeles y EMA de 0,99, con un coste de aproximadamente 23 minutos en una A100 de 40 GB.

La innovacion tecnica principal es el entrenamiento para teselado sin costuras: parte de las teselas se componen con una franja del 25 % con difuminado (feathered) de teselas vecinas ya pintadas, lo que permite un flujo de trabajo de "wave-front tiling" en el que cada tesela se genera a partir de las anteriores sin discontinuidades visibles. El prompt de ejemplo insiste en "strict 1:1 orthographic bird's-eye", "pixel-locked geometry" y "continuous top-down ground filling all four edges", lo que refleja que el modelo esta condicionado para respetar la proyeccion ortografica y los bordes de la tesela. No se documenta el uso de RLHF ni de DPO, algo esperable en un adaptador de difusion.

## Capacidades

- Conversion de renders 3D ortograficos (whitebox semantico) en mapas isometricos con estetica anime, gouache y acuarela.
- Preservacion 1:1 de la geometria: huellas de edificios, trazado de carreteras y lineas de costa no se desplazan respecto al control.
- Teselado sin costuras: genera teselas contiguas sin discontinuidades visibles en los bordes.
- Control semantico por color: interpreta colores planos del render (verde para terreno, ambar para acantilados, turquesa para agua, crema para carreteras, techos en amarillo, azul, rojo, terracota o verde jade).
- Generacion de detalle urbano denso: bloques de edificios con techos variados sobre muros de crema y blanco.
- Edicion de imagen a imagen guiada por texto, con control de fuerza mediante el peso del LoRA.
- No soporta tool calling, agentes, razonamiento multi-paso ni audio; es un modelo puramente generativo de imagen.

## Casos de uso

- Mapas interactivos de videojuegos: el modelo convierte los renders del motor en teselas estilizadas para un mapa del mundo navegable, como demuestra el proyecto Moris 3D con 1.320 teselas de Mauricio.
- Visualizacion urbana y cartografia estilizada: a partir de datos GIS o de un modelo 3D de una ciudad, se generan mapas con estetica ilustrada para presentaciones, webs o material divulgativo, manteniendo las huellas reales de los edificios.
- Produccion de mapas para juegos de rol o tableros: se renderiza un plano ortografico simple y el LoRA lo transforma en un mapa isometrico con acabado de tinta y acuarela, listo para usar como handout.
- Generacion de assets para entornos 3D: el resultado puede servir como referencia de texturizado o como capa de fondo de un mapa de mundo, con la ventaja de que la geometria coincide con el modelo 3D subyacente.
- Prototipado rapido de estilos cartograficos: al ser un LoRA de 88 MB y 500 pasos de entrenamiento, el flujo se puede replicar para otras regiones o paletas con un coste de computo bajo (una A100 durante menos de media hora).
- Ilustracion editorial y turistica: mapas de islas o regiones con estetica anime para guias, posters o merchandising, partiendo de un render semantico controlado.
- Investigacion en difusion condicionada por control: sirve como caso de estudio de LoRA pareado con preservacion geometrica y teselado, util para experimentos de coherencia entre parches.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye ejemplos visuales (grade de validacion con teselas no vistas y el mapa completo de la isla) y no reporta metricas cuantitativas como FID, CLIP score, SSIM ni LPIPS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 4B parametros y se infiere a 1024 × 1024, lo que en precision bf16 requiere del orden de 8-12 GB de VRAM solo para los pesos, mas el overhead de activaciones y del VAE.
- GPU recomendadas: el autor entreno en una A100 de 40 GB; para inferencia son razonables GPUs de 16-24 GB (RTX 4090, RTX 4080, A10G, L4) y, con cuantizacion del modelo base, GPUs de 12 GB.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 y RTX 4080 con el modelo base en bf16 o fp8; en GPUs de 12 GB requerira cuantizacion del base.
- Opciones de despliegue: `diffusers` (libreria declarada), con soporte de carga de LoRA; tambien cabria en ComfyUI y en pipelines basados en diffusers. No se documenta soporte de vLLM, llama.cpp ni Ollama, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles. El entrenamiento tardo unos 23 minutos en una A100-40GB, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros base | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Isometric Anime Map (este) | 4B (FLUX.2-klein-base-4B) | LoRA image-to-image de rango 32 | 1024 × 1024, control image + texto | other | Hugging Face, 12 descargas |
| FLUX.2-klein-base-4B | 4B | Modelo de difusion base | imagen + texto | otra licencia de BFL | Hugging Face (Black Forest Labs) |
| LoRAs estilisticos genericos sobre FLUX | 4B o superior | LoRA de estilo | imagen + texto | variable | Hugging Face, Civitai |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, tipo y licencia.

## Limitaciones y advertencias

- Dependencia estricta del render de control: el modelo espera un whitebox ortografico con la paleta semantica documentada; desviarse de esos colores o de la proyeccion (~32° de inclinacion) degrada la adherencia espacial.
- Prompt negativo vacio: la model card advierte que los prompts negativos no vacios tienden a sobresaturar los verdes, lo que limita el control fino mediante negative prompting.
- El autor recomienda usar el modelo base en lugar de la variante destilada de 4 pasos para obtener mejor adherencia espacial.
- Licencia "other": el uso comercial queda supeditado a los terminos de FLUX.2-klein de Black Forest Labs, que deben revisarse antes de produccion.
- Sesgos: no documentados; al ser un LoRA estilistico, puede heredar sesgos del dataset de 45 teselas (arquitectura y paleta de Mauricio) y generalizar peor a otras regiones o tipologias urbanas.
- Riesgo de alucinacion visual: puede inventar detalles (techos, vegetacion, texturas) que no estan en el whitebox, aunque la geometria declarada se preserva.
- Sin datos de benchmarks, idiomas ni cuantizaciones: la evaluacion es puramente cualitativa.
- Comunidad muy reducida (12 descargas, 0 likes) y publicacion reciente (diciembre de 2026), por lo que no hay validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandeepramgolam/isometric-anime-map-flux2-klein-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/sandeepramgolam/isometric-anime-map-dataset
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Proyecto Moris 3D (mapa anime de Mauricio): https://moris3d.ramgolam.com/anime
- Herramienta de entrenamiento ai-toolkit: https://github.com/ostris/ai-toolkit
- Libreria diffusers: https://github.com/huggingface/diffusers
