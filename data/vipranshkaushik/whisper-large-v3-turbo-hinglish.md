# Vipranshkaushik/whisper-large-v3-turbo-hinglish

## Resumen

Whisper-large-v3-turbo-hinglish es un ajuste fino (fine-tuning) de openai/whisper-large-v3-turbo, desarrollado por Vipranshkaushik como parte de Sabha, un proyecto de investigacion estudiantil que convierte grabaciones de reuniones en hindi-ingles (hinglish) en transcripciones y actas. El modelo aborda el reconocimiento automatico del habla (ASR) con cambio de codigo (code-switching) entre hindi y ingles, un escenario especialmente dificil para los sistemas ASR convencionales porque las transcripciones mezclan palabras en hindi escritas en devanagari con palabras en ingles en alfabeto latino.

El modelo se ha entrenado sobre el corpus MUCS 2021 (subtarea hindi-ingles, OpenSLR 104) y se distribuye en formato safetensors bajo licencia CC BY-SA 4.0. Con 808,8 millones de parametros, hereda la arquitectura encoder-decoder de Whisper large-v3-turbo y esta pensado para transcripcion de voz en contextos academicos y de investigacion, no para produccion sin revision humana.

Su relevancia actual radica en que demuestra que un ajuste fino con LoRA sobre un modelo base grande puede mejorar de forma sustancial el WER en habla code-switched con recursos limitados (un solo epoch en una T4), y publica resultados reproducibles sobre un conjunto de test ciego de MUCS 2021.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite las cuantizaciones habituales de transformers/whisper.cpp, no documentadas en la model card) |
| Idiomas soportados | hindi (hi), ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder de tipo Whisper con 808,8 millones de parametros. El ajuste se realizo mediante LoRA (rango 32, alpha 64) aplicado unicamente a las capas de atencion `q_proj` y `v_proj`, con tasa de aprendizaje 1e-3, 500 pasos de calentamiento, 1 epoch (2.977 pasos), batch de 8 con 2 pasos de acumulacion, precision fp16 y etiquetas con timestamps. Las capas LoRA se fusionaron en el modelo final tras el entrenamiento, que se completo en una NVIDIA T4 en 8,8 horas.

Los datos de entrenamiento proceden del conjunto MUCS 2021 hindi-ingles: 47.622 enunciados (68,0 horas). Como los tiempos de frase originales estaban redondeados a segundos y a menudo cortaban palabras, se reestimaron mediante alineamiento forzado con MahmoudAshraf/mms-300m-1130-forced-aligner y se eliminaron los clips mal alineados tras dos comprobaciones auditivas. La validacion se hizo con 200 enunciados de 26 grabaciones reservadas, obteniendo un T-WER del 9,7%.

## Capacidades

- Reconocimiento automatico del habla (ASR) para hindi e ingles con cambio de codigo.
- Transcripcion con marcas de tiempo (`return_timestamps=True`).
- Salida en devanagari para el hindi y en alfabeto latino para el ingles, siguiendo el formato de las transcripciones de entrenamiento.
- Decodificacion con temperature fallback (0,0 a 1,0) y umbrales de compression-ratio 1,35, log-probability -1,0 y no-speech 0,6, configuracion usada en la evaluacion.
- Compatible con el pipeline `automatic-speech-recognition` de transformers y con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No soporta tool calling, agentes, vision ni audio mas alla del ASR estandar de Whisper.

## Casos de uso

- Transcripcion de reuniones bilingues hindi-ingles: el modelo convierte grabaciones de reuniones donde los participantes alternan hindi y ingles en texto con marcas de tiempo, que despues puede procesarse para generar actas. Es el caso de uso original del proyecto Sabha.
- Generacion de subtitulos para videos educativos en hinglish: con `return_timestamps=True` se obtienen segmentos alineados temporalmente, utiles para subtitulado automatico de material docente.
- Investigacion en ASR code-switched: sirve como punto de partida o linea base para experimentos sobre cambio de codigo, con resultados publicados sobre el test ciego de MUCS 2021 y una metodologia reproducible.
- Analisis de clases y seminarios grabados: el modelo esta entrenado sobre habla de tipo lecture (videos Spoken Tutorial de temas de computacion), por lo que es adecuado para transcribir material academico de un solo hablante.
- Creacion de corpus anotados: las transcripciones con timestamps pueden servir como entrada para alineamiento forzado, etiquetado o construccion de datasets de habla code-switched.
- Prototipos de asistentes de notas para estudiantes: integrado en un pipeline de transcripcion y resumen, permite generar borradores de apuntes a partir de grabaciones de clase en hinglish.
- Evaluacion comparativa de modelos ASR: al publicar WER, CER y T-WER frente a whisper-small, whisper-large-v3 y whisper-small ajustado igual, facilita comparaciones controladas en entornos academicos.

