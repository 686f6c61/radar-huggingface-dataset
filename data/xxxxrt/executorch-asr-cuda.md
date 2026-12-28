# XXXXRT/executorch-asr-cuda

## Resumen

`XXXXRT/executorch-asr-cuda` es un repositorio de modelos de reconocimiento automático del habla (ASR) empaquetados como programas ExecuTorch compilados y cuantizados para GPUs NVIDIA. No es un modelo único, sino una colección de ocho sistemas ASR de distintos autores (Qwen3-ASR 0.6B y 1.7B, MOSS-Transcribe-Diarize, Whisper large-v3-turbo, Parakeet TDT 0.6B v3, SenseVoiceSmall, Cohere Transcribe 03-2026 y Nemotron 3.5 ASR streaming 0.6B) convertidos a un formato de despliegue común con decodificación especulativa en los tres modelos principales.

El objetivo es resolver la brecha entre modelos ASR de referencia y despliegue en producción: los programas `.pte` incluyen kernels CUDA precompilados para RTX 20/30/40/50, H100 y H200, además de PTX para GPUs con compute capability 8.6 o superior, lo que permite inferencia sin dependencias de frameworks pesados y con arranque rápido. El repo ocupa 23,2 GB y se distribuye bajo Apache 2.0, si bien cada modelo base conserva su licencia original.

Es relevante porque ofrece una vía de despliegue homogénea para ASR en GPU NVIDIA, con decodificación especulativa que acelera la generación de tokens, y porque documenta de forma explícita los límites medidos (cambios de idioma en grabaciones largas, GPUs no verificadas), algo poco habitual en artefactos de este tipo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Variable según modelo base: Qwen3-ASR (encoder/decoder), MOSS-Transcribe-Diarize, Whisper large-v3-turbo, Parakeet TDT, SenseVoice, Cohere Transcribe, Nemotron 3.5 ASR |
| Parámetros totales | 0,6B y 1,7B (Qwen3-ASR); 0,6B (Parakeet, Nemotron); no disponible para el resto |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la caché del decoder admite 6144 filas, equivalente a varios minutos de audio) |
| Tipos de cuantización | int4, int6, bfloat16 (encoder en bfloat16); los cinco modelos en ramas usan bfloat16 completo |
| Idiomas soportados | no disponible en la ficha del repo; el modelo base Cohere Transcribe y Qwen3-ASR son multilingües |
| Licencia | Apache 2.0 (repo); modelos base: MIT (Whisper), CC BY 4.0 (Parakeet), FunASR Model License 1.1 (SenseVoice), OpenMDW 1.1 (Nemotron), Apache 2.0 (Cohere) |
| Formato de pesos | `.ptd` (pesos ExecuTorch) y `.pte` (programas compilados) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: reempaqueta checkpoints existentes en programas ExecuTorch compilados ahead-of-time. Los tres modelos principales (Qwen3-ASR 0.6B, Qwen3-ASR 1.7B y MOSS-Transcribe-Diarize) se dividen en dos programas, `encoder.pte` y `decoder.pte`, con cuantización mixta: int4 para el decoder de 0.6B, int6 para el de 1.7B e int6 en atención y cabeza de salida con int4 en MLP para MOSS, manteniendo el encoder en bfloat16. Los cinco modelos de las ramas secundarias se compilan como un único programa en bfloat16 que va de las muestras de audio a los tokens.

La innovación técnica principal es la decodificación especulativa mediante drafts `dflash` (de `wilsonzheng0327`), que reducen el coste de generación de tokens. Los kernels CUDA se seleccionaron y compilaron en una H100 (y en una H200 para los kernels de RTX 20 y del decoder de Qwen3-ASR 1.7B). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que corresponden a los modelos base y no se detallan aquí.

## Capacidades

