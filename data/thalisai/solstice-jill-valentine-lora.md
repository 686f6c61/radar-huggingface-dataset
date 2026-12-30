# ThalisAI/solstice-jill-valentine-lora

## Resumen

Solstice Jill Valentine LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes ThalisAI/solstice-62m-pixel-art, desarrollado por ThalisAI. Su proposito es especializar un modelo generativo de pixel art de 62 millones de parametros en la generacion de sprites y retratos en 32x32 de un personaje concreto, Jill Valentine, en cinco variantes de vestuario distintas.

El adaptador resuelve el problema de la consistencia de personaje en generacion de pixel art de baja resolucion: permite obtener representaciones reconocibles del personaje tanto en cuerpo completo (vista frontal y trasera, con proporciones de videojuego o de pelicula) como en retratos de busto, manteniendo una deriva muy baja sobre la distribucion original del modelo base.

Es relevante ahora porque demuestra que incluso con modelos base de 62 millones de parametros es posible aplicar tecnicas de adaptacion parametrizador eficiente (PEFT) para generar activos de juego especificos, reduciendo el coste de inferencia y permitiendo su ejecucion en hardware de consumo. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable en flujos de trabajo de desarrollo de videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image ThalisAI/solstice-62m-pixel-art; rango final 6 (entrenado a rango 16, alpha 16), aplicado a capas de atencion y MLP |
| Parametros totales | No disponible (el adaptador LoRA es de rango 6 sobre el modelo base de 62M); tamano del repositorio 0.0 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos archivos: fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre el modelo base ThalisAI/solstice-62m-pixel-art, orientado a generacion de imagenes en estilo pixel art. Se entreno a rango 16 con alpha 16 sobre las capas de atencion y MLPI, y posteriormente se redujo a rango 6 mediante el comando `reduce` del trainer de liberacion. El conjunto de datos consistio en sprites sinteticos generados por Krea 2 (cuerpo completo y retratos), con aproximadamente un octavo reservado para validacion.

El entrenamiento uso el optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento seguidos de tasa constante), tamano de batch 16, mirroring activado y una tasa del 50% de prior preservation (sprites ordinarios generados por el modelo base sin el nombre del personaje) para limitar la deriva sobre conceptos no relacionados. Se ejecutaron 5.000 pasos y se publico la ultima iteracion (5000/5000), seleccionada visualmente sobre hojas de semilla fija. La perdida de validacion paso de 0.1256 en el modelo base a 0.0818 con el checkpoint publicado (minimo de 0.0742 en el paso 3.750).

## Capacidades

- Generacion text-to-image de pixel art en resolucion 32x32, orientada a sprites de videojuego.
- Especializacion en un personaje concreto (Jill Valentine) con cinco vestuarios: camiseta azul con pantalon cargo, uniforme S.T.A.R.S., top azul sin tirantes con mini falda, traje de buceo tactico azul marino y top rojo granate con shorts negros.
- Generacion de vistas de cuerpo completo (frontal y trasera) en proporciones de videojuego o de pelicula, y retratos de busto en tres cuartos.
- Control mediante prompt en lenguaje natural, con el nombre del personaje priorizado al inicio.
- Compatibilidad tanto con la variante Regular como con Turbo del modelo base.
- Control de semilla para reproducibilidad de poses y props.
- No se documentan capacidades de razonamiento, codigo, tool calling, agentes ni vision adicional.

## Casos de uso

- Creacion de sprites de personaje para videojuegos 2D: el LoRA genera sprites de 32x32 en cinco vistas y cinco vestuarios distintos con una sola invocacion, lo que permite poblar atlas de animacion y estados de personaje con coherencia visual.
- Generacion de retratos para dialogos y fichas de personaje: los retratos de busto en tres cuartos sirven como avatares de interfaz y assets de conversacion sin requerir ilustracion manual.
- Prototipado rapido de mods y fangames: al estar bajo licencia Apache 2.0, se puede integrar en prototipos de videojuegos independientes y mods sin restricciones de licencia comercial, con requisito de atribucion.
- Pruebas de concepto en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar generacion y postproceso de sprites dentro de un flujo automatizado de produccion de assets.
- Generacion en hardware de consumo: el modelo base de 62M y el adaptador de rango 6 permiten ejecutar inferencia en estaciones de trabajo modestas o incluso en CPU, acelerando la iteracion creativa sin depender de GPUs de datacenter.
- Experimentos academicos de PEFT en modelos generativos pequenos: el repositorio documenta configuracion de entrenamiento, metricas de perdida y comparativas de deriva, lo que lo convierte en un caso de estudio replicable para investigacion sobre adaptacion de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, FID, etc.) en la informacion disponible. La model card documenta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Checkpoint publicado | 5.000 pasos de una ejecucion de 5.000 |
| Rango LoRA | 6 (entrenado a rango 16, alpha 16) |
| Tasa de aprendizaje, batch | 2e-4, batch 16 |
| Imagenes de prior preservation | 0.5 por batch |
| Perdida de validacion | 0.1256 en el modelo base, 0.0818 con el checkpoint publicado (minimo 0.0742 en el paso 3.750) |
| Deriva en sprites no relacionados | +0.5% de cambio de perdida frente al modelo base en 156 sprites de validacion (objetivo: menos del 1%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo base de 62M de parametros con un adaptador de rango 6, el requisito es muy reducido, compatible con GPUs de gama baja y posible ejecucion en CPU.
- GPU recomendadas: no disponibles en la documentacion; por el tamano del modelo es viable en cualquier GPU consumer actual (por ejemplo, RTX 3060 o superiores), aunque no se especifican modelos concretos.
- Caben en GPU de consumo: si, por el tamano reducido del modelo base y del adaptador.
- Opciones de despliegue: el script `generate.py` del modelo base con el flag `--lora`, y el nodo LoRA de Pixel Art Nodes para ComfyUI. No se documentan vLLM, llama.cpp, Ollama ni TGI (son orientados a texto, no a difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personaje para pixel art de 32x32 sobre un modelo de 62M).

## Limitaciones y advertencias

- Riesgo de alucinacion visual: la model card recomienda comenzar con fuerza 1.0 y colocar "Jill Valentine" al inicio del prompt; el nombre es necesario para activar el personaje, y sin el la deriva sobre otros conceptos es baja (+0.5%), pero la semejanza no esta garantizada.
- Sesgos conocidos: el entrenamiento se realizo sobre sprites sinteticos generados por Krea 2, lo que puede introducir sesgos de estilo y composicion del generador sintetico.
- Limitaciones de contexto o idioma: no hay informacion sobre soporte multilingue; los prompts de la model card estan en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: la model card advierte que la boina S.T.A.R.S. puede hacer que las proporciones de pelicula se parezcan a las de videojuego, que la camiseta azul a veces evoca el peinado bob de Jill incluso sin su nombre, y que las poses de carrera y props de mano varian segun la semilla. El checkpoint se selecciono manualmente sobre hojas de semilla fija, no por metrica automatica.
- La version beta (d62-1211) esta en un subdirectorio con configuracion propia; usar la version del directorio raiz (d62-1224) para el rendimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-jill-valentine-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=jill-valentine
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo LoRA para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento: train-config.json (en el repositorio del modelo)
- Prompts de demostracion: prompts.txt (en el repositorio del modelo)
