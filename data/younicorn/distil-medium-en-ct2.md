# Younicorn/distil-medium.en-CT2

## Resumen

distil-medium.en-CT2 es una conversión a CTranslate2 del modelo de reconocimiento automático de voz distil-whisper/distil-medium.en, publicada por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: el autor toma los pesos destilados de Whisper (variante "medium" en inglés) y los empaqueta en el formato que consume la librería CTranslate2, pensada para inferencia eficiente en CPU y GPU. El resultado es un paquete de 1,2 GB en el repositorio que contiene dos variantes de precisión: float16 (794 MB) e int8_float16 (403 MB).

El modelo hereda la arquitectura encoder-decoder de Whisper, en su versión destilada, que reduce el número de capas del decoder respecto al Whisper medium original manteniendo el encoder. Está especializado exclusivamente en inglés y su propósito es la transcripción de audio a texto con un coste computacional menor que el modelo completo. La relevancia de esta conversión radica en que CTranslate2 permite ejecutar el modelo con distintos tipos de cómputo seleccionables en tiempo de carga, lo que facilita desplegarlo tanto en servidores con CUDA como en CPUs convencionales.

La ficha se basa únicamente en la información disponible en Hugging Face; el autor no ha publicado detalles sobre datos de entrenamiento, benchmarks ni idiomas adicionales, por lo que varios apartados quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper destilado, distil-medium.en) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper: 30 s por segmento) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (en la carpeta float16); tipos int8 (en la carpeta int8_float16) |
| Idiomas soportados | inglés (modelo ".en") |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo subyacente es distil-whisper/distil-medium.en, una variante destilada de Whisper medium para inglés. Whisper emplea una arquitectura transformer encoder-decoder que procesa espectrogramas de audio de 30 segundos y genera tokens de texto de forma autorregresiva. La destilación reduce el tamaño del decoder (menos capas) manteniendo el encoder, lo que disminuye la latencia y el consumo de memoria a costa de una ligera pérdida de precisión frente al modelo original. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no los detalla.

La contribución específica de esta publicación es la conversión a CTranslate2, que reorganiza los pesos para permitir la carga con distintos tipos de cómputo sin necesidad de reconvertir el modelo. La carpeta float16/ puede cargarse como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este último para CPUs Intel), mientras que la carpeta int8_float16/ ocupa la mitad y solo admite los tipos int8. Esta flexibilidad es la innovación práctica del artefacto: un mismo repositorio sirve para despliegues en CPU y en GPU con distintos compromisos de memoria y velocidad.

## Capacidades

- Transcripción de voz a texto en inglés (speech-to-text) sobre segmentos de audio de hasta 30 segundos.
- Detección de idioma limitada al inglés, al ser un modelo ".en".
- Generación de marcas de tiempo (timestamps) a nivel de segmento, capacidad heredada de Whisper.
- Ejecución en CPU y GPU mediante CTranslate2, con selección del tipo de cómputo en la carga.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso; no aplica a un modelo ASR.
- No se ha documentado soporte de visión, audio más allá de la transcripción ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo convierte audio en inglés a texto con un coste bajo gracias a la destilación, adecuado para procesar lotes de grabaciones en servidores sin GPU dedicada.
- Subtitulado automático de vídeos: la generación de timestamps por segmento permite alinear los subtítulos con el audio en pipelines de postproducción.
- Dictado y notas de voz: integrado en aplicaciones de escritorio o móviles mediante CTranslate2, ofrece transcripción local en inglés sin depender de servicios en la nube.
- Atención al cliente con análisis de llamadas: permite transcribir conversaciones telefónicas en inglés para su posterior análisis de sentimiento o extracción de entidades.
- Indexación y búsqueda de archivos de audio: la transcripción previa habilita motores de búsqueda sobre el contenido hablado de podcasts o archivos corporativos.
- Prototipado rápido en CPU: al poder cargarse en int8 sobre CPU, sirve para entornos de desarrollo y pruebas donde no hay GPU disponible, antes de escalar a un modelo mayor.
- Transcripción en dispositivos con recursos limitados: la variante int8_float16 (403 MB) reduce el peso en memoria y es apta para equipos con poca VRAM o RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la carpeta float16/ (794 MB) requiere aproximadamente 1 GB de memoria al cargarse en float16; la carpeta int8_float16/ (403 MB) reduce el consumo a unos 0,5 GB en tipos int8.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente dado el tamaño reducido; no se requiere una A100 ni H100. Una RTX 3060 o superior ofrece margen de sobra.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en iGPU con soporte CUDA.
- Opciones de despliegue: CTranslate2 es el runtime nativo; se integra habitualmente con faster-whisper para la capa de preprocesado de audio y decodificación.
- Latencia y throughput: no disponibles; dependerán del hardware y del tipo de cómputo elegido, pero la destilación y la cuantización int8 reducen la latencia frente a Whisper medium completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| distil-medium.en-CT2 (este) | no disponible | 30 s por segmento | inglés | MIT | CTranslate2 |
| distil-whisper/distil-medium.en | no disponible | 30 s por segmento | inglés | MIT | safetensors |
| openai/whisper-medium | 769 M (aprox.) | 30 s por segmento | multilingüe | MIT | safetensors, etc. |
| openai/whisper-small | 244 M (aprox.) | 30 s por segmento | multilingüe | MIT | safetensors, etc. |

La comparativa se limita a los modelos de la familia Whisper; los datos de parámetros de los modelos de OpenAI son aproximados y no se han verificado en la información proporcionada. Este artefacto se diferencia de distil-whisper/distil-medium.en únicamente en el formato (CTranslate2 frente a safetensors) y en la posibilidad de seleccionar el tipo de cómputo al cargar.

## Limitaciones y advertencias

- Solo admite inglés; no transcribe otros idiomas aunque el audio los contenga.
- Al ser un modelo destilado, puede presentar mayor tasa de errores que Whisper medium completo, especialmente en audio con ruido o acentos marcados.
- Riesgo de alucinación: como todo modelo generativo de ASR, puede inventar texto en silencios o segmentos ininteligibles.
- Ventana de audio limitada a 30 segundos por segmento; para audios largos es necesario segmentar previamente.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base distil-whisper/distil-medium.en.
- No hay información publicada sobre sesgos demográficos o acústicos específicos de esta conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación de la comunidad.
- La fecha de creación indicada (2026-12-12) es posterior a la fecha habitual de consulta; conviene verificar la integridad del artefacto antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/distil-medium.en-CT2
- Modelo base: https://huggingface.co/distil-whisper/distil-medium.en
- Repositorio de distil-whisper: https://github.com/huggingface/distil-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
