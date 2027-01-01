# Rupert-Griffin12/Naidan-Side-View-Arcade-Fighters

## Resumen

Side-View Arcade Fighters es un LoRA de direccion artistica para generacion de imagenes text-to-image, publicado por el usuario Rupert-Griffin12 bajo el paraguas de la serie Naidan (etiquetas `naidan` y `naidan-games`). Su proposito es fijar una composicion muy concreta: dos luchadores en vista lateral sobre una misma linea de suelo horizontal, con poses de combate, barras de vida enfrentadas, temporizador central y medidores de energia, todo con estetica de pixel art de arcade de los anos noventa.

El repositorio se distribuye como un unico archivo safetensors por variante (`diffusion-single-file`) y ofrece dos versiones del adaptador: una para el modelo base Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB). El prompt de activacion es `sideviewarcadefight`. La model card documenta el conjunto de entrenamiento (100 imagenes con 100 descripciones en ingles, revisadas una a una), 40 disenos de personaje y 20 escenarios distintos.

Es relevante para desarrolladores e investigadores interesados en adaptadores LoRA pequenos y muy especializados, en la generacion de material para videojuegos de lucha 2D y en la tecnica de parchear el modelo base con pesos de bajo rango para controlar composicion y elementos de interfaz (HUD) de forma consistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; arquitectura del modelo base no disponible |
| Parametros totales | No disponible en la informacion proporcionada; los pesos publicados ocupan 234,7 MB (variante Krea 2) y 148,7 MB (variante MOSS Image) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | No disponible; se distribuye en precision del archivo safetensors (la card cita un checkpoint de prueba `darkbeast3_krea2_fp8` para la variante Krea 2) |
| Idiomas soportados | Zh, en (etiquetas de prompt en ingles y chino) |
| Licencia | `mitnc-1.0`, declarada como `license: other` con enlace a LICENSE en el repositorio |
| Formato de pesos | Safetensors de archivo unico (`diffusion-single-file`) para ComfyUI |

## Arquitectura y entrenamiento

El entregable no es un modelo completo sino un parche LoRA de baja redundancia que se aplica sobre un checkpoint base de difusion text-to-image. La model card identifica dos bases compatibles: Krea 2 y MOSS Image, cada una con su propio archivo safetensors (`sideviewarcadefight--v3391514.safetensors` y `sideviewarcadefight--v3419283.safetensors`). La arquitectura interna del modelo base (backbone, mecanismo de atencion, text encoder) no se detalla en la informacion disponible.

El conjunto de entrenamiento documentado es pequeno y curado manualmente: 100 imagenes con 100 descripciones en ingles, revisadas una por una para verificar personajes, acciones, composicion de cuerpo completo y elementos de interfaz. El material cubre 40 disenos de personaje (hombres adultos ficticios de 18 a 24 anos, con variacion de tono de piel, peinado, complexion atletica y vestuario: camisetas de tirantes, chaquetas de entrenamiento, uniformes de artes marciales, pantalones cortos, guantes de boxeo y vendas de muneca) y 20 escenarios (calles, muelles de carga, callejones de neones, azoteas, estaciones, almacenes, dojos, patios de templo, litoral, nieve, canales e instalaciones industriales). No se indica uso de RLHF o DPO, ni numero de pasos o tasa de aprendizaje del entrenamiento; tampoco se declara si el adaptador se entrena con captions estructurados o con regularizacion.

## Capacidades

