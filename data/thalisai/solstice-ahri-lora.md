# ThalisAI/solstice-ahri-lora

## Resumen

Solstice Ahri LoRA es un adaptador LoRA de bajo rango diseñado para el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de generacion de imagenes texto-a-imagen de 62 millones de parametros especializado en pixel art. El adaptador permite generar sprites y retratos en pixel art de 32x32 del personaje Ahri (de League of Legends) en seis atuendos distintos, con proporciones de juego o de pelicula.

El LoRA se entrena sobre 259 sprites sinteticos generados con Krea 2, incluyendo 80 retratos, con rango y alpha de 16 en capas de atencion y MLP, y un 50% de preservacion previa. Funciona tanto con el modo Regular como con el modo Turbo del modelo base, y se distribuye en formato safetensors (fp32 y bf16).

Su relevancia radica en que demuestra un flujo de trabajo completo de personalizacion de personajes sobre un modelo generativo pequeno (62M), con pesos de solo 0.0 GB en el repositorio, lo que facilita su despliegue en entornos con recursos limitados y su integracion en pipelines de generacion de assets para videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image Solstice 62M |
| Parametros totales | No disponible (el LoRA usa rango y alpha de 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (ficheros ahri.safetensors y ahri.bf16.safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion texto-a-imagen especializado en pixel art de 32x32. El entrenamiento se realizo durante 2.000 pasos completos sobre 297 sprites sinteticos generados con Krea 2, de los cuales 259 se usaron para entrenamiento (incluyendo 80 retratos) y 38 quedaron reservados para validacion. Se aplico un 50% de preservacion previa para reducir el olvido de las capacidades originales del modelo base.

La perdida de validacion descendio de 0.2214 a 0.1242 durante el entrenamiento. En 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +4.17% respecto al modelo base, lo que mide la deriva del modelo pero no la fidelidad al personaje. El adaptador funciona con los modos Regular y Turbo del modelo base, y se recomienda una fuerza de 1.0 con el token "Ahri" al inicio del prompt.

## Capacidades

- Generacion de sprites pixel art de 32x32 del personaje Ahri en seis atuendos predefinidos (vestido wrap rojo y blanco, chaqueta K/DA, kimono Spirit Blossom, chaqueta arcade, bikini rojo y blanco, y top negro de encaje).
- Generacion de retratos (head-and-shoulders) y cuerpos completos en vistas frontal, trasera y tres cuartos.
- Control de proporciones mediante tokens de prompt: "game proportions" (cabeza mas grande, cuerpo mas corto) y "film proportions" (figura mas alta).
- Compatibilidad con el nodo LoRA de Pixel Art Nodes para ComfyUI.
- Ejecucion mediante el script generate.py del modelo base, que anade automaticamente el prefijo de pixel art.
- No dispone de capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, al ser un modelo de generacion de imagenes.

## Casos de uso

- Generacion de assets para videojuegos indie: el LoRA produce sprites de 32x32 listos para usar en juegos 2D, con seis variantes de vestuario y control de proporciones, lo que acelera la creacion de hojas de personajes.
- Creacion de retratos para dialogos: el adaptador genera retratos head-and-shoulders en vistas frontal y tres cuartos, adecuados para cajas de dialogo en juegos de rol o visual novels.
- Prototipado rapido de personajes: al ejecutarse sobre un modelo base de solo 62M de parametros, permite iterar rapidamente en diseno de personajes sin necesidad de GPUs de gama alta.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, se puede incorporar la generacion de sprites en flujos de trabajo automatizados de produccion de assets.
- Generacion de variaciones de vestuario: los seis atuendos definidos en el prompt permiten crear conjuntos consistentes de sprites para un mismo personaje sin reentrenar.
- Experimentacion con preservacion previa: el 50% de preservacion previa y la deriva medida (+4.17%) lo convierten en un caso de estudio para investigar el olvido catastrofico en LoRAs de modelos pequenos.
- Demostracion de personalizacion de modelos pequenos: sirve como ejemplo reproducible de entrenamiento de LoRA sobre modelos de 62M para investigadores que exploran la eficiencia de adaptadores de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son la perdida de validacion (0.2214 a 0.1242) y la deriva del +4.17% en 256 sprites sin el nombre del personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un LoRA sobre un modelo base de 62M de parametros, el requisito es el del modelo base, que es muy bajo.
- GPU recomendadas: no disponible. Por el tamano del modelo base (62M), es probable que funcione en GPUs consumer, pero no se especifican modelos concretos.
- Cabe en GPU consumer: no confirmado en la informacion disponible, aunque el tamano del modelo base sugiere que si.
- Opciones de despliegue: script generate.py del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El personaje Ahri pertenece a Riot Games (League of Legends). El repositorio no esta afiliado ni respaldado por Riot Games, y la licencia Apache 2.0 de los pesos del adaptador no otorga derechos sobre el personaje, nombre o imagen subyacente.
- El uso comercial debe revisarse con cuidado, ya que la licencia no cubre los derechos del personaje.
- Todos los sprites de entrenamiento son sinteticos, generados con Krea 2; no se incluyen fotogramas de juego ni imagenes con derechos de autor.
- La deriva medida del +4.17% en sprites sin el nombre indica que el adaptador puede afectar ligeramente a prompts no relacionados.
- El LoRA esta disenado para un unico personaje y seis atuendos; no generaliza a otros personajes ni vestuarios fuera de los definidos.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma.
- Las licencias de Krea 2 y del pixel-art LoRA se aplican por separado a esas herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-ahri-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=ahri
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Pixel-art LoRA de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
