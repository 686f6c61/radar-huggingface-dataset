# Xylolabs/VoxCPM2-GGUF

## Resumen

VoxCPM2-GGUF es la version cuantizada en formato GGUF del modelo de sintesis de voz (text-to-speech) VoxCPM2 desarrollado por OpenBMB. La cuantizacion, realizada por Xylolabs con tecnicas de imatrix, permite ejecutar el modelo en llama.cpp y en entornos con memoria limitada, reduciendo el peso de los ficheros hasta 0,76 GB frente a los 1.471.744.128 parametros del modelo original. El modelo resuelve el problema de desplegar un sistema TTS de alta calidad en hardware local, incluyendo portatiles y GPUs de consumo.

VoxCPM2 es un modelo TTS autoregresivo y de difusion sin tokenizador, con aproximadamente 2.000 millones de parametros segun la model card original, entrenado sobre mas de 2 millones de horas de audio multilingue. Genera audio a 48 kHz y soporta 30 idiomas sin necesidad de etiqueta de idioma. Incluye diseno de voz a partir de descripciones en lenguaje natural, clonacion controlable y clonacion avanzada con audio de referencia y transcripcion.

La relevancia actual radica en que combina una licencia Apache 2.0 (apta para uso comercial), soporte multilingue amplio y una version GGUF optimizada con tablas de fidelidad frente a BF16, lo que facilita su integracion en aplicaciones de sintesis de voz offline, agentes conversacionales y pipelines de audio en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS autoregresivo y de difusion sin tokenizador (tokenizer-free) |
| Parametros totales | 1.471.744.128 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M |
| Idiomas soportados | 30 idiomas (arabe, birmano, chino, danes, neerlandes, ingles, finlandes, frances, aleman, griego, hebreo, hindi, indonesio, italiano, japones, jemer, coreano, lao, malayo, noruego, polaco, portugues, ruso, espanol, suajili, sueco, tagalo, tailandes, turco, vietnamita) y 10 dialectos del chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector de audio `mmproj-VoxCPM2-Q8_0.gguf`) |

## Arquitectura y entrenamiento

VoxCPM2 es un modelo de texto a voz autoregresivo y de difusion que prescinde de tokenizador de audio. El modelo base cuenta con unos 2.000 millones de parametros y genera audio a 48 kHz mediante un AudioVAE V2 que incorpora superresolucion interna: acepta referencias de 16 kHz y produce salida a 48 kHz sin necesidad de sobremuestreo externo. La arquitectura tambien incluye un proyector de audio (mmproj) que facilita el procesamiento multimodal de audio en llama.cpp.

El entrenamiento se realizo sobre mas de 2 millones de horas de datos de voz multilingue, cubriendo los 30 idiomas listados. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens, la composicion del dataset ni sobre si se emplearon tecnicas de RLHF o DPO. La version GGUF de Xylolabs aplica cuantizacion con imatrix (matriz de importancia) y publica metricas de divergencia KL frente a BF16 sobre WikiText-2, chat y texto reservado, con una concordancia Top-1 del 91,91% en Q8_0 y del 74,03% en Q4_K_M.

## Capacidades

- Sintesis de voz multilingue en 30 idiomas sin etiqueta de idioma explicita.
- Diseno de voz a partir de una descripcion en lenguaje natural (genero, edad, tono, emocion, ritmo), sin audio de referencia.
- Clonacion de voz controlable a partir de un clip corto, con guia de estilo opcional para modular emocion, ritmo y expresion manteniendo el timbre.
- Clonacion avanzada mediante audio de referencia y su transcripcion (clonacion por continuacion de audio).
- Salida de audio a 48 kHz de calidad de estudio con superresolucion integrada.
- Sintesis consciente del contexto: infiere prosodia y expresividad a partir del contenido del texto.
- Streaming en tiempo real con RTF tan bajo como ~0,3 en una NVIDIA RTX 4090 y ~0,13 con Nano-VLLM.
- Soporte de prompt de estilo entre parentesis (por ejemplo, "(A calm male narrator)Hello world") en el flujo de llama-tts.
- Compatible con endpoints (segun los tags del Hub).

## Casos de uso

- Atencion al cliente automatizada: sintetizar respuestas en tiempo real con prosodia adecuada al contexto, usando la inferencia de prosodia y el streaming de baja latencia (RTF ~0,3) para mantener conversaciones fluidas.
- Audiolibros y narracion: generar voces consistentes para capitulos completos mediante diseno de voz o clonacion de una voz de referencia, con salida a 48 kHz para publicacion.
- Accesibilidad y lectura de pantalla: integrar el modelo GGUF en aplicaciones de escritorio con llama.cpp para leer texto en 30 idiomas sin depender de servicios en la nube.
- Doblaje y localizacion de contenido: aprovechar el soporte multilingue y la clonacion controlable para mantener el timbre original mientras se cambia el idioma y el estilo emocional.
- Agentes conversacionales locales: combinado con un LLM y llama.cpp, el modelo permite construir asistentes de voz completamente offline en hardware de consumo gracias a las cuantizaciones Q4_K_M (0,92 GB) e IQ4_XS (0,83 GB).
- Generacion de avisos y locuciones dinamicas: sintetizar mensajes personalizados (nombre, tono, emocion) en sistemas de telefonia o notificaciones mediante el diseno de voz por descripcion.
- Prototipado de experiencias de voz en videojuegos: crear voces diversas sin grabar actores, ajustando tono y edad con descripciones en lenguaje natural.

