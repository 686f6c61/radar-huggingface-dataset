# ohmeet-com/openthai2.1-asr-offline-whisper-q8_0

## Resumen

OpenThai2.1 ASR Offline (q8_0) es una conversión a formato GGML del modelo de reconocimiento automático del habla en tailandés desarrollado por iApp Technology Co., Ltd. bajo el nombre `iapp/OpenThai2.1-ASR-Offline-20261212`. Esta variante concreta, publicada por el usuario `ohmeet-com`, no es un reentrenamiento: se ha convertido el `model.safetensors` original al formato GGML de whisper.cpp y se ha cuantizado a q8_0, de modo que pueda ejecutarse de forma totalmente offline en aplicaciones de escritorio.

El modelo está pensado para transcripción de voz en tailandés sin conexión, y su uso principal declarado es la app de notas de reuniones para macOS OhMeet, que lo integra sobre whisper.cpp. Al ser una cuantización de 8 bits del modelo base, mantiene la arquitectura Whisper original pero reduce el peso a unos 874 MB, lo que permite ejecutarlo en portátiles sin GPU dedicada.

Su relevancia radica en que facilita el despliegue local de ASR tailandés en entornos de privacidad estricta (reuniones, notas personales) sin depender de servicios en la nube, aunque con la limitación de licencia comunitaria para grandes organizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), convertida a GGML |
| Parametros totales | no disponible (peso q8_0 de 874.188.075 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio típica de Whisper, no especificada en la ficha) |
| Tipos de cuantizacion | q8_0 (8 bits) |
| Idiomas soportados | tailandés (th) |
| Licencia | OpenThai Community License 1.1 |
| Formato de pesos | GGML (`ggml-model-q8_0.bin`), derivado de safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper, el modelo encoder-decoder de OpenAI para reconocimiento automático del habla, en la variante entrenada por iApp Technology para tailandés. El repositorio original se distribuye en `model.safetensors` (formato transformers) y esta copia se ha convertido mediante el script `convert-h5-to-ggml.py` de whisper.cpp en la revisión concreta que compila OhMeet, para después cuantizar a q8_0 con `whisper-quantize`.

No se ha realizado ningún reentrenamiento ni ajuste fino en esta variante: los pesos son los del modelo base `iapp/OpenThai2.1-ASR-Offline-20261212` (revisión `dc71e78f9f5b7e216bae785a13dab3f11266dda7`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card remite a la ficha del modelo original de iApp para esos detalles.

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés, con salida de texto a partir de audio.
- Ejecución completamente offline mediante whisper.cpp, sin dependencia de red ni de API externas.
- Inferencia en CPU y GPU a través del ecosistema whisper.cpp (incluye soporte para aceleración por hardware según la build).
- Cuantización q8_0 que reduce el peso a ~874 MB manteniendo precisión de 8 bits.
- Integración pensada para aplicaciones de escritorio (caso OhMeet en macOS) con procesamiento local de audio de reuniones.
- No se documentan capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento extendido.

## Casos de uso

- Notas de reuniones offline en macOS: OhMeet usa este modelo sobre whisper.cpp para transcribir audio de reuniones localmente, sin enviar datos a la nube, gracias a su peso reducido (~874 MB) y a la ejecución en CPU.
- Transcripción de entrevistas y grabaciones periodísticas en tailandés: el modelo procesa audio en local, lo que resulta adecuado para material sensible que no debe salir del dispositivo.
- Subtitulado de vídeo en tailandés: se puede integrar en un pipeline de postproducción que genere subtítulos automáticos en un equipo de escritorio sin GPU dedicada.
- Asistentes de voz para aplicaciones de productividad: al ejecutarse en whisper.cpp, puede embeberse en apps de escritorio o móviles con requisitos de privacidad.
- Digitalización de actas y reuniones corporativas en entornos con normativa de protección de datos: el procesamiento local evita transferencias internacionales de audio.
- Investigación en ASR tailandés: sirve como punto de partida cuantizado para experimentos de evaluación o comparación de calidad frente al modelo en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: al ser q8_0 con un peso de ~874 MB, el modelo cabe holgadamente en menos de 2 GB de memoria, tanto en RAM como en VRAM.
- GPU recomendadas: cualquier GPU con al menos ~1-2 GB de VRAM libre; no requiere A100 ni H100. Funciona en GPUs consumer como GTX 1660, RTX 3060, RTX 4090, o incluso en Apple Silicon (M1/M2/M3) mediante Metal.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna; también funciona en CPU pura.
- Opciones de despliegue: whisper.cpp (formato nativo GGML), con builds para macOS, Linux y Windows; no es compatible directamente con vLLM, TGI ni Ollama en su formato actual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1 ASR Offline q8_0 (este) | no disponible (~874 MB en q8_0) | no disponible | no disponible | OpenThai Community License 1.1 | Hugging Face (ohmeet-com) |
| iapp/OpenThai2.1-ASR-Offline-20261212 | no disponible (safetensors) | no disponible | no disponible | OpenThai Community License 1.1 | Hugging Face (iapp) |
| Whisper large-v3 (OpenAI) | 1.550 M | ventana de 30 s de audio | benchmarks públicos en múltiples idiomas | MIT | Hugging Face / whisper.cpp |

La comparativa con Whisper large-v3 se incluye como referencia general de la familia; no se dispone de datos de benchmarks del modelo tailandés para comparar numéricamente.

## Limitaciones y advertencias

- Licencia: OpenThai Community License 1.1 es gratuita para individuos y organizaciones con ingresos anuales de hasta 10 millones de USD, incluido uso comercial; por encima de ese umbral se requiere una Enterprise License de iApp.
- Solo soporta tailandés; no está entrenado ni validado para otros idiomas.
- Es una cuantización q8_0: puede haber una ligera pérdida de precisión frente al modelo en safetensors, aunque no se han publicado métricas comparativas.
- No se han publicado benchmarks ni evaluaciones en la información disponible, por lo que el rendimiento real en producción no está documentado.
- Al ser un modelo de ASR, puede cometer errores en audio con ruido, acentos marcados, solapamiento de voces o terminología técnica.
- La model card no detalla sesgos específicos ni riesgos de alucinación en transcripción.
- La integración está orientada a whisper.cpp; no hay soporte documentado para otros runtimes (vLLM, TGI, Ollama) en este formato GGML concreto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una copia reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/ohmeet-com/openthai2.1-asr-offline-whisper-q8_0
- Modelo base (iApp): https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212
- Perfil del autor original: https://huggingface.co/iapp
- whisper.cpp (runtime): https://github.com/ggerganov/whisper.cpp
