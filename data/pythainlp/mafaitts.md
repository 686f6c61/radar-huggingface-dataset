# pythainlp/MaFaiTTS

## Resumen

MaFaiTTS es un modelo de síntesis de voz (text-to-speech) multilingüe publicado en el Hub de Hugging Face bajo el identificador `pythainlp/MaFaiTTS`, con licencia Apache-2.0 y 2.290.004.544 parámetros de pesos completos (aproximadamente 2,29 mil millones). La model card del repositorio lo presenta como VoxCPM2, un modelo de TTS difusivo autorregresivo y sin tokenizador desarrollado en el ecosistema OpenBMB, con salida de audio a 48 kHz y soporte para 30 idiomas, clonación de voz y diseño de voz a partir de una descripción en lenguaje natural.

El modelo resuelve el problema de la generación de voz de alta fidelidad y controlable sin necesidad de un tokenizador de texto intermedio: emplea una cadena de módulos (LocEnc, TSLM, RALM y LocDiT) sobre un backbone basado en MiniCPM-4, y un AudioVAE V2 asimétrico que acepta referencias de 16 kHz y produce audio de 48 kHz mediante superresolución integrada. Se entrenó con más de 2 millones de horas de voz multilingüe.

Su relevancia actual radica en que combina clonación de voz controlable, diseño de voz sin audio de referencia, streaming en tiempo real (RTF de aproximadamente 0,30 en una RTX 4090, y aproximadamente 0,13 con Nano-VLLM) y una licencia permisiva para uso comercial, con un requisito de VRAM estimado de unos 8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS difusivo autorregresivo sin tokenizador (LocEnc → TSLM → RALM → LocDiT), backbone basado en MiniCPM-4 |
| Parámetros totales | 2.290.004.544 (aproximadamente 2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud máxima de secuencia) |
| Tipos de cuantización | no disponible (pesos en bfloat16 según la model card) |
| Idiomas soportados | 30 idiomas: zh, en, ar, my, da, nl, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi; más dialectos del chino (sichuanés, cantonés, wu, dongbei, henanés, shaanxi, shandong, tianjin, minnan) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 5,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de texto a voz difusivo autorregresivo sin tokenizador de texto, compuesto por cuatro módulos encadenados: LocEnc, TSLM, RALM y LocDiT. El backbone está basado en MiniCPM-4 y suma un total de 2B parámetros. El módulo de audio, AudioVAE V2, tiene codificación y decodificación asimétricas: acepta audio de referencia a 16 kHz y genera salida a 48 kHz mediante superresolución integrada, sin necesidad de un upsampler externo. La tasa de tokens del modelo de lenguaje es de 6,25 Hz y la longitud máxima de secuencia es de 8192 tokens, con pesos en bfloat16.

El entrenamiento se realizó sobre más de 2 millones de horas de datos de voz multilingüe. La model card no detalla la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Entre las innovaciones técnicas destacables están la eliminación del tokenizador de texto, la superresolución integrada en el VAE de audio, la síntesis consciente del contexto (que infiere prosodia y expresividad a partir del contenido del texto) y el soporte de streaming en tiempo real con aceleración mediante Nano-VLLM.

## Capacidades

- Generación de voz multilingüe en 30 idiomas sin necesidad de etiqueta de idioma: el texto de entrada se procesa directamente en el idioma detectado.
- Diseño de voz (voice design): genera una voz nueva a partir de una descripción en lenguaje natural (género, edad, tono, emoción, ritmo), sin audio de referencia.
- Clonación de voz controlable: clona una voz a partir de un clip corto, con guía opcional de estilo para modular emoción, ritmo y expresión manteniendo el timbre.
- Clonación de máxima fidelidad ("ultimate cloning"): acepta audio de referencia junto con su transcripción exacta para clonación por continuación de audio.
- Salida de audio a 48 kHz de calidad de estudio, con entrada de referencia de 16 kHz y superresolución integrada.
- Síntesis consciente del contexto: infiere prosodia y expresividad a partir del contenido del texto.
- Streaming en tiempo real con `generate_streaming`.
- Control de parámetros de inferencia: `cfg_value` e `inference_timesteps`.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz para clonación.

## Casos de uso

