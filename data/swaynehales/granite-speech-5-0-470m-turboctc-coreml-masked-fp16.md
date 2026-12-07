# swaynehales/granite-speech-5.0-470m-turboctc-coreml-masked-fp16

## Resumen

Granite Speech 5.0 470M TurboCTC CoreML masked fp16 es una conversión no oficial a Core ML del modelo de reconocimiento automático del habla (ASR) Granite Speech 5.0 470M TurboCTC de IBM, publicada por el usuario swaynehales. El modelo original es un sistema ASR multilingüe de 470 millones de parámetros basado en 16 bloques conformer entrenados con CTC, con una cabeza BPE multilingüe de 16.384 tokens, orientado a transcripción con puntuación y mayúsculas nativas. Esta conversión empaqueta los pesos en formato Core ML ML Program con precisión fp16 y añade una máscara de longitud válida (`valid_frames`) que reproduce fielmente las cuatro etapas de enmascaramiento del modelo original.

La relevancia de esta ficha radica en que permite ejecutar ASR multilingüe de calidad en Apple Silicon de forma local, sin depender de servicios en la nube. La conversión corrige un defecto de las versiones Core ML anteriores sin máscara, que perdían el punto final de la frase en 119 de 141 clips de un corpus de prueba; esta versión acierta en 141 de 141. Soporta inglés, francés, alemán, español, portugués, italiano y japonés, con una ventana de audio de hasta 327,68 segundos por invocación.

Es importante subrayar que se trata de un artefacto derivado: todo el crédito del modelo pertenece a IBM Granite, y la conversión solo cambia el formato, la precisión numérica (bf16 a fp16), un ajuste del tokenizador y añade avisos de modificación. La licencia es Apache 2.0, lo que permite uso comercial y redistribución con atribución y aviso de cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (16 bloques conformer, subsampling temporal 8x, atención por bloques de 128 frames, CTC auto-condicionado desde capa intermedia) |
| Parametros totales | 470M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 frames de entrada (327,68 s de audio a 50 frames/s); salida de 4.096 frames (80 ms por frame) |
| Tipos de cuantizacion | fp16 (sin compresión de pesos); activaciones fp16, ruta de máscara en fp32 |
| Idiomas soportados | multilingüe: inglés, francés, alemán, español, portugués, italiano, japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program (`GraniteSpeech.mlpackage`), mínimo macOS 15 |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR CTC construido sobre 16 bloques conformer con una cabeza de clasificación CTC de 16.384 tokens BPE multilingüe. Aplica un subsampling temporal de 8x que reduce la tasa de frames de 100 Hz a 12,5 Hz, emplea atención por bloques de 128 frames y utiliza CTC auto-condicionado desde la capa intermedia, una técnica que realimenta las predicciones intermedias para mejorar la convergencia y la calidad de la transcripción. La conversión a Core ML mantiene la arquitectura intacta y solo altera el formato de ejecución.

