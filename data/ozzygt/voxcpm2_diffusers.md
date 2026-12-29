# OzzyGT/voxcpm2_diffusers

## Resumen

VoxCPM2 Diffusers es una adaptacion al ecosistema `diffusers` del modelo de sintesis de voz openbmb/VoxCPM2, publicada por el usuario OzzyGT. Se trata de un modelo de text-to-speech que genera audio a partir de texto en 30 idiomas, con dos modos principales: clonacion de voz a partir de un clip de referencia y diseno de voz mediante descripcion textual (edad, genero, timbre, emocion y estilo). El problema que resuelve es disponer de un pipeline de TTS multiidioma con control fino de la voz sin necesidad de entrenar un modelo especifico por locutor.

La relevancia de esta publicacion es de integracion: reempaqueta el modelo original en formato `safetensors` con bloques modulares de `diffusers` (ModularPipelineBlocks), lo que permite encadenar componentes y usar infraestructura estandar de la libreria. El repositorio declara un tamano de 5,0 GB y la model card indica que la inferencia requiere aproximadamente 5 GiB de VRAM, lo que lo sitúa en el rango de GPU de consumo alta. El modelo se publica bajo licencia Apache-2.0, la misma que el modelo base.

Esta ficha se redacta con la informacion disponible en la pagina de Hugging Face y la model card; no se dispone de especificaciones detalladas de arquitectura, parametros ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: openbmb/VoxCPM2; publicacion en formato `diffusers` con bloques modulares) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card usa `torch.bfloat16` en su ejemplo) |
| Idiomas soportados | 30: zh, en, ar, my, da, nl, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base openbmb/VoxCPM2 ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion, RLHF o DPO). La model card de la adaptacion no describe la red neuronal, el tipo de decodificador acustico ni el vocoder.

Lo que si documenta la model card es la interfaz de inferencia: el pipeline consume texto con anotaciones descriptivas entre parentesis (por ejemplo, descripciones de edad, timbre, emocion y volumen) y genera audio a 48 kHz; el ejemplo oficial escribe audio en `scene.wav` con `np.concatenate` de segmentos y pausas de 24.000 muestras a 48 kHz. La llamada al pipeline expone el parametro `max_patches_per_token` (con valor 3 en el ejemplo) y acepta un `generator` de PyTorch para fijar semilla, lo que permite reproducibilidad. No se detalla a que componente corresponde ese parametro ni su significado interno.

La adaptacion requiere `diffusers>=0.41.0` y `transformers>=5.0.0`, ademas de `soundfile` y `soxr`. La carga del pipeline se hace mediante `ModularPipelineBlocks.from_pretrained` con `trust_remote_code=True`, ejecutando codigo Python descargado del repositorio `OzzyGT/voxcpm2_custom_blocks`.

## Capacidades

- Generacion de voz a partir de texto en 30 idiomas, incluido espanol.
- Diseno de voz: la model card documenta el uso de descripciones textuales entre parentesis para controlar edad, genero, timbre (voz grave, fragil, aguda), emocion (panico, terror, alegria, tristeza) y volumen (susurro, grito).
- Clonacion de voz: segun la model card, el modelo puede hablar con una voz clonada a partir de un clip.
- Control de pausas y concatenacion de segmentos para construir escenas multi-locutor mediante la API del pipeline.
- Generacion reproducible con semilla fija (`torch.Generator`).
- Soporte de audio a 48 kHz en el ejemplo oficial.
- Soporte de tool calling, function calling, razonamiento multi-paso o agentes: no disponible (modelo de TTS, no de texto generativo).
- Capacidad de vision o audio de entrada: no disponible; la model card solo documenta texto como entrada.

## Casos de uso

