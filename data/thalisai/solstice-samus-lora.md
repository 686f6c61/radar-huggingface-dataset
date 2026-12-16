# ThalisAI/solstice-samus-lora

## Resumen

Solstice Samus LoRA es un adaptador LoRA de bajo rango (rank 16) desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagenes pixel art Solstice 62M. Su funcion concreta es introducir el personaje Samus Aran de la saga Metroid como sprite de 32x32 pixeles, tanto con su Power Suit o Gravity Suit como con el Zero Suit, en la pose, vista y encuadre que se describa en el prompt.

El adaptador se entrena sobre 132 sprites sinteticos y se distribuye en formato safetensors (fp32 y bf16) con licencia Apache 2.0. Es relevante porque demuestra un caso de uso muy acotado de personalizacion de un modelo de difusion pequeno (62M de parametros) mediante LoRA: ensenar un concepto de personaje concreto con un dataset minimo y controles explicitos de proporciones (`game proportions` frente a `film proportions`) sin reentrenar el modelo base.

El repo ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta. La ficha se centra en el adaptador y en el modelo base al que acompana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Solstice 62M; rank 16 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no aplica ventana de contexto) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a la seccion "Sources and rights" |
| Formato de pesos | safetensors (`samus.safetensors` en fp32 y `samus.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 que se acopla a los pesos del modelo base Solstice 62M, release d62-1211 en su variante Regular. Segun la model card, el LoRA solo encaja con los pesos d62-1211; tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene bajar la fuerza si se sobrepasa. El entrenamiento se realizo sobre 132 sprites sinteticos de Samus Aran, con captions que describen traje, pose, encuadre y direccion.

La innovacion tecnica destacable no esta en el adaptador en si, sino en el diseno del dataset y de los prompts: dos palabras clave (`game proportions` y `film proportions`) controlan la proporcion del sprite de cuerpo entero (cabeza grande y cuerpo corto frente a figura esbelta con cabeza pequena), y los retratos de cabeza y hombros se entrenaron sin ninguna de esas palabras clave. Las descripciones de traje usadas en los captions (Power Suit, Gravity Suit, Zero Suit) actuan como vocabulario de control, aunque la model card indica que trajes no presentes en la tabla tambien funcionan.

## Capacidades

- Generacion de sprites pixel art de 32x32 de Samus Aran a partir de prompts de texto en ingles.
- Control de proporcion mediante las palabras clave `game proportions` y `film proportions` en sprites de cuerpo entero.
- Soporte de tres trajes descritos con vocabulario especifico: Power Suit (naranja y rojo), Gravity Suit (purpura con hombreras rojas) y Zero Suit (azul).
- Vistas frontales, tres cuartos, laterales y traseras, asi como encuadres de cuerpo entero y retratos de cabeza y hombros.
- Fuerza de LoRA recomendada de 1.0; la model card senala que en los modelos Turbo puede requerir valores menores.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de assets para videojuegos retro: el adaptador produce sprites de 32x32 de Samus Aran listos para usar como frames de personaje en prototipos o proyectos de pixel art, con control de vista y pose mediante el prompt.
- Creacion de hojas de personaje (character sheets): combinando `game proportions` y `film proportions` con vistas frontales, laterales y traseras se obtienen variantes consistentes del mismo personaje para documentacion de diseno.
- Ilustracion de fan art y contenido de comunidad: la model card incluye ejemplos de prompts para retratos y escenas, utiles para generar imagenes de Samus en trajes no vistos en entrenamiento (por ejemplo, un traje blanco y verde).
- Prototipado rapido de conceptos de personaje: al funcionar sobre un modelo base de 62M y poder ejecutarse en 1.0 a 1.4 GB de VRAM con el text encoder Prism 60M, es viable iterar prompts en equipos modestos.
- Automatizacion de pipelines de generacion de sprites en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros nodos de pixel art para producir lotes de imagenes con seeds fijas.
- Investigacion sobre personalizacion con LoRA en modelos pequenos: el caso de 132 sprites sinteticos y rank 16 sirve como referencia reproducible para estudiar cuantos ejemplos y que rango bastan para fijar un concepto de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1.0 y 1.4 GB de GPU si se usa el text encoder Prism 60M (`--text-encoder prism-60m`) en lugar del text encoder por defecto, que es gated.
- El modelo base tiene 62M de parametros y el LoRA es de rank 16, por lo que cabe con holgura en GPU de consumo.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Opciones de despliegue: script `generate.py` del repo de Solstice 62M y ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personaje para modelos de difusion pequenos de pixel art).

## Limitaciones y advertencias

- Las vistas traseras de los trajes blindados salen mirando al espectador: un prompt de vista trasera dibuja el frontal de la Power Suit, visor incluido.
- Las vistas laterales derivan hacia vistas de tres cuartos: un prompt lateral suele acabar girado parcialmente hacia el espectador.
- La direccion y la pose varian segun la seed, por lo que no hay control determinista de la orientacion.
- El LoRA solo encaja con los pesos d62-1211; en los modelos Turbo el efecto puede ser mas fuerte y conviene reducir la fuerza.
- Los prompts de ejemplo estan en ingles; no hay informacion sobre soporte de otros idiomas.
- Los derechos sobre el personaje Samus Aran no estan cubiertos por la licencia Apache 2.0 de los pesos: la model card remite a la seccion "Sources and rights" para el personaje.
- El repo no registra descargas ni likes, por lo que no hay evidencia de uso en produccion.
- Riesgo de alucinacion y sesgos: no hay datos especificos en la informacion disponible; al ser un modelo de difusion de 62M, la fidelidad de detalles finos depende del prompt y de la seed.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-samus-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