## Benchmarks y rendimiento

Resultados sobre el test ciego de MUCS 2021 hindi-ingles (4.034 enunciados, 35 grabaciones, 6,24 horas), nunca usados en entrenamiento ni ajuste. Misma decodificacion y puntuacion para todos los modelos; intervalos bootstrap del 95% sobre grabaciones.

| Modelo | WER % | CER % | T-WER % |
|---|---|---|---|
| openai/whisper-small | 86,5 | 71,6 | 83,6 |
| openai/whisper-large-v3 | 31,8 | 26,0 | 24,3 [22,1; 26,8] |
| whisper-small ajustado igual (3 epochs) | 23,7 | 18,7 | 21,0 [18,1; 24,3] |
| este modelo | 21,1 | 16,2 | 18,8 [16,0; 22,0] |

Por pares sobre grabaciones, este modelo es 5,6 puntos de T-WER mejor que whisper-large-v3 (intervalo [4,0; 7,0]) y mejor en 32 de las 35 grabaciones. Excluyendo las 177 frases de test que tambien aparecen en los datos de entrenamiento, el T-WER es del 19,1%. La normalizacion de texto difiere del scorer oficial de MUCS, por lo que estas cifras no son directamente comparables con resultados publicados de MUCS.

Validacion interna: 200 enunciados de 26 grabaciones reservadas, T-WER del 9,7%.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6 GB de pesos mas memoria de activaciones y cache; el repo ocupa 1,6 GB en el Hub.
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), A100, H100 para alto throughput; cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 4 GB o mas de VRAM.
- Opciones de despliegue: pipeline de transformers, endpoints de Hugging Face (tag `endpoints_compatible`), y conversiones habituales a whisper.cpp/GGUF o servidores tipo TGI/vLLM para Whisper (no documentadas en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo (1 epoch, 2.977 pasos) tardo 8,8 horas en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER (MUCS test ciego) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este modelo | 808,8 M | ventana Whisper de 30 s | 21,1 % | CC BY-SA 4.0 | Hugging Face |
| openai/whisper-large-v3-turbo (base) | 808,8 M | ventana Whisper de 30 s | no disponible en la model card | MIT (OpenAI) | Hugging Face |
| openai/whisper-large-v3 | no disponible en la informacion | ventana Whisper de 30 s | 31,8 % | MIT (OpenAI) | Hugging Face |
| openai/whisper-small | no disponible en la informacion | ventana Whisper de 30 s | 86,5 % | MIT (OpenAI) | Hugging Face |
| whisper-small ajustado igual | no disponible en la informacion | ventana Whisper de 30 s | 23,7 % | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado sobre habla de tipo lecture (videos Spoken Tutorial sobre temas de computacion), con un solo hablante a la vez; no se ha evaluado en reuniones, habla solapada, audio ruidoso ni otros temas.
- Solo un epoch de entrenamiento por limitaciones de cuota de GPU; la perdida de validacion seguia bajando, por lo que el modelo puede estar infraentrenado.
- Solo hindi e ingles; no se entrenaron otras lenguas indias.
- La normalizacion de texto empleada difiere del scorer oficial de MUCS, por lo que los numeros no son directamente comparables con resultados publicados.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos Whisper, especialmente en audio ruidoso o fuera de dominio; se recomienda revisar las transcripciones antes de confiar en ellas.
- Uso previsto para investigacion y educacion; la model card no garantiza idoneidad para produccion.
- Licencia CC BY-SA 4.0 impuesta por los datos de entrenamiento (MUCS 2021, CC BY-SA 4.0); el modelo base es MIT. La obligacion de compartir igual bajo CC BY-SA puede afectar a usos comerciales o derivados.
- Sesgos no documentados en la model card; el corpus de entrenamiento (habla docente de IIT Bombay) puede introducir sesgo de dominio y de acento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vipranshkaushik/whisper-large-v3-turbo-hinglish
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Proyecto Sabha (repositorio GitHub): https://github.com/KaushikVipransh/Bilingual-Hinglish-Meeting-Transcriber
- Corpus MUCS 2021 (OpenSLR 104): https://www.openslr.org/104/
- Alineador forzado usado en el preprocesado: https://huggingface.co/MahmoudAshraf/mms-300m-1130-forced-aligner
- Referencia MUCS 2021 (Diwan et al., Interspeech 2021): no disponible como enlace directo en la informacion proporcionada
- Referencia Whisper (Radford et al., ICML 2023): no disponible como enlace directo en la informacion proporcionada
- Referencia LoRA (Hu et al., ICLR 2022): no disponible como enlace directo en la informacion proporcionada
