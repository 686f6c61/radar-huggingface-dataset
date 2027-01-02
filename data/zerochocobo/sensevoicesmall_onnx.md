# zerochocobo/SenseVoiceSmall_ONNX

## Resumen
SenseVoiceSmall_ONNX es un espejo de descarga del modelo de reconocimiento automático del habla SenseVoiceSmall de FunAudioLLM/FunASR (Alibaba Group), convertido a ONNX en precisión INT8 para su uso con sherpa-onnx. El repositorio, publicado por el usuario zerochocobo, no introduce modificaciones sobre el modelo original: únicamente cambia los nombres de fichero.

El modelo resuelve la transcripción de voz a texto en cinco idiomas (chino mandarín, cantonés, inglés, japonés y coreano) y se distribuye como un único fichero ONNX de 239 MB acompañado de un vocabulario `tokens.txt`, lo que permite inferencia local en CPU con onnxruntime o sherpa-onnx sin necesidad de GPU. Su relevancia actual reside en que ofrece una alternativa compacta y ejecutable en entornos con recursos limitados para pipelines de ASR en producción.

El repositorio ocupa 0,2 GB y no registra descargas ni "likes" en el momento de la consulta (2027-01-02). La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada: se detalla a continuación lo que consta y se marca como no disponible lo que no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor indica que es una conversion ONNX INT8 de SenseVoiceSmall; no se detalla la arquitectura interna en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (fichero `model.int8.onnx` convertido a ONNX) |
| Idiomas soportados | chino (zh), cantonés (yue), inglés (en), japones (ja), coreano (ko) |
| Licencia | FunASR Model Open Source License Agreement 1.1 (funasr-model-license-1.1) |
| Formato de pesos | ONNX (`sensevoice-c71f0ce00bec.onnx`, 239.233.841 bytes) mas `tokens.txt` (315.894 bytes) |

## Arquitectura y entrenamiento
La model card de este repositorio no describe la arquitectura interna del modelo. Se limita a indicar que se trata de una copia sin modificaciones de la conversión INT8 ONNX de SenseVoiceSmall a partir del repositorio `csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17` (revisión `2365baeacb507f821a0c8120fcee3d484dba7a07`), y que el primer fichero corresponde a `model.int8.onnx` de dicha conversión y el segundo a su `tokens.txt`.

No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineamiento o ajuste (RLHF/DPO) ni innovaciones técnicas concretas en la documentación proporcionada. Cualquier descripción detallada de la arquitectura de SenseVoiceSmall debe consultarse en el repositorio original de FunAudioLLM/SenseVoice, fuera del alcance de esta ficha.

## Capacidades
- Reconocimiento automático del habla (ASR) en chino mandarín, cantonés, inglés, japonés y coreano.
- Inferencia mediante ONNX Runtime y sherpa-onnx, con pesos cuantizados a INT8 para reducir el consumo de memoria.
- Ejecución en CPU sin requisito de GPU, gracias al formato ONNX con operadores estándar de onnxruntime.
- Integración en pipelines de transcripción de audio locales (ficheros WAV, flujos en tiempo real con sherpa-onnx).
- Capacidad de transcripción multilingüe en un único modelo (códigos de idioma zh, yue, en, ja, ko).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio a audio, ni modo de razonamiento.

