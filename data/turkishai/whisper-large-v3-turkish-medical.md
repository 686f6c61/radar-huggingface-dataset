# turkishai/whisper-large-v3-turkish-medical

## Resumen

Whisper Large V3 - Turkish Medical (M2) es un ajuste fino del modelo de reconocimiento automático del habla `openai/whisper-large-v3` orientado a la transcripción de dictado clínico y terminología médica en turco. Lo desarrolla el proyecto TurkMedSTT (repositorio original `turkmedstt/whisper-large-v3-turkish-medical`), y esta versión de `turkishai` es un espejo comunitario sin modificación de pesos que solo añade atribución y documentación de licencia.

El modelo parte de Whisper large-v3 (arquitectura encoder-decoder transformer de ~1.550 millones de parámetros) y se adapta mediante LoRA sobre las proyecciones `q_proj` y `v_proj`, con r=64, alpha=128 y dropout 0,05, entrenado durante 1 época con una tasa de aprendizaje de 1e-4. La mezcla de entrenamiento combina aproximadamente 140 horas de habla turca general (Common Voice, ISSAI y OpenSLR) con el corpus sintético médico `medv3`, muestreado 3 veces. El adaptador LoRA se fusionó en los pesos base, de modo que el repositorio contiene el modelo `transformers` completo y no requiere cargar un adaptador PEFT aparte.

Su relevancia radica en que ataca un punto débil concreto de los ASR multilingües en turco: la transcripción de nombres de fármacos y términos médicos de origen latino o griego. Frente al modelo base, el M2 reduce el WER en voz médica real del 0,1060 al 0,0854 y eleva el recall de términos médicos del 0,808 al 0,918, manteniendo prácticamente intacto el rendimiento en turco general (WER 0,0795 frente a 0,1213 del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper large-v3) con ajuste LoRA fusionado |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no ha sido verificado; no debe inferirse del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper large-v3: 30 s por segmento, no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible (el repo solo declara pesos `safetensors` en `transformers`) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (modelo `transformers` completo con ficheros de procesador) |

## Arquitectura y entrenamiento

Se trata de un fine-tuning de `openai/whisper-large-v3` sobre el que se aplica LoRA con módulos objetivo `q_proj` y `v_proj`, rango 64, alpha 128, dropout 0,05 y tasa de aprendizaje 1e-4 durante 1 época. Tras el entrenamiento, el adaptador se fusiona en el modelo base, por lo que la inferencia se realiza con `transformers` estándar sin PEFT. El repo ocupa 3,1 GB.

Los datos de entrenamiento son de dos tipos: alrededor de 140 horas de turco general equilibrado procedente de Common Voice, ISSAI y OpenSLR, y el corpus médico sintético `medv3` (generado con TTS), muestreado tres veces en la mezcla. La receta de preparación de datos, con fuentes, licencias y reglas de limpieza, está publicada en el repositorio GitHub del proyecto. El diseño experimental es una ablación en tres modelos: M0 (base sin adaptar), M1 (solo turco general) y M2 (este modelo, turco general más médico sintético), de forma que la diferencia entre M1 y M2 aísla el efecto de los datos médicos. No se menciona RLHF ni DPO: es un ajuste supervisado de ASR.

## Capacidades

- Reconocimiento automático del habla en turco, con salida de transcripción de texto.
- Reconocimiento mejorado de nombres de fármacos y terminología médica de origen latino y griego.
- Transcripción de dictado clínico en turco (con la advertencia de revisión humana obligatoria).
- Fuerte rendimiento en turco general, con WER de 0,0795 y CER de 0,0228 en la evaluación de habla real general.
- Capacidad de ser reutilizado como checkpoint base para nuevos ajustes LoRA en `transformers`.
- No dispone de tool calling, ni modo de razonamiento, ni capacidades de visión o audio generativo: es exclusivamente un modelo ASR.
- No se declara soporte multilingüe: la ficha indica únicamente `tr`.

## Casos de uso

- Dictado clínico asistido: transcripción de notas médicas habladas en turco en consulta, con reconocimiento mejorado de fármacos y términos clínicos para reducir correcciones manuales; siempre con revisión humana antes de incorporar a la historia clínica.
- Investigación en ASR médico en turco: punto de partida reproducible para experimentos sobre terminología clínica y evaluación de ablaciones (M0/M1/M2) gracias a la receta de datos publicada.
- Evaluación comparativa de ASR: uso como referencia especializada en dominio médico para medir la diferencia frente a Whisper large-v3 genérico o adaptaciones solo de turco general.
- Prototipado de pipelines de transcripción en aplicaciones de salud: integración en un servicio `transformers` o en un endpoint compatible para generar borradores de transcripción que un profesional revisa.
- Normalización de terminología farmacológica: detección automática de nombres de medicamentos pronunciados en audio para enlazarlos en bases de datos internas, aprovechando el 0,918 de recall de términos médicos en voz real (mejor altavoz).
- Docencia y formación sanitaria: transcripción de simulaciones o grabaciones de aula en turco con vocabulario clínico, para generar material escrito y analizar casos.
- Base para ajuste adicional: al ser un modelo `transformers` completo con licencia Apache 2.0, puede adaptarse de nuevo con LoRA a subdominios concretos (radiología, farmacia, enfermería) partiendo de un checkpoint que ya conoce terminología médica turca.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en la model card (`model-index`), marcados como no verificados. La tabla original del autor compara M0 (base), M1 (solo turco general) y M2 (este modelo):

