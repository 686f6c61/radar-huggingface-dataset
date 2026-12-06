# openlimi/uzbek-stt-tiny

## Resumen

Tunar STT Tiny es un modelo de reconocimiento automático del habla (ASR) especializado exclusivamente en uzbeko, desarrollado por OpenLimi. Se trata de un fine-tuning del modelo Moonshine Tiny de moonshine-ai, una arquitectura encoder-decoder compacta pensada para inferencia en dispositivos con recursos limitados. Con tan solo 18,8 millones de parámetros, el modelo renuncia deliberadamente a la cobertura multilingüe para concentrar toda su capacidad en una única lengua de bajos recursos.

El modelo aborda un problema concreto: la mayoría de sistemas ASR disponibles para uzbeko dependen de arquitecturas multilingües grandes, innecesariamente costosas cuando la aplicación solo requiere transcripción en uzbeko. Tunar propone la vía opuesta, un modelo especializado y mínimo que pueda ejecutarse en móviles, sistemas embebidos o entornos sin GPU. Emplea un tokenizador BPE propio de 4.096 tokens adaptado al nuevo alfabeto latino uzbeko, con caracteres dedicados para sonidos específicos (ö, ğ, ş, ç).

La relevancia actual del modelo reside en su enfoque hacia el edge computing y el reconocimiento offline en una lengua escasamente representada en la investigación ASR. La versión publicada corresponde al experimento de entrenamiento `v3_1500h`, lo que sugiere un corpus de aproximadamente 1.500 horas de audio uzbeko, aunque el autor no detalla la composición exacta del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine encoder-decoder |
| Parametros totales | 18.835.200 (18,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta ~30 segundos |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | uzbeko (uz) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32) |
| Frecuencia de muestreo | 16.000 Hz, mono |
| Tokenizador | BPE propio, vocabulario de 4.096 tokens |
| Modelo base | moonshine-ai/moonshine-tiny |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Moonshine Tiny, una arquitectura encoder-decoder diseñada específicamente para ASR y optimizada para ser más eficiente que los enfoques tipo Whisper en audio de duración variable. Sobre esa base, OpenLimi realizó un fine-tuning con un pipeline centrado en uzbeko, empleando un corpus a gran escala de audio y transcripciones. El identificador del experimento, `v3_1500h`, apunta a un conjunto de entrenamiento de aproximadamente 1.500 horas, si bien la model card no desglosa la procedencia, la duración media de los segmentos ni las condiciones acústicas del corpus.

La innovación técnica más destacable es la sustitución del tokenizador por uno BPE de 4.096 tokens adaptado al nuevo alfabeto latino uzbeko. Este alfabeto modernizado introduce grafías compactas para sonidos que tradicionalmente se escribían con dígrafos o apóstrofos (oʻ → ö, gʻ → ğ, sh → ş, ch → ç), de modo que el modelo genera directamente la representación nueva y el usuario puede normalizarla al alfabeto tradicional mediante una función de postprocesado incluida en la model card. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Transcripción de voz a texto en uzbeko, con salida en el nuevo alfabeto latino uzbeko.
- Procesamiento de audio mono a 16 kHz con segmentos recomendados de hasta unos 30 segundos.
- Generación directa de caracteres específicos del nuevo alfabeto (ö, ğ, ş, ç) gracias al tokenizador dedicado.
- Conversión del resultado al alfabeto latino uzbeko tradicional mediante postprocesado (función `normalize_uzbek` documentada).
- Inferencia en CPU o GPU, con un consumo de memoria mínimo por el reducido número de parámetros.
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la transcripción.
- No es multilingüe: únicamente reconoce uzbeko.

## Casos de uso

