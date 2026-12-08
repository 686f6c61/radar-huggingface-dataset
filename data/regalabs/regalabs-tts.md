# RegaLabs/RegaLabs-TTS

## Resumen

RegaLabs-TTS es una adaptación de texto a voz (TTS) para kurdo central (sorani, código ISO `ckb`) desarrollada por RegaLabs sobre el modelo base FunAudioLLM/Fun-CosyVoice3-0.5B-2512. El modelo parte del motor CosyVoice 3, un sistema TTS de 0,5 mil millones de parámetros, y añade un adaptador LoRA específico para sorani sobre el componente LLM, junto con un checkpoint de flujo acústico reentrenado. El resultado es un sistema capaz de sintetizar voz en sorani con clonación de voz zero-shot a partir de un audio de referencia corto.

La relevancia del modelo radica en la escasez de recursos TTS de calidad para lenguas minoritarias como el sorani. El autor declara un entrenamiento sobre 53 horas de audio en sorani (aproximadamente 35-40 horas de voces masculinas y 13-18 horas de voces femeninas), lo que constituye un volumen considerable para una lengua con poca representación en sistemas comerciales. El modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial con atribución obligatoria, aunque las voces de muestra incluidas tienen restricción no comercial.

El repositorio ocupa 1,4 GB e incluye los pesos del adaptador LoRA, el checkpoint de flujo, scripts de inferencia (`infer.py`), una interfaz Gradio (`app.py`) y un filtro de contenido específico para sorani con verificación de integridad mediante SHA-256. La arquitectura subyacente es la de CosyVoice 3, un pipeline de TTS neuronal que combina un modelo de lenguaje para la generación de tokens acústicos con un modelo de flujo para la síntesis de forma de onda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CosyVoice 3 (LLM + flow matching) con adaptador LoRA para sorani |
| Parametros totales | 0,5 mil millones (modelo base Fun-CosyVoice3-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kurdo central / sorani (ckb) |
| Licencia | Apache 2.0 (checkpoint y codigo); voces de muestra solo uso no comercial |
| Formato de pesos | PyTorch (`.pt`): checkpoint de flujo y adaptador LoRA |

## Arquitectura y entrenamiento

El modelo se construye sobre CosyVoice 3, un sistema TTS neuronal que combina un componente de modelo de lenguaje encargado de generar tokens acústicos a partir del texto y un modelo de flujo (flow matching) que transforma esos tokens en forma de onda. La adaptación de RegaLabs consiste en un adaptador LoRA sobre el LLM (`cosyvoice3_sorani_lora_refined_best.pt`) y un checkpoint de flujo reentrenado (`cosyvoice3_sorani_flow_best_step2300.pt`, en el paso 2300), acompañado de su configuración YAML correspondiente. No se detalla en la información disponible si se aplicaron técnicas de RLHF o DPO, ni la composición exacta del dataset más allá del volumen de horas y el desglose por género de los hablantes.

El entrenamiento se realizó sobre 53 horas de audio en sorani de alta calidad, con un desequilibrio notable entre voces masculinas (35-40 horas) y femeninas (13-18 horas). Ese desequilibrio se refleja en las capacidades declaradas: la clonación de voces masculinas se describe como evaluada y funcional, mientras que la clonación zero-shot de voces femeninas no ha sido evaluada. El modelo incluye un filtro de contenido fail-closed (`sorani/censor.py`) que sustituye obscenidades sexuales por puntos suspensivos antes de la síntesis; la lista de términos está firmada con SHA-256 y el checkpoint de flujo debe coincidir con el hash oficial, de modo que la síntesis se niega a ejecutarse si alguno de los dos se modifica. El propio autor reconoce que esta protección opera en la capa de texto y puede ser eludida por un atacante con acceso completo al código.

## Capacidades

- Síntesis de voz en kurdo central (sorani) a partir de texto escrito en alfabeto árabe.
- Clonación de voz zero-shot mediante un audio de referencia y su transcripción (`--prompt-wav` y `--prompt-text`).
- Clonación de voces masculinas evaluada y descrita como de alta similitud, prosodia y tono natural.
- Clonación de voces femeninas no evaluada (zero-shot femenino sin validar).
- Interfaz web Gradio incluida (`app.py`) para demostración interactiva.
- Filtro de contenido integrado para obscenidades sexuales en sorani, con verificación de integridad criptográfica.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá del prompt de referencia.

## Casos de uso

- Accesibilidad para hablantes de sorani: conversión de texto escrito a voz para lectores de pantalla y sistemas de asistencia, aprovechando que el modelo cubre una lengua con escasa oferta TTS.
- Locución de contenidos periodísticos o educativos en sorani: generación de audio a partir de artículos o materiales didácticos, con la posibilidad de fijar una voz de referencia autorizada para mantener consistencia entre episodios.
- Audiolibros y narración: el modelo permite clonar una voz concreta (con consentimiento) y narrar textos largos en sorani, si bien la longitud de contexto no está documentada y conviene trocear el texto.
- Doblaje y localización de vídeos: síntesis de pistas de voz en sorani para contenidos subtitulados, usando una voz de referencia del propio elenco autorizado.
- Sistemas de respuesta por voz para servicios públicos en región kurda: integración del modelo en un pipeline de atención telefónica o IVR que genere respuestas habladas en sorani.
- Preservación lingüística y documentación: generación de muestras de audio controladas para materiales de aprendizaje del sorani o para comparar variantes de pronunciación.
- Investigación en TTS para lenguas de bajos recursos: el modelo sirve como punto de partida (fine-tuning adicional) para otras variedades kurdas o lenguas próximas, dado que el adaptador LoRA y el checkpoint de flujo son reutilizables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS, similitud de hablante (SECS) ni tasas de error, y solo describe cualitativamente el rendimiento en clonación de voces masculinas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,5 mil millones de parámetros en el modelo base, la inferencia en FP32 requiere del orden de 2 GB solo para pesos, más el coste del modelo de flujo y del vocoder. En FP16 el peso del LLM ronda 1 GB, pero el total del pipeline (LLM + flujo + vocoder) puede situarse en varios GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU consumer con 8-12 GB de VRAM debería ser suficiente; una RTX 4090 o A100 no son necesarias pero reducirían la latencia.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 0,5 B del modelo base, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: el repositorio proporciona `infer.py` (script de inferencia) y `app.py` (interfaz Gradio). La librería declarada es `cosyvoice`, y la instalación se realiza vía `pip install git+https://github.com/RegaLabs/RegaLabs-TTS.git` sobre el motor CosyVoice clonado recursivamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegaLabs-TTS | 0,5 B (base) + LoRA | no disponible | sorani (ckb) | Apache 2.0 (muestras no comercial) | Hugging Face + GitHub |
| Fun-CosyVoice3-0.5B-2512 | 0,5 B | no disponible | multilingüe (modelo base) | no disponible en la informacion | Hugging Face (FunAudioLLM) |
| Otros TTS para sorani | no disponible | no disponible | sorani | no disponible | no disponible |

La comparación directa con alternativas específicas para sorani no está disponible en la información proporcionada. El modelo base Fun-CosyVoice3-0.5B-2512 es el referente inmediato: RegaLabs-TTS añade la especialización en sorani y el filtro de contenido, a costa de perder la cobertura multilingüe del original.

## Limitaciones y advertencias

- Desequilibrio de género en el entrenamiento: 35-40 horas masculinas frente a 13-18 femeninas, y la clonación femenina zero-shot no ha sido evaluada, por lo que su calidad es incierta.
- El filtro de contenido solo cubre obscenidades sexuales en sorani y opera en la capa de texto; el autor admite que puede eludirse con acceso completo al código. No protege frente a otros usos indebidos.
- Riesgo de clonación de voz no consentida: el sistema clona cualquier voz de referencia que se le proporcione. El autor prohíbe expresamente la clonación sin consentimiento y el uso para suplantación, fraude, deepfakes, difamación o acoso.
- El audio generado debe tratarse siempre como sintético; no debe usarse como evidencia de las palabras de una persona real.
- Licencia dual: el checkpoint y el código son Apache 2.0 con atribución obligatoria a RegaLabs, pero las voces de muestra y los audios de demostración son solo para uso no comercial y no pueden redistribuirse con fines comerciales.
- Cobertura limitada a un único idioma (sorani); no se documentan capacidades multilingües en esta adaptación.
- No se documentan la longitud de contexto, los tipos de cuantización ni métricas objetivas de calidad, lo que dificulta la planificación de producción.
- Riesgo de alucinación acústica y de pronunciación incorrecta en textos con préstamos, nombres propios o diacríticos poco representados en el corpus de entrenamiento; no hay datos publicados al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RegaLabs/RegaLabs-TTS
- Repositorio GitHub: https://github.com/RegaLabs/RegaLabs-TTS
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Repositorio del motor CosyVoice: https://github.com/FunAudioLLM/CosyVoice
- DOI: https://doi.org/10.57967/hf/12310
- ORCID del autor: https://orcid.org/0009-0002-3878-9249
- Muestra de audio: https://huggingface.co/RegaLabs/RegaLabs-TTS/resolve/main/samples/aran_en021.wav
