# openlimi/Tunar-stt-tiny

## Resumen

Tunar STT Tiny es un modelo de reconocimiento automatico del habla (ASR) especializado exclusivamente en uzbeko, desarrollado por OpenLimi. Se trata de un fine-tuning del modelo Moonshine Tiny de moonshine-ai, una arquitectura encoder-decoder compacta disenada originalmente para transcripcion de voz eficiente. Con solo 18,8 millones de parametros, el modelo busca reducir drasticamente el coste computacional de la transcripcion en uzbeko, un idioma historicamente infrarepresentado en la investigacion ASR.

A diferencia de los sistemas multilingues de gran tamano, Tunar apuesta por la especializacion: un unico idioma, un tokenizer BPE personalizado de 4.096 tokens adaptado al nuevo alfabeto latino uzbeko y un corpus de entrenamiento a gran escala de habla uzbeka (experimento `v3_1500h`). El modelo procesa audio mono a 16 kHz y esta pensado para segmentos de hasta unos 30 segundos.

Su relevancia actual radica en la viabilidad de desplegar ASR uzbeko en dispositivos con recursos limitados: moviles, sistemas embebidos, asistentes de voz offline y entornos edge. El repo ocupa apenas 0,1 GB en safetensors FP32, lo que facilita su distribucion e integracion en pipelines locales sin dependencia de infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine encoder-decoder |
| Parametros totales | 18.835.200 (18,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio recomendados de hasta ~30 s) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; cuantizacion no documentada) |
| Idiomas soportados | uzbeko (`uz`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

Tunar STT Tiny emplea la arquitectura Moonshine encoder-decoder, heredada del modelo base Moonshine Tiny. Se trata de un transformer compacto para ASR que procesa audio mono a 16.000 Hz y genera transcripciones mediante decodificacion autoregresiva. El modelo incorpora un tokenizer BPE personalizado de 4.096 tokens, adaptado especificamente al nuevo alfabeto latino uzbeko, con caracteres dedicados para sonidos propios del idioma (por ejemplo, `ö`, `ğ`, `ş`, `ç` en lugar de las grafias tradicionales `o'`, `g'`, `sh`, `ch`).

El entrenamiento consistio en un fine-tuning sobre el modelo base Moonshine Tiny utilizando un corpus a gran escala de habla uzbeka con sus transcripciones correspondientes. El autor asocia la ejecucion al experimento `v3_1500h`, lo que sugiere un volumen de datos del orden de 1.500 horas de audio, aunque la model card no detalla la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). No se documentan innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en uzbeko, unico idioma soportado.
- Procesamiento de audio mono a 16 kHz con segmentos recomendados de hasta ~30 segundos.
- Generacion de texto en el nuevo alfabeto latino uzbeko, con caracteres dedicados (`ö`, `ğ`, `ş`, `ç`).
- Conversion del output al alfabeto latino uzbeko estandar mediante funcion de normalizacion proporcionada por el autor.
- Inferencia local eficiente gracias a su reducido numero de parametros (18,8 M).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio adicional ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion offline en moviles: el modelo cabe en dispositivos moviles y puede ejecutar ASR uzbeko sin conexion, gracias a sus 18,8 M de parametros y pesos de ~75 MB en FP32.
- Asistentes de voz embebidos: integracion en dispositivos IoT o sistemas empotrados que requieran reconocimiento de comandos en uzbeko con latencia baja y sin GPU dedicada.
- Servicios de transcripcion de reuniones y entrevistas: procesamiento por segmentos de hasta 30 segundos con remuestreo a 16 kHz, adecuado para pipelines batch de transcripcion en uzbeko.
- Subtitulado automatico de contenido audiovisual uzbeko: generacion de subtitulos en el nuevo alfabeto latino uzbeko con posterior normalizacion al alfabeto estandar.
- Aplicaciones de accesibilidad: dictado por voz para usuarios uzbekoparlantes en entornos con recursos computacionales limitados.
- Procesamiento en el edge con privacidad de datos: al ejecutarse localmente, evita enviar audio a servicios cloud, relevante en entornos sanitarios, legales o administrativos.
- Investigacion en lenguas de bajos recursos: punto de partida para experimentos de ASR en uzbeko y comparativas de eficiencia frente a modelos multilingues de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (18,8 M de parametros, ~75 MB de pesos); el consumo real dependera del framework y del tamano del audio de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100 ni H100. Funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, e incluso en Raspberry Pi y dispositivos moviles.
- Opciones de despliegue: transformers (libreria nativa, con `MoonshineForConditionalGeneration`), y potencialmente otros runtimes compatibles con safetensors. No se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tunar STT Tiny | 18,8 M | ~30 s por segmento | uzbeko | no disponible | Hugging Face |
| Moonshine Tiny (base) | ~27 M (referencia publica) | segmentos cortos | ingles principalmente | licencia Moonshine (no verificada aqui) | Hugging Face |
| Whisper tiny | ~39 M | 30 s | multilingue (99 idiomas) | MIT | Hugging Face, OpenAI |
| Whisper small | ~244 M | 30 s | multilingue | MIT | Hugging Face, OpenAI |

La comparativa se limita a modelos de la misma categoria (ASR compacto). Tunar ofrece el menor numero de parametros de la tabla a costa de especializarse en un unico idioma. Whisper tiny y small cubren uzbeko como parte de su entrenamiento multilingue, pero con mayor coste computacional. No se dispone de datos de benchmarks comparativos publicados para Tunar que permitan evaluar la calidad relativa frente a estas alternativas.

## Limitaciones y advertencias

- Modelo mono-idioma: solo transcribe uzbeko; el rendimiento en otros idiomas sera deficiente o nulo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o consultar el repo antes de usarlo en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (WER) frente a alternativas como Whisper, lo que dificulta evaluar su idoneidad en produccion.
- Riesgo de alucinacion: como todo modelo generativo ASR, puede producir transcripciones plausibles pero incorrectas, especialmente con audio ruidoso o acentos no representados en el corpus de entrenamiento.
- Limitacion de segmento: disenado para audios de hasta ~30 segundos; audios mas largos requieren troceado manual.
- Salida en el nuevo alfabeto latino uzbeko: requiere postprocesado (funcion `normalize_uzbek`) para convertir al alfabeto estandar, lo que anade un paso en el pipeline.
- Corpus de entrenamiento no detallado: se desconoce la composicion del dataset (dominios, hablantes, calidad), lo que limita el analisis de sesgos y cobertura.
- Pesos en FP32: no se ofrecen versiones cuantizadas oficiales; habria que generarlas manualmente si se busca reducir aun mas el footprint.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran integracion con herramientas externas desde el propio modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openlimi/Tunar-stt-tiny
- Modelo base Moonshine Tiny: https://huggingface.co/moonshine-ai/moonshine-tiny
- Repositorio Moonshine (referencia de arquitectura): no disponible en la informacion proporcionada
- Paper de Moonshine: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