## Benchmarks y rendimiento

La model card de la version GGUF publica metricas de fidelidad (divergencia KL frente a BF16 y acuerdo Top-1) medidas con llama.cpp build b13270 y `-ngl 99` sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL Medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,57 GB | 0,02129 | 0,01144 | 0,00937 | 0,01403 | 91,91% |
| Q6_K | 1,21 GB | 0,04769 | 0,03026 | 0,02393 | 0,03396 | 87,12% |
| Q5_K_M | 1,06 GB | 0,07389 | 0,05014 | 0,03911 | 0,05438 | 84,33% |
| Q5_K_S | 1,03 GB | 0,07900 | 0,05160 | 0,04231 | 0,05764 | 83,80% |
| Q4_K_M | 0,92 GB | 0,20157 | 0,15061 | 0,13100 | 0,16106 | 74,03% |
| Q4_K_S | 0,87 GB | 0,21690 | 0,15746 | 0,13877 | 0,17104 | 73,20% |
| IQ4_XS | 0,83 GB | 0,24820 | 0,15857 | 0,14873 | 0,18517 | 72,54% |
| Q3_K_M | 0,76 GB | 0,54150 | 0,38004 | 0,35324 | 0,42493 | 59,69% |

No se han publicado resultados de benchmarks estandar de TTS (MOS, WER, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,76 GB y 1,57 GB segun la cuantizacion, mas el proyector de audio `mmproj-VoxCPM2-Q8_0.gguf` (1,24 GB), por lo que el total ronda entre 2,0 GB y 2,8 GB.
- GPU recomendadas: NVIDIA RTX 4090 (RTF ~0,3 segun la model card original) y acceleracion adicional con Nano-VLLM (RTF ~0,13).
- Cabe en GPU de consumo: si, las cuantizaciones Q4_K_M, IQ4_XS y Q3_K_M caben en GPUs consumer con 4-6 GB de VRAM; Q8_0 requiere en torno a 3-4 GB.
- Opciones de despliegue: llama.cpp (con `llama-tts` y el flag `-ngl 99`), Nano-VLLM; la libreria original `voxcpm` permite usar el modelo completo en PyTorch (Python >= 3.10, PyTorch >= 2.5.0, CUDA >= 12.0).
- Latencia y throughput: RTF de ~0,3 en RTX 4090 y ~0,13 con Nano-VLLM segun la model card original.

## Comparativa con modelos similares

No se dispone de datos de modelos TTS comparables en la informacion proporcionada para realizar una comparativa con cifras verificables. La model card menciona una tabla comparativa completa en `BENCHMARKS.md`, pero no se incluyen sus valores en la informacion disponible.

## Limitaciones y advertencias

- Se trata de una cuantizacion, no del modelo original: las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M) degradan notablemente la fidelidad (Top-1 del 72,54% y 59,69% respectivamente); para produccion se recomienda Q5_K_M o superior.
- La clonacion de voz presenta riesgos de uso indebido (suplantacion de identidad, deepfakes); se debe evaluar el cumplimiento normativo y aplicar mecanismos de consentimiento.
- Los sesgos de voces, acentos y calidad pueden variar entre idiomas; la model card no detalla la distribucion de datos por idioma.
- La informacion disponible no detalla la longitud maxima de contexto ni limites de duracion de audio; conviene validar estos parametros antes de desplegar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion indicada en NOTICE y respetar las condiciones de la licencia.
- El modelo no esta pensado para tareas fuera de la sintesis de voz; no se debe asumir razonamiento de texto ni otras capacidades generativas.
- La etiqueta de idioma no es necesaria, pero la calidad puede degradarse en idiomas con menos datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio GitHub: https://github.com/OpenBMB/VoxCPM
- Documentacion: https://voxcpm.readthedocs.io/en/latest/
- Demo en vivo: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Pagina de muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Paper (arXiv 2509.24650): https://arxiv.org/abs/2509.24650
- Nano-VLLM para VoxCPM: https://github.com/a710128/nanovllm-voxcpm
- Discord: https://discord.gg/KZUx7tVNwz
- Documentacion OpenBMB: https://openbmb.cn/docs/
- Fichero de benchmarks: https://huggingface.co/Xylolabs/VoxCPM2-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/VoxCPM2-GGUF/blob/main/accuracy-by-size.csv
