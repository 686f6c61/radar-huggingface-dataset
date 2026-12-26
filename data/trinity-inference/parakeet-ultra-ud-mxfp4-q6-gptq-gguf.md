# Trinity-Inference/parakeet-ultra-UD-MXFP4-Q6-GPTQ-GGUF

## Resumen
parakeet-ultra-UD-MXFP4-Q6-GPTQ-GGUF es una cuantización GGUF de precisión mixta de moondream/parakeet-ultra, un modelo de reconocimiento automático del habla (ASR) basado en FastConformer-TDT de 0,6B de parámetros, a su vez post-entrenado desde nvidia/parakeet-tdt-0.6b-v3. Lo publica Trinity-Inference y está empaquetado para inferencia local en transcribe.cpp y Tacita. Resuelve la transcripción multilingüe en 24 idiomas europeos con detección automática de idioma, ocupando solo 368,31 MiB (4,92 bits por peso, 3,3 veces más pequeño que FP16).

El modelo mantiene una precisión cercana a FP16 sin cuantizar (WER macro de 24 idiomas de 8,89 % frente a 8,90 % del baseline) y no produce alucinaciones en audio no verbal. Está diseñado para ejecutarse localmente en GPU de escritorio, CPU, iPhone y Android, lo que lo hace relevante para aplicaciones de dictado y transcripción en dispositivo sin depender de la nube. El checkpoint se publica bajo licencia CC BY 4.0 con 627.265.543 parámetros totales y capacidad de procesar audio de 16 kHz en 128 canales mel.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Transformer convolucional autoregresivo con decodificación TDT), 24 capas de encoder |
| Parámetros totales | 627.265.543 (0,6B) |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (ventana de audio en 128-mel a 16 kHz; tamaño máximo de chunk no especificado) |
| Tipos de cuantización | MXFP4 con precisión mixta (4,92 bpw, configuración UD-MXFP4-Q6-GPTQ); activaciones W4A8 (Q8_0) o W4A16 (FP16) |
| Idiomas soportados | 25 idiomas europeos: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (archivo parakeet-ultra-UD-MXFP4-Q6-GPTQ-d10.gguf, 386.198.048 bytes) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura FastConformer-TDT de NVIDIA: un encoder convolucional de 24 capas que procesa espectrogramas mel de 128 canales a 16 kHz y un decoder TDT (Token-and-Duration Transducer) que predice simultáneamente tokens y duraciones para decodificación no autoregresiva. El vocabulario consta de 8192 tokens BPE más un token blank. La cuantización aplicada es MXFP4 con esquema GPTQ (Q6 en la denominación) que reduce el peso a 4,92 bits por peso con precisión mixta selectiva.

El entrenamiento original proviene de nvidia/parakeet-tdt-0.6b-v3, del que se post-entrenó moondream/parakeet-ultra. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica principal del checkpoint publicado es su estrategia de cuantización: mantiene activaciones en W4A8 o W4A16 para preservar la precisión ASR, con resultados de WER muy próximos a FP16 en hardware muy dispar (servidor, móvil y CPU de escritorio).

## Capacidades
- Reconocimiento automático del habla multilingüe en 25 idiomas europeos con detección automática de idioma.
- Transcripción de audio mono a 16 kHz con normalización de texto tipo Whisper.
- Decodificación TDT que reduce pile-up y latencia frente a CTC o transformer-decoder clásico.
- Robusto ante audio no verbal: 0 alucinaciones en 18 clips de no-habla.
- Ejecución multiplataforma vía ggml: GPU Vulkan, CUDA, Metal y CPU.
- Soporte de cuantización MXFP4 con activaciones cuantizadas opcionales (W4A8/W4A16).
- No soporta tool calling, function calling, agentes ni capacidades de visión o audio generativo; es un modelo ASR puro.

