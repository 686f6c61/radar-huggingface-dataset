# peonist-ai/moss-soundeffect-v2-loom

## Resumen

MOSS SoundEffect v2.0 Loom es un paquete de inferencia listo para ejecutar del modelo de generacion de efectos de sonido MOSS-SoundEffect-v2.0, desarrollado originalmente por el OpenMOSS Team y empaquetado por peonist-ai para hardware AMD Strix Halo (arquitectura gfx1151). El paquete convierte el pipeline text-to-audio en un servicio compatible con el endpoint `/v1/audio/speech` de la API de OpenAI mediante la imagen halogen-flash-server, sin necesidad de PyTorch ni de pasos de conversion adicionales.

El modelo genera efectos de sonido mono a 48 kHz con duraciones configurables entre 0,5 y 30 segundos a partir de una descripcion textual en ingles, con parametros expuestos para pasos de difusion Euler, escala de classifier-free guidance, schedule shift de flow matching y un umbral opcional de TeaCache para acelerar la inferencia. El repositorio ocupa 6,6 GB e incluye los pesos ya convertidos a BF16 (DiT y decoder de VAE), el shard del codificador de texto y el tokenizador sin modificar respecto a la revision upstream `517659da401f2702565ddafda9379efc7ccfc6ab`.

Es relevante ahora porque demuestra un flujo de despliegue local de generacion de audio en GPUs integradas AMD Strix Halo, con mediciones reales de rendimiento (aproximadamente 14 s para un clip de 5 s con 50 pasos en BF16) y soporte de streaming PCM, y porque se distribuye bajo licencia Apache-2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con flow matching para generacion de audio; decoder de VAE convolucional para la reconstruccion de la forma de onda |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionado por prompt de texto y duracion objetivo de 0,5 a 30 s) |
| Tipos de cuantizacion | BF16 (unico formato incluido en el paquete); no se distribuyen variantes GGUF, INT8 ni INT4 |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache-2.0 (ficheros bajo `motif/` procedentes de ROCm/hrx-loom-library, MIT) |
| Formato de pesos | safetensors (`parameter/dit_bf16.safetensors`, `parameter/vae_decoder_cl.safetensors`), mas `tokenizer.json` |

## Arquitectura y entrenamiento

La parte generativa es un diffusion transformer (DiT) con formulacion de flow matching, que produce representaciones latentes de audio a partir de un prompt de texto codificado y de la duracion solicitada (el parametro `append_duration_suffix` anade por defecto el sufijo `" duration: X.Xs"` al prompt positivo). La decodificacion a forma de onda la realiza el decoder de un autoencoder de audio convolucional. En este paquete, `dit_bf16.safetensors` es el transformer upstream convertido a BF16 y con las dimensiones de entrada unica eliminadas; `vae_decoder_cl.safetensors` es la mitad decoder del autoencoder, con la weight normalization plegada en los pesos y las convoluciones reordenadas a un layout de memoria alternativo, presumiblemente adaptado a kernel OpenCL en Strix Halo.

La inferencia se controla con parametros explicitos de difusion: `steps` (Euler, 1 a 200, por defecto 100), `cfg_scale` (classifier-free guidance, por defecto 4,0), `sigma_shift` (schedule shift de flow matching, por defecto 5,0) y un umbral opcional de TeaCache (`tea_cache_l1_thresh`, por ejemplo 0,08 para una aceleracion de 1,5 a 2,6 veces con similitud coseno de 0,9916 respecto a la version sin cache). El muestreo usa un generador Philox de 64 bits con semilla configurable. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo upstream.

## Capacidades

- Generacion de efectos de sonido a partir de texto (text-to-audio), en mono a 48 kHz, con duraciones de 0,5 a 30 segundos.
- Control de duracion exacta mediante el parametro `seconds`/`duration` y del numero de pasos de difusion.
- Prompt negativo opcional mediante `negative_prompt` para classifier-free guidance (sin coste adicional declarado en los pasos del DiT).
- Aceleracion opcional con TeaCache (`tea_cache_l1_thresh`), con degradacion controlada medida por similitud coseno.
- Streaming de audio en formato PCM cuando se solicita `response_format: "pcm"` con `stream: true`.
- Semilla determinista reproducible mediante `seed` de 64 bits.
- Servicio compatible con el endpoint `/v1/audio/speech` de la API de OpenAI, lo que facilita integraciones existentes.
- No hay soporte declarado de tool calling, agentes, vision, audio de entrada ni capacidades multilingues verificadas.

## Casos de uso

- Prototipado de efectos de sonido para videojuegos: el modelo genera clips de 0,5 a 30 s a partir de descripciones como "heavy rain on a tin roof with distant thunder", lo que permite iterar librerias de SFX sin sesiones de grabacion y fijar la duracion exacta en funcion de la animacion.
- Diseno sonoro para audiovisual: generacion de ambientes y foleys en 48 kHz mono con semillas reproducibles, util para rehacer pistas concretas de forma determinista durante el montaje.
- Doblaje y accesibilidad: creacion de efectos ambientales de fondo para audiodescripcion o contenido narrado, con control fino de duracion para encajar en huecos de tiempo entre locuciones.
- Backend de una API interna de audio: al exponer `/v1/audio/speech`, se puede conectar un cliente compatible con OpenAI y servir generacion de SFX dentro de una plataforma de edicion o un CMS sin cambiar el codigo cliente.
- Generacion en tiempo real en aplicaciones interactivas: el soporte de `stream: true` con PCM y la aceleracion con TeaCache (aprox. 9,7 s para un clip de 5 s con 50 pasos en gfx1151) permiten flujos casi interactivos en hardware Strix Halo.
- Procesado por lotes en una maquina local: con `B = 2` concurrentes y cien pasos se miden aproximadamente 10,2 s por clip, lo que hace viable batch nocturno de cientos de efectos en un único nodo Strix Halo.
- Investigacion en modelos de difusion de audio: el paquete expone los hiperparametros del scheduler (steps, shift, cfg) y TeaCache, por lo que sirve como banco de pruebas reproducible de sus efectos en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni metricas de calidad de audio como FAD o CLAP score). La unica medicion disponible es de rendimiento de inferencia en AMD Strix Halo (gfx1151):

