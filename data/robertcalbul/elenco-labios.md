# RobertCalbul/elenco-labios

## Resumen

`RobertCalbul/elenco-labios` es un repositorio de agregacion publicado en Hugging Face que reune, sin modificaciones, once archivos procedentes de otros proyectos para poder cargar un pipeline de generacion de video a partir de imagen (image-to-video) con avatar parlante desde un unico punto. No es un modelo entrenado por el autor: el propio README indica que se trata de una copia de archivos ajenos con sus revisiones exactas y hashes SHA-256 documentados.

El modelo subyacente es `meituan-longcat/LongCat-Video-Avatar-1.6`, un sistema de sintesis de video con avatar condicionado por audio, distribuido en formato cuantizado a int8 (cuatro shards `quantized_model-0000X-of-00004.safetensors`), acompanado de dos adaptadores LoRA (`loraA` y `loraB`), un codificador de audio Whisper large-v3, un VAE de LongCat-Video y un text encoder UMT5-XXL en fp16 procedente de `Comfy-Org/Wan-2.2`.

Su relevancia es practica: facilita el despliegue reproducible de un pipeline de avatar hablante (lip-sync) en 8 bits, con todas las piezas necesarias y trazabilidad de origen, aunque el repositorio en si no aporta mejoras tecnicas sobre el modelo original. El tamano total del repositorio es de 35,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion video image-to-video con avatar condicionado por audio (modelo base LongCat-Video-Avatar 1.6); componentes: UNet/difusion cuantizado int8, VAE, text encoder UMT5-XXL, audio encoder Whisper large-v3, adaptadores LoRA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos del modelo de difusion en 4 shards safetensors); text encoder en fp16 |
| Idiomas soportados | no disponible |
| Licencia | other (MIT + Apache 2.0; ver LICENSE y LICENSE-MIT en el repo) |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: agrega artefactos de inferencia. El nucleo es el modelo de difusion de `meituan-longcat/LongCat-Video-Avatar-1.6` cuantizado a int8, que genera video de un avatar a partir de una imagen de referencia y una pista de audio. El pipeline se completa con dos LoRA (`avatar/loraA/lora.safetensors` y `avatar/loraB/lora.safetensors`) que presumiblemente aplican el condicionamiento de avatar y sincronizacion labial, un VAE de `meituan-longcat/LongCat-Video` para codificar/decodificar video, un text encoder UMT5-XXL en fp16 (de `Comfy-Org/Wan-2.2`, originalmente `google/umt5-xxl`) y un codificador de audio Whisper large-v3 para procesar la voz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada. Todos los archivos se referencian a revisiones concretas con hashes SHA-256 verificables, lo que permite reproducir exactamente el conjunto.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con avatar humano.
- Sincronizacion labial (lip-sync) condicionada por audio, gracias al codificador Whisper large-v3 integrado.
- Condicionamiento textual mediante text encoder UMT5-XXL (prompts de descripcion de escena/estilo).
- Aplicacion de adaptadores LoRA para especializacion del avatar.
- Ejecucion en 8 bits para reducir huella de memoria frente al modelo original.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo generativo de video, no un LLM.
- Capacidades multilingues: no disponible (dependen del modelo base y del audio de entrada).

## Casos de uso

- Generacion de avatares parlantes para formacion corporativa: a partir de una foto fija y una locucion grabada, el pipeline produce un video con labios sincronizados, util para cursos y onboarding sin rodaje.
- Marketing y redes sociales: creacion rapida de videos cortos con un presentador virtual a partir de guiones locutados, reduciendo coste de produccion.
- Doblaje y localizacion de contenido: sustituir la pista de audio de un video por una version en otro idioma y regenerar el movimiento labial del avatar.
- Atencion al cliente con agentes visuales: generar respuestas en video de un asistente virtual para FAQs o tutoriales, con coherencia visual del personaje.
- Prototipado de personajes para videojuegos o animacion: previsualizar expresiones y sincronizacion labial de un personaje antes de la produccion final.
- Accesibilidad: producir videos en lenguaje de signos o con narracion sincronizada para contenido educativo, usando el avatar como refuerzo visual.
- Investigacion en generacion de video: servir como punto de partida reproducible (con hashes verificados) para experimentar con cuantizacion int8 y LoRA en pipelines de difusion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 35,9 GB en disco; la inferencia en int8 del modelo de difusion mas text encoder fp16 y Whisper large-v3 requiere previsiblemente entre 16 y 24 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible de forma explicita; por tamano, GPUs de 24 GB o mas (RTX 3090/4090, A10, L4, A100 40/80 GB, H100).
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 (24 GB) con la cuantizacion int8; no confirmado en la informacion disponible.
- Opciones de despliegue: libreria `diffusers` (pipeline image-to-video); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion de video).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RobertCalbul/elenco-labios` (este repo) | Agregacion image-to-video con avatar | int8 + LoRA | no disponible | MIT + Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `meituan-longcat/LongCat-Video-Avatar-1.6` | Modelo original de avatar hablante | pesos completos | no disponible | MIT | Hugging Face (oficial) |
| `Wan-AI/Wan2.1-T2V-14B` | Texto-a-video 14B | fp16 | no disponible | Apache 2.0 | Hugging Face |
| `openai/whisper-large-v3` | Reconocimiento de voz (componente) | fp16 | 30 s por ventana | MIT | Hugging Face |

La comparativa directa con otros sistemas de avatar hablante (por ejemplo, SadTalker, EchoMimic o LivePortrait) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo original: es una copia de archivos de terceros; cualquier problema de calidad o seguridad proviene de los modelos de origen.
- Licencia "other" con doble texto (MIT y Apache 2.0): conviene revisar `LICENSE` y `LICENSE-MIT` antes de uso comercial, ya que los terminos aplicables pueden variar por componente.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion de video (deformaciones faciales, parpadeo, incoherencias temporales), especialmente en int8.
- La cuantizacion int8 puede degradar la fidelidad del lip-sync y los detalles finos respecto al modelo en precision completa.
- Uso de avatares humanos: riesgo de deepfakes y suplantacion; es necesario contar con consentimiento de la persona cuya imagen se utilice y cumplir la normativa aplicable.
- No se documentan sesgos conocidos ni limitaciones de idioma del modelo base.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-29: no hay evidencia de uso en produccion ni validacion comunitaria.
- No se especifican requisitos de hardware oficiales; las estimaciones de VRAM son orientativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RobertCalbul/elenco-labios
- Modelo base: https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.6
- LongCat-Video (VAE y tokenizer): https://huggingface.co/meituan-longcat/LongCat-Video
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
- Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- UMT5-XXL: https://huggingface.co/google/umt5-xxl
- Comfy-Org/Wan-2.2 (text encoder fp16): https://huggingface.co/Comfy-Org/Wan-2.2
