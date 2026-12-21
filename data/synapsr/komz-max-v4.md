# Synapsr/komz-max-v4

## Resumen

Komz Max v4 (identificado internamente como v0.4) es un modelo de reconocimiento automático del habla (ASR) especializado en bretón, desarrollado por Synapsr dentro de la familia Komz. Se construye como un fine-tuning del checkpoint Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton y se distribuye directamente en formato CTranslate2 para su uso con faster-whisper, lo que permite un despliegue inmediato sin conversión adicional.

El modelo aborda un problema concreto: la transcripción precisa de bretón, un idioma de bajos recursos con escasa cobertura en los modelos ASR generalistas. Con 809 millones de parámetros y una arquitectura Whisper Large-v3-Turbo (encoder de 128 mel y decoder de 4 capas), Komz Max v4 ofrece dos variantes listas para usar (FP16 de 1,62 GB e INT8 de 819 MB) con precisión prácticamente idéntica entre ambas.

Es relevante porque demuestra que es posible obtener mejoras sustanciales en idiomas minoritarios mediante fine-tuning cuidadoso sobre corpus especializados (301,9 horas de bretón de alta precisión), manteniendo la compatibilidad directa con el ecosistema faster-whisper. No obstante, el propio autor marca esta versión como heredada y recomienda migrar a versiones posteriores (v0.5 y v1.1) con mejoras notables en WER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large-v3-Turbo (encoder 128-mel + decoder de 4 capas) |
| Parametros totales | 809 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estandar de Whisper, 30 s por segmento) |
| Tipos de cuantizacion | FP16 (CTranslate2) e INT8 (`int8_float16`) |
| Idiomas soportados | Bretón (br), francés (fr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

Komz Max v4 se basa en la arquitectura Whisper Large-v3-Turbo, un transformer encoder-decoder con 809 millones de parámetros. El encoder procesa espectrogramas de 128 bandas mel y el decoder consta de 4 capas, lo que reduce el coste computacional frente a Whisper Large-v3 completo manteniendo una calidad de transcripción cercana. El checkpoint de partida es `Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton`, convertido a CTranslate2 como `Synapsr/bretagne-whisper-ct2`.

El entrenamiento se realizó sobre 301,9 horas de audio en bretón de alta precisión, compuestas por 76,2 horas de "Gold" humano puro (corpus multi-hablante y de estudio), 220 horas de radio bretona de seis emisoras (Tier-1 Platinum) y 6 horas de francés. Se usaron pesos maestros en FP32 con BF16 AMP. El autor declara verificación de cero fuga de datos de test (0/410 en Selaou, 0/1000 en Public Gold y 0/2865 de solapamiento con CV22 en los manifiestos de entrenamiento). No se menciona uso de RLHF ni DPO, algo esperable en un modelo ASR.

## Capacidades

- Transcripción de voz a texto en bretón con precisión competitiva en corpus de radio y voz común.
- Reconocimiento bilingüe bretón-francés (el modelo incluye 6 horas de francés en el entrenamiento).
- Ejecución con faster-whisper y CTranslate2, con dos variantes listas para producción (FP16 e INT8).
- Inferencia rápida: 66,2× tiempo real en una RTX 5080 con la variante FP16.
- Sin bucles de repetición en el test de Common Voice 22 (según el autor).
- Compatibilidad drop-in con el pipeline `automatic-speech-recognition` de Hugging Face.
- No dispone de soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento (es un modelo ASR puro).

## Casos de uso

- **Transcripción de radio bretona**: el modelo está entrenado específicamente con 220 horas de radio de seis emisoras bretonas, por lo que es adecuado para archivar y transcribir emisiones de radio en bretón con un WER del 14,46 % en Selaou Gold Radio.
- **Subtitulado y accesibilidad en bretón**: integrado en pipelines de faster-whisper, permite generar subtítulos automáticos para contenido audiovisual en bretón, un idioma con escasa oferta de subtitulado.
- **Documentación de patrimonio oral**: investigadores y archivos lingüísticos pueden transcribir grabaciones de hablantes nativos con la variante INT8 (819 MB) en hardware modesto, facilitando el procesamiento por lotes de corpus históricos.
- **Aplicaciones educativas para aprendizaje de bretón**: el modelo puede alimentar herramientas de práctica oral que transcriban la pronunciación del estudiante y la comparen con texto de referencia.
- **Asistentes de voz para servicios públicos en Bretaña**: con 66,2× tiempo real en GPU consumer, se puede desplegar en servidores modestos para transcripción en tiempo real de consultas en bretón y francés.
- **Análisis de contenido para medios locales**: redacciones y productoras pueden transcribir entrevistas y reportajes en bretón para búsqueda y archivado, aprovechando la variante FP16 para máxima precisión.
- **Evaluación de modelos ASR para lenguas minoritarias**: el modelo sirve como referencia reproducible (licencia MIT, formatos CTranslate2) para comparar avances en ASR de bajos recursos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Dataset | WER FP16 | CER FP16 | WER INT8 | CER INT8 |
|---|---:|---:|---:|---:|
| Selaou Gold Breton Radio Test (410 segs) | 14,46 % | 7,69 % | 14,48 % | 7,65 % |
| Public Gold Breton Dev (600 segs) | 46,03 % | 24,14 % | 45,53 % | 24,08 % |
| Mozilla Common Voice 22.0 Breton Test (1.000 segs) | 5,11 % | 1,12 % | 4,91 % | 1,10 % |

El autor compara con el modelo base `Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton`: en Selaou Gold Radio el base obtiene 15,10 % WER / 8,51 % CER (mejora de -0,64 pts WER); en Public Gold Dev el base obtiene 52,21 % WER / 29,79 % CER (mejora de -6,68 pts WER). En Common Voice 22 el autor indica que no hay bucles de repetición, pero no proporciona el valor comparativo del base.

## Requisitos de hardware

- **VRAM estimada**: la variante FP16 ocupa 1,62 GB en disco y requiere aproximadamente 2-3 GB de VRAM para inferencia; la variante INT8 ocupa 819 MB y requiere aproximadamente 1-2 GB de VRAM.
- **GPU recomendadas**: RTX 5080 (66,2× tiempo real con FP16, según el autor); cualquier GPU consumer con más de 4 GB de VRAM es suficiente para la variante INT8; A100/H100 no son necesarias pero funcionan.
- **Consumer GPU**: sí, cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida para la variante INT8.
- **Opciones de despliegue**: faster-whisper (recomendado, es el runtime nativo), CTranslate2, y cualquier framework que consuma CTranslate2; no se distribuye en GGUF ni safetensors.
- **Latencia y throughput**: 66,2× tiempo real en RTX 5080 con FP16 (según el autor); no se proporcionan cifras para CPU ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER Selaou | WER Public Gold | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Max v0.4 (FP16) | 809 M | 30 s/segmento | 14,46 % | 46,03 % | MIT | CTranslate2 (HF) |
| Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton | 809 M | 30 s/segmento | 15,10 % | 52,21 % | No disponible | Whisper (HF) |
| Komz Max v0.5 | 809 M | 30 s/segmento | 14,09 % (Selaou-Expert-Clean) | 39,15 % | MIT | CTranslate2 (HF) |
| Komz Max v1.1 | No disponible | No disponible | 12,55 % (Selou) | 33,29 % | MIT | CTranslate2 (HF) |

Komz Max v0.4 mejora al modelo base en todos los benchmarks reportados, pero ha sido superado por versiones posteriores de la misma familia (v0.5 y v1.1) con mejoras de entre 3 y 20 puntos de WER según el conjunto de evaluación. Para proyectos nuevos, el autor recomienda v1.1.

## Limitaciones y advertencias

- **Versión heredada**: el autor marca explícitamente v0.4 como archivada y recomienda usar v1.1 (o v0.5) para proyectos nuevos; v0.4 se mantiene solo por reproducibilidad.
- **WER elevado en Public Gold Dev**: 46,03 % en FP16 y 45,53 % en INT8, lo que indica que el modelo tiene dificultades significativas en ese dominio concreto (probablemente audio más ruidoso o con mayor variabilidad de hablantes).
- **Riesgo de alucinación**: como todo modelo Whisper, puede generar texto inventado en segmentos con silencio, ruido o audio ininteligible, aunque el autor afirma ausencia de bucles de repetición en CV22.
- **Cobertura lingüística limitada**: solo bretón y francés; no debe esperarse buen rendimiento en otros idiomas.
- **Sesgos**: el entrenamiento se basa en 220 horas de radio de seis emisoras y 76,2 horas de corpus Gold; puede estar sesgado hacia variedades dialectales o registros concretos (el autor menciona que la variante Gwenedeg/Vannetais es un punto difícil, con 12,50 % WER en v0.5 pero no reportado para v0.4).
- **Licencia MIT**: permite uso comercial sin restricciones, pero conviene verificar las licencias de los corpus de entrenamiento subyacentes si se redistribuye el modelo.
- **Formato no estandar**: solo se distribuye en CTranslate2; no hay safetensors ni GGUF, lo que limita su uso fuera de faster-whisper/CTranslate2.
- **Datos de benchmarks no verificados**: todos los resultados del model-index tienen `verified: false`; conviene reproducirlos antes de decisiones críticas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-max-v4
- Versión recomendada (v1.1): https://huggingface.co/Synapsr/komz-max-v1.1
- Versión intermedia (v0.5): https://huggingface.co/Synapsr/komz-max-v0.5
- Colección Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Modelo base: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton
- Conversión del base a CT2: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Sitio del proyecto Komz: https://komz.synapsr.io
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
