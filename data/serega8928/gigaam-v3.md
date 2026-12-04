# Serega8928/GigaAM-v3

## Resumen

GigaAM-v3 es un modelo fundacional para reconocimiento automático del habla (ASR) en ruso, desarrollado por el equipo de Sber (SALUTE Developers) y distribuido en el repositorio de Serega8928 en Hugging Face. Se trata de la tercera generación de la familia GigaAM y emplea una arquitectura Conformer de entre 220 y 240 millones de parámetros, preentrenada con el objetivo HuBERT-CTC sobre 700.000 horas de audio en ruso.

El modelo resuelve el problema del reconocimiento de voz en dominios difíciles donde los sistemas genéricos fallan: conversaciones de call center, habla natural espontánea, audio con música de fondo y habla con características atípicas. Según la model card, las nuevas variantes mejoran en promedio un 30% en estos dominios respecto a generaciones anteriores, manteniendo la misma calidad en los benchmarks públicos.

La familia incluye cinco variantes: un codificador auto-supervisado (`ssl`), dos modelos ASR con decodificadores CTC y RNN-T (`ctc`, `rnnt`) y dos modelos end-to-end que generan texto con puntuación y normalización (`e2e_ctc`, `e2e_rnnt`). Su licencia MIT y su integración con Transformers lo hacen relevante para investigadores y desarrolladores que necesitan ASR de alta calidad en ruso sin depender de soluciones propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con cabecera CTC o RNN-T |
| Parametros totales | 220–240 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (principal), ingles (segun tags del repo) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,4 GB, cargado con `AutoModel` y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

GigaAM-v3 se basa en un encoder Conformer, una arquitectura que combina convoluciones locales con auto-atención para capturar dependencias acústicas tanto cercanas como de largo alcance. El preentrenamiento sigue el objetivo HuBERT-CTC, es decir, aprendizaje auto-supervisado sobre representaciones acústicas enmascaradas con una cabeza CTC, lo que permite aprovechar grandes volúmenes de audio sin transcripciones. El corpus de preentrenamiento asciende a 700.000 horas de habla en ruso.

Sobre ese encoder se afinan dos tipos de decodificador: CTC, para alineamiento directo y decodificación rápida, y RNN-T, que modela dependencias entre tokens de salida y suele ofrecer menor tasa de error. Las variantes `e2e_ctc` y `e2e_rnnt` añaden puntuación y normalización de texto de forma nativa, eliminando la necesidad de un postprocesado separado. El entrenamiento incorpora datasets internos nuevos (conversaciones de call center, habla con música de fondo, habla natural y habla con características atípicas), lo que explica la mejora del 30% en esos dominios. No se detalla en la información disponible si se aplicaron técnicas de RLHF o DPO, algo poco habitual en modelos ASR.

## Capacidades

- Transcripción de voz a texto en ruso con alta precisión en dominios diversos (lectura, habla espontánea, call center, audio con ruido musical).
- Variante `ssl` como extractor de representaciones acústicas para tareas posteriores (diarización, clasificación, fine-tuning).
- Decodificación CTC y RNN-T, con la segunda ofreciendo menor WER a costa de mayor coste computacional.
- Generación de texto puntuado y normalizado directamente en las variantes `e2e_ctc` y `e2e_rnnt`.
- Manejo de habla con características atípicas (trastornos del habla), con WER de 20,6% (CTC) y 19,2% (RNN-T) frente al 51–59% de alternativas.
- Procesamiento de audio de campo lejano (far-field) con WER de 4,5% (CTC) y 3,9% (RNN-T) en Golos Farfield.
- Integración con el ecosistema Transformers mediante `AutoModel` y `trust_remote_code=True`, con un método `transcribe()` para ficheros WAV.
- Soporte declarado de inglés en los tags del repositorio, aunque la model card se centra exclusivamente en ruso.
- No se documentan capacidades de tool calling, agentes, visión ni audio multimodal.

## Casos de uso

- Transcripción de conversaciones de call center: el modelo está entrenado específicamente con este dominio y logra un WER del 10,3% (CTC) y 9,5% (RNN-T), frente al 13,5% de T-One + LM y el 23,9% de Whisper. Se usaría para generar actas y analítica de calidad sobre grabaciones reales.
- Subtitulado y transcripción de medios en ruso: las variantes end-to-end producen texto puntuado y normalizado directamente, lo que simplifica la generación de subtítulos sin postprocesado adicional.
- Asistentes de voz para habla espontánea: el WER de 7,8% (CTC) y 6,9% (RNN-T) en habla natural lo hace adecuado para dictado y comandos en aplicaciones de consumo.
- Accesibilidad para personas con trastornos del habla: la mejora sustancial en habla atípica (19,2% frente al 59,3% de Whisper) permite construir sistemas de comunicación asistida.
- Investigación en ASR auto-supervisado: la variante `ssl` sirve como encoder preentrenado para fine-tuning en tareas de voz con pocos datos etiquetados.
- Análisis de audio en entornos ruidosos: el entrenamiento con música de fondo permite transcribir podcasts, retransmisiones y grabaciones ambientales donde otros modelos degradan su precisión.
- Pipeline de diarización y transcripción: combinable con `pyannote-audio` (versión recomendada 4.0.0) para separar hablantes y transcribir cada segmento.