- Aplicaciones móviles de dictado en uzbeko: el modelo cabe holgadamente en la memoria de un teléfono moderno y puede ejecutarse de forma local sin conexión, eliminando costes de API y problemas de privacidad del audio.
- Subtitulado offline de contenido en uzbeko: para vídeos o podcasts de hasta 30 segundos por segmento, se puede trocear el audio y transcribir en local con un consumo de CPU moderado.
- Asistentes de voz embebidos: en dispositivos tipo Raspberry Pi o sistemas domóticos, el modelo puede alimentar comandos de voz en uzbeko sin depender de la nube.
- Servicios de transcripción de bajo coste: para empresas uzbekas que necesitan procesar grandes volúmenes de audio, un modelo de 18,8 M de parámetros permite escalar horizontalmente en CPU con coste por hora muy reducido.
- Digitalización de archivos orales: entrevistas, registros históricos o material etnográfico en uzbeko pueden transcribirse en lotes con un pipeline sencillo basado en `transformers`.
- Investigación en lenguas de bajos recursos: sirve como punto de partida para experimentos de fine-tuning, comparación de arquitecturas compactas o evaluación de ASR especializado frente a modelos multilingües.
- Integración en sistemas de accesibilidad: dictado por voz para personas con movilidad reducida en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (18,8 M de parámetros, ~75 MB de pesos); en la práctica, el modelo completo y el runtime de PyTorch ocupan menos de 2 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para ellas.
- Cabe en cualquier GPU de consumo, incluida una GTX 1650 o una iGPU moderna; también funciona en CPU sin dificultad.
- Opciones de despliegue: `transformers` con `MoonshineForConditionalGeneration` (documentado en la model card); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de audio no son las rutas habituales.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia muy baja en CPU y prácticamente despreciable en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tunar STT Tiny | 18,8 M | ~30 s por segmento | uzbeko | no disponible | Hugging Face |
| moonshine-ai/moonshine-tiny (base) | ~27 M (aprox., no confirmado en la informacion) | audio variable | ingles | no disponible en la informacion | Hugging Face |
| Whisper tiny | 39 M | 30 s | multilingue (99 idiomas) | MIT (segun el proyecto original) | Hugging Face, OpenAI |
| Whisper small | 244 M | 30 s | multilingue | MIT (segun el proyecto original) | Hugging Face, OpenAI |

La comparación directa con Whisper tiny es la más pertinente: Tunar es aproximadamente la mitad de pequeño y está especializado en uzbeko, mientras que Whisper tiny ofrece cobertura multilingüe pero con menor calidad esperada en uzbeko por el reparto de capacidad entre idiomas. No se dispone de métricas de WER comparativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está especificada en la model card, lo que impide confirmar si el uso comercial está permitido; conviene contactar con OpenLimi antes de desplegarlo en producción.
- Es un modelo exclusivamente uzbeko: no transcribe otros idiomas y puede producir salidas degeneradas si se le alimenta audio en otra lengua.
- El rendimiento en condiciones acústicas adversas (ruido de fondo, acentos regionales, audio telefónico) no está documentado y probablemente sea inferior al de modelos multilingües grandes.
- Riesgo de alucinación y de transcripciones inventadas en segmentos con silencio, música o habla solapada, un comportamiento habitual en modelos encoder-decoder pequeños.
- La salida emplea el nuevo alfabeto latino uzbeko, no el tradicional; es necesario aplicar `normalize_uzbek` si se integra con sistemas que esperan la ortografía convencional.
- El límite recomendado de ~30 segundos por segmento implica que audios largos deben trocearse, con el riesgo de cortes en mitad de palabra y pérdida de contexto entre segmentos.
- El modelo base Moonshine Tiny está orientado a inglés; la adaptación al uzbeko puede arrastrar sesgos del corpus original.
- No se documentan sesgos demográficos ni de género específicos, pero al entrenarse con un corpus no descrito, la representatividad de acentos y registros es incierta.
- Con solo 78 descargas y 2 likes en el momento de la consulta, la validación comunitaria es prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openlimi/uzbek-stt-tiny
- Modelo base Moonshine Tiny: https://huggingface.co/moonshine-ai/moonshine-tiny
- Repositorio de Moonshine (proyecto original): https://github.com/moonshine-ai/moonshine
- Documentación de `MoonshineForConditionalGeneration` en transformers: https://huggingface.co/docs/transformers/model_doc/moonshine
- Perfil del autor OpenLimi: https://huggingface.co/openlimi
