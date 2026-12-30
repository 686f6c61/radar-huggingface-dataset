# yujiepan/magi-2-tiny-random

## Resumen

`yujiepan/magi-2-tiny-random` es un checkpoint de depuración, no un modelo generativo utilizable. Se trata de una versión de escala mínima con pesos inicializados aleatoriamente, derivada de la arquitectura de `sand-ai/MAGI-2`, un paquete nativo de generación conjunta de audio y vídeo. Lo publica el usuario yujiepan con el propósito explícito de facilitar pruebas de integración y depuración («for testing and debugging») del runtime de inferencia.

El valor técnico del repositorio no reside en el modelo en sí, sino en que empaqueta el runtime fijado de `SandAI-org/MAGI-2` dentro del directorio `inference/`, junto con los checkpoints reducidos de todos los componentes. Esto permite validar el contrato de arquitectura completo —DiT con MoE, torre de texto Qwen3.5, Turbo-VAED, Wan2.2 VAE y εar-VAE— sin descargar los 965 GB del modelo base.

Los números lo confirman: el checkpoint original declara 481,98 mil millones de parámetros en BF16 y 283,60 millones en F32, frente a los 4,30 millones en BF16 y 500,28 mil en F32 de esta versión. El repositorio ocupa 10,75 MB en cuatro ficheros safetensors, frente a los 41 ficheros y 965,09 GB del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con MoE, más torre de texto Qwen3.5 y cadena de VAEs (Turbo-VAED, Wan2.2 VAE, εar-VAE) |
| Parametros totales | 4,30 M en BF16 + 500,28 K en F32 (checkpoint de depuración); 481,98 B en BF16 + 283,60 M en F32 en el modelo base |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en BF16 y F32) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (4 ficheros) |

## Arquitectura y entrenamiento

El repositorio preserva el contrato arquitectónico de MAGI-2 reduciendo cada dimensión manteniendo las restricciones estructurales. El DiT consta de 6 capas (frente a 40 en el base) con ancho 64, 4 cabezas de query y 1 de KV, y `head_dim` de 32. Mantiene 2 capas MoE con 256 expertos y enrutamiento top-8, ancho de split/merge de 64 (divisible entre las 16 cabezas), 4 corrientes residuales multi-cabeza (MHC), attention sinks y puerta sigmoide en la salida. La atención corre sobre FlashAttention 2, lo que impone que `head_dim` sea múltiplo de 8.

La torre de texto conserva las 64 capas de Qwen3.5 con cadencia híbrida 3:1 de atención lineal/completa, de modo que el tap de la capa 61 sigue leyendo una capa transformer; reduce ancho a 8, cabezas a 1 y `head_dim` a 8, manteniendo el vocabulario de 248.320 tokens. El vision tower del texto conserva 27 capas. El decodificador Turbo-VAED se reduce a anchos 4, 8, 16 y 32; el Wan2.2 VAE pasa a dimensión 4 con latente z de 48; el εar-VAE a 1 canal con latente de 64. Los canales latentes de vídeo (48) y audio (64) se mantienen idénticos al base.

No hubo entrenamiento: el autor indica que los pesos están inicializados aleatoriamente. El código de generación del repo incluye `create_model.py`, `model.log` y `env.json`. Los únicos cambios en el runtime upstream son tres: la lectura de configuración desde `vae/config.json`, `ear_vae/config/model_config.json` y un marcador `tiny_checkpoint` en `text_encoder/config.json`, todos marcados con comentarios.

## Capacidades

- Ninguna capacidad generativa real: los pesos son aleatorios, por lo que la salida de vídeo y audio es ruido sin relación con el prompt.
- Sirve como banco de pruebas del pipeline text-to-video completo: carga de checkpoint, ejecución del sampler Euler desplazado de 16 pasos, muxado de audio y vídeo con `ffmpeg` vía `imageio`.
- Valida el contrato de forma y precisión de cada componente del runtime (DiT, torre de texto, VAEs) antes de invertir en el modelo real.
- Soporte de tool calling, agentes y razonamiento multi-paso: no aplica; no es un modelo de lenguaje generativo en este estado.
- Multilingüismo: no disponible.
- Capacidad especial: el runtime admite un «prompt enhancer» opcional que se omite si no se define `MAGI2_PE_API_KEY` o se pasa `--no-enhance`.

