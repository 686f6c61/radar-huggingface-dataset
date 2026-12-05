# paloik/Qwen3-TTS-12Hz-1.7B-CustomVoice-int4-mixed-ov

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-int4-mixed-ov es una conversión a formato OpenVINO IR con cuantización mixta del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. La conversión la firma el usuario paloik y su objetivo es ejecutar un modelo TTS de 1.700 millones de parámetros en hardware Intel (CPU, GPUs Arc integradas y discretas, y procesadores Core Ultra) con un consumo de memoria reducido y sin sacrificar la calidad del audio.

El problema que resuelve es concreto: la cuantización uniforme a INT4/INT8 de un modelo TTS degrada el vocoder y produce artefactos metálicos o robóticos. Esta versión aplica cuantización híbrida selectiva: el backbone Talker va en INT4 asimétrico con respaldo INT8, el predictor de código acústico en INT8 asimétrico, y el vocoder, el encoder de hablante y los embeddings se mantienen en FP16 sin cuantizar. El resultado ocupa unos 2,76 GB en disco (4,9 GB el repositorio completo) frente a los aproximadamente 3,4 GB del modelo base en FP16.

Es relevante para quien quiera desplegar TTS multilingüe con clonación de voz y control de estilo en equipos sin GPUs NVIDIA, aprovechando el ecosistema OpenVINO GenAI y Optimum Intel. Soporta diez idiomas, nueve perfiles de voz integrados y control de emoción mediante instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer TTS con backbone LLM (Talker), predictor de código acústico y vocoder/tokenizer de audio a 12 Hz |
| Parametros totales | 1.700 millones (modelo base Qwen3-TTS-12Hz-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4_ASYM (group_size=128, ratio=0.9, con respaldo INT8) en el Talker; INT8_ASYM per-channel en el predictor de código; FP16 sin cuantizar en vocoder, encoder de hablante y embeddings |
| Idiomas soportados | en, zh, de, ja, ko, fr, es, it, pt, ru (10 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin) |

## Arquitectura y entrenamiento

El modelo original sigue una arquitectura de TTS neural con tres bloques diferenciados. El Talker es un backbone tipo LLM que genera tokens acústicos a partir del texto y de las condiciones de estilo o hablante; el Code Predictor refina esos tokens acústicos; y un tokenizer de audio a 12 Hz (Qwen3-TTS-Tokenizer-12Hz) codifica y decodifica la señal de voz, actuando el decoder como vocoder. La variante CustomVoice incorpora nueve perfiles de voz predefinidos (Vivian, Serena, Uncle_Fu, Dylan, Eric, Ryan, Aiden, Ono_Anna, Sohee) y permite controlar estilo y emoción mediante el campo `instruct` en lenguaje natural.

Esta conversión no reentrena el modelo: parte de los pesos de Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice y los exporta a OpenVINO IR aplicando compresión de pesos con NNCF en precisión mixta. La innovación técnica está en la asignación de precisión por componente: el Talker usa INT4 asimétrico con grupo de 128 y ratio 0.9 guiado por el error de cuantización de pesos, con respaldo INT8; el predictor de código usa INT8 asimétrico por canal para evitar tartamudeos y sibilancia; y el vocoder, el encoder de hablante y los embeddings quedan en FP16 para preservar detalle de alta frecuencia y fase. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en diez idiomas: inglés, chino, alemán, japonés, coreano, francés, español, italiano, portugués y ruso.
- Nueve perfiles de voz integrados seleccionables por nombre.
- Control de estilo y emoción mediante instrucciones en lenguaje natural (`instruct`).
- Clonación de voz: el encoder de hablante se mantiene en FP16 sin cuantizar precisamente para preservar la fidelidad de la clonación.
- Tokenización y decodificación de audio a 12 Hz mediante el tokenizer integrado Qwen3-TTS-Tokenizer-12Hz.
- Inferencia en CPU Intel, GPUs Arc integradas y discretas, y procesadores Core Ultra, con selección de dispositivo `GPU`, `CPU` o `AUTO`.
- Caché de kernels compilados (`CACHE_DIR`) para arranques casi instantáneos tras la primera ejecución.
- Integración con OpenVINO GenAI (`Text2SpeechPipeline`) y con Optimum Intel (`OVModelForTextToSpeechSeq2Seq`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- **Atención al cliente automatizada:** generar respuestas de voz naturales en español, inglés o alemán para asistentes telefónicos o chatbots con audio, usando los perfiles de voz integrados y el control de emoción para adaptar el tono según el contexto de la conversación.
- **Audiolibros y narración bajo demanda:** sintetizar textos largos en varios idiomas con un perfil de voz consistente; el control mediante `instruct` permite ajustar el estilo narrativo (sereno, enérgico, cercano) sin reentrenar.
- **Locución para vídeo y publicidad:** producir pistas de voz para prototipos y contenidos internos en equipos con GPU Intel Arc, aprovechando que el vocoder en FP16 conserva la calidez y evita artefactos metálicos.
- **Accesibilidad:** convertir texto a voz en aplicaciones de lectura para personas con discapacidad visual, desplegando en portátiles con CPU Intel y Core Ultra sin necesidad de GPU dedicada.
- **Clonación de voz con consentimiento:** crear voces personalizadas para usuarios que autoricen el uso de su voz, por ejemplo en sistemas de comunicación aumentativa; el encoder de hablante sin cuantizar mantiene la similitud de timbre.
- **Doblaje y localización de contenidos:** generar versiones en español, francés, italiano o portugués de material formativo o corporativo, manteniendo el mismo perfil de voz entre idiomas.
- **Prototipado de interfaces de voz:** integrar TTS en demos y pruebas de concepto con OpenVINO GenAI, usando `AUTO` para que el runtime elija el mejor dispositivo disponible y la caché de kernels para iterar rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas de calidad de audio (MOS, WER, similitud de hablante) ni comparativas con el modelo base en FP16.

## Requisitos de hardware

- **Tamaño en disco:** aproximadamente 2,76 GB para el conjunto de submodelos OpenVINO IR; 4,9 GB el repositorio completo.
- **VRAM/RAM estimada para inferencia:** no disponible de forma explícita; por el tamaño de los pesos (el mayor es el Talker con 1.352,1 MB en INT4), se puede estimar un consumo en el entorno de 3 a 4 GB contando activaciones y caché, pero esta cifra no está confirmada por el autor.
- **GPU recomendadas:** GPUs Intel Arc discretas e integradas y procesadores Intel Core Ultra; el autor no detalla modelos concretos (por ejemplo, Arc A770 o B580) ni cifras de rendimiento por dispositivo.
- **CPU:** soportado como dispositivo de inferencia (`device="CPU"`), lo que permite ejecución sin GPU dedicada.
- **Compatibilidad con GPU de consumo:** el modelo está pensado para hardware Intel; no se documenta soporte para GPUs NVIDIA o AMD en esta conversión.
- **Opciones de despliegue:** OpenVINO GenAI (`ov_genai.Text2SpeechPipeline`) y Optimum Intel (`OVModelForTextToSpeechSeq2Seq`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- **Latencia y throughput:** no disponibles. El autor recomienda configurar `CACHE_DIR` para cachear los kernels compilados y lograr arranques casi instantáneos tras la primera ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-int4-mixed-ov (este) | 1,7 B | 10 | OpenVINO IR (INT4/INT8/FP16 mixto) | Apache-2.0 | Optimizado para hardware Intel, ~2,76 GB |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (base) | 1,7 B | 10 | safetensors (FP16/BF16, presumiblemente) | Apache-2.0 | Pesos originales, sin optimizar para OpenVINO |
| Otros modelos TTS open source de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La información disponible no incluye benchmarks que permitan comparar la calidad de audio o el rendimiento de esta conversión frente al modelo base u otras alternativas TTS.

## Limitaciones y advertencias

- **Riesgo de uso indebido de la clonación de voz:** el propio autor advierte de que no se debe clonar ni sintetizar la voz de ninguna persona sin su permiso explícito, y de que se deben cumplir las leyes aplicables sobre medios sintéticos.
- **Artefactos de cuantización residuales:** aunque la estrategia mixta preserva el vocoder en FP16, el Talker en INT4 puede introducir diferencias sutiles frente al modelo base; no se han publicado evaluaciones objetivas que lo cuantifiquen.
- **Sesgos:** no se documentan sesgos conocidos del modelo base ni de esta conversión en la información disponible.
- **Alucinación en TTS:** no aplica en el sentido habitual de generación de texto, pero el modelo puede producir prosodia o pronunciación incorrectas en textos ambiguos, siglas o nombres propios; no hay datos publicados al respecto.
- **Cobertura de idiomas:** se anuncian diez idiomas, pero no se detalla la calidad relativa de cada uno; el español figura entre los soportados sin métricas específicas.
- **Restricciones de hardware:** la conversión está orientada exclusivamente al ecosistema OpenVINO e Intel; no es directamente utilizable en GPUs NVIDIA o AMD sin reconversión.
- **Dependencia de versiones:** requiere OpenVINO y OpenVINO GenAI u Optimum Intel compatibles; no se especifican versiones mínimas en la información disponible.
- **Licencia:** Apache-2.0 permite uso comercial, pero se deben conservar los avisos de copyright y atribución del modelo original de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paloik/Qwen3-TTS-12Hz-1.7B-CustomVoice-int4-mixed-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Repositorio oficial de Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
