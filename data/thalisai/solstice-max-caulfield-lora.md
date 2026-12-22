# ThalisAI/solstice-max-caulfield-lora

## Resumen

Solstice Max Caulfield LoRA es un adaptador LoRA de bajo rango desarrollado por ThalisAI sobre el modelo base Solstice 62M Pixel Art, un generador de imagenes texto-a-imagen especializado en sprites y retratos pixel art de 32×32 pixeles. El adaptador introduce el personaje Max Caulfield (de *Life is Strange: Double Exposure*) en el espacio latente del modelo base, permitiendo generar sprites de cuerpo completo y retratos con distintas vistas, poses y seis conjuntos de ropa predefinidos.

El modelo resuelve un problema muy concreto: la generacion consistente de un personaje concreto en resolucion pixel art minima (32×32), manteniendo coherencia entre vistas (frontal, lateral, trasera) y variaciones de vestuario. Con un rango y alpha de 16 y un entrenamiento parcial (3.750 de 10.000 pasos), el adaptador modifica las capas de atencion y MLP del modelo base, incluyendo los dos bloques de pixeles de 32×32, con una preservacion previa del 50% para limitar el olvido catastrofico.

Su relevancia radica en que demuestra un flujo de trabajo completo de personalizacion de modelos generativos pequenos (62M de parametros) para produccion de assets pixel art, con pesos publicados en safetensors (fp32 y bf16) bajo licencia Apache 2.0 para los pesos del adaptador, aunque con advertencias legales claras sobre los derechos del personaje subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo base de difusion texto-a-imagen Solstice 62M Pixel Art |
| Parametros totales | No disponible (adaptador LoRA con rank 16 y alpha 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | fp32 y bf16 (archivos `max-caulfield.safetensors` y `max-caulfield.bf16.safetensors`) |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 (solo para los pesos del adaptador; no cubre derechos del personaje) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 que se aplica sobre las capas de atencion y MLP del modelo base Solstice 62M Pixel Art, incluyendo los dos bloques de pixeles de 32×32 (configuracion `all+pix`). El entrenamiento se realizo sobre sprites sinteticos generados con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores de personaje de la comunidad para Krea 2, con un conjunto de validacion reservado. Se aplico una preservacion previa del 50% para reducir el desplazamiento del modelo base en prompts no relacionados.

El entrenamiento se detuvo en el paso 3.750 de 10.000. En fuerza 0.75, la perdida sobre 256 sprites ordinarios sin el nombre del personaje cambio un +3.91% respecto al modelo base, metrica que el autor indica explicitamente que mide deriva y no parecido. La configuracion completa de entrenamiento esta disponible en `train-config.json` en el repositorio.

## Capacidades

- Generacion de sprites pixel art de 32×32 pixeles de cuerpo completo y retratos del personaje Max Caulfield.
- Soporte de multiples vistas: frontal, lateral izquierda/derecha y trasera, con coherencia del pelo castano y el abrigo entre vistas.
- Seis conjuntos de ropa predefinidos: abrigo marron de invierno con vaqueros oscuros, chaqueta vaquera azul sobre sudadera gris, impermeable mostaza con botas negras, jersey burdeos con falda de cuadros, vestido de noche esmeralda y banador azul marino.
- Control de proporciones mediante prefijos de prompt: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguno para retratos.
- Compatible con los modos Regular (normal) y Turbo del modelo base.
- Funciona con fuerza de LoRA recomendada de 0.75 y el nombre `Max Caulfield` al inicio del prompt.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision mas alla de la generacion de imagenes.

## Casos de uso

- Produccion de sprites para videojuegos independientes en estilo pixel art: el modelo genera sprites de 32×32 de cuerpo completo en vistas frontal, lateral y trasera con coherencia de personaje, adecuado para juegos 2D con personajes de resolucion minima.
- Creacion de retratos de personaje para dialogos y fichas: con el prompt de retrato y sin prefijo de proporciones, el modelo produce retratos de 32×32 con hombros y expresiones como sonrisa.
- Generacion de variantes de vestuario para un mismo personaje: los seis conjuntos de ropa documentados permiten producir assets de un personaje en distintas indumentarias manteniendo el parecido facial y el pelo.
- Prototipado rapido de personajes para narrativas interactivas: la coherencia entre vistas y poses (de pie, saludando, con camara en la cintura) permite montar hojas de personaje para pruebas de concepto.
- Pruebas de concepto de LoRA sobre modelos pequenos: el repositorio sirve como referencia reproducible de entrenamiento LoRA (rank 16, alpha 16, preservacion previa del 50%) sobre un modelo de difusion de 62M de parametros.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se puede encadenar en flujos de generacion por lotes de sprites con semillas fijas para reproducibilidad.
- Evaluacion de deriva de adaptadores: el autor publica comparativas con el modelo base usando los mismos prompts y semillas, utiles para medir el impacto del LoRA en prompts no relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo publicado es la variacion de perdida del +3.91% sobre 256 sprites ordinarios sin el nombre del personaje en fuerza 0.75 respecto al modelo base, que el autor describe como medida de deriva y no de parecido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 62M de parametros, por lo que la huella deberia ser reducida, pero no se publican cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por el tamano del modelo base (62M) es plausible que quepa en GPU de consumo, pero no se confirma en la documentacion.
- Opciones de despliegue: el autor documenta dos vias: el nodo LoRA de Pixel Art Nodes para ComfyUI, y el script `generate.py` del repositorio del modelo base con los argumentos `--lora`, `--lora-strength` y `--prompt`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personaje sobre modelos texto-a-imagen pixel art de 32×32). El unico punto de comparacion documentado es el propio modelo base Solstice 62M Pixel Art sin el adaptador, frente al cual el LoRA cambia la generacion de Max Caulfield y produce una deriva del +3.91% en prompts no relacionados.

## Limitaciones y advertencias

- El adaptador se entreno solo hasta el paso 3.750 de 10.000, por lo que el parecido del personaje puede ser inferior al de un entrenamiento completo.
- La metrica publicada (+3.91% de cambio de perdida) mide deriva del modelo base, no fidelidad al personaje; no hay evaluacion cuantitativa de parecido.
- El prompt debe incluir `Max Caulfield` al inicio y usar fuerza 0.75; fuera de esas condiciones el comportamiento no esta documentado.
- Limitaciones cualitativas reportadas por el autor: una sonrisa en retrato suele incluir los hombros, la camara se ve mejor en la cintura que en un sprite de cuerpo completo, y saludar puede levantar ambas manos.
- El pelo castano corto y el abrigo se mantienen entre vistas, pero no se garantiza coherencia perfecta en todas las poses.
- Restricciones legales: la licencia Apache 2.0 cubre unicamente los pesos del adaptador y no otorga derechos sobre el personaje, el nombre ni la imagen de Max Caulfield, propiedad de Square Enix y Deck Nine. El repositorio no esta afiliado ni respaldado por estas empresas.
- Uso comercial: el autor advierte explicitamente de revisar las normas aplicables, especialmente en uso comercial, y senala que las licencias de Krea 2 y del LoRA de pixel art se aplican por separado.
- No se incluyen fotogramas del juego, stills de pelicula ni imagenes fuente en el repositorio; todo el entrenamiento uso imagenes sinteticas.
- El modelo no soporta texto, codigo, razonamiento ni tool calling; su unico dominio es la generacion de imagenes pixel art de 32×32.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-max-caulfield-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=max-caulfield
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