- Generacion text-to-image con composicion fija de dos luchadores en vista lateral sobre una linea de suelo compartida.
- Control de pose por personaje: posicion de espera, defensa, punetazo, patada, salto y ataque de energia, atribuibles de forma independiente a cada combatiente.
- Generacion de HUD de arcade coherente: retratos masculinos asociados a cada luchador, etiquetas 1P/2P, barras de vida simetricas, temporizador central y medidores de energia en la zona inferior.
- Estilo pixel art de arcade de los anos noventa con contornos escalonados, cajas de pixeles legibles y fondos de escenario por capas.
- Repertorio de escenarios: 20 conceptos distintos de fondo (urbano, industrial, dojo, templo, litoral, nieve, canal).
- Variabilidad de personajes dentro de un mismo estilo: 40 especificaciones de diseno, con distintos tonos de piel, peinados, complexiones y vestuario.
- Activacion mediante prompt cue `sideviewarcadefight`, lo que permite componerlo con otros LoRA en un grafo de ComfyUI.
- Idiomas de prompt: ingles y chino.
- No se documentan capacidades de edicion de imagen, inpainting, control de pose por esqueleto, vision por computador ni razonamiento textual.

## Casos de uso

- Prototipado de videojuego de lucha 2D: generar capturas conceptuales de pantallas de combate completas (personajes, escenario y HUD) para validar direccion de arte antes de producir sprites reales, aprovechando que el LoRA reproduce la composicion de pantalla de arcade.
- Generacion de fondos y marcos de HUD reutilizables: producir variaciones de las 20 tipologias de escenario con las mismas convenciones de interfaz (barras, temporizador, medidores) para usarlas como capas separables en un pipeline de arte.
- Documentacion y material promocional de un juego de lucha: ilustraciones listas para portada de version, articulos de prensa o fichas de personaje con dos contendientes enfrentados y etiquetas 1P/2P claras.
- Creacion de avatares y retratos de personaje: el adaptador genera retratos masculinos coherentes con el estilo pixel art, utiles como avatares de perfil o iconos de seleccion de luchador.
- Exploracion de diseno de personajes (character design): iterar sobre las 40 especificaciones de vestuario y complexion (dobok, chaqueta de entrenamiento, guantes de boxeo, vendas) sin salir del estilo visual, para comparar combinaciones.
- Composicion con otros LoRA: al estar pensado para ComfyUI y ser un adaptador pequeno, se puede encadenar con LoRA de estilo o de vestuario y ajustar pesos para heredar solo la composicion de combate y el HUD.
- Investigacion sobre fine-tuning de bajo rango con datasets muy pequenos: sirve como caso de estudio de un adaptador entrenado con 100 imagenes y descripciones verificadas manualmente, replicable en otros dominios visuales cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, comparaciones cuantitativas); solo documenta ajustes de inferencia observados en las imagenes de ejemplo:

| Version | Checkpoint de prueba | Peso LoRA | Steps | CFG | Sampler / Schedule |
|---|---|---|---|---|---|
| Krea 2 (con otros LoRA) | `darkbeast3_krea2_fp8` | 0,85 | 30 | 1,35 | Euler / simple |
| MOSS Image | `pornmasterMoss_v1` | 0,5 | 50 | 3 | Euler / simple |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende casi por completo del modelo base (Krea 2 o MOSS Image) y de la cuantizacion elegida; el LoRA anade una sobrecarga marginal al cargar pesos de 234,7 MB o 148,7 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada. La variante Krea 2 referencia un checkpoint en `fp8`, lo que sugiere ejecucion en GPUs con soporte de punto flotante de 8 bits (familia Ada/Hopper y superiores).
- Cabe en GPU de consumo: no confirmado. Las cajas actuales de gama alta (24 GB) son candidatas razonables para modelos base de difusion cuantizados, pero no hay dato que lo acredite en la card.
- Opciones de despliegue: ComfyUI, al tratarse de un archivo safetensors de `diffusion-single-file` con etiqueta `comfyui`. Otras herramientas (diffusers, Automatic1111, Forge) no se mencionan; vLLM, llama.cpp, Ollama y TGI no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles. Los ajustes de ejemplo usan 30 steps (Krea 2) y 50 steps (MOSS Image), lo que orienta sobre el coste por imagen pero no equivale a una medicion de latencia.
- Almacenamiento: el repositorio completo ocupa 0,4 GB; la descarga individual de cada adaptador es de 234,7 MB o 148,7 MB.
- Integridad: el repositorio publica un archivo `SHA256SUMS.txt` para verificar los pesos tras la descarga.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada (ni parametros, ni metricas, ni tiempos). La comparativa se limita a caracteristicas declaradas de las dos variantes del propio adaptador y a alternativas de categoria generica sin cifras verificables:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Side-View Arcade Fighters (Krea 2) | Adaptador de 234,7 MB sobre base no especificada | No aplica | No disponible | `mitnc-1.0` | Hugging Face y Civitai (version 3391514) |
| Side-View Arcade Fighters (MOSS Image) | Adaptador de 148,7 MB sobre base no especificada | No aplica | No disponible | `mitnc-1.0` | Hugging Face y Civitai (version 3419283) |
| LoRA de estilo pixel art para difusion | No disponible | No aplica | No disponible | Variable segun autor | Comunidad |
| Modelos base Krea 2 / MOSS Image | No disponible | No aplica | No disponible | No disponible | Usados como base por este adaptador |

