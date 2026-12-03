# paloik/Qwen3-TTS-12Hz-1.7B-Base-int4-mixed-ov

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-int4-mixed-ov es una conversión a OpenVINO IR de precisión mixta del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-Base, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. La conversión la firma el usuario paloik y está optimizada para ejecutarse sobre CPUs Intel, GPUs Intel Arc (integradas y discretas) y procesadores Intel Core Ultra mediante OpenVINO y OpenVINO GenAI.

El modelo resuelve el problema de desplegar un sistema TTS de 1.700 millones de parámetros con clonación de voz en hardware Intel sin GPU dedicada de gran formato. Para ello aplica una cuantización híbrida selectiva que mantiene en FP16 los componentes críticos para la fidelidad acústica (vocoder, codificador de hablante y embeddings) y comprime el backbone del talker a INT4 asimétrico con respaldo INT8, mientras el predictor de código acústico queda en INT8.

Es relevante porque demuestra que es posible reducir el peso total a unos 2,79 GB conservando la calidad de audio y la precisión de clonación, algo que la cuantización uniforme INT4/INT8 suele degradar con artefactos metálicos. La variante Base permite clonación de voz rápida a partir de una referencia de 3 segundos en los diez idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en LLM (talker backbone) con tokenizador de audio Qwen3-TTS-Tokenizer-12Hz, predictor de codigo acustico y vocoder (codec decoder); convertida a OpenVINO IR |
| Parametros totales | 1.7B (modelo base Qwen3-TTS-12Hz-1.7B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: INT4_ASYM (group_size=128, ratio=0.9) con respaldo INT8 en talker; INT8_ASYM per-channel en code predictor; FP16 sin cuantizar en vocoder, speaker encoder, codec encoder y embeddings |
| Idiomas soportados | en, zh, de, ja, ko, fr, es, it, pt, ru (10 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un sistema TTS de dos etapas basado en un backbone tipo LLM (talker) que genera tokens acústicos a 12 Hz, los cuales son decodificados por un vocoder (codec decoder) para producir la forma de onda. El modelo incorpora además un codificador de hablante (speaker encoder) para la clonación de voz y un codificador de tokens de audio (codec encoder) que actúa como tokenizador de habla. La variante Base está orientada a clonación de voz a partir de una referencia de audio más su texto transcrito.

La conversión a OpenVINO aplica compresión de pesos de precisión mixta con NNCF: el talker usa cuantización INT4 asimétrica con tamaño de grupo 128 y ratio 0,9, con respaldo INT8 en las capas sensibles; el predictor de código acústico se cuantiza a INT8 asimétrico por canal; y el vocoder, el codificador de hablante y todos los embeddings se mantienen en FP16 sin cuantizar. El objetivo es preservar las altas frecuencias y el detalle de fase que la cuantización uniforme destruye. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Síntesis de voz (text-to-speech) en 10 idiomas: inglés, chino, alemán, japonés, coreano, francés, español, italiano, portugués y ruso.
- Clonación de voz rápida a partir de una referencia de audio de unos 3 segundos (`ref_audio` + `ref_text`).
- Codificación y decodificación de audio mediante el tokenizador integrado Qwen3-TTS-Tokenizer-12Hz.
- Extracción de embeddings de hablante para la clonación.
- Inferencia optimizada en CPU Intel, GPU Intel Arc integrada y discreta, y procesadores Intel Core Ultra.
- Soporte de caché de kernels compilados (`CACHE_DIR`) para arranques casi instantáneos tras la primera ejecución.
- Integración con OpenVINO GenAI (`Text2SpeechPipeline`) y con Optimum Intel (`OVModelForTextToSpeechSeq2Seq`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión en la información disponible.

## Casos de uso

- Clonación de voz para locuciones personalizadas: a partir de una muestra de 3 segundos del hablante, el modelo genera audio nuevo con su timbre en cualquiera de los 10 idiomas, útil para doblaje y audiolibros.
- Generación de voz en aplicaciones de escritorio y embebidas sobre CPU Intel: al pesar unos 2,79 GB y ejecutarse con OpenVINO, cabe en equipos con Intel Core Ultra sin GPU dedicada.
- Asistentes de voz en local: el pipeline de OpenVINO GenAI permite integrar síntesis de voz en aplicaciones de escritorio o edge con baja dependencia de servicios en la nube.
- Accesibilidad: lectura en voz alta de contenido para usuarios con discapacidad visual, con voces naturales y multilingües.
- Localización de contenido multimedia: generación de pistas de audio en español, francés, alemán, etc. manteniendo la identidad vocal del locutor original.
- Prototipado de interfaces conversacionales: pruebas rápidas de UX de voz en hardware Intel de gama consumer antes de escalar a producción.
- Generación de contenido educativo o de formación: narración de cursos y materiales con voces consistentes y clonables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 3,0 GB; suma de submodelos OpenVINO: aproximadamente 2,79 GB.
- Desglose de pesos: talker INT4 ~1352 MB, text embeddings FP16 ~593 MB, vocoder FP16 ~435 MB, codec encoder FP16 ~209 MB, code predictor INT8 ~107 MB, embeddings del code predictor FP16 ~120 MB, speaker encoder FP16 ~23 MB, embeddings del talker FP16 ~12 MB.
- VRAM/RAM estimada para inferencia: en torno a 3 GB o algo más considerando activaciones y caché de kernels; no se especifica cifra exacta.
- Hardware objetivo: CPUs Intel, GPUs Intel Arc (integradas y discretas), procesadores Intel Core Ultra.
- Cabe en GPUs consumer Intel Arc; no se documenta soporte para GPU NVIDIA ni AMD en esta conversión.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.Text2SpeechPipeline`) y Optimum Intel (`OVModelForTextToSpeechSeq2Seq`), con dispositivo `GPU`, `CPU` o `AUTO`.
- Se recomienda configurar `CACHE_DIR` para cachear los kernels compilados y acelerar el arranque.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-int4-mixed-ov (esta ficha) | 1.7B | 10 | OpenVINO IR (INT4/INT8/FP16 mixto) | Apache-2.0 | Intel CPU / Arc / Core Ultra |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base (original) | 1.7B | 10 | safetensors (no confirmado en la información) | Apache-2.0 | GPU genérica |
| Otras conversiones OpenVINO de TTS | no disponible | no disponible | OpenVINO IR | no disponible | Intel |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 del talker puede introducir degradaciones sutiles de calidad frente al modelo original en FP16/BF16; el autor la mitiga manteniendo vocoder y embeddings en FP16, pero no se aportan métricas objetivas de calidad (MOS, etc.).
- Riesgo de artefactos acústicos residuales (sibilancia, stuttering) pese al INT8 del code predictor; conviene validar el audio en el dominio de uso.
- La clonación de voz plantea riesgos éticos y legales: el autor exige permiso explícito del hablante y el cumplimiento de la legislación sobre medios sintéticos.
- No se documentan sesgos lingüísticos ni de hablante; la cobertura de acentos y variedades dialectales dentro de cada idioma es desconocida.
- El rendimiento en idiomas distintos de inglés y chino no está cuantificado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se deben conservar los avisos de copyright y atribución del modelo original de Qwen.
- Dependencia del ecosistema OpenVINO: no es directamente portable a otros runtimes sin reconversión.
- No se especifican requisitos de contexto ni límites de longitud de texto de entrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paloik/Qwen3-TTS-12Hz-1.7B-Base-int4-mixed-ov
- Modelo base original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Repositorio oficial de Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- OpenVINO: https://github.com/openvinotoolkit/openvino
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Optimum Intel: https://github.com/huggingface/optimum-intel
- NNCF (compresión de pesos): https://github.com/openvinotoolkit/nncf