Esta versión concreta reproduce las cuatro etapas de enmascaramiento del modelo original de IBM: tras la proyección de entrada, sobre las claves de atención, antes de cada convolución depthwise y reduciendo la longitud a la mitad tras cada capa de subsampling. El frontend de extracción de características (log-mel más delta) no está incluido en el grafo: debe calcularse con el procesador de Hugging Face en Python o con `GraniteFeatureExtractor` de Granite-MLX en Swift. Los detalles de datos de entrenamiento, número de tokens y composición del dataset no están disponibles en la información proporcionada; se remite a la model card de IBM en la revisión fijada.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe con puntuación y capitalización nativas en siete idiomas.
- Transcripción de audio de hasta 327,68 segundos por invocación (16.384 frames de entrada).
- Manejo correcto de la longitud válida mediante el input `valid_frames`, que evita artefactos de padding.
- Conservación del marcador final de frase (punto o 。) que las versiones sin máscara perdían.
- Salida de tokens CTC por frame de 80 ms, adecuada para alineamiento temporal aproximado.
- Ejecución en Apple Silicon (CPU y GPU; la colocación en Neural Engine no fue medida).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de transcripción.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción local en macOS: integrar el `.mlpackage` en una app de Apple Silicon para dictado o notas de voz sin enviar audio a la nube, aprovechando la ventana de 327 s por llamada.
- Subtitulado de reuniones y entrevistas: procesar grabaciones en inglés, español, francés o alemán con puntuación nativa, dividiendo el audio en fragmentos de menos de 327 s y concatenando las salidas.
- Asistentes de voz en dispositivos: usar la salida CTC por frame de 80 ms para alinear transcripción y audio en interfaces de reproducción o búsqueda dentro de grabaciones.
- Accesibilidad: generar transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos macOS, con la ventaja de que el modelo corre íntegramente en el dispositivo.
- Análisis de llamadas de atención al cliente: transcribir conversaciones multilingües y aplicar posteriormente NLP sobre el texto para clasificación o extracción de entidades.
- Archivado y búsqueda de contenido audiovisual: indexar bibliotecas de audio o vídeo transcribiendo cada fragmento y almacenando el texto con marcas temporales derivadas de los frames.
- Prototipado de pipelines ASR en Python: usar el ejemplo de carga incluido en el repositorio para validar la conversión antes de integrarla en una app Swift con Granite-MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una métrica de fidelidad respecto a la inferencia oficial: coincidencia del marcador final de frase en 141 de 141 clips del corpus de prueba, frente a 119 de 141 en la versión sin máscara.

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 1,0 GB; los pesos en fp16 de un modelo de 470M rondan los 0,9-1,0 GB, por lo que cabe holgadamente en memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o posterior); se recomienda `cpu-gpu` como unidades de cómputo. La colocación en Neural Engine no fue medida.
- Cabe en GPU de consumo: sí, en cualquier Mac con memoria unificada; no está pensado para GPU NVIDIA.
- Opciones de despliegue: Core ML (`GraniteSpeech.mlpackage`) con un cargador que soporte `model_type` `granite_speech5_coreml_ctc_masked`; la versión fijada de Granite-MLX (`7ad6b19`) todavía no lo carga, por lo que hasta entonces debe usarse el ejemplo en Python del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Granite Speech 5.0 470M TurboCTC CoreML masked fp16 (esta ficha) | 470M | 327,68 s | 7 | Apache 2.0 | Core ML fp16 |
| Granite Speech 5.0 470M TurboCTC (IBM, original) | 470M | 327,68 s | 7 | Apache 2.0 | safetensors (bf16) |
| Granite Speech 5.0 470M TurboCTC CoreML sin máscara (swaynehales) | 470M | 327,68 s | 7 | Apache 2.0 | Core ML fp16 |
| Granite Speech 5.0 470M TurboCTC-NC (IBM) | 470M | no disponible | solo inglés | CC-BY-NC-SA-4.0 | safetensors |

## Limitaciones y advertencias

- Conversión no oficial: IBM no ha revisado ni respaldado este artefacto; para producción crítica conviene validar contra el modelo original.
- Requiere un cargador compatible con `granite_speech5_coreml_ctc_masked`; la versión fijada de Granite-MLX no lo soporta todavía.
- El frontend de características no está en el grafo: hay que calcular log-mel y delta por separado, lo que añade complejidad de integración.
- Guarda obligatoria: `valid_frames` debe estar entre 1 y 16.384; fuera de ese rango la salida no es fiable (20000 devuelve 5000 frames válidos sobre 4096, y -1 devuelve -1). Los valores 1-3 devuelven 0 frames.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes; no se han publicado tasas de error por idioma.
- Solo siete idiomas; no cubre otras lenguas ni code-switching más allá de lo que el modelo base soporte.
- No confundir con `granite-speech-5.0-470m-turboctc-nc`, modelo distinto, solo inglés y con licencia CC-BY-NC-SA-4.0 que prohíbe uso comercial.
- La licencia Apache 2.0 exige incluir copia de la licencia y aviso de cambios en la redistribución; el repositorio incluye `LICENSE` y `MODIFICATIONS.md` a tal efecto.
- No dispone de tool calling, agentes ni razonamiento; usarlo fuera de ASR no es adecuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/swaynehales/granite-speech-5.0-470m-turboctc-coreml-masked-fp16
- Modelo base IBM: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Revisión fijada del modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/tree/91dcb0605daf65f88dbb04fef015c423241d941d
- Model card del modelo base en revisión fijada: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/blob/91dcb0605daf65f88dbb04fef015c423241d941d/README.md
- Modelo NC (no usado aquí): https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc-nc
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
