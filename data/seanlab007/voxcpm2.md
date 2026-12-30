# seanlab007/VoxCPM2

## Resumen
VoxCPM2 es un modelo de síntesis de voz (text-to-speech) de tipo diffusion autoregressive y sin tokenizer, publicado por el proyecto OpenBMB y redistribuido en el Hub bajo el identificador `seanlab007/VoxCPM2`. Con aproximadamente 2.290 millones de parámetros, cubre 30 idiomas (además de diez dialectos del chino) y genera audio a 48 kHz directamente, sin necesidad de un upsampler externo. El problema que resuelve es la conversión de texto a voz de alta fidelidad con control fino sobre el timbre y el estilo, incluyendo diseño de voz nueva a partir de una descripción en lenguaje natural y clonación de voz a partir de una referencia corta.

Su relevancia actual radica en la combinación de salida a 48 kHz, soporte multilingüe sin etiquetas de idioma, clonación controlable y streaming en tiempo real con un factor de tiempo real (RTF) de aproximadamente 0,30 en una RTX 4090, todo ello con licencia Apache-2.0 que permite uso comercial. La arquitectura se apoya en un backbone derivado de MiniCPM-4 con un decodificador de audio AudioVAE V2 asimétrico, y el modelo declara un entrenamiento sobre más de 2 millones de horas de voz multilingüe.

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 5,0 GB, está etiquetado con el pipeline `text-to-speech` y se acompaña de una librería Python propia (`voxcpm`) para inferencia, diseño de voz, clonación y streaming.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion autoregressive sin tokenizer (LocEnc → TSLM → RALM → LocDiT), backbone basado en MiniCPM-4; audio vía AudioVAE V2 asimétrico |
| Parámetros totales | 2.290.004.544 (~2B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (frecuencia de tokens de lenguaje de 6,25 Hz) |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | 30 idiomas: zh, en, ar, my, da, nl, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi; más dialectos del chino (sichuanés, cantonés, wu, dongbei, henanés, shaanxi, shandong, tianjin, minnan) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dtype bfloat16) |

## Arquitectura y entrenamiento
VoxCPM2 emplea una arquitectura diffusion autoregressive sin tokenizer en la que la entrada de texto pasa por un codificador local (LocEnc), seguido de un modelo de lenguaje temporal (TSLM) y un modelo de lenguaje autorregresivo (RALM), y finalmente un decodificador de difusión local (LocDiT). El backbone se basa en MiniCPM-4 y suma unos 2B de parámetros en total. La modalidad de audio se gestiona mediante AudioVAE V2, un VAE asimétrico que codifica referencias a 16 kHz y decodifica a 48 kHz, integrando la superresolución dentro del propio modelo y eliminando la necesidad de un upsampler externo.

El modelo declara un entrenamiento sobre más de 2 millones de horas de discurso multilingüe y una frecuencia de tokens de lenguaje de 6,25 Hz, con una longitud máxima de secuencia de 8192 tokens. La model card no detalla la composición exacta del dataset ni si hubo etapas de RLHF o DPO. En cuanto a innovaciones destacables, el modelo soporta síntesis sensible al contexto (infiere prosodia y expresividad a partir del contenido del texto), decodificación por difusión con un número configurable de pasos de inferencia (`inference_timesteps`, por defecto 10), y aceleración mediante Nano-vLLM (RTF ≈0,13 en RTX 4090 frente a ≈0,30 en modo estándar). El modelo admite además ajuste fino supervisado completo (full SFT), según se indica en la model card.

## Capacidades
- Generación de voz multilingüe sin etiqueta de idioma: el texto de entrada en cualquiera de los 30 idiomas se sintetiza directamente.
- Salida de audio a 48 kHz de calidad de estudio, con referencia opcional a 16 kHz y superresolución integrada.
- Diseño de voz (voice design) a partir de una descripción en lenguaje natural (género, edad, tono, emoción, ritmo) sin necesidad de audio de referencia.
- Clonación de voz controlable: clona un timbre a partir de un clip corto y permite guiar emoción, ritmo y expresión mediante indicaciones de estilo entre paréntesis.
- Clonación de alta fidelidad ("ultimate cloning") proporcionando audio de referencia y su transcripción exacta para clonación por continuación de audio.
- Síntesis sensible al contexto, con inferencia automática de prosodia y expresividad.
- Streaming en tiempo real mediante `generate_streaming`.
- Control de generación mediante `cfg_value` e `inference_timesteps`.
- Dialectos del chino: sichuanés, cantonés, wu, dongbei, henanés, shaanxi, shandong, tianjin y minnan.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de las referencias de voz para clonación.

