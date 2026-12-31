# suliniacats/VoxCPM2

## Resumen

VoxCPM2 es un modelo de texto a voz (TTS) de codigo abierto desarrollado por OpenBMB, publicado en el Hub bajo el identificador `suliniacats/VoxCPM2`. A diferencia de los enfoques clasicos basados en tokenizador de audio, VoxCPM2 es un modelo autorregresivo de difusion sin tokenizador, con 2.290 millones de parametros y un backbone derivado de MiniCPM-4. Genera audio a 48 kHz a partir de texto en 30 idiomas sin necesidad de etiquetas de idioma.

El modelo resuelve tres problemas habituales en TTS de produccion: la calidad de salida (48 kHz mediante el AudioVAE V2 con superresolucion integrada, que acepta referencias de 16 kHz), el control creativo de la voz (diseno de voz por descripcion en lenguaje natural y clonacion controlable por estilo) y la latencia (streaming en tiempo real con RTF de ~0,30 en una RTX 4090). Se entrena sobre mas de 2 millones de horas de habla multilingue.

Su relevancia actual radica en que combina licencia Apache-2.0, uso comercial libre y pesos abiertos en safetensors, lo que lo situa como alternativa directamente desplegable frente a servicios TTS propietarios. El repositorio ocupa 5,0 GB y el modelo esta pensado para inferencia en bfloat16 con un consumo de VRAM de aproximadamente 8 GB segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autorregresiva de difusion sin tokenizador (LocEnc -> TSLM -> RALM -> LocDiT), backbone MiniCPM-4 |
| Parametros totales | 2.290.004.544 (~2,29 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8192 tokens de secuencia (tasa de tokens del LM: 6,25 Hz) |
| Tipos de cuantizacion | bfloat16 (dtype declarado); no se detallan otras cuantizaciones |
| Idiomas soportados | 30: arabe, birmano, chino, danes, neerlandes, ingles, finlandes, frances, aleman, griego, hebreo, hindi, indonesio, italiano, japones, jemer, coreano, lao, malayo, noruego, polaco, portugues, ruso, espanol, suajili, sueco, tagalo, tailandes, turco y vietnamita; mas 9 dialectos del chino (sichuan, cantonés, wu, dongbei, henan, shaanxi, shandong, tianjin, minnan) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `voxcpm`) |

## Arquitectura y entrenamiento

VoxCPM2 sigue una arquitectura autorregresiva de difusion sin tokenizador organizada en cuatro modulos encadenados: LocEnc, TSLM, RALM y LocDiT. El backbone del modelo de lenguaje esta basado en MiniCPM-4 y suma 2B parametros en total, con una tasa de emision de tokens de 6,25 Hz. El decodificador de audio es AudioVAE V2, con codificacion y decodificacion asimetricas: acepta audio de referencia a 16 kHz y produce salida a 48 kHz mediante superresolucion integrada, sin necesidad de un upsampler externo. La secuencia maxima manejada por el LM es de 8192 tokens.

El entrenamiento se realizo sobre mas de 2 millones de horas de habla multilingue. La model card no detalla la composicion del dataset, el numero de tokens de texto ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa; la aceleracion documentada proviene de la integracion con Nano-VLLM, que reduce el RTF de ~0,30 a ~0,13 en una RTX 4090. La model card indica que el modelo admite ajuste fino supervisado completo (SFT), aunque el texto disponible se corta al inicio de esa seccion.

## Capacidades

- Sintesis de voz multilingue en 30 idiomas sin etiqueta de idioma: el texto de entrada se procesa directamente en el idioma detectado.
- Diseno de voz (voice design): genera una voz nueva a partir de una descripcion en lenguaje natural (genero, edad, tono, emocion, ritmo), sin audio de referencia.
- Clonacion controlable: clona una voz desde un clip corto y permite guiar el estilo (emocion, ritmo, expresion) preservando el timbre.
- Clonacion de maxima fidelidad: con audio de referencia y su transcripcion exacta, reproduce matices vocales mediante continuacion de audio.
- Salida a 48 kHz con calidad de estudio, con superresolucion integrada desde referencias de 16 kHz.
- Sintesis sensible al contexto: infiere prosodia y expresividad a partir del contenido del texto.
- Streaming en tiempo real mediante `generate_streaming`, con RTF de ~0,30 en RTX 4090 y ~0,13 con Nano-VLLM.
- Control de inferencia mediante parametros `cfg_value` e `inference_timesteps` (por ejemplo, 2,0 y 10 en los ejemplos de la model card).
- Dialectos del chino: 9 variantes regionales soportadas.
- No se documentan capacidades de vision, audio de entrada como tarea principal ni tool calling; es un modelo especifico de texto a voz.

## Casos de uso

