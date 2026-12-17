# ThalisAI/solstice-shadowheart-lora

## Resumen

Solstice Shadowheart LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, desarrollado por ThalisAI y disenado para funcionar sobre el modelo base ThalisAI/solstice-62m-pixel-art. Su proposito concreto es anadir al modelo base la capacidad de generar sprites y retratos del personaje Shadowheart (Dungeons & Dragons) en cinco atuendos distintos, con proporciones de videojuego o de pelicula y en vistas frontal, trasera o de tres cuartos.

El adaptador se distribuye en formato safetensors (fp32 y bf16) y se aplica mediante el nodo LoRA de Pixel Art Nodes para ComfyUI o mediante la CLI `generate.py` incluida en el repositorio del modelo base. El entrenamiento se realizo sobre 224 sprites sinteticos (incluyendo 70 retratos) generados con Krea 2, con rank y alpha 16, en capas de atencion y MLP, y un 50% de preservacion previa (prior preservation) para reducir el desplazamiento de la distribucion original del modelo base.

Es relevante porque ejemplifica el flujo tipico de personalizacion de modelos generativos pequenos (62M de parametros) para arte pixelado con identidad de personaje consistente, y porque publica metricas de deriva (drift) sobre prompts no relacionados, algo poco habitual en adaptadores LoRA de este tipo. La ficha se centra en el adaptador; los detalles del modelo base se referencian cuando son necesarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image ThalisAI/solstice-62m-pixel-art |
| Parametros totales | no disponible (el modelo base tiene 62M; el adaptador no declara su numero de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors: `shadowheart.safetensors` y `shadowheart.bf16.safetensors`) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (solo cubre los pesos del adaptador; no concede derechos sobre el personaje, nombre ni imagen) |
| Formato de pesos | safetensors |
| Rank / alpha | 16 / 16 |
| Capas adaptadas | atencion y MLP |
| Fuerza recomendada | 1.0 (compatible con modo Regular y Turbo) |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M, un modelo text-to-image de pixel art. Se ofrecen dos variantes de precision: fp32 y bf16 (esta ultima con la mitad de tamano). El adaptador es compatible tanto con el modo Regular (normal) como con el modo Turbo del modelo base.

El entrenamiento utilizo 256 sprites sinteticos generados con Krea 2: 224 para entrenamiento (70 de ellos retratos) y 32 reservados para validacion. Se aplico un 50% de preservacion previa para limitar el olvido de las capacidades originales del modelo base. El entrenamiento se detuvo en el paso 1.500 de 2.000, con una perdida de validacion que descendio de 0.1431 a 0.0915. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3.17% respecto al modelo base; el autor senala explicitamente que esta metrica mide deriva (drift) y no parecido (likeness). La configuracion de entrenamiento esta publicada en `train-config.json` dentro del repositorio.

## Capacidades

- Generacion de sprites pixel art de 32x32 y retratos del personaje Shadowheart.
- Cinco atuendos definidos por prompt: armadura de clerigo plateada y morada con tabardo oscuro; tunica de campamento negra con cuello plateado; tunica de sacerdotisa lunar blanca y plateada; vestido de terciopelo azul medianoche; corset de cuero negro con cordones plateados.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza mas grande, cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Vistas controlables: cuerpo entero, retrato de cabeza y hombros, vista frontal, trasera y de tres cuartos.
- Compatibilidad con el modo Regular y el modo Turbo del modelo base.
- Uso como adaptador LoRA via nodo de ComfyUI (Pixel Art Nodes) o via CLI `generate.py` del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo text-to-image.

## Casos de uso

- Generacion de sprites para videojuegos 2D: el adaptador produce sprites de 32x32 con vistas frontales y traseras consistentes del personaje, adecuados para hojas de sprites de un RPG o roguelike con identidad visual fija.
- Creacion de retratos de dialogo: con prompts de retrato de cabeza y hombros y vista de tres cuartos, se pueden generar pares de retratos por atuendo para pantallas de conversacion, manteniendo la semilla fija para comparar variaciones.
- Personalizacion de atuendos en un pipeline de arte: cambiando el bloque de descripcion del atuendo en el prompt se obtienen las cinco variantes definidas por el autor, lo que permite generar un conjunto coherente de assets para un mismo personaje.
- Prototipado rapido de personajes para mods o proyectos de fans: el adaptador reduce el trabajo manual de dibujar pixel art al permitir iterar sobre proporciones (`game` vs `film`) y vistas con una sola linea de prompt.
- Integracion en ComfyUI para flujos de generacion por lotes: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion de hojas de sprites con semillas fijas y comparar resultados frente al modelo base.
- Evaluacion de adaptadores LoRA en investigacion: el repositorio publica configuracion de entrenamiento, perdida de validacion y una metrica de deriva (+3.17% sobre prompts no relacionados), lo que lo convierte en un caso reproducible para estudiar personalizacion de modelos generativos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos publicados son de entrenamiento: perdida de validacion de 0.1431 a 0.0915 entre el paso inicial y el paso 1.500 de 2.000, y un incremento de perdida del +3.17% sobre 256 sprites ordinarios sin el nombre del personaje respecto al modelo base. El autor indica que esta ultima cifra mide deriva y no parecido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 62M de parametros, por lo que la inferencia es muy ligera; el adaptador anade un sobrecoste minimo (dos ficheros safetensors, uno fp32 y otro bf16 de la mitad de tamano).
- GPU recomendadas: no disponible. Por el tamano del modelo base (62M), es previsible que cualquier GPU consumer moderna sea suficiente, pero la model card no especifica requisitos.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del modelo base; no se indican modelos concretos.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, o la CLI `generate.py` del repositorio del modelo base con el flag `--lora`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de pixel art para personajes concretos) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre unicamente los pesos del adaptador; no concede derechos sobre el personaje, el nombre ni la imagen de Shadowheart. El proyecto es independiente y no esta respaldado por los titulares de los derechos.
- El adaptador esta entrenado sobre sprites sinteticos generados con Krea 2; la calidad y la fidelidad al personaje dependen de esa distribucion sintetica.
- La metrica de deriva publicada (+3.17%) mide desplazamiento sobre prompts no relacionados, no parecido con el personaje; no hay evaluacion cuantitativa de fidelidad.
- El entrenamiento se detuvo en el paso 1.500 de 2.000, por lo que el adaptador no esta completamente entrenado segun la configuracion prevista.
- Los prompts de ejemplo estan en ingles; no se declaran idiomas soportados.
- El adaptador esta disenado para un modelo base concreto (ThalisAI/solstice-62m-pixel-art); no se garantiza su funcionamiento sobre otros modelos.
- El repositorio figura con 0.0 GB de tamano y 0 descargas en los metadatos, lo que sugiere un proyecto reciente o poco difundido; no hay evidencia de uso en produccion.
- No se han publicado benchmarks de calidad de imagen ni comparaciones con otros adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-shadowheart-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento: `train-config.json` (en el repositorio del adaptador)
- Prompts de ejemplo: `prompts.txt` (en el repositorio del adaptador)
- Licencia: `LICENSE` (Apache 2.0, en el repositorio del adaptador)
