# ThalisAI/solstice-poison-ivy-lora

## Resumen

Solstice Poison Ivy LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes en pixel art que introduce al personaje Poison Ivy sobre el modelo base ThalisAI/solstice-62m-pixel-art (62 millones de parámetros). Lo desarrolla ThalisAI y se publica bajo licencia Apache 2.0 en Hugging Face, con un tamaño de repositorio de 0,1 GB.

El adaptador genera sprites de 32×32 píxeles y retratos del personaje en seis atuendos distintos y cinco vistas (frontal y trasera de juego, frontal y trasera de cine, y busto). Resuelve el problema de consistencia de personaje en modelos de difusión pequeños: permite fijar la identidad visual de Poison Ivy con un único trigger (`Poison Ivy`) al inicio del prompt, manteniendo coherencia entre vistas y vestuario.

Es relevante porque demuestra que un LoRA de rango reducido (rango 6) puede aplicarse sobre un modelo de 62M parámetros con un impacto mínimo en el comportamiento del modelo base sobre prompts no relacionados (deriva de solo +0,1 % en loss sobre sprites ordinarios). Compatible tanto con el modo Regular como con Turbo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión Solstice 62M; rango 6 tras reducción (entrenado a rango 16, alpha 16) sobre capas de atención y MLP |
| Parametros totales | No disponible (adaptador LoRA de rango 6; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos fp32 y bf16) |
| Idiomas soportados | No disponible (prompts en inglés en la documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las capas de atención y MLP del modelo base Solstice 62M 1.0 (d62-1224). Se entrenó a rango 16 con alpha 16 y posteriormente se redujo a rango 6 mediante el comando `reduce` del trainer de release. El entrenamiento se realizó sobre sprites sintéticos generados con Krea 2 (cuerpo completo y retratos) con un conjunto de validación reservado, durante 5.000 pasos (checkpoints cada 250 pasos), con learning rate 2e-4 y batch 16. La mitad de cada batch empleó imágenes previas (prior preservation) generadas por el propio modelo base para preservar el comportamiento sobre prompts ordinarios.

El checkpoint publicado (paso 5.000) se seleccionó por inspección visual en hojas de semillas fijas. La loss de validación es 0,1088 para el modelo base y 0,0632 para el LoRA publicado (el mínimo de la ejecución fue 0,0613 en el paso 3.750). Sin el trigger, la deriva sobre sprites ordinarios del modelo base es de +0,1 %. Existen archivos beta para la versión d62-1211 en el subdirectorio `d62-1211/`.

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles del personaje Poison Ivy.
- Generación de retratos, bustos, planos de cintura y cuerpo completo con palabras de encuadre (`portrait`, `bust`, `waist-up`, `full body`).
- Seis atuendos diferenciados definidos mediante prompts (bodysuit verde, blazer, jersey, vestido de noche, bikini y bustier).
- Vistas controladas: frontal, trasera y tres cuartos.
- Control de proporciones de personaje: `game proportions` (cabeza mayor, cuerpo más corto) y `film proportions` (figura más alta).
- Compatible con modo Regular y Turbo del modelo base.
- Trigger mediante el nombre `Poison Ivy` al inicio del prompt; funciona sin trigger con efectos limitados sobre prompts no relacionados.
- No soporta tool calling, agentes, ni capacidades multilingües documentadas.

## Casos de uso

- Producción de sprites para videojuegos 2D: generación de hojas de personaje con vistas frontal y trasera consistentes en varias poses, útil para prototipado rápido de assets antes del trabajo de píxel art manual.
- Creación de retratos y bustos para diálogos de videojuego: el encuadre `bust` o `portrait` permite obtener iconos de personaje coherentes para cajas de diálogo o fichas de personaje.
- Generación de variaciones de vestuario: los seis atuendos documentados permiten producir sets temáticos de un mismo personaje manteniendo identidad visual, útil para DLC, skins o colecciones de merchandising.
- Prototipado de personajes para cómics o webcómics de estilo pixel art: las vistas `game proportions` y `film proportions` permiten comparar estilos de figura para decidir la dirección artística.
- Integración en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador en flujos de generación automatizada de assets por lotes.
- Pruebas comparativas de identidad de personaje: la capacidad de activar y desactivar el trigger permite evaluar la fidelidad del personaje frente al modelo base con las mismas semillas.
- Generación de material para prototipos de juegos indie: con un modelo base de 62M parámetros y un adaptador de rango 6, el flujo completo puede ejecutarse en hardware modesto para iteración rápida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos publicados son métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Loss de validacion (modelo base) | 0,1088 |
| Loss de validacion (LoRA publicado) | 0,0632 |
| Loss de validacion minima (paso 3.750) | 0,0613 |
| Deriva sin trigger sobre sprites ordinarios | +0,1 % |
| Pasos de entrenamiento | 5.000 de 5.000 |
| Rango del LoRA | 6 (entrenado a 16, alpha 16) |
| Learning rate / batch | 2e-4 / 16 |
| Proporcion de imagenes previas en batch | 0,5 |

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; el adaptador ocupa 0,1 GB en disco y se aplica sobre un modelo base de 62M parámetros, por lo que la huella en memoria es pequeña.
- GPU recomendadas: no disponibles en la documentación. Por el tamaño del modelo base (62M), una GPU consumer de gama media debería ser suficiente, aunque no se especifican modelos concretos.
- Compatibilidad con GPU consumer: previsiblemente sí por el tamaño del modelo base, pero no confirmado en la información disponible.
- Opciones de despliegue: ComfyUI mediante Pixel Art Nodes (nodo LoRA); script `generate.py` del repositorio del modelo base con el flag `--lora`; carga de `poison-ivy.safetensors` (fp32) o `poison-ivy.bf16.safetensors` (bf16, mitad de tamaño).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThalisAI/solstice-poison-ivy-lora | LoRA rango 6 sobre base 62M | No disponible | Apache 2.0 | Adaptador de personaje para pixel art |
| Modelos similares | No disponible | No disponible | No disponible | No disponibles |

## Limitaciones y advertencias

- Requiere el modelo base Solstice 62M 1.0 (d62-1224) con sus pesos 1.0; los archivos beta del subdirectorio `d62-1211/` corresponden a otra versión del base.
- Impacto limitado pero no nulo sobre prompts no relacionados: aunque la deriva es de +0,1 %, visualmente aparecen píxeles dispersos y un leve sesgo hacia el personaje en prompts cercanos a él.
- Sin el trigger, el control de bodysuit verde sale como un traje vacío sin cara (el modelo base dibuja una figura de piel verde), lo que indica dependencia del trigger para la identidad.
- En las vistas traseras, el pelo largo tapa buena parte de la espalda; para distinguir faldas cortas de faldas asimétricas hay que mirar el dobladillo.
- La documentación del modelo está en inglés y no hay idiomas declarados; no se garantiza el comportamiento con prompts en otros idiomas.
- Riesgo de alucinación de detalles en prendas o anatomía no especificados, dado el tamaño reducido del modelo base (62M).
- Restricciones de licencia: Apache 2.0 permite uso comercial citando la licencia; no se indican restricciones adicionales en la documentación disponible.
- El adaptador está entrenado sobre un personaje concreto; su uso para otros personajes o estilos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-poison-ivy-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Prompts exactos: `prompts.txt` (en el repositorio del modelo)
- Configuración de entrenamiento: `train-config.json` (en el repositorio del modelo)
- Archivos beta (d62-1211): `d62-1211/` (en el repositorio del modelo)