## Benchmarks y rendimiento

Word Error Rate (%) según la model card:

| Set Name | V3_CTC | V3_RNNT | T-One + LM | Whisper |
|---|---:|---:|---:|---:|
| Open Datasets | 3,0 | 2,6 | 5,7 | 12,0 |
| Golos Farfield | 4,5 | 3,9 | 12,2 | 16,7 |
| Natural Speech | 7,8 | 6,9 | 14,5 | 13,6 |
| Disordered Speech | 20,6 | 19,2 | 51,0 | 59,3 |
| Callcenter | 10,3 | 9,5 | 13,5 | 23,9 |
| **Average** | **9,2** | **8,4** | **19,4** | **25,1** |

En la comparación end-to-end de `e2e_ctc` y `e2e_rnnt` frente a Whisper-large-v3, usando Gemini 2.5 Pro como juez LLM, los modelos GigaAM-v3 ganan con un margen medio de 70:30. Los resultados detallados están en el fichero `evaluation.md` del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 220–240 M de parámetros, la inferencia en fp32 requiere aproximadamente 1 GB de pesos, y en fp16 alrededor de 0,5 GB, más el overhead de activaciones y del decodificador.
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 en adelante) e incluso en CPU para audio de duración moderada.
- Opciones de despliegue: el modelo se carga vía `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM, no a ASR). El flujo recomendado usa `torch==2.8.0`, `torchaudio==2.8.0`, `transformers==4.57.1`, `pyannote-audio==4.0.0` y `torchcodec==0.7.0`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER medio (tabla) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v3 (RNN-T) | 220–240 M | ruso, ingles | 8,4 | MIT | Hugging Face |
| GigaAM-v3 (CTC) | 220–240 M | ruso, ingles | 9,2 | MIT | Hugging Face |
| T-One + LM | no disponible | ruso | 19,4 | no disponible | no disponible |
| Whisper (large-v3) | 1.550 M | multilingue | 25,1 | MIT | OpenAI / Hugging Face |

GigaAM-v3 supera claramente a T-One + LM y a Whisper en los dominios evaluados, con un tamaño de parámetros muy inferior al de Whisper-large-v3 (aproximadamente 6–7 veces menor), lo que se traduce en menor coste de inferencia. La comparación se limita al ruso; para otros idiomas Whisper sigue siendo la opción multilingüe de referencia.

## Limitaciones y advertencias

- El modelo está especializado en ruso; el soporte de inglés aparece en los tags pero no se documenta en la model card, por lo que su calidad en inglés es incierta.
- Riesgo de alucinación y errores en audio muy ruidoso o con solapamiento de hablantes; el WER en habla atípica sigue siendo del 19–21%, aceptable pero no perfecto.
- No se documentan sesgos específicos, pero al entrenarse con 700.000 horas de audio ruso puede heredar sesgos dialectales, de género o de registro presentes en el corpus.
- La licencia MIT permite uso comercial sin restricciones, pero conviene verificar las licencias de los datasets de entrenamiento originales, no detalladas en la información disponible.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; en producción conviene auditar dicho código.
- Las versiones de dependencias son estrictas (torch 2.8.0, transformers 4.57.1); incompatibilidades pueden romper la carga del modelo.
- No hay información sobre cuantización ni sobre despliegue en motores de inferencia de alto rendimiento; el throughput en producción no está medido públicamente.
- El repositorio tiene muy pocas descargas (29) y ningún "like", lo que sugiere que es una réplica no oficial del modelo original `ai-sage/GigaAM-v3`; para producción se recomienda usar el repositorio oficial.

## Enlaces

- Hugging Face (réplica): https://huggingface.co/Serega8928/GigaAM-v3
- Hugging Face (oficial, referenciado en la model card): https://huggingface.co/ai-sage/GigaAM-v3
- Paper: https://arxiv.org/abs/2506.01192 (GigaAM: Efficient Self-Supervised Learner for Speech Recognition, InterSpeech 2025)
- Repositorio GitHub: https://github.com/salute-developers/GigaAM
- Métricas detalladas: https://github.com/salute-developers/GigaAM/blob/main/evaluation.md
- Ejemplo Colab: https://github.com/salute-developers/GigaAM/blob/main/colab_example.ipynb
