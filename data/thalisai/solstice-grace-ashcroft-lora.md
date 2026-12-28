# ThalisAI/solstice-grace-ashcroft-lora

## Resumen

Solstice Grace Ashcroft LoRA es un adaptador LoRA de generacion de imagenes texto-a-imagen desarrollado por ThalisAI, disenado para funcionar sobre el modelo base ThalisAI/solstice-62m-pixel-art. El adaptador especializa al modelo base en la generacion de sprites y retratos en pixel art de 32x32 del personaje Grace Ashcroft, con seis conjuntos de vestuario predefinidos y control de proporciones (game proportions, film proportions o ninguna para retratos).

El modelo resuelve el problema de la consistencia de personaje en generacion de pixel art: permite obtener representaciones coherentes de un personaje concreto a partir de prompts en texto, manteniendo el estilo del modelo base. Se distribuye como safetensors en fp32 y bf16, es compatible tanto con el modo Regular como con Turbo del modelo base y se integra con el nodo LoRA de Pixel Art Nodes para ComfyUI.

El adaptador se publico en diciembre de 2026 (version 1.0, entrenada sobre el checkpoint d62-1224) bajo licencia Apache 2.0, aunque los derechos sobre el personaje subyacente pertenecen a Capcom y la licencia no los cubre. Es relevante para desarrolladores que necesitan pipelines de generacion de sprites coherentes para juegos 2D sin reentrenar modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango sobre modelo base text-to-image Solstice 62M) |
| Parametros totales | No disponible (LoRA entrenada con rango 16 y reducida a rango 6) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; distribucion en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador) |
| Formato de pesos | safetensors (`grace-ashcroft.safetensors` en fp32 y `grace-ashcroft.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es una LoRA aplicada sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo text-to-image de 62 millones de parametros orientado a pixel art. La LoRA se entreno inicialmente con rango y alpha 16 sobre las capas de atencion y MLP, con un 50% de prior preservation (sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje). La optimizacion uso AdamW a 2e-4, con 100 pasos de warmup seguidos de tasa constante, batch 16 y mirroring activado. Posteriormente se redujo a rango 6 mediante el comando `reduce` del trainer de publicacion.

El conjunto de entrenamiento consistio en sprites sinteticos generados con Krea 2, con cuerpo completo y retratos, reservando aproximadamente un octavo para validacion. El entrenamiento se detuvo en el paso 5000 de 5000. La perdida de validacion paso de 0.1188 a 0.0739 (minimo de 0.0712 en el paso 3250). Sobre 156 sprites ordinarios retenidos generados por el modelo base 1.0, sin el nombre del personaje, la perdida cambio un +0.6% respecto al base, lo que mide la deriva y no el parecido del personaje. Existe tambien una version beta (d62-1211) en el paso 750 de 2000.

## Capacidades

- Generacion de sprites pixel art de 32x32 con cuerpo completo, vistas frontales y laterales, y poses (de pie, sentado).
- Generacion de retratos de busto y hombros con vistas de tres cuartos.
- Control de proporciones mediante las etiquetas `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o sin etiqueta para retratos.
- Seis conjuntos de vestuario predefinidos: blazer negro con camisa blanca y gafas; blusa blanca de hombros descubiertos y falda negra; jersey crema y vaqueros; trenca beige sobre traje negro; vestido de coctel negro y tacones rojos; top rojo y pantalones negros.
- Consistencia de personaje mediante el trigger `Grace Ashcroft` al inicio del prompt.
- Compatibilidad con los modos Regular y Turbo del modelo base, con fuerza de LoRA recomendada de 1.0.
- Accesorios condicionados al prompt: las gafas aparecen solo si se nombran; la linterna aparece en ambos seeds.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.

## Casos de uso

- Generacion de sprites de personaje para juegos 2D: permite producir hojas de sprites coherentes del mismo personaje en varias poses y vistas, lo que acelera la produccion de assets sin modelado manual.
- Creacion de retratos de dialogo: la etiqueta de retrato de busto y hombros con vista de tres cuartos sirve para generar avatares de personajes para cuadros de dialogo.
- Prototipado rapido de personajes con multiples vestuarios: los seis outfits predefinidos permiten generar variantes del mismo personaje para distintas escenas o estados de la historia.
- Exploracion de diseno visual: el Atlas de LoRA de Solstice permite previsualizar pesos y el Atlas de Embeddings permite explorar las representaciones del prompt sin ejecucion local.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion con otros nodos de postproceso para flujos automaticos de assets.
- Investigacion sobre adaptacion de bajo rango en modelos de imagen pequenos: el repositorio documenta configuracion de entrenamiento, metricas de deriva (prior preservation) y comparativas con el modelo base, utiles como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las metricas de entrenamiento y deriva: perdida de validacion de 0.1188 a 0.0739 (minimo 0.0712 en el paso 3250) y un cambio de +0.6% en la perdida sobre 156 sprites ordinarios retenidos sin el nombre del personaje, frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62 millones de parametros y el adaptador se ofrece en fp32 y bf16 (bf16 con la mitad de tamano), por lo que la huella es pequena.
- GPU recomendadas: no disponible en la informacion proporcionada. Dado el tamano del modelo base (62M), es probable que quepa en GPUs de consumo, aunque no se confirma en la documentacion.
- Opciones de despliegue: el script `generate.py` del modelo base (con el flag `--lora`) y el nodo LoRA de Pixel Art Nodes para ComfyUI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-grace-ashcroft-lora | LoRA rango 6 sobre base de 62M | No aplica | Sin benchmarks publicados | Apache 2.0 (pesos del adaptador) | Hugging Face |
| ThalisAI/solstice-62m-pixel-art (base) | 62M | No aplica | Sin benchmarks publicados | No disponible | Hugging Face |
| ThalisAI/Krea-2-Pixel-Art-LoRAs | No disponible | No aplica | Sin benchmarks publicados | No disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros adaptadores de personaje de la misma categoria.

## Limitaciones y advertencias

- Derechos de propiedad intelectual: Grace Ashcroft es un personaje de Resident Evil propiedad de Capcom. El repositorio no esta afiliado ni respaldado por Capcom, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, el nombre ni la imagen subyacentes.
- Restricciones para uso comercial: hay que revisar las normas aplicables, especialmente en uso comercial; las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas.
- Deriva sobre prompts no relacionados: aunque la metrica de deriva es baja (+0.6% en perdida), no mide el parecido del personaje; conviene comparar la fila del base con la del adaptador en prompts no relacionados.
- Dependencia del trigger: el nombre `Grace Ashcroft` debe ir primero en el prompt para activar el personaje.
- Accesorios condicionados: las gafas solo aparecen si se nombran en el prompt.
- Resolucion fija de los sprites: 32x32, con proporciones y vistas limitadas a las documentadas.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Modelo base pequeno (62M): la calidad y el detalle estan acotados por las capacidades del base ThalisAI/solstice-62m-pixel-art.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-grace-ashcroft-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Atlas de LoRA de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=grace-ashcroft
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
