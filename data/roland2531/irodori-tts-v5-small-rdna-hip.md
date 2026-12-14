# Roland2531/Irodori-TTS-v5-Small-RDNA-HIP

## Resumen

Irodori-TTS-v5-Small-RDNA-HIP es un paquete de pesos preconvertidos y un motor de inferencia nativo para HIP/ROCm del modelo de sintesis de voz Irodori-TTS-v5-Small, desarrollado originalmente por Aratako. El autor de este repositorio, Roland2531, no reentrena el modelo: redistribuye los pesos del TTS base en formato propietario `.rird` (precision mixta F16/FP32 sin perdida) y el vocoder Semantic-DACVAE-Japanese-32dim en formato `.rdac` (FP32 nativo), junto con un binario ejecutable compilado para seis arquitecturas AMD RDNA 4 y RDNA 3. El objetivo es ofrecer una ruta de inferencia TTS completamente nativa en GPUs AMD Radeon, sin depender de PyTorch ni de CUDA.

El modelo subyacente es un sistema TTS japones basado en flow matching con un backbone transformer (RF-DiT) y un vocoder DACVAE a 48 kHz, complementado por un encoder de texto ModernBERT. La innovacion de este repositorio es el empaquetado y el motor: un binario `rdna_irodori.exe` con cero spill de registros para `gfx1200`, `gfx1201` y `gfx1100`-`gfx1103`, y un bundle portable para Windows x64 con ROCm 10.2.

Es relevante para desarrolladores que trabajan con hardware AMD y necesitan TTS japones de baja latencia en produccion, ya que reporta un RTF de 0,047 y un consumo de VRAM de aproximadamente 1,80 GiB con offload de encoders a CPU. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con flow matching: RF-DiT (transformer) + vocoder DACVAE + encoder de texto ModernBERT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 mixto (matrices 2D en FP16; normas, biases, AdaLN, MLPs de condicionamiento, proyectores y predictor de duracion en FP32); vocoder FP32 nativo |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | `.rird` (F16 mixto, 2,30 GiB) y `.rdac` (FP32, 353,6 MiB); no usa safetensors ni GGUF |
| Tamano del repo | 3,1 GB |
| Frecuencia de muestreo de audio | 48 kHz |
| Motor de inferencia | `rdna_irodori.exe` (HIP/ROCm nativo, 6 arquitecturas RDNA) |
| Hardware verificado | AMD Radeon RX 9070 (`gfx1201`), Windows ROCm 10.2 |

## Arquitectura y entrenamiento

El modelo base Irodori-TTS-v5-Small emplea una arquitectura de flow matching para la generacion de mel-espectrogramas o latentes, con un transformer de difusion rectificada (RF-DiT) como generador y un vocoder DACVAE que sintetiza audio a 48 kHz. El texto de entrada se procesa mediante un encoder ModernBERT, y el sistema incluye un predictor de duracion para alinear la salida. El vocoder Semantic-DACVAE-Japanese-32dim opera con representaciones semanticas de 32 dimensiones y ha sido reempaquetado en FP32 nativo, plegando WeightNorm y Snake1d de FP64 a FP32 sin cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este repositorio es el empaquetado de precision mixta: las matrices grandes del transformer se almacenan en FP16 mientras que los componentes sensibles a la precision (normas, AdaLN, proyectores y predictor de duracion) permanecen en FP32, lo que permite paridad numerica con PyTorch FP32 segun las verificaciones reportadas. Ademas, el binario incluye un tokenizador Unigram embebido y soporta compilacion para seis arquitecturas RDNA con auditoria ISA de 52 kernels sin spill.

## Capacidades