- Audiolibros y narracion multi-locutor: la model card muestra exactamente este escenario con una escena de cinco personajes descritos por edad, timbre y emocion; el modelo permite generar cada intervencion por separado con semilla fija y concatenar los segmentos con pausas para obtener una escena coherente.
- Prototipado de voces para videojuegos: las descripciones de voz permiten definir perfiles de personaje (capitan anciano, nina, mujer joven) sin disponer de grabaciones reales ni entrenar un modelo por personaje.
- Accesibilidad y lectura de contenido: el soporte de 30 idiomas permite convertir articulos y documentacion a audio en el idioma del usuario, con control del idioma por medio del texto de entrada.
- Clonacion de voz para contenido localizado: a partir de un clip de un locutor, generar nuevas locuciones en los idiomas soportados reutilizando el timbre, util para doblaje o versiones regionales.
- Asistentes conversacionales con voz: integracion como etapa TTS en un sistema de dialogo por voz; el pipeline acepta texto plano y devuelve audio, y en el ejemplo se ejecuta con aproximadamente 5 GiB de VRAM en una GPU consumer de gama alta.
- Avisos y locuciones dinamicas: generacion de mensajes de voz parametrizados (desde anuncios publicitarios hasta avisos de transporte) con variacion de emocion y volumen segun el contexto.
- Investigacion en TTS: el empaquetado en `ModularPipelineBlocks` permite sustituir o experimentar con componentes del pipeline de forma aislada, lo que lo hace util como base para comparar decodificadores o vocoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GiB segun la model card, usando `torch.bfloat16`.
- Requisitos de software: PyTorch, `diffusers>=0.41.0`, `transformers>=5.0.0`, `soundfile` y `soxr`.
- GPU recomendadas: no disponible; el ejemplo oficial llama a `pipe.to("cuda")` sin especificar GPU.
- Cabida en GPU consumer: con unos 5 GiB en `bfloat16`, cabe en GPU consumer de gama alta (por ejemplo, RTX 3090, RTX 4080 o RTX 4090, con 24 GB o mas); en tarjetas de 8 GB el margen es estrecho y no esta verificado. No se dispone de datos para modelos concretos con menos memoria.
- Opciones de despliegue: el repositorio usa `diffusers` con bloques modulares y `trust_remote_code=True`; no se documentan integraciones con `vLLM`, `llama.cpp`, `Ollama`, `TGI` ni servidores de inferencia de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OzzyGT/voxcpm2_diffusers | no disponible | no disponible | 30 | Apache-2.0 | Hugging Face, formato `diffusers` + `safetensors` |
| openbmb/VoxCPM2 | no disponible | no disponible | no disponible | Apache-2.0 (segun la model card de la adaptacion) | Hugging Face, modelo base |
| Otras alternativas de TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

Los dos modelos de la tabla son el mismo modelo en dos empaquetados: la adaptacion de OzzyGT y el original de openbmb. No se dispone de informacion suficiente para comparar con otras familias de TTS open source.

## Limitaciones y advertencias

- La carga del pipeline requiere `trust_remote_code=True`, que ejecuta codigo Python descargado del Hub (en concreto, del repositorio `OzzyGT/voxcpm2_custom_blocks`); solo debe usarse con repositorios revisados y de confianza.
- El modelo es una adaptacion de terceros, no oficial; el autor del repositorio es OzzyGT y el modelo base es openbmb/VoxCPM2. No se documenta el proceso de conversion ni verificacion de equivalencia numerica entre ambos.
- No hay informacion sobre sesgos de voz (genero, edad, acento, etnia) ni sobre el rendimiento por idioma; los 30 idiomas listados no implican calidad uniforme.
- Riesgo de alucinacion y artefactos de audio: no se publican evaluaciones subjetivas (MOS) ni metricas objetivas.
- Licencia Apache-2.0: permite uso comercial, pero se deben mantener los avisos de licencia y atribucion correspondientes. El original se declara con la misma licencia segun la model card.
- Uso de clonacion de voz: aunque la licencia no lo restringe, la clonacion de la voz de una persona concreta plantea riesgos legales y eticos (suplantacion, consentimiento) que deben gestionarse en produccion.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta y fue publicado el 28 de diciembre de 2026: se trata de una publicacion muy reciente y sin validacion comunitaria.
- El tamano de 5,0 GB del repositorio no permite inferir el numero de parametros de forma fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OzzyGT/voxcpm2_diffusers
- Bloques modulares: https://huggingface.co/OzzyGT/voxcpm2_custom_blocks
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Ejemplo de audio: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/voxcpm2/lighthouse_scene.wav
- Licencia: https://huggingface.co/OzzyGT/voxcpm2_diffusers/blob/main/LICENSE