| Evaluación | Métrica | M0 | M1 | M2 |
|---|---|---:|---:|---:|
| Turco general, 320 clips reales | WER | 0,1213 | 0,0792 | 0,0795 |
| Turco general, 320 clips reales | CER | 0,0546 | 0,0226 | 0,0228 |
| Médico con voz real, 3 hablantes / 120 clips | WER | 0,1060 | 0,1176 | 0,0854 |
| Médico con voz real, 3 hablantes / 120 clips | CER | 0,0258 | 0,0250 | 0,0190 |
| Médico con voz real, mejor hablante | WER | 0,0956 | 0,1033 | 0,0588 |
| Médico con voz real, mejor hablante | CER | 0,0186 | 0,0170 | 0,0103 |
| Médico con voz real, mejor hablante | Recall de términos | 0,808 | 0,781 | 0,918 |
| Médico sintético, validación medv3, 332 clips | WER | - | - | 0,0055 |
| Médico sintético, validación medv3, 332 clips | CER | - | - | 0,0008 |
| Médico sintético, validación medv3, 332 clips | Recall de términos | - | - | 1,000 |

En el `model-index` del autor, los valores declarados para M2 son WER 0,0795 y CER 0,0228 en turco general real; WER 0,0055, CER 0,0008 y recall de términos 1,0 en la evaluación sintética médica; y WER 0,0588, CER 0,0103 y recall 0,918 en la evaluación médica con voz real del mejor hablante. El propio autor advierte que los resultados sintéticos en dominio son un techo superior y no deben equipararse al rendimiento con voz real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 3,1 GB (coherente con un Whisper large-v3 en precisión de 16 bits), pero no se declara un requisito de VRAM. La estimación debe calcularse a partir de los pesos del checkpoint, no del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo?: no confirmado en la ficha; no se dispone de datos oficiales sobre este punto.
- Opciones de despliegue: `transformers` (indicado en la librería y en la etiqueta `endpoints_compatible`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Datos de ajuste | WER turco general | WER médico voz real | Licencia |
|---|---|---|---:|---:|---|
| whisper-large-v3-turkish-medical (M2) | whisper-large-v3 | Turco general + médico sintético | 0,0795 | 0,0854 (3 hablantes) | Apache 2.0 |
| whisper-large-v3-turkish-general (M1) | whisper-large-v3 | Solo turco general | 0,0792 | 0,1176 (3 hablantes) | no disponible en la información proporcionada |
| openai/whisper-large-v3 (M0) | - | Sin adaptar | 0,1213 | 0,1060 (3 hablantes) | no disponible en la información proporcionada |

La comparativa de referencia del propio autor (M0/M1/M2) muestra el compromiso real: el M2 casi no pierde rendimiento en turco general frente al M1 (0,0795 frente a 0,0792) y gana de forma clara en voz médica real (0,0854 frente a 0,1060 y 0,1176). No se dispone de datos para comparar con otros ASR turcos especializados.

## Limitaciones y advertencias

- No es un dispositivo médico y no debe usarse para decisiones clínicas.
- Las transcripciones no deben incorporarse a historiales de pacientes ni a flujos clínicos sin supervisión humana.
- Los datos médicos de entrenamiento son sintéticos (TTS); no se emplearon datos de pacientes reales.
- Los resultados en dominio sintético son un techo superior y no deben tomarse como rendimiento equivalente a voz real.
- El rendimiento empeora con acentos, ruido de fondo, habla solapada y pronunciación ambigua.
- Los benchmarks declarados no están verificados por un tercero.
- El rendimiento en voz real médica varía según el hablante: 0,0854 de WER en el conjunto de 3 hablantes frente a 0,0588 en el mejor hablante.
- Repositorio espejo: `turkishai/whisper-large-v3-turkish-medical` es una copia de `turkmedstt/whisper-large-v3-turkish-medical`; debe citarse al autor original.
- Licencia Apache 2.0: permite uso comercial con cumplimiento de atribución, pero no se detalla ningún caveat adicional.
- Solo turco: no declara otros idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turkishai/whisper-large-v3-turkish-medical
- Repositorio original: https://huggingface.co/turkmedstt/whisper-large-v3-turkish-medical
- Versión concreta del original: https://huggingface.co/turkmedstt/whisper-large-v3-turkish-medical/tree/0e74ec8ad2e4bd62a1e8d28eda9b7455063a2cbc
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset: https://huggingface.co/datasets/turkmedstt/medv3-turkish-medical-asr
- Receta de datos (GitHub): https://github.com/muhammedkumcu/turkmedstt/blob/main/docs/DATA_PIPELINE.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