- Audiolibros y narración automatizada: el modelo sintetiza texto largo en 30 idiomas con prosodia inferida del contexto, y su ventana de 8192 tokens permite procesar pasajes extensos sin fragmentación excesiva.
- Atención al cliente con voz sintética: la clonación controlable permite mantener un timbre de marca consistente mientras se ajusta el tono (por ejemplo, más cercano o más formal) según la conversación.
- Doblaje y localización de contenidos: con 30 idiomas y clonación de voz, se puede reutilizar la voz de un actor original en otro idioma manteniendo el timbre.
- Asistentes de voz en tiempo real: el streaming con RTF de aproximadamente 0,30 en RTX 4090 (y aproximadamente 0,13 con Nano-VLLM) habilita respuestas habladas con latencia baja en aplicaciones interactivas.
- Accesibilidad y lectura de pantalla: la salida a 48 kHz y el diseño de voz permiten generar voces personalizadas para usuarios con preferencias específicas de tono y ritmo.
- Generación de voces para personajes y videojuegos: el diseño de voz a partir de descripciones en lenguaje natural evita disponer de grabaciones de referencia para crear voces nuevas.
- Prototipado de contenido audiovisual: la clonación de máxima fidelidad con transcripción permite reproducir matices vocales concretos para pruebas de doblaje o maquetas.

## Benchmarks y rendimiento

La model card indica que VoxCPM2 alcanza resultados estado del arte o competitivos en benchmarks principales de TTS zero-shot y controlable (Seed-TTS-eval, CV3-eval, InstructTTSEval y MiniMax Multilingual Test), pero remite al repositorio de GitHub para las tablas completas. No se han publicado resultados numéricos de benchmarks en la información disponible.

Datos de rendimiento disponibles en la model card:

| Métrica | Valor |
|---|---|
| RTF en NVIDIA RTX 4090 (estándar) | aproximadamente 0,30 |
| RTF con Nano-VLLM | aproximadamente 0,13 |
| VRAM estimada | aproximadamente 8 GB |
| Tasa de tokens del LM | 6,25 Hz |
| Frecuencia de salida | 48 kHz |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB según la model card, con pesos en bfloat16.
- GPU recomendadas: NVIDIA RTX 4090 para streaming en tiempo real (RTF aproximado de 0,30); con Nano-VLLM el RTF baja a aproximadamente 0,13. No se especifican requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, en el rango de 8 GB de VRAM (por ejemplo, RTX 4090); no se detallan otros modelos concretos.
- Opciones de despliegue: paquete `voxcpm` (Python ≥ 3.10, PyTorch ≥ 2.5.0, CUDA ≥ 12.0) y aceleración con Nano-VLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de aproximadamente 0,30 en RTX 4090 y aproximadamente 0,13 con Nano-VLLM; no se proporcionan cifras de throughput en segundos de audio por segundo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card menciona los benchmarks Seed-TTS-eval, CV3-eval, InstructTTSEval y MiniMax Multilingual Test como referencia de evaluación, pero no incluye tablas comparativas con modelos concretos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al entrenarse con más de 2 millones de horas de voz multilingüe, es razonable esperar sesgos derivados de la distribución de los datos, pero no se detallan.
- Riesgo de alucinación o artefactos de audio: no se documenta explícitamente; en TTS difusivo existe riesgo de prosodia incorrecta o pronunciación errónea en textos ambiguos o fuera de dominio.
- Limitaciones de contexto: longitud máxima de secuencia de 8192 tokens; los textos más largos requieren fragmentación.
- Limitaciones de idioma: aunque se soportan 30 idiomas, no se detalla la calidad relativa por idioma; los dialectos del chino están listados aparte.
- Restricciones de licencia: Apache-2.0, permisiva y apta para uso comercial según la model card.
- Caveats para producción: la clonación de voz plantea riesgos de suplantación y requiere controles de consentimiento y uso responsable; el modelo requiere GPU con al menos aproximadamente 8 GB de VRAM para inferencia en bfloat16.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-22; conviene verificar la procedencia y el mantenimiento del repositorio antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/pythainlp/MaFaiTTS
- GitHub: https://github.com/OpenBMB/VoxCPM
- Documentación: https://voxcpm.readthedocs.io/en/latest/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Página de muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Discord: https://discord.gg/KZUx7tVNwz
- Nano-VLLM: https://github.com/a710128/nanovllm-voxcpm
- Wiki de MiniCPM: https://openbmb.cn/docs/
- Paper (arXiv): arxiv:2509.24650