| Escenario | Configuracion | Tiempo | Notas |
|---|---|---|---|
| Clip de 5,0 s, 50 pasos, BF16 sin cache | `steps=50`, sin TeaCache | ~14,0 s de pared | Baseline |
| Clip de 5,0 s, 50 pasos, BF16 con TeaCache | `tea_cache_l1_thresh=0.08` | ~9,7 s de pared | Similitud coseno 0,9916 frente a la version sin cache |
| Clip de 4,0 s, 100 pasos, lote de 2 | `tea_cache_l1_thresh=0.08`, `B=2` | ~10,2 s por clip | Inferencia concurrente |

## Requisitos de hardware

- GPU AMD Strix Halo con arquitectura gfx1151 obligatoria; el paquete no esta preparado para NVIDIA, AMD con gfx distinto o CPU.
- Memoria: repositorio de 6,6 GB en disco; no se especifica con exactitud la VRAM o memoria unificada necesaria en tiempo de ejecucion, mas alla de que debe poder cargar pesos BF16 del DiT y del decoder de VAE.
- No cabe en GPU de consumo NVIDIA; esta disenado sobre todo para un SoC con memoria unificada, por lo que despliega en maquinas equipadas con Strix Halo (por ejemplo portatiles y mini-PC Ryzen AI Max).
- Despliegue mediante Podman o Docker con la imagen `ghcr.io/peonist-ai/halogen-flash-server:latest`, que debe ser posterior a 0.24.2 (0.24.2 y anteriores devuelven 404 en `/v1/audio/speech`).
- Dispositivos `/dev/kfd` y `/dev/dri` mapeados, opciones `--group-add keep-groups` y `--security-opt seccomp=unconfined`.
- No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete, dado que no se distribuye en formatos como GGUF y requiere el servidor halogen.
- Latencia y throughput estimados: los indicados en la tabla de rendimiento (aprox. 9,7 a 14 s para clips de 5 s segun el uso de TeaCache; aprox. 10,2 s por clip con lote concurrente de 2).

## Comparativa con modelos similares

| Modelo | Parametros | Duracion de salida | Frecuencia de muestreo | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MOSS SoundEffect v2.0 Loom (este paquete) | no disponible | 0,5 a 30 s | 48 kHz mono | AMD Strix Halo (gfx1151) | Apache-2.0 (MIT en libreria de soporte) | Hugging Face, via halogen-flash-server |
| OpenMOSS-Team/MOSS-SoundEffect-v2.0 (upstream) | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos text-to-audio de efectos de sonido | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa sustentada por la informacion disponible es la del paquete frente al modelo upstream del que deriva: el paquete fija los pesos a BF16, elimina dimensiones de entrada unica en el DiT, pliega la weight normalization del decoder y reordena las convoluciones, y anade un servidor con API compatible con OpenAI orientado a Strix Halo; el upstream no describe en la informacion proporcionada su metodo de despliegue ni sus requisitos de hardware.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en AMD Strix Halo (gfx1151) con una version de `halogen-flash-server` posterior a 0.24.2; no hay ruta de despliegue en NVIDIA ni en CPU.
- Licencia y portabilidad: aunque la licencia es Apache-2.0, los ficheros bajo `motif/` provienen de ROCm/hrx-loom-library y se distribuyen bajo MIT; conviene revisar las obligaciones de atribucion al redistribuir.
- Solo se incluyen pesos BF16, sin cuantizaciones GGUF, INT8 o INT4, lo que limita la ejecucion en dispositivos con menos memoria.
- El modelo genera audio mono a 48 kHz; no hay soporte declarado de voz, musica ni audio estereo.
- No consta informacion sobre sesgos, dominio de entrenamiento ni idiomas soportados; los prompts de ejemplo estan en ingles y podrian ser necesarios prompts en ingles para resultados fiables.
- Riesgo de alucinacion o artefactos en audio: al ser un modelo de difusion, los prompts ambiguos o muy largos pueden derivar en efectos que no corresponden semantica o acusticamente a la descripcion; no se documentan metricas de calidad percibida.
- El uso de TeaCache (`tea_cache_l1_thresh` mayor que 0) introduce aproximacion; aunque la similitud coseno medida es 0,9916 con umbral 0,08, no se documenta la variacion subjetiva de calidad.
- Restricciones en produccion: el contenedor requiere `--security-opt seccomp=unconfined` y acceso a `/dev/kfd` y `/dev/dri`, lo que reduce el aislamiento; el servidor no se documenta con autenticacion y en el ejemplo se liga a 127.0.0.1.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica sobre el empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peonist-ai/moss-soundeffect-v2-loom
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- Codigo del programa (repositorio textiles): https://github.com/peonist-ai/textiles/tree/main/programs/wenis/moss-soundeffect-v2