## Casos de uso

- Pruebas de humo en CI/CD del runtime de MAGI-2: ejecutar el entry point con este checkpoint verifica en minutos que el entorno (torch 2.13.0+cu126, transformers 5.17.0, diffusers 0.38.0, flash-attn 2.8.3.post2) funciona antes de lanzar trabajos con el modelo de 965 GB.
- Integración continua de cambios en el runtime: detecta regresiones en la carga de safetensors, en las dimensiones de los latentes (48 canales de vídeo, 64 de audio) o en el sampler sin necesidad de GPU de gran memoria.
- Validación de instalación de FlashAttention en arquitectura sm_90: el DiT exige `head_dim` múltiplo de 8 y el repo está construido para probar justo ese camino de código.
- Formación de desarrolladores e investigadores: permite explorar el grafo completo de MAGI-2 (MoE con 256 expertos, 4 corrientes residuales, attention sinks) ejecutándolo localmente en una única GPU.
- Pruebas de muxado audio-vídeo: el pipeline incluye `imageio` con binario `ffmpeg`; este checkpoint permite verificar que el contenedor de salida se produce correctamente a 540p y 12,5 fps.
- Depuración de la interfaz de prompt enhancer: con `--no-enhance` se puede aislar el comportamiento del pipeline base frente al que invoca el servicio externo de mejora de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Carece de sentido evaluar calidad de generación en un checkpoint con pesos aleatorios.

## Requisitos de hardware

- VRAM para inferencia: muy baja, del orden de megabytes de pesos (10,75 MB en disco). No se han publicado cifras exactas de VRAM pico.
- GPU recomendadas: el ejemplo verificado se ejecuta en una sola GPU Hopper (sm_90), requisito impuesto por la compilación de `flash-attn` con `FLASH_ATTN_CUDA_ARCHS=90`.
- GPU de consumo: no hay confirmación de que funcione en RTX 4090 u otras GPU de consumo, dado que el runtime fijado está construido para sm_90.
- Despliegue: exclusivamente mediante el runtime empaquetado en `inference/pipeline/entry.py`, lanzado con `torch.distributed.run --nproc_per_node=1`. No es un pipeline de Transformers ni de Diffusers, por lo que no aplican vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; la configuración de humo usa `--seconds 1` y 16 pasos de denoising, frente a los 10 segundos de las ejecuciones de producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Propósito |
|---|---|---|---|---|---|
| `yujiepan/magi-2-tiny-random` | 4,30 M BF16 + 500,28 K F32 | No disponible | No disponible | Pública en Hugging Face | Depuración del runtime MAGI-2 |
| `sand-ai/MAGI-2` (base) | 481,98 B BF16 + 283,60 M F32 | No disponible | No disponible | Pública en Hugging Face (965,09 GB) | Generación nativa audio-vídeo |
| Otros text-to-video | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han facilitado datos de modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- No es un modelo funcional: los pesos son aleatorios y no producen vídeo ni audio coherentes con el prompt. Cualquier evaluación cualitativa carece de sentido.
- Licencia no declarada: no se puede asumir permiso de uso comercial, redistribución ni modificación. Es una advertencia relevante dado que hereda código del runtime de `SandAI-org/MAGI-2`.
- Idiomas no declarados, aunque el tokenizador conserva el vocabulario de 248.320 entradas de Qwen3.5.
- Riesgo de alucinación no aplicable; en su lugar existe el riesgo de confundir este checkpoint con el modelo base si se usa sin leer la model card.
- Dependencias muy específicas y frágiles: versiones fijadas de torch, transformers, diffusers, pydantic, imageio y FlashAttention compilado para sm_90. La reproducción en otras arquitecturas de GPU no está documentada.
- El runtime upstream requiere `MAGI2_PE_API_KEY` para el prompt enhancer; su ausencia no falla, pero omite ese paso.
- La model card indica que el repositorio fue generado por DeepSeek-V4.1-Flash; conviene tenerlo en cuenta al auditar la procedencia del código.
- Rendimiento real del modelo base no verificable a partir de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yujiepan/magi-2-tiny-random
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Runtime upstream referenciado en la model card: `SandAI-org/MAGI-2` (directorio `inference/`)
- Ficheros auxiliares citados en el repo: `.meta/create_model.py`, `.meta/model.log`, `.meta/env.json`
