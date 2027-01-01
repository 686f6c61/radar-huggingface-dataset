# wondtech/Sudan-TTS-V1

## Resumen

Sudan TTS V1 es un modelo de síntesis de voz (text-to-speech) especializado en árabe sudanés, desarrollado por WondTech y publicado en Hugging Face bajo el identificador `wondtech/Sudan-TTS-V1`. Se construye como un ajuste fino de `Chatterbox Multilingual` de ResembleAI (licencia MIT), una arquitectura basada en transformers orientada a TTS multilingüe, y está entrenado sobre 5,6 horas de audio (2.657 enunciados depurados) de hablantes nativos sudaneses, tanto masculinos como femeninos.

El modelo resuelve un problema concreto: la práctica ausencia de sistemas TTS que reproduzcan fielmente la fonética y la cadencia del dialecto sudanés (Khartoum/Omdurman), frente a modelos generalistas de árabe estándar que derivan hacia acentos extranjeros. Incluye ocho voces de estudio verificadas auditivamente (cuatro masculinas y cuatro femeninas) y genera audio limpio a 24 kHz, listo para doblaje, publicidad y flujos de lip-sync con ComfyUI y Wan 2.2 S2V.

Su relevancia actual radica en el soporte completo de diacríticos árabes (tashkeel), que permite una pronunciación precisa de términos coloquiales, y en su despliegue multiplataforma (CUDA, Apple Silicon MPS y CPU) con un repositorio de 3,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chatterbox Multilingual (modelo TTS de ResembleAI, familia transformer; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar (árabe sudanés; entrada de texto con diacríticos árabes) |
| Licencia | MIT (heredada de ResembleAI/chatterbox) |
| Formato de pesos | safetensors (según dependencia declarada `safetensors` y repositorio de 3,2 GB) |

## Arquitectura y entrenamiento

El modelo se basa en `Chatterbox Multilingual` de ResembleAI, una arquitectura de TTS multilingüe implementada en la librería `chatterbox-tts`. WondTech ha realizado un ajuste fino sobre 5,6 horas de audio sudanés (2.657 enunciados limpios) procedente de hablantes nativos, tanto masculinos como femeninos. No se han publicado detalles sobre la composición exacta del dataset, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

La inferencia se controla mediante parámetros propios de Chatterbox: `exaggeration` (0,50 en el ejemplo), `cfg_weight` (0,48) y `temperature` (0,72), además del identificador `language_id="ar"` y un prompt de audio (`audio_prompt_path`) que selecciona la voz. El modelo admite texto con tashkeel completo para mejorar la pronunciación de términos coloquiales sudaneses. Se integra en ComfyUI mediante el nodo oficial `ComfyUI-Sudan-TTS` y produce audio de 24 kHz.

## Capacidades

- Síntesis de voz en árabe sudanés con cadencia y fonética de Khartoum/Omdurman.
- Ocho voces de estudio verificadas auditivamente: `sd_male_1`..`sd_male_4` y `sd_female_1`..`sd_female_4`.
- Soporte completo de diacríticos árabes (tashkeel) para una pronunciación precisa.
- Salida de audio limpia a 24 kHz apta para emisión y postproducción.
- Control de estilo mediante parámetros (`exaggeration`, `cfg_weight`, `temperature`) y prompt de voz.
- Ejecución en NVIDIA CUDA, Apple Silicon (MPS) y CPU.
- Interfaz CLI incluida (`speak_sudan.py`) con listado de voces y salida a WAV.
- Integración con ComfyUI y con flujos de lip-sync de Wan 2.2 S2V.
- No se documenta soporte de tool calling, agentes, visión ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Doblaje de contenido audiovisual al dialecto sudanés: las ocho voces de estudio y la salida a 24 kHz permiten doblar series, vídeos cortos y reels con coherencia de acento y género entre personajes.
- Publicidad y locución comercial: la voz `sd_male_1` (broadcast principal) y `sd_female_1` (estudio principal) están pensadas para spots y promociones dirigidas al público sudanés.
- Integración en flujos de creación de vídeo con ComfyUI: el nodo `ComfyUI-Sudan-TTS` genera audio compatible con `SaveAudio`, `VHS_VideoCombine` y lip-sync de Wan 2.2 S2V, permitiendo producir vídeos con personajes hablando en sudanés.
- E-learning y audiolibros en árabe sudanés: el soporte de tashkeel asegura una pronunciación correcta de material formativo dirigido a estudiantes sudaneses.
- Atención al cliente por voz en centros de contacto locales: voces masculinas y femeninas permiten generar avisos y respuestas pregrabadas en dialecto local, más cercanas al usuario que un TTS de árabe estándar.
- Accesibilidad para personas con discapacidad visual: conversión de textos noticias o documentos al dialecto sudanés mediante el CLI `speak_sudan.py` en máquinas sin GPU (CPU) o con Apple Silicon.
- Preservación y documentación lingüística: generación de corpus audibles en dialecto sudanés para investigación o materiales didácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 3,2 GB, lo que da una orientación del orden de peso del modelo, aunque no se detalla el consumo en memoria por cuantización.
- GPU recomendadas: no se especifican modelos concretos; la model card indica compatibilidad con NVIDIA CUDA, Apple Silicon (MPS) y CPU.
- Cabe en GPU de consumo: sí, presumiblemente en tarjetas NVIDIA de gama media-alta con CUDA y en Mac con Apple Silicon, dado el tamaño del repositorio (3,2 GB); no se garantiza en GPUs de gama de entrada.
- Opciones de despliegue: librería `chatterbox-tts` (Python), CLI `speak_sudan.py` y nodo de ComfyUI `ComfyUI-Sudan-TTS`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sudan TTS V1 | TTS (fine-tune de Chatterbox Multilingual) | Árabe sudanés | 8 (4M + 4F) | MIT | Hugging Face (`wondtech/Sudan-TTS-V1`) |
| Chatterbox Multilingual (ResembleAI) | TTS multilingüe base | Multilingüe | Varias (no especificado) | MIT | Hugging Face |
| Otros TTS en árabe sudanés | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al modelo base Chatterbox Multilingual, Sudan TTS V1 aporta voces específicas sudanesas y ajuste al dialecto, a costa de un alcance lingüístico limitado al árabe sudanés. No se han identificado en la información disponible alternativas comparables especializadas en este dialecto.

## Limitaciones y advertencias

- Alcance lingüístico restringido: el modelo está entrenado para árabe sudanés; su rendimiento fuera de ese dialecto no está documentado.
- Datos de entrenamiento limitados (5,6 horas, 2.657 enunciados): existe riesgo de sobreajuste a las voces y estilos del corpus y menor cobertura ante dominios léxicos poco representados.
- No se han publicado benchmarks objetivos (MOS, WER, similitud de hablante), por lo que la calidad debe evaluarse manualmente antes de producción.
- Posible deriva de acento o pronunciación en textos sin diacríticos o con terminología técnica no vista en entrenamiento.
- Licencia MIT heredada de ResembleAI/chatterbox: permite uso comercial, pero se recomienda revisar las obligaciones de atribución del modelo base.
- No se documentan sesgos específicos de género, edad o acento dentro del dialecto sudanés; las únicas voces disponibles son las ocho incluidas.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: no hay validación comunitaria pública todavía.

## Enlaces

- Hugging Face: https://huggingface.co/wondtech/Sudan-TTS-V1
- Muestras de audio: https://huggingface.co/wondtech/Sudan-TTS-V1/resolve/main/samples/demo_sd_male_1.wav y https://huggingface.co/wondtech/Sudan-TTS-V1/resolve/main/samples/demo_sd_female_1.wav
- Web del desarrollador: https://wondtech.com
- Contacto: info@wondtech.com
- Modelo base: ResembleAI/chatterbox (https://huggingface.co/ResembleAI/chatterbox)
- Nodo ComfyUI: `ComfyUI-Sudan-TTS` (no se proporciona URL en la model card)
