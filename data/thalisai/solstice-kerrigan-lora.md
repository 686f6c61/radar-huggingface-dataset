# ThalisAI/solstice-kerrigan-lora

## Resumen

Solstice Kerrigan LoRA (v2) es un adaptador LoRA de bajo rango para generación de sprites y retratos en pixel art de 32×32 del personaje Sarah Kerrigan (StarCraft) sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusion de texto a imagen de 62 millones de parametros. Lo desarrolla ThalisAI y resuelve el problema de fijar la identidad visual de un personaje concreto con cinco conjuntos de ropa distinguibles (armadura zerg de Reina de Espadas, traje Ghost, chaqueta militar terran, mono de cuero negro y conjunto con placas de caparazon) manteniendo coherencia entre vistas de cuerpo completo, vistas traseras y retratos.

Es relevante ahora porque demuestra un flujo de entrenamiento reproducible con datos 100 % sinteticos (256 sprites generados con Krea 2, 224 de entrenamiento y 32 retenidos) y publica la configuracion completa, lo que permite evaluar el sobreajuste y la deriva del adaptador con metricas concretas. El modelo es muy pequeno y cabe en cualquier GPU de consumo, por lo que resulta util para pipelines de videojuegos retro, prototipado de assets y estudios sobre personalizacion de modelos de difusion de baja escala.

La versión v2 renombra los ficheros internos a `sarah-kerrigan` y añade vistas traseras y comparativas explicitas frente al modelo base, con instrucciones de prompting y semillas fijas para reproducir los resultados. Se distribuye bajo licencia Apache 2.0 en safetensors (fp32 y bf16) y funciona tanto con el modo Regular como con el modo Turbo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Solstice 62M |
| Parametros totales | no disponible (rango y alpha = 16 en capas de atencion y MLP; el modelo base tiene 62M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; no se especifica longitud de prompt maxima) |
| Tipos de cuantizacion | fp32 y bf16 (ficheros `sarah-kerrigan.safetensors` y `sarah-kerrigan.bf16.safetensors`) |
| Idiomas soportados | no disponible (prompts en ingles en toda la documentacion) |
| Licencia | Apache 2.0 (los pesos del adaptador; el personaje pertenece a Blizzard Entertainment) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion de 62 millones de parametros especializado en pixel art de 32×32. El entrenamiento empleo 256 sprites sinteticos generados con Krea 2: 224 usados para entrenar (70 de ellos retratos) y 32 reservados para validacion. Se aplico un 50 % de preservacion del prior para reducir la deriva sobre prompts ajenos al personaje. La configuracion completa esta publicada en `train-config.json`.

El entrenamiento se detuvo en el paso 1750 de 2000, con una perdida de validacion que bajo de 0.1189 a 0.0815. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3.78 % respecto al modelo base; el autor aclara explicitamente que esta cifra mide deriva y no parecido. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal, ni datos sobre RLHF o DPO, que no aplican a este tipo de adaptador.

## Capacidades

- Generacion de sprites en pixel art de 32×32 y retratos del personaje Sarah Kerrigan en cinco conjuntos de ropa distintos.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto), `film proportions` (figura mas alta) o ninguna de las dos para retratos.
- Soporte de vistas de cuerpo completo, retratos de cabeza y hombros, vistas frontales, tres cuartos y traseras.
- Compatibilidad con los modos Regular y Turbo del modelo base Solstice 62M.
- Funcionamiento con fuerza de LoRA (strength) ajustable; el autor recomienda partir de 1.0.
- Prompting en ingles con el nombre `Sarah Kerrigan` al inicio del prompt como palabra de activacion.
- No dispone de tool calling, razonamiento multi-paso, soporte de agentes ni capacidades multilingues documentadas; es exclusivamente texto-a-imagen.

## Casos de uso

