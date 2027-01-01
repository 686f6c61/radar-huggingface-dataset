# uabbas79/quran-phoneme-w2v-bert

## Resumen

El modelo `uabbas79/quran-phoneme-w2v-bert` es un sistema de reconocimiento de fonemas para recitación coránica (Hafs 'an 'Asim) basado en `Wav2Vec2BertForCTC`, un ajuste fino de `facebook/w2v-bert-2.0` con 606 millones de parámetros. Escucha audio de recitación (entrada de 16 kHz mono) y transcribe los fonemas pronunciados —incluidas vocales cortas, longitud vocálica y sukun— sin necesidad de recibir la aleya como entrada, generando un fotograma de salida cada 40 ms.

El autor mantiene un ritmo de versionado muy activo (v4.10 en enero de 2027) con cabezas auxiliares y comprobaciones opcionales para taywid: verificación de longitud de madd, de ghunna, una rama de segunda opinión para errores de pronunciación, y una puntuación GOP por sustitución. La versión actual alcanza un 0,54 % de tasa de error de fonemas (PER) en el conjunto de prueba y solo marca erróneamente un 1,24 % de recitaciones correctas con umbral de 0,3.

Es relevante porque combina un modelo base robusto multilingüe con un vocabulario de 43 fonemas propietario del dominio islámico, permitiendo detectar errores de recitación en tiempo real o de forma asíncrona, con especial utilidad para aplicaciones educativas y de corrección automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2BertForCTC (wav2vec2-bert, transformer CTC) |
| Parametros totales | 605.722.475 (~606 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio de 40 ms por fotograma; longitud máxima no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabic (ar) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | facebook/w2v-bert-2.0 |
| Tasa de frames | 1 fotograma cada 40 ms |
| Vocabulario de salida | 43 fonemas (blank = `[PAD]` = 0) |
| Muestreo de audio | 16 kHz mono |
| Componentes adicionales | add_h1c/, add_h2p/ (v4.3), mid_head/ (6,3 M), rvc_head/ (6,3 M), reloc_head.json, branch_head/ (315 M) |

## Arquitectura y entrenamiento

El modelo se basa en `Wav2Vec2BertForCTC`, una arquitectura wav2vec2-bert con head de tipo CTC, ajustada a partir de `facebook/w2v-bert-2.0`. La cabeza de salida emite los 43 símbolos fonéticos de `obadx/muaalem-model-v3_2` (definidos en `vocab.json`), donde las vocales largas se representan como letras madd repetidas (por ejemplo `َاا`). El modelo procesa audio a 16 kHz y genera un fotograma de salida cada 40 ms, lo que equivale a una tasa de 25 Hz para la secuencia de fonemas.

Sobre el modelo principal se han añadido componentes modulares: dos fine-tunes adicionales (`add_h1c/` y `add_h2p/`) para indicadores de vocal y longitud, una cabeza intermedia `mid_head/` (6,3 M) que confirma vocales o longitud vocálica cuando ninguna otra comprobación lo hace, una segunda cabeza `rvc_head/` (6,3 M) que distingue errores reales de errores plantados, un modelo logístico `reloc_head.json` (10 características) que reubica indicadores, y una rama de segunda opinión `branch_head/` (315 M) que reutiliza las capas superiores (13 a 24) del encoder principal. El entrenamiento se realizó sobre datos de los datasets `obadx/muaalem-annotated-v3`, `tarteel-ai/tlog` y `fawazahmed0/quran-audio`; no se detallan el número de tokens ni la composición exacta de los datos, ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de fonemas en recitación coránica con las 43 unidades del vocabulario muaalem.
- Transcripción de audio sin necesidad de proporcionar la aleya (desde v4.3.2 localiza la aleya por sí mismo).
- Detección de palabras recitadas de forma distinta a cualquier lectura legal conocida (lecturas Hafs 'an 'Asim).
- Verificación opcional de longitud de vocales largas (`--madd`) y de ghunna en noon y meem con shadda (`--ghunna`).
- Puntuación GOP por sustitución (`--subgop`) para evaluar la calidad de pronunciación por palabra.
- Modo de benchmark con manifiesto (`--manifest`) que utiliza los modelos adicionales para las banderas de vocal y longitud.
- Uso como modelo CTC compatible con la librería `transformers` y endpoints_compatible.

## Casos de uso

- Corrección de recitación en aplicaciones móviles: el modelo transcribe los fonemas del audio del alumno en tiempo real y marca las palabras recitadas de forma incorrecta frente a cualquier lectura legal, lo que permite dar retroalimentación inmediata sin procesar la aleya aparte.
- Detección de errores de taywid en plataformas de memorización del Corán: las comprobaciones `--madd` y `--ghunna` añaden veredictos sobre longitud de vocales largas y sobre ghunna, útiles para evaluar el cumplimiento de las reglas de taywid en centros de enseñanza.
- Evaluación automatizada de jueces de recitación: con `--subgop`, el modelo penaliza sustituciones de consonantes confusas, cambios vocálicos o fonemas omitidos, y suele funcionar mejor en aprendices nativos o arabófonos.
- Generación de corpus fonemáticos anotados: el modelo puede etiquetar audios sin alineación previa, sirviendo para enriquecer datasets de recitación con transcripción fonética detallada.
- Control de calidad en producción de audio coránico: en flujos de grabación y edición de recitaciones, el modelo verifica automáticamente que cada versículo cumpla la lectura Hafs 'an 'Asim antes de su publicación.
- Investigación en procesamiento de voz árabe: su vocabulario de 43 fonemas y su arquitectura wav2vec2-bert sirven de base para estudios de reconocimiento fonético en árabe clásico y dialectal.
- Asistentes de memorización multi-turno: la capacidad de localizar la aleya a partir del audio permite integrar el modelo en sistemas conversacionales que preguntan la aleya, la escuchan y responden con correcciones puntuales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Test PER | 0,54 % |
| Recitaciones marcadas erróneamente (umbral 0,3) | 1,24 % |
| Tasa de error de fonemas | 0,54 % |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no es de propósito general. Los datos de la tabla corresponden a métricas internas del autor para la versión v4.10.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle. Con 606 M de parámetros, la cuantización en fp16 requeriría aproximadamente 1,2 GB de pesos; la cuantización en 8 bits, unos 606 MB; en 4 bits, unos 303 MB. No se detallan tipos de cuantización soportados.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con al menos 4 GB de VRAM debería poder ejecutar el modelo en fp16.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4070 o superiores, aunque el autor no lo documenta.
- Opciones de despliegue: al ser un modelo `transformers` con safetensors, es compatible con `transformers`, vLLM (con adaptadores CTC) y pipelines de Hugging Face; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El modelo emite un fotograma cada 40 ms, lo que fija la resolución temporal de la salida; no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rol |
|---|---|---|---|---|
| uabbas79/quran-phoneme-w2v-bert | 606 M | no disponible | MIT | Reconocimiento fonemico coranico con taywid |
| facebook/w2v-bert-2.0 | no disponible | no disponible | no disponible | Modelo base multilingue wav2vec2-bert |
| obadx/muaalem-model-v3_2 | no disponible | no disponible | no disponible | Referencia del vocabulario de 43 fonemas |
| tarteel-ai/tlog (dataset) | no aplica | no aplica | no disponible | Dataset de alineacion y transcripcion |

No se dispone de modelos comparables de la misma tarea con datos públicos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre la lectura Hafs 'an 'Asim; otras lecturas legales del Coran no estan soportadas.
- El idioma es exclusivamente arabe; el modelo no transcribe audio en otros idiomas.
- Riesgo de alucinacion y de falsos positivos en idiomas o acentos no representados en el entrenamiento; el autor reporta un 1,24 % de recitaciones correctas marcadas erroneamente con umbral 0,3.
- La puntuacion `--subgop` es mas fuerte en aprendices nativos o arabofonos y mas debil en habla de no nativos; el autor advierte de esta asimetria.
- Las comprobaciones `--madd`, `--ghunna` y `--subgop` estan desactivadas por defecto y modifican la salida; hay que activarlas explicitamente.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (obadx/muaalem-annotated-v3, tarteel-ai/tlog, fawazahmed0/quran-audio) que no se detallan en la ficha.
- No se documentan sesgos especificos, ni restricciones de contexto maximo, ni el comportamiento en audio de baja calidad; la version v4.9.1 introduce un enrutador por tipo de grabacion (estudio, telefono, telefono filtrado) para el umbral de ghunna.
- En produccion, las versiones cambian con frecuencia (v4.10 en enero de 2027); conviene fijar una version concreta de pesos para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Modelo de vocabulario fonetico: https://huggingface.co/obadx/muaalem-model-v3_2
- Dataset: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset: https://huggingface.co/datasets/fawazahmed0/quran-audio
