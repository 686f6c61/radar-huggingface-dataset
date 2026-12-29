# peonist-ai/voxcpm2-loom

## Resumen

VoxCPM2 Loom es un paquete empaquetado para el runtime Loom (familia halogen) del modelo de texto-a-voz VoxCPM2 de OpenBMB, con pesos de 4,58 GB en BF16 y 48 kHz mono en streaming. Lo publica peonist-ai el 28 de diciembre de 2026 y su proposito es ejecutar el TTS sin PyTorch ni pasos de conversion sobre hardware AMD Strix Halo (gfx1151). El peso del modelo es de aproximadamente 2B parametros, segun se indica en el titulo de la model card.

Resuelve el despliegue en produccion de un TTS con clonacion de voz en runtime: incluye diseno de voz (Voice Design), clonacion mediante `POST /v1/audio/voices`, "Ultimate Cloning", soporte de 30 idiomas y batching continuo con B = 1..8. Su relevancia radica en que convierte el modelo original de OpenBMB en un paquete listo para servir por HTTP sobre ROCm/HRX, con latencia medida de 118-174 ms hasta el primer audio y un factor de tiempo real de 2,7-3,0x en un solo stream.

La arquitectura del paquete incluye un VAE de audio (`audiovae_v2_cl.safetensors`) modificado respecto al original: normalizacion de pesos plegada analiticamente en FP64 a FP32, convoluciones reempaquetadas en channels-last, condicionamiento de frecuencia de muestreo de 48 kHz y tablas LongRoPE y `dt=0` incrustadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base VoxCPM2 de OpenBMB; paquete Loom `speech` v2 con VAE de audio) |
| Parametros totales | ~2B (indicado en el titulo de la model card; no se desglosa) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos sin modificar); no se indican otros formatos cuantizados |
| Idiomas soportados | 30 idiomas (segun la model card; no se enumeran) |
| Licencia | Apache-2.0 (archivos bajo `motif/`: MIT, de ROCm/hrx-loom-library) |
| Formato de pesos | Safetensors (`weights/model.safetensors`, 4,58 GB BF16; `parameter/audiovae_v2_cl.safetensors`) + tokenizer JSON + PCM de voz por defecto |

## Arquitectura y entrenamiento

Se desconoce la arquitectura interna de VoxCPM2 a partir de la informacion disponible: la model card no detalla si el modelo base es transformer o hibrido, ni el numero de tokens de entrenamiento ni la composicion del dataset. Lo que si se documenta es el procedimiento de reempaquetado en Loom: `weights/model.safetensors` se mantiene identico a la revision upstream `7936080b41163874f38610f46f438e2c0757f9fd` de `openbmb/VoxCPM2`, mientras que el VAE de audio (`audiovae_v2_cl.safetensors`) se deriva del `audiovae.pth` original mediante plegado analitico de la normalizacion de pesos en FP64 a FP32, reempaquetado channels-last de convoluciones, incrustacion del condicionamiento a 48 kHz y de las tablas LongRoPE y `dt=0`. El tokenizer reproduce el `tokenizer.json` de upstream con `post_processor` a `null`.

La innovacion practica esta en el empaquetado y la ejecucion: el paquete `speech` v2 expone un servidor HTTP (`halogen-flash-server` 0.25.0 o superior) que ejecuta inferencia nativa sobre ROCm/HRX en AMD Strix Halo (gfx1151), con batching continuo de hasta 8 streams. No se aportan datos sobre RLHF, DPO ni composiciones del dataset de entrenamiento.

## Capacidades

- Texto-a-voz en streaming a 48 kHz mono.
- Diseno de voz mediante el campo `instructions` (por ejemplo, "A warm clear narrator"); el paquete incluye `voice/default_voice.pcm` como centinela de 4 bytes en cero para este modo.
- Clonacion de voz en runtime: carga de audio de referencia con `POST /v1/audio/voices` y uso posterior por `id`.
- "Ultimate Cloning" (capacidad anunciada en la model card; sin mas detalle tecnico).
- Soporte de 30 idiomas.
- Batching continuo con B = 1..8.
- Salida en WAV (`response_format`) a traves de la API HTTP compatible con `/v1/audio/speech`.
- No se documentan tool calling, agentes, vision ni otros modos de razonamiento.

## Casos de uso

