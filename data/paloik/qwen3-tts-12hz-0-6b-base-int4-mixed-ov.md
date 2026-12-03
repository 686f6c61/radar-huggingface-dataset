# paloik/Qwen3-TTS-12Hz-0.6B-Base-int4-mixed-ov

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-int4-mixed-ov es una conversion a formato OpenVINO IR del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-Base, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. La conversion la firma el usuario paloik y aplica una compresion de pesos de precision mixta (INT4, INT8 y FP16) mediante NNCF, con el objetivo de ejecutar el modelo en CPUs Intel, GPUs Intel Arc (integradas y discretas) y procesadores Intel Core Ultra a traves de OpenVINO y OpenVINO GenAI.

El modelo resuelve un problema concreto en el despliegue de TTS: la cuantizacion uniforme a INT4 o INT8 degrada la calidad del vocoder, introduciendo artefactos metalicos o roboticos por perdida de detalle en alta frecuencia y fase. Esta variante aplica cuantizacion selectiva: el backbone Talker se comprime a INT4 asimetrico (con respaldo INT8), el predictor acustico a INT8 asimetrico, y el vocoder, el encoder de hablante y las proyecciones de embeddings se mantienen en FP16 sin cuantizar.

Con 0.6B parametros, soporte para 10 idiomas y clonacion de voz a partir de 3 segundos de audio de referencia, la variante Base esta pensada para integracion en pipelines de sintesis y clonacion de voz sobre hardware Intel, sin necesidad de GPUs dedicadas de gran formato. El repositorio ocupa aproximadamente 1.34 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en LLM (Talker backbone) con predictor acustico y vocoder (codec decoder); exportada a OpenVINO IR |
| Parametros totales | 0.6B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4_ASYM (group_size=128, ratio=0.9) + INT8_ASYM, INT8_ASYM per-channel, FP16 |
| Idiomas soportados | en, zh, de, ja, ko, fr, es, it, pt, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin) |
| Tamano del repositorio | ~1.4 GB (submodelos ~1.34 GB) |
| Tokenizador de audio | Qwen3-TTS-Tokenizer-12Hz (FP16) |
| Dispositivos objetivo | CPU Intel, GPU Intel Arc (iGPU/dGPU), Intel Core Ultra, AUTO |
| Libreria | openvino, openvino-genai, optimum-intel |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-Base |

## Arquitectura y entrenamiento

El modelo original sigue una arquitectura de sintesis de voz basada en LLM: un backbone denominado Talker que genera tokens acusticos, un predictor de codigo acustico (code predictor), un vocoder o codec decoder que reconstruye la forma de onda, un encoder de hablante para embeddings de voz y un tokenizador de audio Qwen3-TTS-Tokenizer-12Hz. La variante Base esta orientada a clonacion de voz: acepta un clip de referencia (`ref_audio` + `ref_text`) y sintetiza nuevas locuciones con esa identidad vocal.

Esta conversion concreta no reentrena el modelo; aplica compresion de pesos de precision mixta con NNCF sobre el checkpoint original. La asignacion es: Talker backbone en INT4_ASYM con `group_size=128`, `ratio=0.9` y criterio `WEIGHT_QUANTIZATION_ERROR`, con respaldo INT8; code predictor en INT8_ASYM per-channel; y vocoder (`codec_decoder`), speaker encoder y embeddings (talker, text, code predictor) en FP16 sin cuantizar. Los tamanos de los submodelos binarios son: talker 242.2 MB, codec decoder 435.0 MB, text embeddings 296.8 MB, codec encoder 209.3 MB, code predictor 105.2 MB, embeddings del predictor 60.0 MB, speaker encoder 16.9 MB y embeddings del talker 6.0 MB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original dentro de la informacion proporcionada.

## Capacidades

- Sintesis de texto a voz (text-to-speech) en 10 idiomas: ingles, chino, aleman, japones, coreano, frances, espanol, italiano, portugues y ruso.
- Clonacion de voz rapida a partir de un clip de referencia de aproximadamente 3 segundos (`ref_audio` + `ref_text`).
- Generacion de audio con preservacion de calidez y detalle de alta frecuencia gracias al vocoder en FP16.
- Integracion con OpenVINO GenAI (`Text2SpeechPipeline`) y con Optimum Intel (`OVModelForTextToSpeechSeq2Seq`).
- Ejecucion en CPU, GPU Intel Arc y dispositivos Intel Core Ultra, con seleccion de dispositivo `GPU`, `CPU` o `AUTO`.
- Cache de kernels compilados (`CACHE_DIR`) para arranques casi instantaneos tras la primera ejecucion.
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada mas alla del clip de referencia para clonacion.

