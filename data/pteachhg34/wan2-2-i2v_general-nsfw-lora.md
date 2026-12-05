# Pteachhg34/Wan2.2-I2V_General-NSFW-LoRA

## Resumen

Wan2.2-I2V_General-NSFW-LoRA es un adaptador LoRA publicado por el usuario Pteachhg34 en Hugging Face, disenado para especializar el modelo base Wan-AI/Wan2.2-I2V-A14B (un modelo de generacion de video imagen-a-video de la familia Wan 2.2) hacia contenido para adultos. El repositorio es un espejo (mirror) del modelo original alojado en Civitai con el identificador 1307155, y se distribuye en formato diffusers con la plantilla `diffusion-lora`.

El adaptador emplea la palabra de activacion `nsfwsks` (instance prompt) para disparar la generacion del estilo aprendido. El repositorio ocupa 1,2 GB y esta etiquetado como `not-for-all-audiences`, lo que restringe su uso a contextos de mayoria de edad. La informacion publicada por el autor es minima: no se detallan hiperparametros de entrenamiento, dataset, numero de pasos ni licencia.

A pesar de estar etiquetado en Hugging Face como `text-to-image`, el modelo base es un sistema imagen-a-video (I2V) con arquitectura de difusion, por lo que el adaptador hereda esa funcion de generacion de video condicionada por una imagen de entrada, no de imagen estatica a partir de texto puro. Esta ficha describe lo que se puede verificar en la informacion disponible y marca explicitamente como no disponible todo aquello que el autor no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion para video imagen-a-video (base Wan2.2-I2V-A14B) |
| Parametros totales | no disponible (adaptador LoRA; el base es A14B, tamano exacto no especificado en la informacion) |
| Parametros activos | no disponible (el base Wan2.2 es de tipo MoE segun su nomenclatura A14B, pero el adaptador no documenta detalles) |
| Longitud de contexto | no disponible (no aplica a difusion; condicionado por la ventana de frames del base) |
| Tipos de cuantizacion | no disponible (formato diffusers; compatible con los tipos soportados por el base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato diffusers, plantilla diffusion-lora) |
| Palabra de activacion | `nsfwsks` |
| Tamano del repositorio | 1,2 GB |
| Modelo base | Wan-AI/Wan2.2-I2V-A14B |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base para modificar su comportamiento sin reentrenar los pesos completos. El modelo base, Wan2.2-I2V-A14B, pertenece a la familia Wan 2.2 de generacion de video, con nomenclatura "A14B" que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 14 mil millones de parametros activos, aunque la model card del adaptador no aporta confirmacion tecnica de estos detalles.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos, la tasa de aprendizaje, la resolucion de las muestras ni si se aplicaron tecnicas como regularizacion o captions automaticos. El unico dato de entrenamiento documentado es la palabra de activacion `nsfwsks`, que actua como instance prompt para invocar el estilo aprendido. Tampoco se documenta si el adaptador se entreno sobre el modelo completo o sobre algun componente especifico (por ejemplo, el codificador de texto o el UNet/DiT).

## Capacidades

- Generacion de video imagen-a-video: el adaptador modifica el comportamiento del base Wan2.2-I2V-A14B, que toma una imagen de referencia y genera una secuencia de video a partir de ella.
- Especializacion en contenido para adultos: el LoRA esta entrenado para producir material NSFW, activado mediante la palabra `nsfwsks`.
- Compatibilidad con el ecosistema diffusers: al seguir la plantilla `diffusion-lora`, puede cargarse con las utilidades de LoRA de la libreria diffusers.
- Herencia de capacidades del base: cualquier capacidad del modelo Wan2.2-I2V-A14B (movimiento de camara, coherencia temporal, condicionamiento por imagen) esta potencialmente disponible, aunque no se documenta explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible (no aplica a modelos de difusion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingues: no disponible; el condicionamiento textual dependera del codificador de texto del base.

## Casos de uso

- Generacion de video para adultos con imagen de referencia: el caso de uso principal documentado; se parte de una imagen y se aplica el LoRA con la palabra `nsfwsks` para generar una secuencia de video con el estilo aprendido.
- Prototipado de pipelines de difusion con LoRA: util para desarrolladores que quieran estudiar como se integra un adaptador LoRA sobre un modelo de video en diffusers, cargando el base y aplicando el adaptador.
- Investigacion sobre filtrado y moderacion de contenido: permite construir conjuntos de prueba para evaluar clasificadores de contenido NSFW en pipelines de generacion de video.
- Pruebas de compatibilidad de adaptadores: sirve para verificar la interoperabilidad entre adaptadores LoRA de terceros y el modelo base Wan2.2-I2V-A14B en distintas versiones de diffusers.
- Benchmarking de rendimiento de LoRA en video: al ser un adaptador pequeno (1,2 GB), permite medir el coste adicional de aplicar LoRA sobre el base en terminos de VRAM y latencia.
- Educacion y divulgacion tecnica: como ejemplo de publicacion de un adaptador en Hugging Face con plantilla `diffusion-lora`, util para entender el formato de metadatos y la estructura de repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; dependera del modelo base Wan2.2-I2V-A14B. Un modelo de video de ~14B parametros activos requiere tipicamente GPUs de alta gama (A100 80 GB, H100) en precision completa, y puede reducirse con cuantizacion.
- GPU recomendadas: no disponibles para este adaptador; para el base se asume A100/H100 como referencia, aunque no se documenta en la informacion.
- Cabe en GPU de consumo: no disponible; el tamano del adaptador (1,2 GB) es reducido, pero el modelo base es el factor limitante.
- Opciones de despliegue: diffusers (libreria declarada), con posibilidad de usar pipelines de video del ecosistema diffusers; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion de video).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de otros adaptadores comparables de la misma categoria (LoRA NSFW sobre modelos de video), por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado `not-for-all-audiences` y genera material NSFW; su uso debe restringirse a personas mayores de edad y a contextos legales.
- Licencia no disponible: al no documentarse la licencia, no se puede confirmar si se permite uso comercial; se recomienda contactar con el autor o consultar el modelo original en Civitai antes de cualquier uso en produccion.
- Falta de documentacion tecnica: no se detallan dataset, hiperparametros ni proceso de entrenamiento, lo que impide evaluar sesgos, calidad o reproducibilidad.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar artefactos, incoherencias temporales o contenido no solicitado, especialmente en secuencias de video largas.
- Dependencia del modelo base: el adaptador solo funciona junto con Wan-AI/Wan2.2-I2V-A14B; cualquier cambio en el base o en la version de diffusers puede afectar a la compatibilidad.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible identificar sesgos demograficos, culturales o de representacion.
- Restricciones de plataforma: el contenido NSFW puede violar las politicas de uso de determinados servicios de alojamiento o APIs en la nube.
- Repositorio sin descargas ni likes: el modelo no cuenta con validacion de la comunidad, lo que anade incertidumbre sobre su calidad y funcionamiento real.

## Enlaces

- Hugging Face: https://huggingface.co/Pteachhg34/Wan2.2-I2V_General-NSFW-LoRA
- Modelo original en Civitai: https://civitai.com/models/1307155
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Repositorio de archivos: https://huggingface.co/lopi999/Wan2.2-I2V_General-NSFW-LoRA/tree/main (referenciado en la model card)
