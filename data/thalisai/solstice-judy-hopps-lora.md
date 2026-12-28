# ThalisAI/solstice-judy-hopps-lora

## Resumen

Solstice Judy Hopps LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes text-to-image especializado en el personaje Judy Hopps de Zootopia, en estilo pixel art de 32x32. Lo desarrolla ThalisAI y se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusion de 62 millones de parametros orientado a sprites y retratos pixel art.

El adaptador permite generar sprites de cuerpo completo y retratos del personaje con seis conjuntos de ropa distintos (uniforme de policia azul, mono naranja, camisa de cuadros rosa, impermeable amarillo, chaqueta deportiva verde y uniforme azul marino con botones dorados), en varias vistas y poses, con control de proporciones mediante prompts. Funciona tanto con el modo Regular como con Turbo del modelo base y se activa colocando el token "Judy Hopps" al principio del prompt.

Es relevante ahora porque demuestra un flujo de entrenamiento de LoRA muy economico y reproducible sobre un modelo de difusion pequeno (62M), con validacion cuantitativa del drift sobre prompts no relacionados (+0.0% de cambio de perdida en 156 sprites de validacion) y publicacion del config de entrenamiento completo. Su uso principal es la generacion de assets de videojuego en pixel art, aunque la licencia no cubre los derechos sobre el personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (Solstice 62M) |
| Parametros totales | Base de 62M; parametros del adaptador no disponibles (rango 8 tras reduccion desde 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | fp32 y bf16 en los pesos publicados del adaptador |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos) |
| Licencia | Apache 2.0 (solo pesos del adaptador) |
| Formato de pesos | safetensors (`judy-hopps.safetensors`, `judy-hopps.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base Solstice 62M, un modelo de difusion text-to-image de 62 millones de parametros especializado en pixel art de 32x32. El LoRA se aplica a las capas de atencion y MLP con rango y alpha 16 durante el entrenamiento, y luego se reduce a rango 8 mediante el comando `reduce` del trainer de publicacion.

Los datos de entrenamiento son sprites sinteticos generados con Krea 2, el pixel-art LoRA del mismo autor y adaptadores de personaje de la comunidad para Krea 2, con aproximadamente un 10% reservado para validacion. No se incluyen pesos de esos adaptadores en el repositorio. El entrenamiento usa preservacion previa del 50% (sprites ordinarios generados por el modelo base sin el nombre del personaje), AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y luego constante), batch de 16 y mirroring activado. Se ejecutaron 5.000 de 5.000 pasos; la perdida de validacion bajo de 0.1745 a 0.0731 (minimo de 0.0726 en el paso 4.000). Sobre 156 sprites de validacion no relacionados, la perdida cambio un +0.0% respecto al base, lo que indica ausencia de drift medible (metrica de drift, no de parecido). Existe tambien una version beta (d62-1211) entrenada 5.000 de 10.000 pasos.

## Capacidades

- Generacion text-to-image de sprites pixel art de 32x32 del personaje Judy Hopps, en cuerpo completo y retrato.
- Seis conjuntos de ropa controlables mediante texto en el prompt (uniforme azul, mono naranja, camisa de cuadros rosa, impermeable amarillo, chaqueta deportiva verde, uniforme azul marino con botones dorados).
- Control de proporciones: `game proportions` (cabeza grande, cuerpo corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Vistas y poses: frontal, lateral izquierdo, de espaldas, saludando, corriendo y sentado.
- Compatible con los modos Regular y Turbo del modelo base.
- Reproducibilidad por semilla (los ejemplos usan semillas 0 y 1).
- No soporta tool calling, agentes ni capacidades multilingues documentadas (es un modelo de imagen, no de texto).

## Casos de uso

- Generacion de sprites para videojuegos indie: producir hojas de personaje coherentes en 32x32 con distintas vistas (frontal, lateral, espalda) y poses de animacion (correr, saludar, sentar), usando el token "Judy Hopps" al inicio del prompt y semillas fijas para mantener consistencia.
- Prototipado rapido de personajes: validar variantes de vestuario (seis conjuntos predefinidos por prompt) antes de encargar arte definitivo, dado que el modelo base de 62M es ligero y permite iterar en local.
- Generacion de retratos para dialogos: prompts de tipo `head-and-shoulders portrait, front view`, utiles para retratos de interfaz de conversacion en juegos de rol o aventuras.
- Assets para documentacion o demos de frameworks de diffusers: el repo incluye script `generate.py` y un nodo LoRA para ComfyUI (Pixel Art Nodes), lo que facilita integrar la generacion en pipelines de prueba.
- Creacion de conjuntos de datos sinteticos etiquetados: al ser sprites pequenos y reproducibles por semilla, sirven como material de entrenamiento de clasificadores o detectores de pixel art.
- Experimentos de investigacion sobre LoRA de bajo rango en modelos de difusion pequenos: el config de entrenamiento, la preservacion previa y la metrica de drift sobre prompts no relacionados estan publicados, lo que permite reproducir el metodo.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar con otros flujos del modelo base para generar escenas o fondos pixel art junto al personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva publicada es la perdida de validacion del LoRA: 0.1745 al inicio y 0.0731 al final del entrenamiento (minimo 0.0726 en el paso 4.000), y un cambio de +0.0% en la perdida sobre 156 sprites no relacionados respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de difusion de 62M de parametros con adaptador LoRA en fp32 o bf16, la huella es muy inferior a la de modelos de difusion de miles de millones de parametros.
- GPU recomendadas: no se indican modelos concretos en la informacion proporcionada.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna, dado el tamano del modelo base de 62M (no confirmado con cifras de VRAM en la informacion).
- Opciones de despliegue: script `generate.py` del checkout del modelo base con el parametro `--lora`; nodo LoRA de ComfyUI (repositorio thalimind/comfyui-pixel-art-nodes); formatos safetensors fp32 y bf16.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada alternativas comparables de LoRA de personaje sobre modelos de difusion de 62M. A continuacion se compara con el propio modelo base y con la version beta del mismo adaptador:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Judy Hopps LoRA 1.0 (d62-1224) | Base 62M + LoRA rango 8 | No aplica | Perdida val. 0.0731; drift +0.0% | Apache 2.0 (adaptador) | Hugging Face |
| Solstice Judy Hopps LoRA beta (d62-1211) | Base 62M + LoRA | No aplica | Entrenado 5.000/10.000 pasos | Apache 2.0 (adaptador) | Hugging Face (`d62-1211/`) |
| Solstice 62M pixel art (base) | 62M | No aplica | Referencia de drift | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Derechos del personaje: Judy Hopps pertenece a Disney (Zootopia). El repositorio no esta afiliado ni respaldado por Disney y la licencia Apache 2.0 solo cubre los pesos del adaptador, no los derechos sobre el personaje, el nombre ni la imagen. Hay que revisar las normas aplicables antes de cualquier uso comercial.
- Licencias de terceros: el entrenamiento uso Krea 2, el pixel-art LoRA y adaptadores de personaje de la comunidad; sus avisos de licencia aplican por separado. No se incluyen pesos de esos adaptadores ni imagenes de pelicula o fotogramas de juego en el repositorio.
- Artefactos conocidos: los primeros planos pueden recortar las orejas; el boligrafo-zanahoria suele aparecer como una zanahoria de tamano completo; el hocico blanco se mantiene entre conjuntos de ropa.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos, y al ser un modelo de difusion de 62M no se documenta riesgo de alucinacion textual; el riesgo principal es la fidelidad limitada del personaje en detalles pequenos.
- Idioma: los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Contexto de aplicacion: el adaptador esta disenado para pixel art de 32x32; su comportamiento fuera de ese estilo o resolucion no esta documentado.
- Integridad de la publicacion: el tamano del repositorio figura como 0.0 GB y las descargas y likes son 0, por lo que conviene verificar la disponibilidad real de los ficheros de pesos al clonar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-judy-hopps-lora
- Modelo base Solstice 62M pixel art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=judy-hopps
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea-2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