## Casos de uso

- Clonacion de voz para locuciones personalizadas: a partir de un clip de 3 segundos del hablante, el modelo genera nuevas frases con esa identidad vocal, util para audiolibros, doblaje o contenido corporativo.
- Sintesis de voz en aplicaciones de accesibilidad: lectura de texto en pantalla en tiempo real sobre portatiles con CPU Intel o Core Ultra, sin GPU dedicada, gracias a la compresion INT4 del backbone.
- Asistentes de voz embebidos en dispositivos Intel Arc: integracion en aplicaciones de escritorio o edge con OpenVINO GenAI, manteniendo el vocoder en FP16 para calidad de audio aceptable.
- Localizacion de contenido multilingue: generacion de la misma locucion en espanol, aleman, frances, italiano, portugues, ruso, japones, coreano, chino e ingles con una unica instancia del modelo.
- Prototipado rapido de productos TTS: el pipeline `ov_genai.Text2SpeechPipeline` permite levantar un servicio de sintesis en pocas lineas de Python sobre hardware Intel existente.
- Generacion de voces para videojuegos o narrativa interactiva: el tamano reducido (~1.34 GB) y la ejecucion en iGPU permiten desplegar el modelo en equipos de desarrollo sin infraestructura GPU dedicada.
- Investigacion en cuantizacion de modelos TTS: la configuracion de precision mixta documentada (INT4 en backbone, INT8 en predictor, FP16 en vocoder) sirve como referencia reproducible para estudiar el impacto de la cuantizacion en la calidad de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el conjunto de pesos ocupa ~1.34 GB, por lo que la huella en memoria es reducida en comparacion con modelos TTS de mayor tamano.
- GPU recomendadas: Intel Arc (integradas y discretas) e Intel Core Ultra; el modelo esta optimizado para OpenVINO y no se documenta soporte para GPUs NVIDIA o AMD en esta conversion.
- CPU: soportado como dispositivo de ejecucion (`CPU`), ademas de `GPU` y `AUTO`.
- Cabe en hardware consumer Intel: si, al estar orientado a iGPU Intel Arc y Core Ultra; no se documenta compatibilidad con GPUs consumer de otros fabricantes.
- Opciones de despliegue: OpenVINO GenAI (`Text2SpeechPipeline`), Optimum Intel (`OVModelForTextToSpeechSeq2Seq`), con `INFERENCE_PRECISION_HINT: f16` y `CACHE_DIR` para cache de kernels.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base-int4-mixed-ov (este) | 0.6B | 10 | OpenVINO IR (INT4/INT8/FP16) | Apache-2.0 | CPU Intel, Intel Arc, Core Ultra |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base (original) | 0.6B | 10 | safetensors (formato original) | Apache-2.0 | GPU generica (no especificado) |
| Otras variantes OpenVINO de Qwen3-TTS | no disponible | no disponible | OpenVINO IR | no disponible | Intel |

La comparativa se limita al modelo original y a esta conversion, ya que no se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 del backbone puede degradar ligeramente la naturalidad frente al modelo original en FP16/BF16, aunque el diseno preserva el vocoder en FP16 para mitigar artefactos.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir pronunciaciones erroneas, ruidos o artefactos en textos complejos, nombres propios o idiomas con menor representacion.
- La clonacion de voz exige consentimiento explicito del hablante; el autor advierte del uso responsable y del cumplimiento de la legislacion sobre medios sinteticos.
- El soporte esta limitado a 10 idiomas; no se documenta cobertura de otras lenguas ni de variantes dialectales.
- La licencia Apache-2.0 permite uso comercial, pero se deben conservar los avisos de copyright y atribucion del modelo original de Qwen Team (Alibaba Cloud).
- Dependencia del ecosistema OpenVINO: el modelo no es directamente compatible con llama.cpp, vLLM, TGI u Ollama; requiere OpenVINO u Optimum Intel.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paloik/Qwen3-TTS-12Hz-0.6B-Base-int4-mixed-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Repositorio oficial de Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
