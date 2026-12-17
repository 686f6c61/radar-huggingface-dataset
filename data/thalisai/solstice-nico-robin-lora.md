# ThalisAI/solstice-nico-robin-lora

## Resumen

Solstice Nico Robin LoRA es un adaptador LoRA de texto a imagen desarrollado por ThalisAI sobre el modelo base ThalisAI/solstice-62m-pixel-art, un generador de pixel art de 62 millones de parametros. El adaptador especializa el modelo base para generar sprites y retratos de 32×32 pixeles del personaje Nico Robin (de One Piece) en seis conjuntos de ropa distintos, con proporciones de videojuego o de pelicula.

El LoRA funciona tanto con la variante Regular como con la variante Turbo del modelo base, y se aplica con fuerza 1.0 colocando el token `Nico Robin` al inicio del prompt. Se distribuye en dos ficheros safetensors (fp32 y bf16) bajo licencia Apache 2.0 para los pesos del adaptador.

Su relevancia radica en que demuestra un flujo completo de personalizacion de un modelo generativo pequeno (62M) para un dominio muy concreto (pixel art 32×32 con un personaje especifico), con un coste de entrenamiento bajo (1250 pasos sobre 266 sprites sinteticos) y despliegue ligero en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image ThalisAI/solstice-62m-pixel-art |
| Parametros totales | No disponible (el modelo base tiene 62M; el adaptador usa rank y alpha 16 en capas de atencion y MLP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se ofrecen pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion de texto a imagen orientado a pixel art. El entrenamiento empleo 304 sprites sinteticos generados con Krea 2, de los cuales 266 se usaron para entrenar (incluidos 84 retratos) y 38 quedaron reservados para validacion. Se aplico un 50% de prior preservation para mitigar el olvido de las capacidades originales del modelo base.

El entrenamiento se detuvo en el paso 1250 de 2000, con una perdida de validacion que bajo de 0.1297 a 0.0799. Como control de deriva, sobre 256 sprites ordinarios sin el nombre del personaje la perdida aumento un +3.25% respecto al modelo base, lo que segun el autor mide deriva y no parecido. La configuracion completa de entrenamiento esta publicada en `train-config.json`.

## Capacidades

- Generacion de sprites pixel art de 32×32 pixeles del personaje Nico Robin en seis conjuntos de ropa (blusa azul con gafas de sol, kimono violeta de Wano, chaqueta caqui, vestido esmeralda, bikini morado con falda floral y top negro con falda corta).
- Generacion de retratos de cabeza y hombros, vistas de cuerpo completo, vistas frontales, traseras y en tres cuartos.
- Control de proporciones mediante los modificadores `game proportions` (cabeza mas grande, cuerpo mas corto) y `film proportions` (figura mas alta).
- Compatibilidad con las variantes Regular y Turbo del modelo base.
- Prompting en ingles con el token `Nico Robin` al inicio y fuerza LoRA de 1.0.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes, y ejecucion por linea de comandos con `generate.py`.

## Casos de uso

- Generacion de assets para videojuegos indie: crear sprites 32×32 coherentes de un personaje en varias poses y vistas para prototipar un juego con estetica pixel art sin contratar arte dedicado.
- Creacion de hojas de personaje (character sheets): producir vistas frontales, traseras y en tres cuartos del mismo personaje y ropa para documentar disenos de personaje.
- Retratos para interfaz de dialogo: generar retratos de cabeza y hombros de 32×32 para cuadros de dialogo en juegos retro o visual novels.
- Prototipado rapido de variantes de vestuario: comparar seis conjuntos de ropa distintos sobre el mismo personaje con prompts cortos y controlados para decidir direccion artistica.
- Pruebas de investigacion sobre LoRA en modelos pequenos: usar el adaptador y su configuracion publicada como referencia reproducible para estudiar el efecto de rank, alpha y prior preservation en un modelo de 62M.
- Flujos de generacion por lotes en ComfyUI: integrar el nodo LoRA en pipelines automatizados que generen conjuntos de sprites con semillas fijas para evaluar consistencia entre ejecuciones.
- Generacion de material para fan art o contenido derivado: producir imagenes de un personaje concreto en estilos pixel art consistentes, teniendo en cuenta las restricciones de derechos sobre el personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de 0.1297 a 0.0799 en el paso 1250 de 2000, y un incremento del +3.25% de perdida en 256 sprites ordinarios sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 62M con un adaptador LoRA de rango 16, la huella es muy reducida y cabe en GPU de consumo.
- GPU recomendadas: cualquier GPU consumer con al menos unos pocos GB de VRAM es suficiente por el tamano del modelo base; no se publican recomendaciones especificas.
- Cabe en GPU consumer: si, dado el tamano de 62M del modelo base y el formato bf16 del adaptador.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, y ejecucion por linea de comandos con `generate.py` del repositorio del modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de pixel art sobre modelo de difusion de 62M) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La licencia Apache 2.0 cubre unicamente los pesos del adaptador; no otorga derechos sobre el personaje, el nombre ni la imagen de Nico Robin. El proyecto es independiente y no esta respaldado por los titulares de derechos.
- El modelo esta entrenado sobre sprites sinteticos generados con Krea 2, por lo que la calidad y diversidad final dependen de esa fuente sintetica.
- El entrenamiento se detuvo en el paso 1250 de 2000, es decir, el adaptador no esta completamente convergido.
- La deriva medida (+3.25% de perdida en sprites sin el nombre) indica un cierto olvido de las capacidades del modelo base, aunque el autor la califica como medida de deriva y no de parecido.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Es un adaptador especifico de un personaje y un estilo (pixel art 32×32); no es un modelo generalista de generacion de imagenes.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-nico-robin-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
