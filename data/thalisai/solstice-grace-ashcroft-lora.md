# ThalisAI/solstice-grace-ashcroft-lora

## Resumen

Solstice Grace Ashcroft LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, desarrollado por ThalisAI sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusion de 62 millones de parametros especializado en sprites y retratos de 32x32 pixeles. El adaptador permite generar de forma consistente al personaje Grace Ashcroft (procedente de la saga Resident Evil de Capcom) en varias vistas, poses y seis conjuntos de ropa distintos.

El LoRA se entrena con rango y alpha 16 sobre capas de atencion y MLP, con un 50% de preservacion previa (prior preservation) para reducir el desplazamiento del modelo base en prompts no relacionados. Funciona tanto con el modo Regular como con Turbo del modelo base, y se distribuye en formato safetensors en fp32 y bf16. Su relevancia practica reside en que demuestra un flujo de personalizacion de personajes sobre un modelo de difusion pequeno, entrenado con datos sinteticos y desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image ThalisAI/solstice-62m-pixel-art |
| Parametros totales | No disponible (adaptador LoRA; rango 16, alpha 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion para pixel art de 32x32. El entrenamiento se realizo con sprites sinteticos generados con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores de personaje de la comunidad para Krea 2, con un conjunto de validacion reservado. Se aplico un 50% de preservacion previa para limitar el olvido de conceptos del modelo base.

El entrenamiento se detuvo en el paso 750 de 2.000. La perdida de validacion bajo de 0,1283 a 0,0849. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3,00% respecto al modelo base, una medida de deriva y no de fidelidad al personaje. No se especifica el numero de tokens ni la composicion exacta del dataset.

## Capacidades

- Generacion text-to-image de sprites y retratos en pixel art de 32x32.
- Personalizacion consistente del personaje Grace Ashcroft mediante la palabra clave `Grace Ashcroft` al inicio del prompt.
- Seis conjuntos de ropa predefinidos: blazer negro con camisa blanca y gafas; blusa blanca de hombros descubiertos con falda negra; jersey crema con vaqueros; trenca beige sobre traje negro; vestido de coctel negro con tacones rojos; top rojo con pantalones negros.
- Control de proporciones mediante las etiquetas `game proportions` (cabeza mas grande, cuerpo mas corto) y `film proportions` (figura mas alta); sin etiqueta se generan retratos.
- Vistas y poses: cuerpo completo, plano medio (head-and-shoulders), vista frontal, lateral y tres cuartos.
- Compatible con los modos Regular (normal) y Turbo del modelo base.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.

## Casos de uso

- Creacion de hojas de sprites para videojuegos: el LoRA permite generar al personaje en varias vistas y poses con consistencia, usando `game proportions` para ajustar la proporcion de sprite de juego.
- Retratos de personaje para dialogos o menus: con prompts de plano medio y vista tres cuartos se obtienen retratos de 32x32 coherentes con el resto del set.
- Variantes de vestuario para narrativa o moda del juego: los seis conjuntos de ropa documentados permiten generar al personaje en contextos distintos sin reentrenar.
- Prototipado rapido de assets en pipelines de arte independiente: al ser un modelo de 62M con adaptador ligero, se puede ejecutar en GPUs de consumo para iterar sobre disenos.
- Integracion en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador en flujos de generacion de pixel art existentes.
- Exploracion de prompts y embeddings: los atlas de LoRA y de embeddings de Solstice permiten inspeccionar el comportamiento del adaptador antes de integrarlo.
- Generacion de material de referencia para artistas: sirve como base visual para bocetos de personaje antes de producir arte final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de entrenamiento: perdida de validacion de 0,1283 a 0,0849 en el paso 750 de 2.000, y un incremento de perdida del +3,00% sobre 256 sprites sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo base de 62M de parametros con adaptador LoRA, la huella es reducida y cabe en GPUs de consumo.
- GPU recomendadas: no se especifican; cualquier GPU consumer con suficiente VRAM para el modelo base de 62M deberia ser suficiente.
- Cabe en GPU consumer: si, segun el tamano del modelo base (62M de parametros).
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Grace Ashcroft LoRA (este) | LoRA sobre difusion text-to-image | Adaptador rango 16 sobre base de 62M | No disponible | Apache 2.0 (adaptador) | Hugging Face |
| Solstice 62M pixel art (base) | Difusion text-to-image | 62M | No disponible | No disponible en la informacion | Hugging Face |
| Krea 2 Pixel Art LoRAs | LoRA de pixel art para Krea 2 | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento se detuvo en el paso 750 de 2.000, por lo que el adaptador no esta completamente entrenado.
- La linterna del personaje es pequena y a veces dificil de ver en las generaciones.
- Los prompts de personaje sentado a veces producen figuras de pie.
- La preservacion previa del 50% reduce pero no elimina la deriva sobre prompts no relacionados (+3,00% de perdida en sprites sin el nombre).
- Grace Ashcroft es un personaje de Resident Evil propiedad de Capcom; el repositorio no esta afiliado ni respaldado por Capcom, y la licencia Apache 2.0 sobre los pesos del adaptador no otorga derechos sobre el personaje, el nombre ni la imagen.
- El uso comercial requiere revisar las condiciones aplicables, incluidos los avisos de licencia de Krea 2 y del LoRA de pixel art, que se aplican por separado.
- No se incluyen frames de juego, fotogramas de pelicula ni imagenes fuente en el repositorio.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura de idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-grace-ashcroft-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=grace-ashcroft
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
