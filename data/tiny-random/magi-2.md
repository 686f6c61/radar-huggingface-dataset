# tiny-random/magi-2

## Resumen

`tiny-random/magi-2` es un checkpoint diminuto de inicializacion aleatoria derivado de [sand-ai/MAGI-2](https://huggingface.co/sand-ai/MAGI-2), un paquete nativo de generacion audio-video (text-to-video con sonido) que no se ejecuta mediante pipelines de Transformers ni Diffusers, sino con su propio runtime `inference/`. El repositorio lo publica la organizacion `tiny-random` con el proposito explicito de servir como banco de pruebas para depuracion de la arquitectura: no es un modelo entrenado ni genera contenido coherente.

El interes tecnico esta en que preserva los contratos arquitectonicos del MAGI-2 completo con dimensiones reducidas: un DiT de 6 capas con dos capas MoE de 256 expertos y enrutamiento top-8, 4 flujos residuales multicabeza (MHC), attention sinks, puerta sigmoidea de salida, latent de video de 48 canales y de audio de 64 canales, mas un codificador de texto con la estructura completa de 64 capas tipo Qwen3.5 y una cadencia de atencion hibrida 3:1 entre lineal y completa. Todo ello ocupa 10,75 MB en 4 ficheros safetensors, frente a los 965,09 GB (41 ficheros) del checkpoint original.

Resulta relevante como herramienta de ingenieria: permite validar en un Hopper o incluso en hardware mucho menor el runtime, el muxado de audio y video, los distintos VAE y la logica de muestreo (Euler desplazado de 16 pasos) sin descargar casi un terabyte de pesos. Es, por tanto, un artefacto de CI y de verificacion de integraciones, no un modelo utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT híbrido con MoE + codificador de texto Qwen3.5 + VAE de video (Wan2.2 VAE, Turbo-VAED, εar-VAE) y audio |
| Parametros totales | 4,30M en BF16 + 500,28K en F32 (checkpoint diminuto); el modelo base MAGI-2 declara 481,98B en BF16 + 283,60M en F32 |
| Parametros activos | MoE de 256 expertos con enrutamiento top-8 en 2 capas; numero exacto de parametros activos no disponible |
| Longitud de contexto | No aplica en el sentido de LLM; el modelo genera video y audio de forma nativa. Duracion de ejemplo en la demo: 1 segundo en modo smoke (540p, 12,5 fps), 10 segundos en produccion |
| Tipos de cuantizacion | No disponible. Precision serializada: BF16 (transformer y texto) y F32 (VAE) |
| Idiomas soportados | No disponibles (el vocabulario del codificador de texto tiene 248.320 entradas) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (4 ficheros: `base/model.safetensors` 5,5 MB, `text_encoder/model.safetensors` 4,3 MB, `turbo_vae/model.safetensors` 0,9 MB, `base/audio_latent_stats.safetensors` 0,0 MB) |

## Arquitectura y entrenamiento

El bloque generativo es un transformer de difusion (DiT) con 40 capas / 6.144 de anchura / 64 cabezas de atencion (8 KV) / `head_dim` 128 en el modelo original, reducido aqui a 6 capas / anchura 64 / 4 cabezas (1 KV) / `head_dim` 32. Se conserva la estructura por modalidad: dos capas iniciales y dos finales especificas de cada modalidad rodeando dos capas MoE (36 capas MoE en el original), con 256 expertos, enrutamiento top-8, anchura de split/merge 64 (8.192 en el original) y 16 cabezas. Ademas mantiene 4 flujos residuales multicabeza, attention sinks, puerta sigmoidea de salida, attention con FlashAttention 2 (`head_dim` multiplo de 8) y un esquema de muestreo Euler desplazado de 16 pasos.

El codificador de texto replica las 64 capas de un Qwen3.5 con anchura 8 y 1 cabeza (`head_dim` 8) frente a las 5.120 y 24 (4) del original, manteniendo el tap en la capa 61 y la cadencia hibrida 3:1 de atencion lineal/completa para que el runtime pueda leer una capa de transformer real. La torre de vision de texto tiene 27 capas. Los decodificadores Turbo-VAED usan anchuras 4, 8, 16 y 32 (frente a 64, 128, 256 y 512). Los VAE de video (Wan2.2 VAE con `dim` 4 y latent `z` 48) y audio (εar-VAE con 1 canal y latent 64) tambien estan reducidos.

No hay datos de preentrenamiento ni de refinamiento: el propio autor indica que se trata de una inicializacion aleatoria ("randomly initialized tiny model") destinada a test y depuracion. No se han publicado numero de tokens, composicion del dataset ni fases de RLHF/DPO. El repositorio se genera con el fichero `.meta/create_model.py` y se publica con la nota de que el artefacto ha sido producido por DeepSeek-V4.1-Flash.

## Capacidades

- Generacion conjunta de video y audio (pipeline `text-to-video`) con resolucion 540p y 12,5 fps en el ejemplo documentado.
- Muestreo con 16 pasos de denoise Euler desplazado.
- Condicionamiento por texto mediante un codificador Qwen3.5 con vocabulario de 248.320 tokens y tap en la capa 61.
- Uso de FlashAttention 2 en la atencion del DiT, con `head_dim` multiplo de 8.
- Ejecucion con `torchrun` en un unico proceso y un unico GPU (`--nproc_per_node=1`).
- Generacion reproducible mediante semilla (`--seed 42`).
- Prompt enhancer opcional mediante variable de entorno `MAGI2_PE_API_KEY`; desactivado con `--no-enhance`.
- Muxado de audio y video en el propio runtime mediante el binario `ffmpeg` provisto por `imageio`.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible.

## Casos de uso

- Pruebas de humo de integraciones de generacion audio-video: el checkpoint permite ejecutar el pipeline completo (`inference/pipeline/entry.py`) con 10,75 MB de pesos y verificar que la salida es un fichero de video muxado con audio correcto antes de desplegar el modelo de 965 GB.
- Integracion continua en repositorios de video generativo: al reducir capas (6 frente a 40), expertos y anchuras, se puede incluir en un job de CI que compruebe regresiones del runtime, cambios en `configs/magi2.json` o incompatibilidades de dependencias (`torch`, `transformers`, `diffusers`, `flash-attn`) sin coste de almacenamiento.
- Validacion de la carga de los tres VAE: el repositorio incluye los ficheros `vae/config.json` y `ear_vae/config/model_config.json`, de modo que resulta util para depurar la lectura de configuraciones del Wan2.2 VAE y del εar-VAE, que no son configurables en el codigo original.
- Depuracion de logica de atencion y MoE: mantiene los 256 expertos top-8, las 4 MHC streams, los attention sinks y la puerta sigmoidea, por lo que sirve para probar en pequeno el comportamiento del enrutador y de la atencion sin cargar 36 capas MoE.
- Verificacion del tap de capa 61 del codificador de texto: al conservarse las 64 capas y la cadencia hibrida 3:1, se puede comprobar que el runtime extrae correctamente la representacion de texto en la capa esperada.
- Pruebas de compatibilidad de `flash-attn` y de arquitecturas SM: el autor indica que la compilacion se ha hecho para sm_90 (`FLASH_ATTN_CUDA_ARCHS=90`), por lo que el repo es un caso de prueba de compatibilidad de kernels en GPUs Hopper.
- Formacion de desarrolladores: permite entender la topologia del paquete MAGI-2 (DiT, Qwen3.5, Turbo-VAED, Wan2.2 VAE, εar-VAE) con un coste de descarga minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint es de inicializacion aleatoria y su proposito declarado es el test y la depuracion, no la evaluacion de calidad generativa. No hay cifras de FVD, CLIP score, FAD ni metricas similares.

Como datos operativos, el ejemplo documentado indica una ejecucion de 1 segundo a 540p y 12,5 fps con `--seconds 1` y 16 pasos de denoise, en un solo GPU Hopper; no se informa de throughput, latencia ni tiempo total de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Por el tamano del repositorio (10,75 MB de pesos en 4 safetensors, 4,30M en BF16 + 500,28K en F32), la huella de memoria de los pesos es del orden de decenas de MB; la mayor parte del consumo vendra de los tensores de activacion y de las latentes de 48 canales de video y 64 de audio.
- GPU recomendadas: el autor indica "one Hopper GPU" para el ejemplo verificado, con `flash-attn==2.8.3.post2` compilado para sm_90, lo que apunta a H100/H200.
- Encaje en GPU de consumo: no disponible; no hay documentacion sobre ejecucion en RTX 4090 ni en GPUs con menos de 80 GB. La limitacion practica es la compilacion de `flash-attn` (FLASH_ATTN_CUDA_ARCHS=90) mas que la memoria.
- Opciones de despliegue: runtime propio en `inference/` ejecutado con `python -m torch.distributed.run --nproc_per_node=1`. No es un pipeline de Transformers ni de Diffusers, por lo que vLLM, llama.cpp, Ollama y TGI no son aplicables.
- Pila de dependencias fijada: `torch==2.13.0+cu126`, `transformers==5.17.0`, `diffusers==0.38.0`, `pydantic==2.12.2`, `imageio==2.37.3` (aporta el binario `ffmpeg`) y `flash-attn==2.8.3.post2`.
- Latencia y throughput: no disponibles. El unico dato es que `--seconds 1` con 16 pasos se considera una configuracion de humo (smoke) y que en produccion se usan 10 segundos.
- Variables de entorno necesarias: `MAGI2_CKPT_ROOT` apuntando al directorio local del checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tiny-random/magi-2 (este) | 4,30M BF16 + 500,28K F32 | No aplica; ejemplo de 1 s a 540p y 12,5 fps (10 s en produccion) | No disponible | Hugging Face, 0 descargas, runtime propio | Checkpoint aleatorio de depuracion |
| sand-ai/MAGI-2 (base) | 481,98B BF16 + 283,60M F32 | No disponible | No disponible | Hugging Face, 965,09 GB en 41 ficheros | Paquete nativo audio-video; mismo runtime `inference/` |
| Modelos de la misma categoria (text-to-video con audio, ~4M parametros) | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo de inicializacion aleatoria: no produce video ni audio coherente con el prompt; las salidas son ruido estructurado. No debe usarse en produccion ni para evaluaciones de calidad.
- No hay licencia declarada en el repositorio. Antes de cualquier reutilizacion conviene verificar la licencia del modelo base `sand-ai/MAGI-2`, ya que aqui no se especifica ninguna.
- Los idiomas soportados no estan documentados; el vocabulario de 248.320 tokens del codificador Qwen3.5 no implica una declaracion oficial de cobertura linguistica.
- No es compatible con pipelines de Transformers ni de Diffusers; el uso queda atado al runtime `inference/` incluido en el propio repositorio, lo que limita la portabilidad y el soporte de herramientas estandar.
- El runtime incluye modificaciones respecto a `SandAI-org/MAGI-2` en tres puntos (lectura de `vae/config.json`, `ear_vae/config/model_config.json` y el marcador `tiny_checkpoint` en `text_encoder/config.json`); las rutas de codigo del upstream quedan condicionadas a la presencia o ausencia de esos ficheros.
- `flash-attn` debe compilarse para sm_90 (`FLASH_ATTN_CUDA_ARCHS=90`), lo que puede impedir su ejecucion en GPUs de generaciones anteriores sin recompilar.
- El prompt enhancer depende de la variable `MAGI2_PE_API_KEY`; sin ella se omite, y en el ejemplo se fuerza con `--no-enhance`. En produccion esto cambia el comportamiento respecto al modelo base.
- El muxado de audio y video requiere el binario `ffmpeg` que aporta `imageio==2.37.3`; un entorno sin esa dependencia hara fallar la salida final.
- Al no haber benchmarks ni datos de entrenamiento publicados, no es posible estimar sesgos, tasas de alucinacion ni calidad percibida.
- El repositorio indica 0 descargas y 0 likes en el momento de la consulta y su contenido se ha generado automaticamente (DeepSeek-V4.1-Flash); conviene tratar la documentacion como no auditada por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/magi-2
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Repositorio upstream del runtime: SandAI-org/MAGI-2 (referenciado en la model card, sin URL completa en la informacion disponible)
- Ficheros internos del repositorio: `.meta/create_model.py`, `.meta/model.log`, `.meta/env.json`
- Paper, blog, demo o repositorio adicionales: no disponible