## Casos de uso
- Dictado local en escritorio: el modelo transcribe en tiempo real con 4,92 bpw y baja latencia sobre GPU integrada (Radeon 780M a 48,8x tiempo real), integrándose en aplicaciones de escritura por voz sin depender de la nube.
- Transcripción de reuniones en inglés: con 9,47 % de WER en AMI-IHM, puede usarse para actas automáticas de reuniones grabadas con múltiples hablantes, aunque requerirá diarización externa.
- Aplicaciones móviles offline: con 55x tiempo real en iPhone 17 Pro Metal y 6,5-13x en Pixel 8 CPU, permite dictado y transcripción sin conexión en apps iOS/Android.
- Subtitulado de contenido en 24 idiomas europeos: WER macro de 8,89 % sobre FLEURS, apto para generar subtítulos en vídeos y podcasts en múltiples lenguas con detección automática.
- Atención al cliente con verificación de llamadas: en un pipeline que convierta audio en texto para búsqueda o análisis, el modelo reduce el coste frente a servicios en la nube y mantiene los datos en local.
- Sistemas de accesibilidad: transcripción de voz a texto para usuarios con discapacidad auditiva en dispositivos de bajo consumo, aprovechando la ejecución en CPU.
- Archivo y búsqueda de audio: transcripción masiva de grabaciones mediante transcribe.cpp en lotes, con throughput suficiente para horas de audio en minutos en GPU de escritorio.

## Benchmarks y rendimiento
Resultados sobre FLEURS test split completo (19.496 enunciados, 404.812 palabras, normalización Whisper, activaciones W4A16):

| Métrica | Valor |
|---|---:|
| WER macro 24 idiomas europeos | 8,89 % |
| WER micro 24 idiomas europeos | 8,86 % |
| Alucinaciones en no-habla (18 clips) | 0 |

WER por idioma (selección representativa):

| Idioma | WER | Idioma | WER |
|---|---:|---|---:|
| Italiano (it) | 2,15 % | Rumano (ro) | 9,54 % |
| Español (es) | 2,80 % | Estonio (et) | 9,68 % |
| Alemán (de) | 3,69 % | Croata (hr) | 10,04 % |
| Portugués (pt) | 3,74 % | Búlgaro (bg) | 10,20 % |
| Inglés (en) | 3,86 % | Checo (cs) | 10,57 % |
| Francés (fr) | 4,41 % | Húngaro (hu) | 11,06 % |
| Ucraniano (uk) | 5,04 % | Sueco (sv) | 11,54 % |
| Ruso (ru) | 5,28 % | Danés (da) | 14,98 % |
| Neerlandés (nl) | 5,64 % | Maltés (mt) | 15,04 % |
| Polaco (pl) | 5,97 % | Lituano (lt) | 16,79 % |
| Eslovaco (sk) | 7,34 % | Letón (lv) | 17,03 % |
| Finlandés (fi) | 9,29 % | Esloveno (sl) | 17,68 % |

Suites adicionales en inglés (W4A16):

| Suite | Clips | WER |
|---|---:|---:|
| FLEURS inglés (normalizado) | 647 | 3,72 % |
| Dictado en directo (stream0) | 24 | 4,97 % |
| AMI-IHM reuniones | 1.000 | 9,47 % |
| Voz en silencio (-20 dB) | 24 | 15,85 % |
| No-habla | 18 | 0 alucinaciones |

Paridad y velocidad (subconjunto FLEURS 240 clips, 24 idiomas, 46 min, 5.065 palabras):

| Hardware y backend | Activaciones | WER 24-EU | WER Big-6 (en/de/fr/es/it/pt) | Throughput |
|---|---|---:|---:|---:|
| Baseline FP16 sin cuantizar | FP16 | 8,90 % | 3,42 % | — |
| RTX 5090 (referencia) | W4A16 | 9,18 % | 3,50 % | — |
| Radeon 780M Vulkan | W4A16 | 9,06 % | 3,50 % | 48,8x RT |
| Ryzen 7 8845H CPU (4 hilos) | W4A8 | 9,38 % | 3,50 % | 21,2x RT |
| iPhone 17 Pro Metal | W4A16 | 9,26 % | 3,57 % | 55,0x RT |
| iPhone 17 Pro CPU | FP16 | 9,24 % | 3,50 % | 26,8x RT |
| Pixel 8 CPU | W4A8 | 9,26 % | 3,57 % | 6,5x RT sostenido / 11-13x pico |