- Audiolibros y narracion larga: el modelo maneja secuencias de hasta 8192 tokens y sintetiza 30 idiomas sin etiquetas, por lo que un pipeline editorial puede generar capitulos completos en varios idiomas con la misma infraestructura y salida a 48 kHz.
- Atencion al cliente con voz de marca: el diseno de voz permite crear una voz corporativa unica a partir de una descripcion textual, sin necesidad de grabar locuciones ni disponer de un locutor de referencia.
- Doblaje y localizacion: la clonacion controlable conserva el timbre de un locutor mientras se ajusta ritmo y emocion, util para doblar contenido a los 30 idiomas soportados manteniendo coherencia de voz entre segmentos.
- Asistentes conversacionales en tiempo real: el streaming con RTF de ~0,13 usando Nano-VLLM permite respuestas habladas con latencia baja, adecuado para agentes de voz interactivos.
- Accesibilidad y lectura de contenido: la sintesis sensible al contexto infiere prosodia del texto, lo que mejora la inteligibilidad en lecturas de documentos tecnicos, noticias o interfaces.
- Produccion de contenido y locuciones publicitarias: la clonacion de maxima fidelidad con transcripcion reproduce matices vocales, y el control de estilo permite generar variantes de una misma locucion (mas rapida, tono alegre) sin regrabar.
- Prototipado de personajes para videojuegos: el diseno de voz por descripcion permite generar voces nuevas para NPC o personajes antes de contratar locucion definitiva.

## Benchmarks y rendimiento

La model card afirma resultados de vanguardia o competitivos en benchmarks de TTS zero-shot y controlable, y remite al repositorio de GitHub para las tablas completas (Seed-TTS-eval, CV3-eval, InstructTTSEval y MiniMax Multilingual Test). No se han publicado cifras concretas de benchmarks en la informacion disponible.

| Metrica | Valor |
|---|---|
| Seed-TTS-eval | no disponible |
| CV3-eval | no disponible |
| InstructTTSEval | no disponible |
| MiniMax Multilingual Test | no disponible |
| RTF en RTX 4090 (estandar) | ~0,30 |
| RTF en RTX 4090 (Nano-VLLM) | ~0,13 |

## Requisitos de hardware

- VRAM estimada: ~8 GB en bfloat16 segun la model card; el repo completo ocupa 5,0 GB en disco.
- GPU recomendadas: NVIDIA RTX 4090 para el RTF de referencia (~0,30 estandar, ~0,13 con Nano-VLLM). No se especifican cifras para A100 o H100.
- Cabe en GPU de consumo: si, con ~8 GB de VRAM el modelo entra en tarjetas de 12 GB o superiores (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090). No se documenta comportamiento en GPU de 8 GB exactos ni en CPU.
- Entorno: Python >= 3.10, PyTorch >= 2.5.0 y CUDA >= 12.0.
- Opciones de despliegue: paquete `voxcpm` (`pip install voxcpm`) con API `VoxCPM.from_pretrained`; soporte de streaming mediante `generate_streaming`; aceleracion con Nano-VLLM (repositorio `a710128/nanovllm-voxcpm`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de ~0,30 en RTX 4090 y ~0,13 con Nano-VLLM, lo que implica generacion mas rapida que el tiempo real en ambos casos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada, por lo que no es posible construir una comparativa con cifras verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxCPM2 | 2,29 B | 8192 tokens (6,25 Hz) | Apache-2.0 | Hugging Face, repo de 5,0 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: la model card no documenta evaluaciones de sesgo; al entrenarse con mas de 2 millones de horas de habla multilingue, es esperable que herede sesgos de pronunciacion, acento y prosodia de los datos, especialmente en idiomas con menos representacion.
- Alucinacion y artefactos: no se publican tasas de error ni evaluaciones de inteligibilidad; en TTS, los riesgos tipicos son omision de palabras, pronunciacion incorrecta de nombres propios y artefactos en textos muy largos o con caracteres no soportados.
- Idioma y contexto: la secuencia maxima es de 8192 tokens a 6,25 Hz, lo que limita la duracion por peticion; los textos fuera de los 30 idiomas y 9 dialectos del chino no estan soportados explicitamente.
- Licencia: Apache-2.0 permite uso comercial, pero la clonacion de voz plantea requisitos legales y eticos ajenos al modelo (consentimiento del locutor, derechos de imagen y voz); el usuario es responsable de su cumplimiento.
- Repositorio: el identificador publicado es `suliniacats/VoxCPM2` (0 descargas, 0 likes, creado y actualizado el 2026-12-30), mientras que los ejemplos de la model card cargan `openbmb/VoxCPM2`; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- Documentacion incompleta: el texto de la model card disponible se interrumpe en la seccion de ajuste fino, y no hay datos publicados de benchmarks, cuantizaciones alternativas ni rendimiento en CPU.
- Dependencias: requiere CUDA >= 12.0 y PyTorch >= 2.5.0; no se documenta soporte para entornos sin GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/suliniacats/VoxCPM2
- Repositorio en GitHub: https://github.com/OpenBMB/VoxCPM
- Documentacion: https://voxcpm.readthedocs.io/en/latest/
- Guia de inicio rapido: https://voxcpm.readthedocs.io/en/latest/quickstart.html
- Demo en vivo: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Discord: https://discord.gg/KZUx7tVNwz
- Wiki de MiniCPM: https://openbmb.cn/docs/
- Nano-VLLM para VoxCPM: https://github.com/a710128/nanovllm-voxcpm
- Paper (arXiv): https://arxiv.org/abs/2509.24650