- Transcripción de voz a texto (ASR) en modo batch para los tres modelos principales y los cinco de ramas secundarias.
- Decodificación especulativa con drafts dflash en Qwen3-ASR 0.6B, Qwen3-ASR 1.7B y MOSS-Transcribe-Diarize.
- Diarización de hablantes en MOSS-Transcribe-Diarize (identificación de quién habla en cada segmento).
- Detección e identificación de idioma en Qwen3-ASR, que nombra un idioma antes de escribir el texto.
- Streaming en Nemotron 3.5 ASR streaming 0.6B (rama `nemotron-3.5-asr-0.6b`).
- Ejecución desde Python mediante los scripts de la carpeta `python` (solo modelos principales) y mediante servidores C++ en el PR 6124 de SGLang Omni (todos los modelos).
- Soporte de audio largo: la caché del decoder de 6144 filas cubre varios minutos de audio con un diccionario extenso.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas: MOSS-Transcribe-Diarize permite separar hablantes y transcribir audio de varios minutos gracias a la caché de 6144 filas del decoder, lo que lo hace adecuado para actas automáticas.
- Subtitulado y transcripción de contenido audiovisual: Whisper large-v3-turbo en la rama `whisper-large-v3-turbo` ofrece un modelo multilingüe consolidado compilado como un único programa, útil para pipelines de subtitulado por lotes.
- Atención al cliente con voz: Nemotron 3.5 ASR streaming 0.6B permite transcripción en streaming de baja latencia para agentes de voz que necesitan texto parcial mientras el usuario habla.
- Dictado y notas de voz en aplicaciones de escritorio: los programas para Windows (RTX 20/30/40/50) permiten integrar ASR local en aplicaciones x86-64 sin depender de la nube.
- Transcripción multilingüe de grabaciones cortas: Qwen3-ASR 0.6B detecta el idioma y transcribe; para grabaciones con cambio de idioma conviene trocear el audio, ya que el 1.7B tiende a volcar el texto en un solo idioma.
- Procesamiento de audio en servidores con GPU de datacenter: los programas para H100 y H200, compilados y probados en esas tarjetas, sirven para servicios de transcripción de alto volumen con vLLM-like serving vía SGLang Omni.
- Investigación en despliegue ExecuTorch: el repo incluye la receta de compilación en `python/`, útil para reproducir el pipeline de cuantización y compilación AOT para otras GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento son:

| Modelo | Entorno | Resultado |
|---|---|---|
| Cinco modelos de ramas secundarias | H200 frente a versiones MLX | Tasa de error dentro de 0,11 puntos en 440 grabaciones (Parakeet: las 171 en inglés) |
| Programas RTX 20 | H200 (código compilado por el driver) | Mismas tasas de error que el resto |
| Qwen3-ASR 1.7B en grabaciones bilingües (60 audios de 35-118 s, chino e inglés) | — | 13 de 60 transcritas mayoritariamente en inglés (12 en el checkpoint sin cuantizar); Qwen3-ASR 0.6B falló en 1 de 60 |

Los tiempos de ejecución medidos por testers en RTX 5080 (Linux) y RTX 5090, 5070 y 3090 (Windows) están enlazados en el PR 6124 de SGLang Omni, pero no se reproducen en la ficha.

## Requisitos de hardware

