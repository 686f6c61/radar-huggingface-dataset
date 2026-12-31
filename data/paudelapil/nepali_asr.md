# paudelapil/nepali_asr

## Resumen
`paudelapil/nepali_asr` es un modelo de reconocimiento automático del habla (ASR) para nepalí, publicado por el usuario de Hugging Face paudelapil. Se trata de un ajuste fino (fine-tune) de `ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large`, un Conformer-Large de aproximadamente 129 millones de parámetros con cabezales híbridos RNNT y CTC, desarrollado originalmente por AI4Bharat. El modelo transcribe audio mono de 16 kHz a texto en escritura devanagari, sin puntuación.

El objetivo declarado es alimentar un agente de voz nepalí para telefonía y navegador, por lo que el ajuste se orienta tanto a habla conversacional como a habla leída. El autor explica que se ajustaron todas las capas sobre más audio en nepalí y que el resultado final se mezcló (blend al 0,5) con el modelo base; los benchmarks publicados comparan base, ajuste completo y esta mezcla.

Su relevancia radica en que el nepalí es un idioma con pocos recursos ASR: el modelo mejora de forma medible el modelo base en llamadas telefónicas reales (WER de 45,22 % a 36,73 %, delta de -8,49 puntos) manteniendo prácticamente el rendimiento del base en FLEURS (23,91 % frente a 24,30 %). Es un lanzamiento inicial con ajustes adicionales previstos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-Large con decodificacion hibrida RNNT + CTC (NeMo) |
| Parametros totales | ~129 M (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Nepalí (ne) |
| Licencia | MIT |
| Formato de pesos | Pesos NeMo (`.nemo`), libreria `nemo` |
| Entrada de audio | 16 kHz mono |
| Salida | Texto en devanagari sin puntuacion |
| Tamano del repositorio | ~0,5 GB |
| Modelo base | ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Conformer-Large de AI4Bharat, una red convolucional y de auto-atención que combina módulos de convolución y Multi-Head Self-Attention, con dos cabezales de decodificación: un decodificador RNNT (Transducer) y un decodificador CTC. El autor indica que se ajustaron todas las capas sobre más audio en nepalí y que el modelo publicado es una mezcla al 0,5 con el modelo base (no se detallan los pesos exactos de la mezcla ni la composición de los datos de ajuste).

Los datos de ajuste provienen de más audio en nepalí, con parte procedente de YouTube; el autor advierte de que no comprobó si los vídeos de YouTube del conjunto de test de podcasts estaban presentes en los datos de entrenamiento. No se especifica el número de tokens, horas de audio, composición del dataset ni si se utilizaron técnicas como RLHF o DPO (no disponibles). El conjunto de evaluación FLEURS se usó para elegir la versión final (la mezcla 0,5), por lo que no es un test completamente virgen.

## Capacidades
- Reconocimiento automático del habla en nepalí para audio mono de 16 kHz.
- Decodificación híbrida: cabezal RNNT (usado en los resultados principales) y cabezal CTC.
- Transcripción a texto en escritura devanagari, sin puntuación.
- Diseñado para habla conversacional y habla leída, con atención especial a llamadas telefónicas (audio original a 8 kHz remuestreado a 16 kHz).
- No soporta tool calling, function calling, ni modo agente.
- No tiene capacidades de visión ni de audio-salida.
- No es un modelo multilingüe más allá del nepalí (un solo idioma).

## Casos de uso
- Agentes de voz para telefonía: el modelo se diseñó para un agente de voz nepalí en telefónica y navegador; transcribe audio de llamadas telefónicas remuestreado a 16 kHz con decodificación RNNT, lo que lo hace adecuado para transcripción en tiempo casi real de conversaciones.
- Transcripción de llamadas de centro de atención: en el conjunto NepTel v0.2 (llamadas reales a 8 kHz), el modelo obtiene un WER de 33,62 % en los 56 segmentos de centro de atención frente al 37,88 % del base, lo que permite generar transcripciones para analítica de calidad o supervisión.
- Asistentes conversacionales en navegador: el ajuste mejora el WER de 59,71 % a 42,87 % en los 22 segmentos de asistente de voz del conjunto NepTel, lo que lo hace viable para dictado y comandos de voz en nepalí.
- Transcripción de podcasts y contenido en YouTube: en el split de test de `SamaFiroz/nepali-english-codeswitch-podcasts` (clips solo en devanagari), el modelo obtiene un WER de 39,69 %, Δ -3,00 puntos frente al base, lo que permite subtitular contenido sin mezcla de scripts.
- Transcripción de audio leído en nepalí para documentos y noticias: en FLEURS (728 frases de Wikipedia leídas) mantiene un WER de 23,91 % con CER de 7,79 %, adecuado para accesibilidad de contenidos normativos o educativos en nepalí.
- Procesamiento por lotes de archivos de audio con NeMo: al ser un modelo NeMo (`.nemo`, ~0,5 GB) con decodificación greedy, se integra en pipelines de inferencia batch en entornos con GPU para transcripción masiva.

## Benchmarks y rendimiento
Todos los resultados declarados por el autor usan decodificación greedy, un archivo cada vez y sin modelo de lenguaje, salvo que se indique lo contrario. Los WER incluyen intervalo de confianza bootstrap del 95 % (1.000 remuestreos, semilla 0).

### NepTel v0.2 (llamadas telefónicas reales a 8 kHz, remuestreadas a 16 kHz)

| Modelo | WER [IC 95 %] | CER | Δ WER vs base |
|---|---|---|---|
| Base | 45,22 % [39,8; 58,3] | 28,30 % | - |
| Ajuste completo | 38,51 % [34,1; 42,3] | 18,83 % | -6,72 [-22,75; -1,48] |
| Este modelo (mezcla 0,5) | 36,73 % [32,7; 43,6] | 18,10 % | -8,49 [-15,69; -5,35] |

Desglose por fuente: centro de atención (56 segmentos) 33,62 % frente a 37,88 % del base (Δ -4,27 [-6,01; -3,04]); asistente de voz (22 segmentos) 42,87 % frente a 59,71 % del base (Δ -16,84 [-21,77; -11,46]). El autor advierte de que estos números usan su propio scorer y no son comparables con la leaderboard oficial de NepTel.

### FLEURS (ne_np, test, 726 frases de Wikipedia leídas)

| Modelo | WER [IC 95 %] | CER | Δ WER vs base |
|---|---|---|---|
| Base | 24,30 % [23,2; 25,4] | 8,21 % | - |
| Ajuste completo | 27,86 % [26,9; 28,9] | 8,20 % | +3,56 [+2,79; +4,38] |
| Este modelo | 23,91 % [22,9; 24,9] | 7,79 % | -0,38 [-0,84; +0,12] |

### FLEURS con decodificador CTC

| Modelo | WER [IC 95 %] | CER | Δ WER vs base RNNT |
|---|---|---|---|
| Base, CTC | 25,47 % [24,4; 26,5] | 8,36 % | +1,17 [+0,74; +1,60] |
| Ajuste completo, CTC | 28,44 % [27,5; 29,5] | 8,25 % | +4,15 [+3,38; +4,93] |
| Este modelo, CTC | 24,99 % [23,9; 26,0] | 7,88 % | +0,69 [+0,15; +1,22] |

### IndicVoices nepalí (validation)

| Modelo | WER | CER |
|---|---|---|
| Este modelo | 17,92 % | 6,04 % |

### Podcasts nepalí-inglés (clips solo en devanagari, 1.558 clips)

| Modelo | WER [IC 95 %] | CER | Δ WER vs base |
|---|---|---|---|
| Base | 42,69 % [36,8; 47,5] | 20,97 % | - |
| Ajuste completo | 39,89 % [35,5; 44,5] | 18,99 % | -2,80 [-4,57; -1,31] |
| Este modelo | 39,69 % [34,6; 44,6] | 19,04 % | -3,00 [-3,83; -2,05] |

Sobre los 7.447 clips incluyendo referencias en script latino: base 60,40 %, ajuste completo 58,47 %, este modelo 57,94 % (Δ -2,46 [-2,82; -2,06]). El autor marca estos resultados como provisionales porque parte del entrenamiento pudo provenir de YouTube y no se comprobó solapamiento con los vídeos de test.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita en la información; por el tamaño (~129 M de parámetros y ~0,5 GB del repositorio), cabe con holgura en una GPU de consumo de 4 GB o menos en FP16.
- GPU recomendadas: cualquier GPU NVIDIA con soporte NeMo (RTX 3060/4060, RTX 4090, A100, H100); no hay datos específicos de rendimiento publicados.
- Cabe en GPU de consumo: sí, por tamaño del modelo, aunque el autor no ha publicado mediciones.
- Opciones de despliegue: NeMo (librería declarada, formato `.nemo`); el autor no documenta despliegue con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo ASR NeMo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER NepTel (test) | WER FLEURS (ne_np) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| paudelapil/nepali_asr (este) | ~129 M | no disponible | 36,73 % (RNNT) | 23,91 % (RNNT) | MIT | Hugging Face, librería NeMo |
| ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large | ~129 M | no disponible | 45,22 % (RNNT) | 24,30 % (RNNT) | no disponible en la información | Hugging Face, librería NeMo |
| Ajuste completo sin mezcla (descrito por el autor) | ~129 M | no disponible | 38,51 % (RNNT) | 27,86 % (RNNT) | no disponible | no publicado como repositorio independiente |

No se han identificado otros modelos comparables en la información disponible; la comparativa se limita al modelo base y a la variante sin mezcla evaluada por el autor.

## Limitaciones y advertencias
- Modelo solo de nepalí y solo en escritura devanagari: no puede producir palabras inglesas en script latino, lo que penaliza gravemente el código mezclado (WER del 57,94 % en podcasts con referencias en latino).
- Sin puntuación en la salida; requiere post-procesado si se necesita texto formateado.
- No verificado por el autor: los resultados de podcasts pueden estar contaminados porque parte del entrenamiento proviene de YouTube y no se comprobó el solapamiento con los vídeos de test; el autor los marca como provisionales.
- FLEURS se usó para elegir la versión final, por lo que no es un conjunto de test completamente limpio.
- Métricas no verificadas (`verified: false` en el model-index): los resultados son declarados por el autor.
- Los números de NepTel usan un scorer propio y no son comparables con la leaderboard oficial de NepTel.
- Sin modelo de lenguaje ni decodificación con LM en los resultados publicados: el rendimiento puede variar con decodificación beam search o LM externo.
- Licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones propias no detalladas en la información disponible.
- Al ser un lanzamiento inicial (0 descargas, 0 likes en el momento de la consulta), no hay evidencia externa de uso en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/paudelapil/nepali_asr
- Modelo base: https://huggingface.co/ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large
- Dataset NepTel v0.2: https://huggingface.co/datasets/ampixa/neptel
- Dataset de podcasts nepalí-inglés: https://huggingface.co/datasets/SamaFiroz/nepali-english-codeswitch-podcasts
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
