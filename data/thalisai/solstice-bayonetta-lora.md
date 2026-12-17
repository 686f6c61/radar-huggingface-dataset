# ThalisAI/solstice-bayonetta-lora

## Resumen

Solstice Bayonetta LoRA es un adaptador LoRA de generacion texto-a-imagen desarrollado por ThalisAI para el modelo base ThalisAI/solstice-62m-pixel-art, un generador de pixel art de 62 millones de parametros. El adaptador especializa el modelo base para producir sprites y retratos en pixel art de 32x32 del personaje Bayonetta en siete conjuntos de ropa distintos, con proporciones configurables (estilo videojuego o estilo pelicula) y multiples vistas (frontal, trasera, tres cuartos).

El modelo resuelve el problema de generar consistentemente un personaje concreto con vestuario y proporciones controladas en un formato de pixel art de baja resolucion, algo que el modelo base por si solo no garantiza. Es relevante porque demuestra la viabilidad de especializar modelos generativos muy pequenos (62M de parametros) mediante LoRA para tareas de generacion de assets de videojuego, con un coste computacional minimo y licencia Apache 2.0 sobre los pesos del adaptador.

El adaptador funciona tanto con la variante Regular como con la variante Turbo del modelo base, y se activa colocando la palabra clave `Bayonetta` al inicio del prompt. Se distribuye en dos formatos de precision: fp32 y bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion texto-a-imagen ThalisAI/solstice-62m-pixel-art |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; depende del encoder de texto del modelo base) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros: `bayonetta.safetensors` y `bayonetta.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (cubre los pesos del adaptador; no otorga derechos sobre el personaje, nombre o imagen) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un generador texto-a-imagen especializado en pixel art. El entrenamiento se realizo sobre 352 sprites sinteticos generados con Krea 2, de los cuales 308 se usaron para entrenamiento (incluyendo 98 retratos) y 44 quedaron reservados para validacion. Se aplico un 50% de preservacion de prior (prior preservation) para reducir el olvido catastrofico sobre prompts no relacionados con el personaje.

El entrenamiento se detuvo en el paso 1.250 de 2.000 planificados. La perdida de validacion evoluciono de 0.1623 a 0.1079. Sobre 256 sprites ordinarios sin la palabra clave del personaje, la perdida cambio un +3.16% respecto al modelo base, una medida de deriva (drift) y no de fidelidad al personaje. La configuracion completa de entrenamiento esta disponible en `train-config.json` en el repositorio.

## Capacidades

- Generacion de sprites pixel art de 32x32 del personaje Bayonetta en siete conjuntos de ropa definidos.
- Generacion de retratos (cabeza y hombros) y figuras de cuerpo completo.
- Control de proporciones mediante modificadores de prompt: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguno para retratos.
- Control de vistas: frontal, trasera, tres cuartos hacia izquierda o derecha, y vista de pie.
- Compatibilidad con las variantes Regular y Turbo del modelo base Solstice 62M.
- Funcionamiento con fuerza (strength) de LoRA configurable, recomendandose empezar en 1.0.
- Palabra clave de activacion: `Bayonetta` al inicio del prompt.

## Casos de uso

- Generacion de sprites para videojuegos indie: el adaptador produce sprites de 32x32 en siete vestuarios y multiples vistas, adecuados para integrarse directamente en hojas de sprites de un juego 2D con un coste de inferencia minimo gracias al modelo base de 62M.
- Prototipado rapido de personajes: permite explorar variaciones de vestuario y proporciones (estilo juego o estilo pelicula) en segundos, facilitando la iteracion de diseno antes de encargar arte final a un artista.
- Generacion de retratos para dialogos o interfaces: la capacidad de producir retratos de cabeza y hombros en vista tres cuartos permite crear avatares consistentes para menus de dialogo o fichas de personaje.
- Creacion de assets para mods y proyectos de fans: al ser un LoRA ligero con licencia Apache 2.0 sobre los pesos, se puede integrar en pipelines de ComfyUI mediante el nodo LoRA de Pixel Art Nodes para generar variantes de forma local.
- Pruebas de concepto de pipelines texto-a-imagen de bajo coste: sirve como caso de estudio de especializacion de modelos generativos pequenos mediante LoRA, util para investigadores que quieran replicar el flujo con otros personajes o estilos.
- Generacion de hojas de comparacion de vestuario: el prompt permite combinar vestuario, vista y proporciones de forma sistematica, lo que facilita producir hojas de referencia (turnarounds) para documentacion de personaje.
- Automatizacion de assets en CI/CD de proyectos de juego: al ejecutarse con `generate.py` y semillas fijas (`--seed 0`), la generacion es reproducible y puede integrarse en scripts de build para regenerar sprites de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento: perdida de validacion de 0.1623 a 0.1079 en el paso 1.250 de 2.000, y un incremento de perdida del +3.16% sobre 256 sprites ordinarios sin la palabra clave respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 62M de parametros, el requisito de VRAM es muy bajo y cabe en cualquier GPU consumer, aunque no se proporcionan cifras concretas.
- GPU recomendadas: no disponible; por el tamano del modelo base (62M), cualquier GPU consumer (incluidas integradas con suficiente memoria) deberia ser capaz de ejecutarlo.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna, dado el tamano del modelo base.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, o el script `generate.py` del repositorio del modelo base con el flag `--lora`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoria (LoRA de personaje sobre generadores de pixel art de baja resolucion). Como referencia interna, el propio modelo base ThalisAI/solstice-62m-pixel-art es la alternativa sin especializacion, pero no se dispone de sus metricas comparativas.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre unicamente los pesos del adaptador; no otorga derechos sobre el personaje, nombre o imagen de Bayonetta. El proyecto es independiente y no esta respaldado por los titulares de los derechos.
- El adaptador esta entrenado sobre sprites sinteticos generados con Krea 2, por lo que la calidad y diversidad de las salidas depende de la calidad de ese dataset sintetico.
- El entrenamiento se detuvo en el paso 1.250 de 2.000, es decir, el modelo no se entreno hasta convergencia completa.
- La metrica de deriva (+3.16% en perdida sobre sprites ordinarios) mide el olvido catastrofico, no la fidelidad al personaje; no hay evaluacion cuantitativa de parecido con Bayonetta.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- La resolucion de salida es de 32x32, adecuada para pixel art pero no para imagenes de alta resolucion.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica que el modelo es muy reciente y no ha sido validado por la comunidad.
- El tamano del repositorio figura como 0.0 GB, lo que puede indicar que los ficheros de pesos no estaban disponibles o no se habian subido en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-bayonetta-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Repositorio de nodos ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento: `train-config.json` en el repositorio del adaptador
- Prompts de ejemplo: `prompts.txt` en el repositorio del adaptador
- Licencia: `LICENSE` (Apache 2.0) en el repositorio del adaptador