## Casos de uso
- Transcripción de reuniones y llamadas en entornos sin GPU: al ser un ONNX INT8 de ~240 MB, puede desplegarse en servidores modestos o portátiles con sherpa-onnx y procesar grabaciones en lote en los cinco idiomas soportados.
- Subtitulado de vídeo multilingüe: el modelo admite simultáneamente chino, cantonés, inglés, japonés y coreano, lo que simplifica la generación de subtítulos en plataformas con contenido asiático sin mantener cinco modelos separados.
- Atención al cliente en kioscos o dispositivos empotrados: la inferencia por CPU con onnxruntime permite ejecutar ASR localmente en terminales de bajo consumo, reduciendo la dependencia de servicios en la nube.
- Pipelines de CI/CD para transcripción de audio: al tratarse de un artefacto ONNX con hash SHA-256 publicado, puede verificarse e integrarse en flujos automatizados de procesamiento de audio con control de versiones.
- Investigación y evaluación de ASR: los hashes y el origen del fichero facilitan reproducir experimentos con la misma conversión que usa sherpa-onnx, comparando resultados con el modelo original de FunASR.
- Aplicaciones de dictado local para desarrollo: con 239 MB de pesos, cabe en un portátil común y permite dictar notas en varios idiomas sin enviar audio a terceros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye métricas de tasa de error de palabras (WER), latencia ni comparativas experimentales. Cualquier dato de rendimiento deberá obtenerse del repositorio original de SenseVoiceSmall y del proyecto sherpa-onnx.

## Requisitos de hardware
- VRAM estimada: no aplica en la práctica, ya que el modelo está pensado para inferencia en CPU con ONNX Runtime; los pesos ocupan ~240 MB en disco y su huella en memoria depende del runtime y del búfer de audio.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en cualquier GPU compatible con onnxruntime, aunque no está optimizado para ella según la información disponible.
- Cabida en GPU de consumo: sí, cabe en cualquier GPU de consumo (incluso las más modestas) solo por tamaño de pesos, pero el caso de uso natural es CPU.
- Opciones de despliegue: sherpa-onnx (referencia del autor de la conversión), ONNX Runtime (C++, Python, Java, etc.).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SenseVoiceSmall_ONNX (este repo) | no disponible | no disponible | zh, yue, en, ja, ko | FunASR Model License 1.1 | ONNX INT8 |
| SenseVoiceSmall original (FunAudioLLM/FunASR) | no disponible | no disponible | zh, yue, en, ja, ko | FunASR Model License 1.1 | PyTorch (no disponible el formato exacto) |
| sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17 | no disponible | no disponible | zh, yue, en, ja, ko | FunASR Model License 1.1 | ONNX INT8 |

No se han encontrado en la información proporcionada otros modelos comparables con datos de parámetros o rendimiento que permitan una comparación cuantitativa. Esta ficha se limita a señalar que el repositorio analizado es un espejo del modelo convertido por sherpa-onnx y del SenseVoiceSmall original.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible; el modelo hereda los del SenseVoiceSmall original.
- Riesgo de alucinación: no se cuantifica; en tareas ASR, el riesgo se manifiesta como transcripciones plausibles pero incorrectas en audio con ruido o acentos.
- Limitaciones de idioma: solo cubre zh, yue, en, ja y ko; no se documenta español ni otros idiomas europeos.
- Licencia: FunASR Model Open Source License Agreement 1.1. La model card indica que exige mantener la fuente, los autores y el nombre del modelo. Debe revisarse el texto completo de la licencia antes de uso comercial.
- Restricciones de producción: al ser un espejo de descarga sin modificaciones, no debe esperarse soporte ni actualizaciones por parte del publicador; las mejoras llegarán únicamente a través del proyecto original.
- Repositorio con 0 descargas y 0 "likes": no hay evidencia pública de uso ni de validación por parte de la comunidad en el momento de la consulta.
- La model card no proporciona información sobre la arquitectura, la longitud de contexto ni el proceso de cuantización más allá de indicar que es INT8; debe asumirse que la fidelidad respecto al modelo original no está verificada en esta documentación.

## Enlaces
- Hugging Face: https://huggingface.co/zerochocobo/SenseVoiceSmall_ONNX
- Repositorio original SenseVoice (FunAudioLLM): https://github.com/FunAudioLLM/SenseVoice
- Conversión de referencia sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Revisión de la conversión: `2365baeacb507f821a0c8120fcee3d484dba7a07`
- Licencia: fichero `LICENSE` dentro del repositorio citado en la model card.