## Requisitos de hardware
- Tamaño del archivo de pesos: 368,31 MiB (386.198.048 bytes), lo que permite inferencia en memoria muy reducida; la VRAM efectiva depende del backend y del tamaño de chunk de audio.
- GPU recomendadas: cualquier GPU con Vulkan o CUDA con soporte MXFP4; el informe cita RTX 5090 como referencia y Radeon 780M integrada como ejemplo funcional.
- Cabe holgadamente en GPU consumer (RTX 4090, RTX 3090, RTX 5090) y en GPU integradas (Radeon 780M).
- Opciones de despliegue: transcribe.cpp (ggml) y Tacita; requiere compilación con soporte MXFP4 activado.
- Latencia y throughput: entre 6,5x y 55x tiempo real según hardware (Pixel 8 CPU a iPhone 17 Pro Metal y Radeon 780M). La cuantización reduce el tamaño 3,3 veces respecto a FP16 con un coste de WER de 0,28 puntos porcentuales en el subconjunto de 24 idiomas.
- Nota importante: en GPU NVIDIA Blackwell (sm_120), evitar rutas CUDA que cuantifiquen activaciones a FP4 (W4A4); mantener W4A8 (Q8_0) o W4A16 (FP16), ya que W4A4 degrada la precisión ASR sobre pesos MXFP4.

## Comparativa con modelos similares
| Modelo | Parámetros | Idiomas | Contexto audio | Licencia | Formato | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Trinity-Inference/parakeet-ultra-UD-MXFP4-Q6-GPTQ-GGUF | 0,6B | 25 (europeos) | no disponible | CC BY 4.0 | GGUF MXFP4 (368 MiB) | Hugging Face, transcribe.cpp |
| moondream/parakeet-ultra (base sin cuantizar) | 0,6B | 25 (europeos) | no disponible | no disponible en la información | safetensors | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | ASR (mayormente inglés) | no disponible | no disponible | no disponible | Hugging Face |
| Whisper-large-v3 (referencia de categoría) | 1,55B | ~99 | 30 s | MIT | safetensors/GGUF | Hugging Face, whisper.cpp |

El modelo cuantizado ofrece un tamaño 3,3 veces menor que FP16 con WER cercano al baseline y una huella de 368 MiB que facilita el despliegue en móvil y dispositivos embebidos, a cambio de no cubrir idiomas no europeos y de requerir un runtime con soporte MXFP4.

## Limitaciones y advertencias
- Sesgos: al estar entrenado mayormente con datos de FLEURS y corpus europeos, el rendimiento cae notablemente en idiomas de menor cobertura (letón 17,03 %, esloveno 17,68 %) frente a los principales (italiano 2,15 %, español 2,80 %).
- Riesgo de alucinación: en audio no verbal el informe indica 0 alucinaciones en 18 clips, pero el conjunto es muy pequeño; en producción conviene validar con audio real y considerar detección de actividad vocal.
- Dependencia de activaciones: no usar W4A4 en Blackwell; se degrada la precisión ASR. Requiere activaciones W4A8 o W4A16.
- Limitación de contexto: no se especifica la longitud máxima de chunk; la ventana de audio debe gestionarse por segmentos en el cliente o runtime.
- Licencia CC BY 4.0: obliga a atribución, pero permite uso comercial con el debido crédito a Trinity Inference, moondream y NVIDIA; revisar NOTICE.txt.
- Latencia en voz en silencio: WER de 15,85 % a -20 dB, por lo que grabaciones con señal muy baja requieren mejora de audio previa.
- Requiere compilación específica de transcribe.cpp/ggml con MXFP4; builds sin este flag no funcionarán.
- En CPU el throughput es menor (21x en Ryzen de 4 hilos, 6,5x sostenido en Pixel 8), lo que puede limitar la transcripción en directo en dispositivos modestos.

## Enlaces
- Hugging Face: https://huggingface.co/Trinity-Inference/parakeet-ultra-UD-MXFP4-Q6-GPTQ-GGUF
- Modelo base (quantized): https://huggingface.co/moondream/parakeet-ultra
- Upstream NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Runtime Tacita: https://gitlab.com/integral-inference/tacita
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
