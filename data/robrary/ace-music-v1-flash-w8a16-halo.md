# robrary/ace-music-v1-flash-w8a16-halo

## Resumen

Braid ACE Music V1 Flash High-Precision (`ace` · `hp`) es una redistribución cuantizada a 8 bits de los pesos del modelo ACE-Music-V1-Flash, publicada por el usuario robrary y orientada especificamente a la generacion local de musica a partir de texto en hardware AMD Strix Halo (GPU integrada Radeon 8060S, arquitectura gfx1151) bajo ROCm. El modelo original es un sistema text-to-music de ACE-Music que combina un LM tipo Qwen3.5-2B en bucle, codificadores de texto y un DiT bidireccional de flujo, junto con un decodificador de audio `EAR_VAE2`. Esta variante no cambia la arquitectura, sino el formato numerico de los pesos: cuantizacion INT8 por fila con escalas F32 para el LM, W8A16 para los codificadores de texto y DiT, y FP16 para el decodificador de audio.

La relevancia de esta ficha radica en que demuestra un caso de despliegue practico de generacion musical generativa en hardware consumer de AMD, sin Python, PyTorch, MIOpen ni LLVM en tiempo de ejecucion, mediante el motor Docker `braid-halo` de 63,2 MB. El repositorio ocupa 8,0 GB en Hugging Face, se distribuye en formato safetensors y se publica bajo licencia Apache 2.0, heredada del modelo base. Las metricas declaradas por el autor muestran una fidelidad numerica muy alta frente a la referencia BF16/FP32 en PyTorch (coseno de latentes de 0,999956 y SNR de audio de 56,32 dB), lo que convierte a esta variante en una opcion interesante para inferencia local sin GPU dedicada de gran formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline generativo text-to-music: LM Qwen3.5-2B en bucle (Gated DeltaNet), codificadores de texto Qwen3.5, DiT bidireccional de flujo de 24 capas y decodificador de audio EAR_VAE2 |
| Parametros totales | no disponible (repositorio de 8,0 GB en safetensors; el LM base es Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 por fila (W8A16) para el LM y los codificadores de texto; FP16 para el decodificador de audio; activaciones BF16 |
| Idiomas soportados | no disponibles (las indicaciones de texto parecen orientadas a ingles, no confirmado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`ace_lm_w8a16.safetensors`, `ace_dit_hp.safetensors`, `ace_decoder_fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base ACE-Music-V1-Flash combina un LM Qwen3.5-2B con estados Gated DeltaNet y un mecanismo de bucle ortogonal precomputado (escalas y decaimientos de frontera), utilizado para condicionar la generacion musical. Sobre ese LM se apoyan codificadores de texto Qwen3.5 cuantizados en W8A16 y un DiT bidireccional de flujo de 24 capas que opera con un solver AB3 de 16 NFE (evaluaciones de funcion). El decodificador de audio `EAR_VAE2` convierte las latentes musicales en PCM, con convoluciones espectrales preplegadas en FP16 y parametros `SnakeBeta` en F32. Los pesos del LM incluyen proyecciones pre-fusionadas (`in_proj_qkvzba`, `qkv_proj`, `gate_up_proj`) optimizadas para el backend de Braid.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset musical, ni si se aplicaron tecnicas de alineacion como RLHF o DPO en el modelo base. La innovacion principal de esta variante es la cuantizacion W8A16 por fila con escalas F32 y activaciones nativas BF16, que segun el autor mantiene una paridad muy alta con la referencia BF16/FP32 de PyTorch: coseno de logits top-64 de 0,999659 en el prefill del LM, coseno de latentes DiT de 0,999956 (40,57 dB SNR) y SNR de PCM de 56,32 dB en el decodificador.

## Capacidades

- Generacion de musica a partir de texto (text-to-music), con piezas instrumentales y con voz.
- Generacion vocal: el autor reporta una pista vocal de tres minutos en 124,72 s sobre Radeon 8060S.
- Condicionamiento mediante LM en bucle con estados Gated DeltaNet.
- Decodificacion de latentes a audio PCM mediante `EAR_VAE2`.
- Inferencia local en GPU AMD Strix Halo (gfx1151) bajo ROCm, sin dependencias de Python, PyTorch, MIOpen ni LLVM en tiempo de ejecucion.
- Carga bajo demanda y expulsion en reposo (idle eviction) dentro del contenedor `braid-halo` de 63,2 MB.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento explicito.

## Casos de uso

- Generacion de bandas sonoras para prototipos de videojuegos o demos: el modelo produce pistas instrumentales de 30 s en unos 21,4 s sobre Radeon 8060S, lo que permite iterar rapidamente sobre temas musicales sin salir del equipo local.
- Creacion de canciones con voz para maquetas musicales: el pipeline soporta pistas vocales de hasta tres minutos, util para compositores que quieran explorar arreglos y letras antes de grabar en estudio.
- Produccion de musica de fondo para podcasts y videos: la generacion local evita depender de servicios en la nube y de licencias de bibliotecas musicales, con coste marginal nulo una vez desplegado el contenedor.
- Investigacion en modelos generativos de audio: el repositorio expone pesos cuantizados con metricas de paridad frente a la referencia BF16/FP32, lo que facilita estudios de degradacion por cuantizacion en pipelines DiT y VAE de audio.
- Despliegue en entornos con GPU AMD integrada: al ejecutarse en un contenedor Docker de 63,2 MB sobre ROCm, encaja en estaciones de trabajo o mini-PC con Ryzen AI MAX+ 395 sin necesidad de GPU dedicada NVIDIA.
- Evaluacion de motores de inferencia alternativos: sirve como banco de pruebas para comparar `braid-halo` frente a `audiocpp` Q8_0 (ggml/HIP) en latencia y fidelidad, con tiempos medidos de 21,40 s, 42,94 s y 124,72 s para 30 s instrumental, 60 s vocal y 180 s vocal respectivamente.
- Generacion de efectos o transiciones musicales bajo demanda: la carga bajo demanda y la expulsion en reposo del motor permiten mantener el servicio activo en segundo plano y liberar memoria cuando no se usa.

## Benchmarks y rendimiento

Tiempos medidos por el autor en AMD Ryzen AI MAX+ 395 / Radeon 8060S (gfx1151) con ROCm 10.2.0, comparando la linea base `audiocpp` Q8_0 (ggml/HIP) con `braid-halo` en perfil High-Precision:

| Carga de trabajo | Linea base original | `braid-halo` actual |
|---|---:|---:|
| Instrumental de 30 s | 74,11 s | 21,40 s |
| Vocal de 60 s | 172,28 s | 42,94 s |
| Vocal de 180 s | 526,81 s | 124,72 s |

Paridad numerica frente a la referencia BF16/FP32 de PyTorch:

| Metrica | Valor |
|---|---|
| Coseno de logits top-64 en prefill del LM | 0,999659 (coincidencia exacta de argmax) |
| Coseno de latentes DiT (768 frames) | 0,999956 (40,57 dB SNR) |
| SNR de PCM del decodificador (768 frames) | 56,32 dB |

No se han publicado resultados de benchmarks estandar de generacion musical (FAD, CLAP, MOS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 8,0 GB en disco y el motor `braid-halo` ocupa 63,2 MB, por lo que se necesita al menos el espacio equivalente a los pesos cargados mas el margen de activaciones y estados del LM.
- GPU recomendadas: Radeon 8060S (AMD Ryzen AI MAX+ 395, gfx1151) es el objetivo declarado y el unico hardware con tiempos medidos; no hay datos para otras GPU.
- Compatibilidad con GPU consumer: disenado para GPU integrada AMD Strix Halo; no se documenta soporte para NVIDIA ni para otras familias AMD.
- Opciones de despliegue: contenedor Docker `braid-halo` (imagen `FROM scratch` de 63,2 MB), con `docker compose up -d --build` y descarga de pesos desde Hugging Face mediante la interfaz web en el puerto 8000; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21,40 s para 30 s de instrumental, 42,94 s para 60 s con voz y 124,72 s para 180 s con voz en Radeon 8060S con ROCm 10.2.0.
- Requisitos de software: ROCm 10.2.0 y Docker; sin Python, PyTorch, MIOpen ni LLVM en tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Braid ACE Music V1 Flash HP (este) | LM base Qwen3.5-2B; total no disponible | no disponible | 124,72 s para 180 s vocal en Radeon 8060S | Apache 2.0 | Hugging Face, safetensors, motor `braid-halo` |
| ACE-Music-V1-Flash (base) | no disponible | no disponible | referencia BF16/FP32 en PyTorch | Apache 2.0 | Hugging Face (`ACE-Music/ACE-Music-V1-Flash`) |
| `audiocpp` Q8_0 (ggml/HIP) | no disponible | no disponible | 526,81 s para 180 s vocal en Radeon 8060S | no disponible | linea base citada por el autor |

No se dispone de datos suficientes para comparar con otros modelos text-to-music de codigo abierto como MusicGen, Stable Audio Open o YuE; no disponible.

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion musical: no se han publicado evaluaciones subjetivas (MOS) ni metricas objetivas de calidad musical (FAD, CLAP) en la informacion disponible.
- La cuantizacion W8A16 introduce una degradacion numerica pequena pero medible (coseno de logits 0,999659, SNR de audio 56,32 dB); para aplicaciones de masterizacion profesional conviene validar frente a la referencia BF16/FP32.
- Soporte de idiomas no documentado; no confirmado para indicaciones en castellano.
- Longitud de contexto del LM no disponible, lo que limita el diseno de prompts largos o composiciones muy detalladas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y manteniendo el aviso de licencia; verificar las condiciones del modelo base ACE-Music-V1-Flash antes de redistribuir derivados.
- Dependencia de hardware muy especifica (AMD Strix Halo, gfx1151, ROCm 10.2.0) y del motor `braid-halo`; no hay soporte documentado para otras GPU ni para backends estandar como vLLM o llama.cpp.
- Los benchmarks publicados corresponden al perfil High-Precision y no se volvieron a medir para la version Max-Speed, segun indica el propio autor.
- El repositorio tiene pocas descargas (43) y cero likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/robrary/ace-music-v1-flash-w8a16-halo
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio del motor `braid-halo`: https://github.com/robertefreeman/braid-halo
- Documentacion de benchmarks: https://github.com/robertefreeman/braid-halo/blob/main/docs/BENCHMARKS.md