## Casos de uso
- Audiolibros y narración multilingüe: el modelo sintetiza texto en 30 idiomas sin etiquetas de idioma y con prosodia inferida del contexto, lo que permite generar capítulos completos en varios idiomas desde un mismo pipeline y a 48 kHz sin post-procesado de audio.
- Atención al cliente con voces de marca: el diseño de voz a partir de una descripción en lenguaje natural permite crear un timbre corporativo coherente sin grabar a un locutor, y la clonación controlable mantiene el timbre mientras ajusta emoción y ritmo según la conversación.
- Doblaje y localización de vídeo: con clonación de alta fidelidad (audio de referencia más transcripción) se puede preservar el timbre del actor original en el idioma destino, y el streaming con RTF ≈0,13 en Nano-vLLM facilita la generación casi en tiempo real.
- Asistentes de voz en tiempo real: el soporte de streaming (`generate_streaming`) y el RTF de ~0,30 en una RTX 4090 permiten emitir audio conforme se genera texto, reduciendo la latencia percibida en interfaces conversacionales.
- Accesibilidad y lectores de pantalla: la síntesis a 48 kHz y el control de ritmo y expresividad permiten generar lecturas de documentos y contenidos web con calidad superior a la de los motores TTS clásicos, y el soporte de 30 idiomas cubre usuarios de comunidades lingüísticas diversas.
- Generación de contenido para medios y videojuegos: el diseño de voz sin referencia permite crear voces de personajes a partir de descripciones, y la clonación controlable ajusta la interpretación (más rápida, tono alegre) sin regrabar, integrándose en pipelines de producción de audio.
- Prototipado de productos de voz en investigación: con licencia Apache-2.0 y pesos en safetensors, el modelo se puede ajustar con SFT completo para dominios específicos (jerga médica, legal o técnica) y desplegar en entornos comerciales sin restricciones de licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que VoxCPM2 obtiene resultados de vanguardia o competitivos en benchmarks de TTS zero-shot y controlable (Seed-TTS-eval, CV3-eval, InstructTTSEval y MiniMax Multilingual Test), pero remite al repositorio de GitHub para las tablas completas y no incluye cifras en la información proporcionada. Los únicos datos de rendimiento disponibles son el RTF de aproximadamente 0,30 en una RTX 4090 en modo estándar y de aproximadamente 0,13 con Nano-vLLM.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 8 GB según la model card, con pesos en bfloat16.
- GPU recomendadas: NVIDIA RTX 4090 para el RTF de referencia (~0,30 estándar, ~0,13 con Nano-vLLM); no se especifican otros modelos en la información disponible.
- Cabe en GPU de consumo: sí, con ~8 GB de VRAM es compatible con tarjetas de gama alta de consumo como la RTX 4090; no se detallan requisitos para GPU de gama media.
- Opciones de despliegue: librería `voxcpm` (instalable con `pip install voxcpm`), con requisitos de Python ≥ 3.10, PyTorch ≥ 2.5.0 y CUDA ≥ 12.0; aceleración mediante Nano-VLLM. No se mencionan vLLM estándar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de aproximadamente 0,30 en RTX 4090 (modo estándar) y aproximadamente 0,13 con Nano-vLLM, lo que implica generación más rápida que el tiempo real en ambos casos.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (TTS multilingüe con clonación de voz) con parámetros, contexto, rendimiento y licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con más de 2 millones de horas de voz multilingüe, es esperable que herede sesgos de los datos de origen, pero no hay evidencia publicada en la ficha.
- Riesgo de alucinación: en TTS el riesgo se manifiesta como prosodia incorrecta, pronunciación errónea o artefactos de audio; no se documentan tasas de error en la información disponible.
- Limitaciones de contexto e idioma: la longitud máxima de secuencia es de 8192 tokens con una frecuencia de 6,25 Hz, lo que acota la duración máxima de una síntesis continua; aunque se soportan 30 idiomas, no se detalla la cobertura ni la calidad relativa por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales en la información disponible.
- Caveats para producción: la clonación de voz tiene implicaciones legales y éticas (consentimiento, suplantación de identidad) que no se abordan en la model card; el identificador del repositorio (`seanlab007/VoxCPM2`) no coincide con el del proyecto original OpenBMB, por lo que conviene verificar la procedencia de los pesos antes de desplegarlos. La inferencia requiere CUDA ≥ 12.0 y PyTorch ≥ 2.5.0, lo que limita entornos con versiones anteriores.

## Enlaces
- Hugging Face: https://huggingface.co/seanlab007/VoxCPM2
- Repositorio GitHub: https://github.com/OpenBMB/VoxCPM
- Documentación: https://voxcpm.readthedocs.io/en/latest/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Página de muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Discord: https://discord.gg/KZUx7tVNwz
- Wiki MiniCPM: https://openbmb.cn/docs/
- Nano-vLLM para aceleración: https://github.com/a710128/nanovllm-voxcpm
- Artículo arXiv: 2509.24650
