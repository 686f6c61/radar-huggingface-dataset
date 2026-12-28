# ThalisAI/solstice-rapunzel-lora

## Resumen

Solstice Rapunzel LoRA es un adaptador LoRA de bajo rango (rank 6 en su version final) para generacion de imagenes de pixel art de 32x32, disenado para anadir el personaje de Rapunzel a la familia de modelos Solstice 62M. Lo desarrolla ThalisAI y se publica bajo licencia Apache 2.0. El adaptador se aplica sobre el modelo base `ThalisAI/solstice-62m-pixel-art` para generar sprites de cuerpo completo y retratos del personaje, con seis conjuntos de ropa distintos y multiples vistas y poses.

Es relevante ahora porque demuestra el flujo completo de personalizacion de un modelo difusor pequeno de 62 millones de parametros para pixel art: el LoRA funciona tanto en modo Regular como en Turbo, se distribuye en safetensors fp32 y bf16, y se publica junto con un atlas interactivo de LoRAs y un atlas de embeddings en el sitio del autor. El modelo base es un modelo de difusion de 62M de parametros cuya arquitectura concreta, ventana de contexto y datos de entrenamiento no se detallan en la informacion disponible.

La ficha se redacta con los datos disponibles: ID `ThalisAI/solstice-rapunzel-lora`, fecha de creacion 2026-12-19, actualizacion 2026-12-27, 0 descargas y 0 likes en el momento de la consulta, pipeline `text-to-image` y tamano de repositorio 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base ThalisAI/solstice-62m-pixel-art con adaptador LoRA de bajo rango (rank 6 en la version 1.0); arquitectura exacta del difusor no disponible |
| Parametros totales | No disponible (modelo base de 62M; parametros del adaptador LoRA no disponibles) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; longitud maxima de prompt no especificada) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en fp32 y bf16, y corre sobre los modos Regular y Turbo del modelo base |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (cubre solo los pesos del adaptador; no otorga derechos sobre el personaje subyacente) |
| Formato de pesos | safetensors (`rapunzel.safetensors` en fp32 y `rapunzel.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango que se aplica sobre el modelo base `ThalisAI/solstice-62m-pixel-art`, un difusor de 62 millones de parametros orientado a pixel art de 32x32. La version 1.0 (etiquetada `d62-1224`) se entreno con sprites sinteticos generados con Krea 2, de cuerpo completo y retratos, con aproximadamente un octavo de los datos reservado para validacion. El entrenamiento se realizo con rank y alpha 16 sobre capas de atencion y MLP, con un 50% de preservacion previa (sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje), optimizador AdamW con tasa 2e-4 (100 pasos de calentamiento y luego constante), tamano de lote 16 y mirroring activado.

Tras completar los 5.000 pasos, el adaptador se redujo a rank 6 con el comando `reduce` del trainer de release; sus hojas de semillas fijas coinciden a simple vista con el fichero de rank 16. La perdida de validacion bajo de 0.1285 a 0.0865 (minimo 0.0831 en el paso 3.750). Sobre 156 sprites ordinarios no mostrados, generados por el modelo base 1.0 y sin el nombre del personaje, la perdida cambio un +0.4% frente al modelo base, lo que mide deriva y no parecido. Existe ademas una version beta (`d62-1211`) en el paso 500 de 2.000. La arquitectura interna del difusor (tipo de bloque, tipo de atencion, numero de capas) no se detalla en la informacion disponible.

## Capacidades

- Generacion de imagenes de pixel art a 32x32 de sprites de cuerpo completo y retratos del personaje Rapunzel.
- Seis conjuntos de ropa predefinidos, con prompts especificos para cuerpo completo y para retrato.
- Control de proporciones a traves de prompts: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Multiples vistas y poses: vista frontal, vista lateral izquierda, vista de espaldas, vista de tres cuartos, de pie y con una mano levantada (que coloca un pequeno pincel en la mano).
- Funciona con los modos Regular y Turbo del modelo base.
- El nombre del personaje funciona como palabra activadora y debe colocarse al inicio del prompt.
- Generacion reproducible con semillas fijas (la model card documenta seeds 0 y 1).
- No se dispone de informacion sobre tool calling, agentes, capacidades multilingues ni otros modos como thinking, vision o audio.

## Casos de uso

- Generacion de sprites para videojuegos: el LoRA produce sprites de 32x32 de cuerpo completo con proporciones de juego (`game proportions`) y vistas frontales o laterales, adecuados para spritesheets de personajes en juegos 2D pixel art.
- Retratos para dialogos e interfaces: con la variante de retrato y vistas de tres cuartos se obtienen avatares de cabeza y hombros consistentes con la misma identidad visual del personaje.
- Personalizacion con conjuntos de ropa: los seis outfits documentados permiten generar variantes de un mismo personaje para distintos capitulos, epocas o estados de la narrativa sin reentrenar el adaptador.
- Exploracion artistica en entornos de nodos: el LoRA se puede cargar mediante el nodo LoRA de Pixel Art Nodes en ComfyUI, lo que facilita integrarlo en flujos de trabajo de generacion iterativa con prompts documentados.
- Reproduccion de resultados para documentacion: al documentarse seeds, prompts y configuracion (`train-config.json`), el adaptador es util para generar hojas de comparacion reproducibles con propositos de evaluacion o demostracion.
- Flujos de curacion de datos para entrenamiento: el LoRA permite generar conjuntos sinteticos de sprites etiquetados por prompt, como los usados en su propio entrenamiento, para constituir datos de ajuste de otros modelos de pixel art.
- Pruebas de investigacion sobre adaptadores difusores: la model card incluye metricas de deriva sobre sprites no relacionados (+0.4% de perdida frente al modelo base), lo que sirve como caso de estudio para evaluar preservacion previa en LoRA de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica documentada es interna al entrenamiento: perdida de validacion de 0.1285 a 0.0865 (minimo 0.0831 en el paso 3.750) y variacion de +0.4% en la perdida sobre 156 sprites ordinarios no mostrados generados por el modelo base 1.0 sin el nombre del personaje. Esta metrica mide deriva, no parecido al personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 62M de parametros con un adaptador de rank 6, la huella del adaptador en fp32 o bf16 es pequena, pero no se han publicado cifras de memoria para el difusor completo ni para el pipeline.
- GPU recomendadas: no disponibles; la model card no indica requisitos de GPU.
- Cabe en GPU de consumo: no disponible de forma explicita, aunque el tamano reducido del modelo base hace razonable esperar compatibilidad con GPUs de consumo; no se ha confirmado en la informacion disponible.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes en ComfyUI, o el script `generate.py` del checkout del modelo base con la opcion `--lora`; tambien se citan los modos Regular y Turbo del modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no para difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-rapunzel-lora | Adaptador LoRA rank 6 sobre base 62M | No disponible | Sin benchmarks; deriva +0.4% sobre sprites no relacionados | Apache 2.0 (pesos del adaptador) | Hugging Face |
| ThalisAI/solstice-62m-pixel-art (base) | 62M | No disponible | Modelo base sobre el que se evalua la deriva | No disponible en la informacion proporcionada | Hugging Face |
| ThalisAI/Krea-2-Pixel-Art-LoRAs | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de otros adaptadores de personaje comparables en la informacion proporcionada. La model card menciona adaptadores de personajes de la comunidad para Krea 2 usados en la generacion de datos sinteticos, pero sin especificar sus nombres ni metricas.

## Limitaciones y advertencias

- Derechos sobre el personaje: Rapunzel es un personaje de *Tangled* de Disney y pertenece a Disney; el repositorio no esta afiliado ni respaldado por Disney, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, el nombre ni la imagen subyacente. Revisar las normas aplicables, especialmente en uso comercial.
- Licencias de terceros: las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas, aunque no se hayan fusionado sus pesos en este adaptador.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento usa sprites sinteticos de un unico personaje generados con Krea 2 y adaptadores de personajes de la comunidad, lo que puede introducir sesgos de estilo y de representacion.
- Alucinacion y deriva: el adaptador puede afectar a prompts no relacionados; la model card documenta que, sin el nombre del personaje, la pluma roja de un caballero se vuelve dorada en una de las semillas.
- Coherencia del personaje: la propia model card advierte que el pelo se acorta con el jersey verde y que la vista de espaldas simple se vuelve parcialmente lateral; ciertos controles no son completamente fiables.
- Contexto e idioma: no se especifican idiomas soportados ni longitud maxima de prompt; los prompts documentados estan en ingles.
- Reproduccion: la seleccion de la version final se hizo a ojo sobre hojas de semillas fijas; no hay garantia de que el rank 6 sea identico al rank 16 (solo coincidencia visual).
- Version beta: existe un checkpoint beta (`d62-1211`) en el paso 500 de 2.000; no debe confundirse con la version 1.0.
- Uso en produccion: al no haber benchmarks publicados ni metricas de parecido al personaje, la evaluacion de calidad en produccion debe realizarse mediante inspeccion visual propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-rapunzel-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Atlas de LoRA de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=rapunzel
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Pixel Art LoRAs para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-rapunzel-lora/blob/main/LICENSE
- Configuracion de entrenamiento (ruta en el repo): `train-config.json`
- Version beta (ruta en el repo): `d62-1211/`
