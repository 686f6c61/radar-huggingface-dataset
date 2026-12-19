# ThalisAI/solstice-pyramid-head-lora

## Resumen

Solstice Pyramid Head LoRA es un adaptador LoRA de bajo rango para generacion de imagenes de pixel art, desarrollado por ThalisAI sobre el modelo base ThalisAI/solstice-62m-pixel-art. Su proposito es incorporar el personaje Pyramid Head (de *Silent Hill 2*) al repertorio de sprites y retratos de 32x32 pixeles que genera el modelo base, con tres variantes de vestuario y dos proporciones corporales (juego y pelicula).

El adaptador se publica en formato safetensors (FP32 y BF16) con rango y alpha 16, aplicado a las capas de atencion y MLP, y fue entrenado con 97 sprites sinteticos generados con Krea 2 (de 113 totales, con 16 reservados para validacion). La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de LoRA de personaje sobre un modelo de difusion pequeno (62M parametros); por otro, advierte de las implicaciones legales de usar un personaje con derechos de autor en un adaptador de pesos abiertos.

La licencia Apache 2.0 cubre unicamente los pesos del adaptador, no los derechos sobre el personaje, el nombre ni la imagen de Pyramid Head.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible (el adaptador es un LoRA de rango 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | FP32 y BF16 (pesos del adaptador); cuantizaciones del base no disponibles |
| Idiomas soportados | No disponibles (prompts en ingles en la model card) |
| Licencia | Apache 2.0 (solo pesos del adaptador; no cubre derechos del personaje) |
| Formato de pesos | safetensors (`pyramid-head.safetensors` en FP32, `pyramid-head.bf16.safetensors` en BF16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion text-to-image orientado a pixel art de 32x32. El entrenamiento se realizo sobre 97 sprites sinteticos (incluyendo 35 retratos) generados con Krea 2, con 16 sprites adicionales reservados para validacion. Se aplico un 50% de preservacion del prior (prior preservation) para reducir el olvido de las capacidades del modelo base.

El checkpoint seleccionado corresponde al paso 1.500 de 2.000. La perdida de validacion descendio de 0,1239 a 0,0793. La perdida no activada (untriggered) sobre 256 sprites ordinarios cambio un +3,13% respecto al base, metrica que el autor describe como medida de deriva y no como puntuacion de parecido. El adaptador esta dirigido a la variante `d62-1211` del base y se recomienda usarlo con el sampler Regular a fuerza 1.0, con el token `Pyramid Head` al inicio del prompt.

## Capacidades

- Generacion de sprites y retratos de 32x32 pixeles del personaje Pyramid Head.
- Tres variantes de vestuario controlables por prompt: delantal de carnicero blanco roto sobre camisa clara, mono de mecanico carbon y chaqueta de trabajo oliva.
- Dos proporciones corporales seleccionables: `game proportions` (mas robusto) y `film proportions` (mas alto); sin modificador genera retratos.
- Vistas frontales y traseras mediante control textual en el prompt.
- Compatibilidad con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- Soporte de Turbo y Regular como samplers en la familia base (segun la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo text-to-image).
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Generacion de hojas de sprites para videojuegos: el adaptador produce sprites de 32x32 con vistas frontales y traseras y tres vestuarios, listos para integrar en un sprite sheet de un juego de terror o survival horror.
- Prototipado rapido de personajes en pixel art: un disenador puede iterar sobre proporciones (`game` vs `film`) y vestuario cambiando el prompt sin reentrenar, gracias a la fuerza 1.0 del LoRA.
- Creacion de retratos de personaje para dialogos o fichas de juego: el adaptador incluye 35 retratos en el conjunto de entrenamiento, lo que permite generar bustos coherentes con el estilo del base.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion de sprites con otros nodos de postprocesado o atlas de texturas.
- Generacion por lotes con semillas fijas: el script `generate.py` acepta `--seed` y `--lora`, lo que facilita la reproducibilidad en pipelines de CI o generacion masiva de assets.
- Experimentacion academica con LoRA de personaje sobre modelos pequenos: el caso documenta el efecto de prior preservation (50%) y la deriva medida (+3,13% en sprites no activados) sobre un base de 62M, util como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de 0,1239 a 0,0793 y un cambio del +3,13% en la perdida no activada sobre 256 sprites ordinarios respecto al base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 62M parametros, la huella es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer con soporte para PyTorch (RTX 3060, RTX 4090, etc.); el modelo base de 62M no requiere GPUs de datacenter.
- Cabe en consumer GPU: si, previsiblemente en practicamente cualquier GPU moderna; no se especifican minimos en la model card.
- Opciones de despliegue: script `generate.py` del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Pyramid Head LoRA (este) | LoRA rango 16 sobre base 62M | No aplica (text-to-image) | Validacion 0,0793; deriva +3,13% | Apache 2.0 (pesos); personaje no cubierto | Hugging Face, 0 descargas |
| Solstice 62M pixel art (base) | 62M | No aplica | Referencia del adaptador | No disponible en la info | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Otros LoRA de personaje sobre modelos de difusion | No disponible | No aplica | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el conjunto de entrenamiento son 97 sprites sinteticos generados con Krea 2, lo que puede introducir sesgos del generador sintetico.
- Riesgo de alucinacion: al ser un modelo text-to-image, puede generar detalles inconsistentes del personaje (por ejemplo, retratos traseros que se leen como angulados, segun la model card).
- Limitaciones de contexto o idioma: no aplica contexto; los prompts de la model card estan en ingles y no se documentan otros idiomas.
- Restricciones de licencia: Apache 2.0 cubre solo los pesos del adaptador; no otorga derechos sobre Pyramid Head, su nombre ni su imagen, personaje de *Silent Hill 2*. El proyecto no esta afiliado ni respaldado por los titulares de derechos.
- Caveat para produccion: el adaptador esta dirigido a la variante `d62-1211` del base y se recomienda fuerza 1.0 con el sampler Regular; el uso con otras variantes o samplers puede degradar el resultado.
- El checkpoint seleccionado es el paso 1.500 de 2.000, no el final del entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-pyramid-head-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