- GPU NVIDIA RTX 20 o superior; los programas cubren RTX 20, 30, 40, 50, H100 y H200, más PTX para compute capability 8.6 o superior.
- Driver NVIDIA 580 o superior.
- CPU x86-64 con AVX2.
- Sistema operativo: Linux x86-64 con glibc 2.34 o superior, o Windows (requiere Microsoft Visual C++ Redistributable).
- VRAM estimada: no disponible de forma explícita; el repo completo ocupa 23,2 GB, pero cada modelo se descarga por separado (los modelos principales van de 0,6B a 1,7B en int4/int6, por lo que caben en GPUs consumer de gama media-alta).
- Los programas para RTX 20 no han sido ejecutados todavía en una tarjeta RTX 20 real.
- Los cinco modelos de ramas secundarias no se han ejecutado en tarjetas GeForce; solo se probaron en H200.
- Despliegue: scripts Python en la carpeta `python/` (solo modelos principales) y servidores C++ en el PR 6124 de SGLang Omni (todos los modelos).
- Latencia y throughput: no disponibles en la información proporcionada (enlazados externamente en el PR).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XXXXRT/executorch-asr-cuda (Qwen3-ASR 0.6B) | 0,6B | no disponible (caché 6144 filas) | Sin benchmarks publicados; 1 fallo en 60 audios bilingües | Apache 2.0 | Hugging Face, ejecución GPU NVIDIA |
| Qwen/Qwen3-ASR-0.6B (original) | 0,6B | no disponible | Referencia del empaquetado | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | no disponible | Sin datos en esta ficha | MIT | Rama del repo y Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | no disponible | Diferencia ≤ 0,11 puntos frente a MLX en 171 audios en inglés (H200) | CC BY 4.0 | Rama del repo y Hugging Face |

La ventaja diferencial del repo frente a los checkpoints originales no es la precisión, sino el formato de despliegue: programas ExecuTorch precompilados con kernels CUDA específicos por GPU y decodificación especulativa, lo que evita compilar en el momento de la inferencia.

## Limitaciones y advertencias

- Cambios de idioma en grabaciones largas: Qwen3-ASR 1.7B escribió 13 de 60 grabaciones bilingües chino-inglés mayoritariamente en inglés; se recomienda trocear el audio o usar la variante 0.6B.
- Los programas para RTX 20 no se han probado en una RTX 20 real.
- Los cinco modelos de ramas secundarias no se han ejecutado en tarjetas GeForce; solo en H200.
- Los scripts Python solo funcionan con los tres modelos principales; los cinco restantes requieren los servidores C++ del PR 6124, que el autor indica que necesitan testers.
- Cada modelo base conserva su licencia: SenseVoice usa FunASR Model License 1.1 y Nemotron usa OpenMDW 1.1, con condiciones distintas a Apache 2.0; revisar antes de uso comercial.
- No hay datos de sesgos, tasas de alucinación ni cobertura de idiomas en la información disponible.
- El repo es un artefacto de despliegue, no un modelo entrenado: cualquier limitación de precisión proviene de los checkpoints base.
- Requiere driver NVIDIA 580 o superior y AVX2, lo que excluye hardware más antiguo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XXXXRT/executorch-asr-cuda
- Rama Whisper: https://huggingface.co/XXXXRT/executorch-asr-cuda/tree/whisper-large-v3-turbo
- Rama Parakeet: https://huggingface.co/XXXXRT/executorch-asr-cuda/tree/parakeet-tdt-0.6b-v3
- Rama SenseVoice: https://huggingface.co/XXXXRT/executorch-asr-cuda/tree/sensevoice-small
- Rama Cohere Transcribe: https://huggingface.co/XXXXRT/executorch-asr-cuda/tree/cohere-transcribe-03-2026
- Rama Nemotron: https://huggingface.co/XXXXRT/executorch-asr-cuda/tree/nemotron-3.5-asr-0.6b
- PR de servidores C++ en SGLang Omni: https://github.com/sgl-project/sglang-omni/pull/6124
- Modelos base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B, https://huggingface.co/Qwen/Qwen3-ASR-1.7B, https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize, https://huggingface.co/openai/whisper-large-v3-turbo, https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3, https://huggingface.co/FunAudioLLM/SenseVoiceSmall, https://huggingface.co/CohereLabs/cohere-transcribe-03-2026, https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Drafts dflash: https://huggingface.co/wilsonzheng0327/Qwen3-ASR-0.6B-dflash, https://huggingface.co/wilsonzheng0327/Qwen3-ASR-1.7B-dflash, https://huggingface.co/wilsonzheng0327/MOSS-Transcribe-Diarize-dflash