## Limitaciones y advertencias

- Dataset muy pequeno: 100 imagenes. La generalizacion a poses, angulos de camara o composiciones fuera de la vista lateral puede degradarse, y es probable que el adaptador sobreajuste a las 40 especificaciones de personaje del conjunto.
- El peso de LoRA recomendado tiene una contradiccion documentada: la model card indica, citando a @Grockster, que el adaptador "solo empieza a funcionar por encima de 2", pero las imagenes de ejemplo se generaron con 0,85 (Krea 2) y 0,5 (MOSS Image). Hay que calibrar el peso por proyecto.
- Todos los personajes son hombres adultos disenados como ficticios de 18 a 24 anos; el adaptador no produce luchadoras ni personajes de otras edades sin alterar el resultado.
- Riesgo de alucinacion en elementos de interfaz: el texto del HUD (etiquetas, numeros de temporizador, medidores) se genera como pixel art y es previsible que contenga caracteres ilegibles o incoherentes; no es una fuente fiable para texto renderizado.
- Riesgo de mezcla de identidades entre los dos combatientes (intercambio de vestuario, rasgos o roles izquierda/derecha) al ser un estilo con dos sujetos en la misma escena.
- Dependencia del modelo base: la calidad final y el comportamiento dependen de Krea 2 o MOSS Image, cuyos usos permitidos, resolucion nativa y disponibilidad no se detallan aqui.
- Licencia `mitnc-1.0` declarada como `other`: antes de uso comercial hay que leer el archivo LICENSE del repositorio, ya que no coincide con una licencia estandar reconocida.
- La variante de ejemplo para MOSS Image usa un checkpoint de terceros de nombre explicito de contenido para adultos; revisar la procedencia y los terminos de los checkpoints con los que se combina.
- Algunos ejemplos publicados anaden otros LoRA al grafo; los resultados combinados no son replicables solo con este adaptador.
- No hay benchmarks ni evaluaciones independientes; el repositorio registra 34 descargas y 1 like, por lo que la validacion comunitaria es practicamente inexistente.
- No se documenta soporte para control estructural (depth, canny, pose) ni para inpainting, por lo que el control preciso de poses dependera del flujo base (por ejemplo, controlnets del modelo subyacente).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Side-View-Arcade-Fighters
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Side-View-Arcade-Fighters/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Side-View-Arcade-Fighters/blob/main/SHA256SUMS.txt
- Descarga variante Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Side-View-Arcade-Fighters/resolve/main/sideviewarcadefight--v3391514.safetensors?download=true
- Descarga variante MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Side-View-Arcade-Fighters/resolve/main/sideviewarcadefight--v3419283.safetensors?download=true
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio de la serie Games: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Subserie Side-scrollers & arcade: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games/games-arcade
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2990884
- Pagina de versiones del LoRA: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3391514 y https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3419283
- Civitai (modelo 2990884): https://civitai.com/models/2990884
- Imagenes de ejemplo en Civitai: https://civitai.com/images/146316692, https://civitai.com/images/146316693, https://civitai.com/images/146316695, https://civitai.com/images/145020453, https://civitai.com/images/145020488