- Narracion de contenido y audiolibros en produccion: se usa `/v1/audio/speech` con una voz por defecto y `instructions` para fijar estilo; la salida a 48 kHz cubre requisitos de calidad de studio y el factor 2,7-3,0x real-time permite generar un capitulo sin tiempos de espera prohibitivos.
- Clonacion de locutores para podcasts y medios: el flujo `POST /v1/audio/voices` con un audio de referencia y el servidor con `voice=<id>` permite reutilizar una voz aprobada sin reentrenamiento.
- Generacion de voz para videojuegos y animacion: el diseno de voz con `instructions` y el soporte de 30 idiomas permiten crear variantes de personaje y localizar dialogos desde un mismo despliegue.
- Atencion al cliente con mensajes de voz sintetizados: el batching continuo hasta B = 8 reduce el coste por peticion para picos de trafico; la latencia de primer audio de 118-174 ms es adecuada para respuestas casi interactivas.
- Sistemas de accesibilidad y lectura de textos: conversion de noticias, articulos o documentos a audio 48 kHz con voices clonadas o disenadas; el paquete no requiere pipeline de PyTorch, lo que simplifica el despliegue en un appliance.
- Prototipado de asistentes de voz y demos tecnicas: el servidor HTTP local (`127.0.0.1:8731`) con API compatible con OpenAI permite conectar el modelo a cualquier cliente que consuma `/v1/audio/speech` sin escribir integracion propia.
- Generacion de audio sintetico para pruebas de pipelines: como el paquete se ejecuta con `podman run` y una imagen fija, se puede montar en entornos de CI que no dispongan de GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Si se incluyen mediciones de rendimiento del autor en AMD Strix Halo (gfx1151, BF16 sin modificar):

| Metrica | Valor medido |
|---|---|
| Single stream (`B = 1`) | ~2,7-3,0x tiempo real |
| TTFA a 48 kHz | 118-174 ms |
| Batching continuo (`B = 8`) | ~9,6-11,0x tiempo real |
| Tiempo por hora de audio a 48 kHz (B = 8) | 5,5-6,3 minutos |

## Requisitos de hardware

- Hardware objetivo: maquina con AMD Strix Halo (arquitectura gfx1151); la model card exige explicitamente ese hardware y la imagen `ghcr.io/peonist-ai/halogen-flash-server:0.25.0` o superior.
- VRAM: no se indica cifra concreta; el paquete ocupa 5,0 GB en disco y los pesos BH16 son 4,58 GB, por lo que la inferencia en BF16 necesita al menos ese espacio junto con margen para el VAE y el tokenizer.
- GPU recomendadas: solo se documenta AMD Strix Halo (iGPU integrada con memoria unificada); no hay datos para A100, H100 ni RTX 4090 porque el runtime halogen es especifico de ROCm/HRX.
- Consumer GPU: no hay indicacion de soporte en GPUs consumer NVIDIA; cabe en equipos Strix Halo de gama portatil o mini-PC, pero no se confirma memoria exacta.
- Opciones de despliegue: contenedor `podman run` con `--device /dev/kfd --device /dev/dri --group-add keep-groups` y `--security-opt seccomp=unconfined`; el servidor escucha en `127.0.0.1:8731`. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA 118-174 ms y 2,7-3,0x real-time con B = 1; hasta 11,0x real-time con B = 8 (ver tabla anterior).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; la model card no incluye comparativa con otros TTS. Como referencia, el mismo modelo en version upstream es `openbmb/VoxCPM2`:

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| peonist-ai/voxcpm2-loom | ~2B | No disponible | Safetensors BF16 + VAE + tokenizer JSON | Apache-2.0 (motif/: MIT) | halogen-flash-server 0.25.0+, AMD Strix Halo |
| openbmb/VoxCPM2 (upstream) | ~2B | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha |

No se han encontrado datos de otros TTS de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Dependencia de hardware: el paquete solo esta declarado para AMD Strix Halo (gfx1151) y requiere `halogen-flash-server` 0.25.0 o superior; no es portable a GPUs NVIDIA ni a ejecucion CPU generica segun la informacion disponible.
- Licencia: Apache-2.0 en el modelo, pero los archivos de `motif/` provienen de ROCm/hrx-loom-library con licencia MIT; conviene revisar ambas antes de redistribuir.
- Riesgo de alucinacion y artefactos de audio: no hay datos sobre calidad, metricas MOS o manejo de errores en la model card; los TTS pueden producir artefactos en textos largos o poco comunes.
- Idiomas: se anuncian 30 idiomas, pero no se enumeran ni se documenta el rendimiento por idioma; el castellano no aparece confirmado explicitamente.
- Sin datos de entrenamiento ni sesgos: no se documenta composicion del dataset, sesgos por acento o genero, ni limites de longitud de texto/audio.
- Clonacion de voz: la funcionalidad de clonacion plantea riesgos legales y eticos (suplantacion, derechos de imagen y voz); el autor no incluye salvaguardas documentadas.
- Versionado: el paquete se publica el 2026-12-28 y apunta a una revision concreta de upstream (`7936080b...`); una actualizacion de VoxCPM2 no se reflejara automaticamente.

## Enlaces

- Hugging Face: https://huggingface.co/peonist-ai/voxcpm2-loom
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Codigo del programa (textiles): https://github.com/peonist-ai/textiles/tree/main/programs/wenis/voxcpm2
- Imagen del servidor: `ghcr.io/peonist-ai/halogen-flash-server:0.25.0`
- Licencia MIT de ROCm/hrx-loom-library: archivo `ROCM-LOOM-LICENSE` incluido en el repositorio
