# ThalisAI/solstice-judy-hopps-lora

## Resumen

Solstice Judy Hopps LoRA es un adaptador LoRA para generacion de texto a imagen, publicado por ThalisAI el 20 de diciembre de 2026, que anade al modelo base Solstice 62M en pixel art la capacidad de generar sprites y retratos de la personaje Judy Hopps (de *Zootopia*) en formato 32x32 con varias indumentarias. El modelo busca resolver una tarea muy acotada: producir arte pixelado coherente de un personaje concreto con proporciones de videojuego o de pelicula, sin necesidad de reentrenar el modelo base.

El adaptador es relevante por su cadena de herramientas y su enfoque de bajo coste: se apoya en un modelo base de solo 62 millones de parametros, se entrena con datos sinteticos generados con Krea 2 y se publica en formato safetensors en fp32 y bf16. Incluye ademas atlas web para inspeccionar pesos LoRA y embeddings, y nodos de ComfyUI. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano declarado es de 0.0 GB.

La arquitectura del modelo base no se detalla en la informacion disponible mas alla de su naturaleza de modelo texto-a-imagen de 62M de parametros; el adaptador modifica las capas de atencion y MLP, incluyendo dos bloques de pixel de 32x32. El contexto, idiomas y cuantizaciones del base no estan documentados en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo texto-a-imagen; modifica capas de atencion y MLP, incluidos dos bloques de pixel 32x32 (all+pix). Arquitectura del base: no disponible |
| Parametros totales | No disponible (modelo base de 62M; el adaptador LoRA usa rango y alpha 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos ofrecidos en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador) |
| Formato de pesos | safetensors (`judy-hopps.safetensors` en fp32, `judy-hopps.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre el modelo base Solstice 62M de pixel art. Segun la model card, cubre las capas de atencion y MLP, incluyendo los dos bloques de pixel de 32x32 (configuracion `all+pix`), y se entreno con un 50 % de preservacion previa (prior preservation). El entrenamiento llego al paso 5.000 de 10.000, con un conjunto de validacion reservado. En el paso 5.000 y con fuerza 0.75, la perdida sobre 256 sprites ordinarios sin el nombre del personaje cambio un +5,16 % respecto al base; segun el autor, esta cifra mide deriva (drift), no parecido facial.

Los datos de entrenamiento son sprites sinteticos generados con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores comunitarios de personajes para Krea 2. No se fusionan ni se incluyen pesos de adaptadores de terceros en este LoRA. La arquitectura interna del modelo base, el numero total de tokens de entrenamiento y la composicion detallada del dataset no se especifican en la informacion disponible. Tampoco se documenta el uso de RLHF o DPO, algo coherente con un adaptador de difusion de este tipo.

## Capacidades

- Generacion de sprites pixel art de 32x32 de Judy Hopps en vistas frontal y lateral, cuerpo completo, posa y retrato.
- Control de proporciones: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna de las dos para retratos.
- Seis indumentarias: uniforme azul de policia con chaleco navy, peto naranja, camisa de cuadros rosa con vaqueros, impermeable amarillo, chaqueta de chandal verde con pantalon negro, y uniforme navy con botones dorados.
- Activacion mediante el nombre `Judy Hopps` al inicio del prompt, con fuerza recomendada de 0.75.
- Compatibilidad con las variantes Regular (normal) y Turbo del modelo base.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI y mediante script `generate.py` del repositorio base con los parametros `--lora` y `--lora-strength`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio, thinking mode ni multilingue.

## Casos de uso

- Diseno de sprites para un videojuego indie o prototipo: se generan sprites de 32x32 consistentes en varias poses y vistas para un personaje jugable, usando las proporciones `game proportions` y la indumentaria elegida, lo que acelera el trabajo de pixel art sin partir de cero.
- Pruebas de concepto de personajes con licencia discutida: el adaptador permite explorar direcciones visuales en fase de maqueta antes de contratar arte original; conviene revisar antes los derechos sobre el personaje y la uso comercial, por la advertencia sobre Disney.
- Variacion de indumentaria rapidamente: los seis conjuntos documentados permiten generar en un mismo lote al mismo personaje en uniforme policial, disfraz o ropa de calle para maquetas de menu de seleccion de skins.
- Retratos para dialogos o fichas de personaje en juegos de rol o fichas NPC: la variante de retrato a 32x32 con `head-and-shoulders portrait` encaja en interfaces retro de bajo ancho de banda.
- Integracion en pipelines de arte generativo con ComfyUI: mediante los nodos de Pixel Art Nodes se puede encadenar la generacion con upsample, limpieza de paleta y exportacion de spritesheets automatizadas.
- Educacion y demostracion de LoRA y difusion de bajo coste: el ejemplo sirve para ilustrar como un adaptador de rango 16 sobre un modelo de 62M consigue control de un personaje concreto y como medir la deriva con prompts sin nombre.
- Generacion de hojas de referencia para artistas: la combinacion de varias semillas, vistas y poses produce hojas de referencia que luego un pixel artist puede retocar manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la deriva reportada por el autor: con fuerza 0.75 y en el paso 5.000, la perdida sobre 256 sprites ordinarios sin el nombre aumento un +5,16 % respecto al base, una medida de drift y no de calidad del personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al apoyarse en un modelo base de 62M parametros y un LoRA de rango 16, los requisitos serian muy inferiores a los de un modelo de difusion de gran escala, pero el dato concreto no se documenta.
- GPU recomendadas: no disponibles. Por el tamano del modelo base, es razonable esperar que funcione en GPU de gama media e incluso en CPU, pero esto no esta confirmado por la documentacion.
- Si cabe en consumer GPU: no disponible; el dato no esta publicado.
- Opciones de despliegue: Pixel Art Nodes para ComfyUI (nodo LoRA), y el script `generate.py` del repositorio del modelo base `ThalisAI/solstice-62m-pixel-art` con las opciones `--lora` y `--lora-strength 0.75`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Judy Hopps LoRA (este) | LoRA de personaje sobre modelo texto-a-imagen 62M | No disponible (base 62M, LoRA rango 16) | No disponible | Apache 2.0 en pesos del adaptador | Hugging Face y Huawei? no, Hugging Face, atlas web y Pixel Art Nodes |
| Solstice 62M Pixel Art (modelo base) | Texto-a-imagen pixel art general | 62M | No disponible | No disponible | Hugging Face |
| Pixel Art LoRA de ThalisAI para Krea 2 | LoRA de estilo pixel art | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Adaptadores de personaje comunitarios para Krea 2 | LoRA de personajes | No disponible | No disponible | No disponible en la informacion | Hugging Face |

La comparativa se limita a las piezas de la cadena de generacion mencionadas en la model card; no se dispone de datos de terceros para medir la calidad relativa de este LoRA frente a otros adaptadores de personaje.

## Limitaciones y advertencias

- Advertencia de derechos: Judy Hopps es un personaje de *Zootopia* de Disney. El repositorio no esta afiliado ni respaldado por Disney, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, el nombre ni la efigie. No se incluyen fotogramas de juego ni fotos de pelicula.
- Uso comercial: debe revisarse la normativa aplicable, en especial el uso comercial, y las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas.
- Sesgos: no disponible; no se documenta ninguna evaluacion de sesgos.
- Riesgo de alucinacion: no aplica como tal en un modelo de imagen, pero la model card admite fallos especificos: el pen de zanahoria a menudo aparece como una zanahoria de tamano real y un gesto de saludo puede convertirse en una posa de pie.
- Limitaciones de contexto e idioma: el idioma de los prompts no esta confirmado; las plantillas documentadas estan en ingles. No se informa de longitud de contexto.
- Entrenamiento incompleto: el adaptador se publica en el paso 5.000 de 10.000, por lo que no se ha completado el programa de entrenamiento previsto.
- Deriva fuera del personaje: al activar el LoRA con fuerza 0.75 la perdida sobre prompts sin nombre cambia un +5,16 %, de modo que puede alterar imagenes que no mencionan al personaje si se usa sin cuidado.
- Encuadres: los primeros planos pueden recortar las orejas; la conservacion del hocico blanco se mantiene entre indumentarias.
- Estado de adopcion: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-judy-hopps-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=judy-hopps
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
