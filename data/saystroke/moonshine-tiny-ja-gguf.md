# Saystroke/moonshine-tiny-ja-gguf

## Resumen

Moonshine Tiny Japanese es una cuantización en formato GGUF (Q8_0) del modelo de reconocimiento automático del habla `moonshine-ai/moonshine-tiny-ja`, redistribuida por Saystroke para su uso con el motor `transcribe.cpp` dentro de su aplicación de transcripción local Saystroke. El modelo original proviene de Moonshine AI (a través del repositorio `UsefulSensors/moonshine-tiny-ja`) y está especializado exclusivamente en transcripción de audio en japonés.

Se trata de un modelo muy compacto: 27.092.736 parámetros en peso completo y un archivo GGUF de 35,5 MB en disco. Esta huella mínima permite ejecutar la transcripción íntegramente en local en ordenadores de consumo, sin envío de audio a servicios en la nube, lo que resulta relevante para aplicaciones de privacidad, transcripción post-grabación y flujos de trabajo en tiempo real en dispositivos con recursos limitados.

La ficha se limita a los datos publicados por el autor de la cuantización: no se detallan la arquitectura interna, la longitud de contexto en segundos de audio ni la composición del dataset de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento automático del habla (detalles de arquitectura no disponibles) |
| Parametros totales | 27.092.736 (27M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Moonshine Community License (uso no comercial; requisitos de registro y elegibilidad para uso comercial) |
| Formato de pesos | GGUF (`moonshine-tiny-ja-Q8_0.gguf`) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo (tipo de encoder/decoder, mecanismo de atención, etc.). Se sabe que es un modelo de la familia Moonshine de Moonshine AI, orientado a reconocimiento automático del habla, y que la versión distribuida por Saystroke es una conversión GGUF Q8_0 realizada por Handy a partir de `UsefulSensors/moonshine-tiny-ja`, redistribuida sin modificaciones.

Tampoco se dispone de datos sobre el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de ajuste como RLHF o DPO. El único dato de calidad publicado es un carácter error rate (CER) de 13,44% en el conjunto FLEURS en japonés, medido por el autor de la conversión GGUF (Handy), no reproducido de forma independiente por Saystroke.

## Capacidades

- Reconocimiento automático del habla (ASR) en japonés, orientado a transcripción tras la grabación.
- Generación de transcripciones de audio local, sin dependencia de servicios en la nube.
- Ejecución mediante `transcribe.cpp` como motor de inferencia.
- Integración en la aplicación Saystroke para descarga y uso directo del modelo.
- No se documentan capacidades de traducción, diarización, puntuación automática, tool calling ni agentes.

## Casos de uso

- Transcripción local de reuniones en japonés: el modelo permite convertir grabaciones en texto directamente en el ordenador del usuario, manteniendo el audio fuera de servicios externos.
- Subtitulado de contenido audiovisual en japonés: al ser un modelo de 27M parámetros y 35,5 MB, puede integrarse en pipelines de generación de subtítulos con coste de cómputo muy bajo.
- Notas de voz y dictado en aplicaciones de escritorio: el tamaño reducido permite ejecutar la transcripción en portátiles sin GPU dedicada usando `transcribe.cpp`.
- Procesamiento por lotes de archivos de audio en japonés: la inferencia local reduce el coste marginal frente a APIs de ASR por minuto.
- Aplicaciones con requisitos de privacidad (sanidad, legal, educación): al no requerir subida de audio a terceros, encaja en escenarios con restricciones de confidencialidad.
- Investigación y evaluación de ASR en japonés: sirve como referencia ligera para comparar CER en conjuntos como FLEURS o para experimentar con cuantizaciones GGUF.

## Benchmarks y rendimiento

| Evaluación | Métrica | Resultado |
|---|---|---:|
| FLEURS · ja | Character error rate (CER) | 13,44% |

El dato procede del README de la conversión GGUF de Handy, citado por Saystroke, que indica que no lo ha reproducido de forma independiente. No se han publicado en la información disponible resultados en MMLU, HumanEval, GSM8K ni otros benchmarks comparativos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 35,5 MB; hay que añadir memoria para el motor `transcribe.cpp` y los buffers de audio (no se especifica una cifra exacta).
- GPU recomendadas: no se especifican; por el tamaño del modelo no requiere GPU dedicada.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, etc.) y previsiblemente también en CPU y dispositivos de gama baja, aunque el autor no publica requisitos mínimos.
- Opciones de despliegue: `transcribe.cpp` (runtime indicado por el autor) y la aplicación Saystroke. No se documenta soporte para vLLM, Ollama, TGI ni llama.cpp en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada para enfrentar este modelo a alternativas de la misma categoría (ASR japonés de pequeño tamaño). No disponible.

## Limitaciones y advertencias

- Licencia Moonshine Community License: el uso es no comercial por defecto; para uso comercial hay que cumplir requisitos de registro y elegibilidad. La licencia del modelo es independiente de la licencia MIT de la aplicación Saystroke.
- Solo japonés: no está destinado a transcripción multilingüe.
- Riesgo de errores de transcripción: el CER publicado es del 13,44% en FLEURS ja, lo que implica una tasa notable de caracteres incorrectos, especialmente en audio ruidoso, acentos marcados o vocabulario especializado.
- Sin reproducción independiente: Saystroke advierte de que no ha verificado las métricas del autor de la conversión GGUF.
- Calidad dependiente de la cuantización Q8_0 y del audio de entrada; no se documentan umbrales de calidad ni límites de duración de audio.
- No se especifican sesgos conocidos ni el comportamiento en variedades dialectales del japonés.
- Ausencia de información sobre arquitectura y entrenamiento dificulta evaluar riesgos de alucinación en transcripción y de robustez ante dominios específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saystroke/moonshine-tiny-ja-gguf
- Modelo base (UsefulSensors): https://huggingface.co/UsefulSensors/moonshine-tiny-ja
- Modelo original (moonshine-ai): https://huggingface.co/moonshine-ai/moonshine-tiny-ja
- Conversión GGUF de Handy (referenciada): https://huggingface.co/handy-computer/moonshine-tiny-ja-gguf/blob/9bddc8011cdade1b88bfdb73921d061972ea578c/README.md
- Catálogo de modelos de Saystroke: https://huggingface.co/Saystroke/speech-models
- Licencia: https://huggingface.co/Saystroke/moonshine-tiny-ja-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-tiny-ja-gguf/blob/main/NOTICE
- Descarga directa GGUF: https://huggingface.co/Saystroke/moonshine-tiny-ja-gguf/resolve/main/moonshine-tiny-ja-Q8_0.gguf?download=true