- Generacion de assets para videojuegos retro: producir hojas de sprites coherentes de un personaje en 32×32 con cinco variantes de vestuario para Prototipos de RTS o RPG de estilo 16 bits, gracias a que el LoRA mantiene la identidad a traves de outfits y vistas.
- Prototipado de retratos para dialogos: generar retratos de cabeza y hombros en vista tres cuartos con proporciones consistentes para cajas de dialogo, usando los prompts de retrato documentados en la tabla de outfits.
- Pruebas de concepto de personajes licenciados o inspirados: evaluar como se comporta un modelo de 62M con un personaje conocido antes de invertir en modelos mayores, con coste de computo minimo.
- Investigacion sobre personalizacion de modelos de difusion pequenos: reproducir el entrenamiento (224 sprites, rango 16, 50 % de preservacion) y medir la deriva con la metrica del +3.78 % publicada.
- Integracion en ComfyUI para estudios de arte pixelado: usar el nodo LoRA de Pixel Art Nodes con el adaptador bf16 y comparar resultados con el modelo base mediante semillas fijas.
- Generacion de comparativas visuales para documentacion o catalogos: aprovechar las vistas traseras y las hojas comparativas incluidas para montar fichas de personaje con varias poses sin reentrenar.
- Validacion de pipelines de inferencia en GPU de consumo: servir el modelo base con el adaptador en entornos locales para medir latencia y throughput en un caso de 62M parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica publicada es la perdida de validacion del entrenamiento (0.1189 → 0.0815) y la variacion de perdida del +3.78 % sobre 256 sprites sin el nombre del personaje respecto al modelo base, que el autor indica que mide deriva y no parecido.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 62 millones de parametros (unos 124 MB en fp32 y unos 62 MB en bf16 solo para los pesos); el adaptador LoRA anade una fraccion pequena, por lo que la VRAM total dependera sobre todo del backend de difusion y de la resolucion de 32×32, no disponible como cifra concreta.
- GPU recomendadas: cualquier GPU moderna; cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, dado el tamano de 62M.
- Cabe en CPU: no se documenta, pero por tamano es viable en inferencia local con PyTorch en CPU, aunque la velocidad no esta medida.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y el nodo LoRA de Pixel Art Nodes para ComfyUI (`github.com/thalismind/comfyui-pixel-art-nodes`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Formatos de carga: cargar un solo fichero, `sarah-kerrigan.safetensors` (fp32) o `sarah-kerrigan.bf16.safetensors` (bf16, la mitad de tamano).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Kerrigan LoRA (v2) | LoRA rango 16 sobre base de 62M | Sprites 32×32 y retratos | Personalizacion de personaje | Apache 2.0 (pesos) | Hugging Face, 0 descargas |
| Solstice 62M pixel art (base) | 62M | Sprites 32×32 | Texto a pixel art generico | no disponible | Hugging Face, mismo autor |
| Krea-2 Pixel Art LoRAs | no disponible | no disponible | LoRA de pixel art para Krea 2 | no disponible | Hugging Face, mismo autor |
| Krea 2 | no disponible | no disponible | Generacion de imagenes usada para datos sinteticos | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no se han encontrado alternativas directas de LoRA de personajes sobre modelos de difusion de 62M en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el conjunto de datos es 100 % sintetico con 224 sprites, por lo que la cobertura de poses y expresiones es limitada.
- Riesgo de alucinacion: como modelo de difusion texto-a-imagen, puede producir anatomia o armaduras inconsistentes, especialmente en vistas traseras o en outfits menos representados (64 de 224 sprites no son retratos).
- Limitaciones de contexto e idioma: toda la documentacion y los prompts estan en ingles; no se declaran idiomas soportados. La salida es 32×32, adecuada solo para pixel art de baja resolucion.
- Restricciones de licencia: la licencia Apache 2.0 se aplica solo a los pesos del adaptador; Sarah Kerrigan es un personaje de StarCraft propiedad de Blizzard Entertainment y el repositorio no esta afiliado ni respaldado por Blizzard. La licencia no otorga derechos sobre el personaje, el nombre ni la imagen. Es especialmente relevante para uso comercial.
- Uso en produccion: el autor no recomienda el adaptador como sustituto de assets oficiales; los ficheros v2 renombrados a `sarah-kerrigan` obligan a reseleccionar el adaptador en flujos existentes.
- Dependencias: las licencias de Krea 2 y del pixel-art LoRA de Krea 2 se aplican por separado a esas herramientas; no se uso ningun adaptador de personaje de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-kerrigan-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Pixel-art LoRAs de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Prompts de ejemplo: `prompts.txt` (en el repositorio)
- Configuracion de entrenamiento: `train-config.json` (en el repositorio)