- Sintesis de voz (text-to-speech) en japones a 48 kHz.
- Generacion de audio condicionada por texto con flow matching y CFG (classifier-free guidance) de 40 pasos.
- Clonacion de voz mediante audio de referencia a 48 kHz (documentado en el repositorio del motor).
- Soporte de LoRA PEFT con hot-scaling para adaptar el modelo sin reiniciar el motor.
- Servidor HTTP compatible con la API de OpenAI para integracion en aplicaciones.
- CLI completa para inferencia por linea de comandos.
- Offload de encoders a CPU (`--cpu-encoders`) con AVX-512/AVX2 para reducir el uso de VRAM.
- Verificacion de paridad numerica contra PyTorch FP32 (`--verify-gold`).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Sintesis de voz para asistentes conversacionales en japones: el modelo genera audio a 48 kHz con un RTF de 0,047, lo que permite respuestas de voz casi en tiempo real en una RX 9070.
- Generacion de audiolibros y contenido narrado: la clonacion de voz con audio de referencia de 48 kHz permite mantener una identidad vocal consistente en textos largos.
- Localizacion de contenido al japones: integrado en pipelines de doblaje, el motor nativo HIP evita la dependencia de CUDA y facilita el despliegue en estaciones de trabajo con GPUs AMD.
- Prototipado de interfaces de voz en entornos Windows: el bundle portable con ROCm 10.2 y el servidor HTTP compatible con OpenAI simplifican la integracion en aplicaciones existentes.
- Investigacion en TTS con hardware AMD: el binario y los pesos permiten reproducir experimentos de flow matching y DACVAE sin configurar PyTorch ni ROCm manualmente.
- Ajuste fino con LoRA para dominios especificos: el soporte de PEFT con hot-scaling permite adaptar el timbre o el estilo a un locutor concreto sin reentrenar el modelo completo.
- Despliegue en entornos con VRAM limitada: con `--cpu-encoders` el consumo baja a aproximadamente 1,80 GiB, lo que permite ejecutar el TTS junto a otros servicios en la misma GPU.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Paridad PyTorch FP32 (`--verify-gold`) | 11/11 PASS |
| DACVAE encode | 98,77 dB |
| ModernBERT | 71,36 dB |
| RF-DiT step-0 | 65,14 dB |
| RF-DiT 40-step CFG | 47,65 dB |
| DACVAE decode 48 kHz | 114,24 dB |
| Tiempo total en caliente (13,84 s de audio) | 655,7 ms |
| RTF | 0,047 |
| VRAM dedicada con `--cpu-encoders` | ~1,80 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un modelo TTS y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,80 GiB con `--cpu-encoders` en una RX 9070; sin offload no se especifica la cifra exacta.
- GPU verificada: AMD Radeon RX 9070 (`gfx1201`) con Windows ROCm 10.2.
- GPUs con compilacion y auditoria ISA (sin verificacion funcional reportada): `gfx1200` (RDNA 4) y `gfx1100`-`gfx1103` (RDNA 3).
- No compatible con GPUs NVIDIA ni con CUDA; requiere hardware AMD RDNA 3 o RDNA 4.
- Opciones de despliegue: binario nativo `rdna_irodori.exe`, bundle portable para Windows x64 con ROCm 10.2, CLI y servidor HTTP compatible con OpenAI.
- Latencia y throughput: 655,7 ms para 13,84 s de audio en caliente (RTF 0,047) en RX 9070.
- El offload de encoders a CPU requiere AVX-512 o AVX2 en el host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware | Formato |
|---|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-RDNA-HIP | no disponible | no disponible | ja | MIT | AMD RDNA 3/4 (HIP) | `.rird` / `.rdac` |
| Aratako/Irodori-TTS-v5-Small (original) | no disponible | no disponible | ja | MIT | PyTorch (CUDA/ROCm) | safetensors (presumible) |
| Aratako/Semantic-DACVAE-Japanese-32dim | no disponible | no disponible | ja | MIT | PyTorch | safetensors (presumible) |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la informacion proporcionada. La comparativa se limita al modelo base original y su vocoder, de los que este repositorio es una conversion de formato y un motor de inferencia alternativo.

## Limitaciones y advertencias

- Solo soporta japones; no se documenta multilingue.
- Requiere hardware AMD RDNA 3 o RDNA 4; no funciona en NVIDIA ni en GPUs AMD mas antiguas.
- La verificacion funcional solo se ha realizado en RX 9070 (`gfx1201`); el resto de arquitecturas solo han pasado compilacion y auditoria ISA, sin pruebas de inferencia reportadas.
- El binario es para Windows x64; no se documenta soporte para Linux.
- El formato de pesos es propietario (`.rird`, `.rdac`) y no es compatible con safetensors, GGUF ni con herramientas estandar como llama.cpp, vLLM u Ollama.
- Riesgo de alucinacion en la pronunciacion o entonacion en textos fuera del dominio de entrenamiento; no se documentan sesgos especificos.
- La clonacion de voz plantea riesgos de uso indebido (suplantacion, deepfakes); la licencia MIT no impone restricciones de uso etico, por lo que la responsabilidad recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validacion por parte de la comunidad.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre sesgos conocidos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Roland2531/Irodori-TTS-v5-Small-RDNA-HIP
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Vocoder base: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Motor de inferencia: https://github.com/ruina37520198-a11y/Irodori-RDNA-HIP
