# statecs/pianissimo-sv-onnx

## Resumen

`statecs/pianissimo-sv-onnx` es un espejo (mirror) no oficial del modelo de reconocimiento automático del habla (ASR) en sueco `KlangAI/pianissimo-sv`, en su variante exportada a ONNX y cuantizada a int8. Lo publica el usuario `statecs` con el único propósito de garantizar que los ficheros permanezcan accesibles en una dirección fija, ya que se trata de una copia sin modificaciones de los ficheros int8 de `KlangAI/pianissimo-sv-onnx` (commit `63730c6021234f26b9bbae9a07a04fec39e7a52e`).

El modelo resuelve la transcripción de voz a texto en sueco (`sv`) y se distribuye en formato ONNX para su uso con la librería `onnx-asr`, lo que facilita la inferencia en entornos sin PyTorch. El repositorio ocupa 0,7 GB y está liberado bajo licencia CC BY 4.0.

Su relevancia es fundamentalmente práctica: al ser un espejo de una cuantización int8, permite desplegar ASR en sueco con requisitos de memoria reducidos y en infraestructura basada en ONNX Runtime. No aporta mejoras técnicas respecto al modelo original de KlangAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base: KlangAI/pianissimo-sv; arquitectura concreta no especificada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | sueco (sv) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `KlangAI/pianissimo-sv` en la documentación proporcionada. La model card del espejo no describe capas, tipo de red (transformer, Conformer, CTC, etc.), número de parámetros ni datos de entrenamiento. Tampoco se indica si hubo ajuste con RLHF, DPO u otras técnicas, ni el volumen o composición del corpus de entrenamiento.

Lo único documentado es que se trata de una exportación a ONNX del modelo original, cuantizada a int8, y que los ficheros se copiaron sin modificación alguna desde el repositorio de KlangAI. La cuantización int8 es la única innovación técnica observable y tiene como objetivo reducir el tamaño y acelerar la inferencia en CPU.

## Capacidades

- Reconocimiento automático del habla (ASR) en sueco: transcripción de audio a texto.
- Inferencia mediante ONNX Runtime a través de la librería `onnx-asr`.
- Ejecución en CPU gracias a la cuantización int8.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación automática, marcas de tiempo ni tool calling.
- No se documenta soporte multilingüe: el modelo está etiquetado únicamente para sueco (`sv`).

## Casos de uso

- Transcripción de reuniones y llamadas en sueco: el modelo convierte grabaciones de audio en texto para actas o búsqueda posterior, con un consumo de memoria reducido gracias a int8.
- Subtitulado de vídeo en sueco: integración en pipelines de postproducción que generan subtítulos a partir de la pista de audio.
- Atención al cliente con voz: transcripción de llamadas entrantes para su registro, análisis de calidad o alimentación de sistemas de tickets.
- Archivado y búsqueda de contenido audiovisual: indexación de audio histórico en sueco para permitir búsquedas por texto.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en sueco.
- Investigación lingüística: obtención de corpus transcritos de sueco para estudios de fonética o análisis de discurso.
- Despliegue en dispositivos con recursos limitados: al ser ONNX int8, puede ejecutarse en servidores CPU sin GPU, útil para entornos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,7 GB en disco, por lo que la inferencia en CPU con int8 requiere del orden de 1 GB de RAM o menos, según el runtime.
- GPU recomendadas: no se especifican; al ser ONNX int8, el modelo está orientado a ejecución en CPU y no requiere GPU.
- Compatibilidad con GPU de consumo: no documentada; es probable que funcione en cualquier GPU con soporte de ONNX Runtime, pero no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime mediante la librería `onnx-asr`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como Whisper (multilingüe) u otros modelos ASR específicos para sueco. La única diferencia verificable frente al original `KlangAI/pianissimo-sv-onnx` es que este repositorio es un espejo no oficial sin modificaciones.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| statecs/pianissimo-sv-onnx | no disponible | no disponible | CC BY 4.0 | ONNX int8, espejo no oficial |
| KlangAI/pianissimo-sv-onnx | no disponible | no disponible | CC BY 4.0 | ONNX int8, original |
| KlangAI/pianissimo-sv | no disponible | no disponible | CC BY 4.0 | modelo base |

## Limitaciones y advertencias

- Es un espejo no oficial: no cuenta con el respaldo de KlangAI y puede quedar desactualizado respecto al repositorio original.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a KlangAI y el cumplimiento de las condiciones de la licencia.
- Solo sueco: no está entrenado ni validado para otros idiomas.
- No hay información sobre sesgos, tasa de alucinación ni calidad en condiciones de ruido o acentos.
- No se documentan requisitos de audio (frecuencia de muestreo, formato, duración máxima) ni el comportamiento ante audios largos.
- Al ser una cuantización int8, es esperable una ligera pérdida de precisión frente al modelo original en punto flotante, aunque no se cuantifica en la documentación.
- No dispone de descargas ni interacciones registradas, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/statecs/pianissimo-sv-onnx
- Modelo base: https://huggingface.co/KlangAI/pianissimo-sv
- Repositorio ONNX original: https://huggingface.co/KlangAI/pianissimo-sv-onnx
- Perfil del autor original: https://huggingface.co/KlangAI
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
