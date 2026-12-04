# vikash128/whisper-small-hindi-disfluency-restoration-v7

## Resumen

El modelo `vikash128/whisper-small-hindi-disfluency-restoration-v7` es un ajuste fino (fine-tune) de `openai/whisper-small` desarrollado por el usuario vikash128 en Hugging Face. Su propósito es la restauración de disfluencias en hindi: dado un audio y su transcripción limpia (sin muletillas ni repeticiones), el modelo genera la transcripción verbatim, es decir, con las disfluencias presentes en el habla original. Se trata, por tanto, de una tarea inversa a la habitual en ASR: no transcribir audio, sino "ensuciar" un texto limpio para alinearlo con lo que realmente se dijo.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper-small, con 241,7 millones de parámetros, y se distribuye en formato safetensors bajo licencia Apache 2.0. Está especializado exclusivamente en hindi (`hi`) y su relevancia es acotada: se enmarca en un contexto de investigación concreto (la model card menciona "DLP 26T3 NPPE-2", presumiblemente un benchmark o tarea interna) y cuenta con un volumen muy bajo de descargas (19) y cero likes, lo que indica que es un artefacto de experimentación más que un modelo listo para producción.

Su interés técnico radica en el uso de prompting del decoder con texto limpio previo mediante las etiquetas especiales de Whisper para condicionar la generación, una técnica poco habitual en modelos ASR estándar. No obstante, la información pública es muy escasa y no se han publicado benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small: ventana de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder con 12 capas en cada bloque, atención multi-cabeza y 241,7 millones de parámetros, entrenado originalmente por OpenAI para reconocimiento automático del habla multilingüe sobre ventanas de audio de 30 segundos. El ajuste fino mantiene esa arquitectura y modifica el comportamiento del decoder mediante prompting.

El entrenamiento se realiza, según la model card, para la tarea "DLP 26T3 NPPE-2", sin que se detallen el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. La innovación técnica destacable es el esquema de condicionamiento: el decoder recibe la transcripción limpia como texto previo usando la secuencia de etiquetas especiales `startofprev` + texto limpio + `startoftranscript` + `hi` + `transcribe` + `notimestamps`, junto con el audio, y genera la transcripción verbatim con muletillas. El código exacto de decodificación se encuentra en el notebook `inference.ipynb` del repositorio. No se dispone de información sobre la composición del corpus de entrenamiento ni sobre técnicas de regularización.

## Capacidades

- Generación de transcripciones verbatim en hindi a partir de audio y una transcripción limpia de referencia.
- Restauración de disfluencias: inserción de muletillas, repeticiones y falsos comienzos en un texto limpio.
- Procesamiento de audio en ventanas de hasta 30 segundos, limitación heredada de Whisper.
- Condicionamiento del decoder mediante texto previo (prompting con etiquetas especiales de Whisper).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al hindi.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Investigación en ASR y disfluencias: generar corpus verbatim sintéticos a partir de transcripciones limpias para entrenar o evaluar sistemas de reconocimiento que deban manejar habla espontánea en hindi.
- Evaluación de robustez de pipelines ASR: comparar la salida del modelo con transcripciones humanas verbatim para medir la tasa de restauración de muletillas.
- Aumento de datos para modelos de limpieza de texto: producir pares (texto limpio, texto verbatim) que sirvan para entrenar modelos inversos de normalización de disfluencias.
- Análisis lingüístico del habla espontánea en hindi: estudiar patrones de muletillas y repeticiones en distintos registros a partir de audios etiquetados.
- Prototipado en entornos de investigación con recursos limitados: sus 241,7 millones de parámetros permiten inferencia en GPU de consumo.
- Reproducción de experimentos: el notebook `inference.ipynb` facilita replicar el esquema de decodificación en estudios académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB para los pesos (241,7 M de parámetros) más overhead de activaciones y audio.
- VRAM estimada en fp16: aproximadamente 0,5 GB para pesos, con margen adicional para el procesamiento de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers (con el esquema de prompting descrito), potencialmente llama.cpp u Ollama si se generan conversiones GGUF (no disponibles en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disfluency restoration |
|---|---|---|---|---|---|
| whisper-small-hindi-disfluency-restoration-v7 | 241,7 M | audio 30 s | hi | Apache 2.0 | Sí (tarea específica) |
| openai/whisper-small | 241,7 M | audio 30 s | multilingüe | Apache 2.0 | No |
| openai/whisper-base | 74 M | audio 30 s | multilingüe | Apache 2.0 | No |
| Modelos de restauración de disfluencias en hindi | no disponible | no disponible | hi | no disponible | Parcial |

No se conocen modelos públicos comparables específicamente entrenados para restauración de disfluencias en hindi; la comparación se limita a la familia Whisper de referencia.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan datos de entrenamiento, métricas ni evaluación, lo que impide valorar su calidad real.
- Especializado exclusivamente en hindi; no funciona en otros idiomas.
- Limitado a ventanas de audio de 30 segundos, como Whisper-small.
- Riesgo de alucinación: al ser un modelo generativo, puede insertar disfluencias no presentes en el audio original.
- Depende de una transcripción limpia de referencia; errores en esa entrada degradan la salida.
- Sin evidencia de uso en producción: 19 descargas y 0 likes sugieren un artefacto de experimentación.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación hace desaconsejable su despliegue sin validación previa.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus no descrito podría reflejar sesgos del mismo.
- No hay garantías de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikash128/whisper-small-hindi-disfluency-restoration-v7
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de referencia de Whisper (OpenAI): https://github.com/openai/whisper
- Notebook de inferencia: incluido en el repositorio del modelo (`inference.ipynb`)
