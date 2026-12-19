# ThalisAI/solstice-mavis-dracula-lora

## Resumen

Solstice Mavis Dracula LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, desarrollado por ThalisAI sobre el modelo base Solstice 62M Pixel Art. Su funcion es incorporar el personaje Mavis Dracula (de la franquicia Hotel Transylvania) al modelo base, permitiendo generar sprites de 32x32 y retratos con varias vestimentas y poses mediante indicaciones textuales.

El adaptador se distribuye en formato safetensors en dos variantes (fp32 y bf16) y funciona tanto con el modo Regular como con el modo Turbo del modelo base. Se trata de un modelo de 62 millones de parametros en su base, orientado a la generacion rapida de sprites para videojuegos y proyectos de pixel art, con licencia Apache 2.0 aplicada unicamente a los pesos del adaptador.

Su relevancia radica en que demuestra un flujo de trabajo de personalizacion de modelos pequenos de difusion para pixel art mediante LoRA, con documentacion de entrenamiento (paso 750 de 2000, perdida de validacion de 0.1195 a 0.0688) y una deriva medida del +3.07% en sprites no relacionados, lo que permite evaluar el equilibrio entre fidelidad al personaje y preservacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion Solstice 62M Pixel Art |
| Parametros totales | No disponible (modelo base de 62M; parametros del adaptador no especificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 (variantes de pesos del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo pesos del adaptador) |
| Formato de pesos | safetensors (`mavis-dracula.safetensors`, `mavis-dracula.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M Pixel Art. El entrenamiento se realizo con sprites sinteticos generados con Krea 2, tanto de cuerpo completo como retratos, con un conjunto de validacion reservado. Se aplico un 50% de preservacion previa (prior preservation) para reducir la deriva sobre el modelo base.

El entrenamiento se detuvo en el paso 750 de 2000. La perdida de validacion descendio de 0.1195 a 0.0688. En 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3.07% respecto al modelo base, metrica que el autor indica que mide deriva y no parecido. No se especifica el numero total de tokens ni la composicion exacta del dataset. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de imagenes text-to-image de pixel art a 32x32 (sprites y retratos).
- Personalizacion de personaje: Mavis Dracula con multiples vestimentas (seis outfits documentados: vestido de cuello alto negro, vestido gótico largo, jersey morado con vaqueros, abrigo rojo de viaje, chaqueta roja con alas de murcielago y vestido de gala morado).
- Control de proporciones mediante indicaciones: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Control de vistas y poses: vista frontal, lateral, tres cuartos, cuerpo completo, de pie, retrato de cabeza y hombros.
- Compatibilidad con los modos Regular y Turbo del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo text-to-image).

## Casos de uso

- Generacion de sprites para videojuegos indie: el adaptador produce sprites de 32x32 con proporciones de juego (`game proportions`) listos para integrar en hojas de sprites de un juego 2D, con poses y vistas controlables por indicacion.
- Creacion de retratos de personaje para dialogos: mediante indicaciones de retrato de cabeza y hombros con vista tres cuartos, se generan avatares consistentes para cajas de dialogo o menus de personaje.
- Prototipado rapido de variantes de vestuario: las seis vestimentas documentadas permiten generar conjuntos de sprites alternativos para un mismo personaje sin reentrenar, comparando variantes como el vestido negro y el vestido de gala morado.
- Ilustracion de contenido fan no comercial: al ser un adaptador ligero sobre un modelo de 62M, permite generar arte de fan de Mavis Dracula en pixel art para proyectos personales, siempre respetando los derechos del personaje.
- Pruebas de personalizacion de modelos pequenos: investigadores pueden usar este LoRA como caso de estudio de entrenamiento con preservacion previa y medir la deriva (+3.07%) frente al modelo base en prompts no relacionados.
- Integracion en flujos de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, se puede encadenar la generacion de sprites dentro de un pipeline de ComfyUI para produccion automatizada de assets.
- Evaluacion de prompts y semillas: la documentacion incluye prompts exactos y comparativas con dos semillas por columna, util para calibrar la fuerza del LoRA (valor inicial recomendado 1.0) antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento: perdida de validacion de 0.1195 a 0.0688 en el paso 750 de 2000, y un cambio de perdida de +3.07% en 256 sprites ordinarios sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador sobre un modelo base de 62M de parametros, el consumo depende principalmente del modelo base y del sampler.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 62M es de tamano reducido, pero no se especifican requisitos concretos.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, o el script `generate.py` del repositorio del modelo base con el parametro `--lora`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personaje para pixel art sobre modelos de difusion pequenos).

## Limitaciones y advertencias

- El murcielago pequeno puede fusionarse con la mano en algunas generaciones.
- Las indicaciones de postura sentada a veces producen figuras de pie.
- El adaptador se entreno solo hasta el paso 750 de 2000, por lo que puede no haber alcanzado su maximo rendimiento.
- La licencia Apache 2.0 cubre unicamente los pesos del adaptador; no otorga derechos sobre el personaje Mavis Dracula, que pertenece a Sony Pictures Animation, ni sobre el nombre o la imagen del personaje.
- El repositorio no esta afiliado ni respaldado por Sony Pictures Animation; el uso comercial requiere revisar las normas aplicables al personaje.
- Las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas.
- No se incluyen imagenes fuente (fotogramas de pelicula, capturas de juego) en el repositorio; todo el entrenamiento uso imagenes sinteticas.
- No hay datos sobre sesgos, riesgo de alucinacion ni limitaciones de idioma, ya que es un modelo text-to-image sin capacidades linguisticas documentadas.
- El tamano del repositorio es de 0.0 GB y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-mavis-dracula-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=mavis-dracula
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
