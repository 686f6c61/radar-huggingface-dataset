# ozankaraali/qitv-asr-tr-moonshine-mid

## Resumen

QiTV ASR Turkish Moonshine Medium es un modelo de reconocimiento automatico del habla (ASR) especializado en turco, con capacidad secundaria de transcripcion en ingles, desarrollado por ozankaraali como parte del proyecto QiTV de subtitulado en directo. Se construye sobre moonshine-ai/moonshine-streaming-medium mediante entrenamiento adicional sobre aproximadamente 7.700 horas de habla turca, mayoritariamente conversacional, y esta optimizado para dialogos de television, series y letras cantadas. Su proposito es ofrecer subtitulado offline en CPU, sin enviar audio a servicios externos y sin coste por minuto.

El modelo cuenta con 237.552.512 parametros segun los pesos en safetensors (el autor cifra en 238M contando todos los tensores y en 266M el modelo base, cuya vocabulario es mayor). La arquitectura es Moonshine Streaming, un transformer de tipo encoder-decoder orientado a ASR en streaming, distribuido tanto en formato PyTorch (safetensors, fp32) como en ONNX cuantizado a int8 para su uso con sherpa-onnx. Soporta turco e ingles y se publica bajo licencia CC BY 4.0, lo que permite uso comercial con atribucion.

Su relevancia actual radica en que cubre un nicho poco atendido: ASR turco de calidad en dialogo televisivo con ejecucion local en CPU. Frente a otros modelos abiertos turcos comparados por el autor (mihu-v2, zipformer-asr-turkish-v1, ufakzeka-kulak y balbal-v2), obtiene una tasa de error de palabra del 11,9 % en su conjunto de prueba Drama A, frente al 19,2 %-26,2 % de los alternativos, aunque reconoce que en habla leida y noticias otros modelos son mas precisos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine Streaming (transformer encoder-decoder para ASR en streaming) |
| Parametros totales | 237.552.512 (238M contando todos los tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta ~25 segundos (recomendado); no se especifica ventana en tokens |
| Tipos de cuantizacion | int8 (ONNX, con escalas SmoothQuant); fp32 en safetensors |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (fp32), ONNX (int8), SentencePiece (`tr.model`) |

## Arquitectura y entrenamiento

El modelo parte de moonshine-ai/moonshine-streaming-medium, un transformer encoder-decoder disenado para reconocimiento de voz en streaming, y se afina sobre aproximadamente 7.700 horas de habla turca, en su mayoria conversacional. El vocabulario es un SentencePiece de 10.623 piezas que cubre turco e ingles, mas pequeno que el del modelo base (de ahi la diferencia de parametros totales entre ambos: 238M frente a 266M). No se detalla en la informacion disponible el uso de RLHF, DPO ni la composicion exacta del dataset de entrenamiento.

La innovacion tecnica mas destacable es la cuantizacion int8 con escalas SmoothQuant aplicada a los ficheros ONNX: antes de cuantizar, las escalas de entrada de cada capa se desplazan al layer norm previo, de modo que los pesos de 8 bits quedan mas cerca del modelo en precision completa. Los pesos de 8 bits se almacenan sin signo, lo que permite que procesadores sin VNNI (incluidos portatiles x86 antiguos) los lean de forma exacta. El modelo incluye ademas un modelo de lenguaje LSTM int8 (`lm/lm.int8.onnx`, 56 MB) sobre las mismas 10.623 piezas para busqueda por haces. El autor advierte que en segmentos de audio muy largos la decodificacion simple puede empezar a repetirse, por lo que recomienda cortar en pausas con un detector de actividad de voz.

## Capacidades

- Transcripcion de voz a texto en turco, con salida en ingles como capacidad secundaria en el mismo modelo.
- Texto con mayusculas y puntuacion, listo para subtitulos.
- Numeros escritos en palabras ("on yedi" en lugar de "17"); el proyecto incluye scripts para convertirlos a digitos en la visualizacion.
- Reconocimiento de dialogos de television, series y letras cantadas con mayor precision que los modelos abiertos turcos comparados por el autor.
- Ejecucion offline en CPU con los ficheros ONNX int8, sin enviar audio fuera del dispositivo.
- Compatibilidad con sherpa-onnx (via `OfflineRecognizer.from_moonshine_v2`) y con Transformers (`MoonshineStreamingForConditionalGeneration`).
- Soporte de busqueda por haces mediante el modelo de lenguaje LSTM incluido.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Subtitulado en directo de television y series turcas: el modelo esta entrenado especificamente para dialogo televisivo y obtiene un 11,9 % de WER en Drama A, por lo que es adecuado para generar subtitulos automaticos en emisiones de ficcion y entretenimiento.
- Accesibilidad para personas sordas o con discapacidad auditiva: al ejecutarse offline en CPU con los ficheros int8, permite integrar subtitulos en aplicaciones de escritorio sin depender de servicios en la nube ni de conexion a internet.
- Aplicaciones de escritorio y moviles con privacidad estricta: el audio no sale del dispositivo, lo que encaja en escenarios donde no se permite enviar voz a terceros (sanidad, entornos corporativos, uso domestico).
- Transcripcion de contenido musical y letras cantadas: el autor senala que lidera a los modelos comparados tambien en letras cantadas, util para karaoke, catalogacion musical o subtitulado de videoclips.
- Herramientas de aprendizaje de turco: la salida con mayusculas, puntuacion y numeros en palabras facilita la lectura y el estudio para estudiantes, con la posibilidad de convertir cifras a digitos mediante los scripts del proyecto.
- Pipelines de investigacion en ASR turco: los pesos, los ficheros ONNX y los scripts de entrenamiento y evaluacion son publicos, lo que permite afinar el modelo con datos propios o reducirlo para desplegarlo en dispositivos con pocos recursos.
- Prototipado rapido con sherpa-onnx o Transformers: el modelo se integra con unas pocas lineas en ambas librerias, adecuado para validar ideas de transcripcion antes de invertir en infraestructura.

## Benchmarks y rendimiento

El autor publica un resultado de WER en su conjunto de prueba Drama A (dialogo de television turca):

| Modelo | WER en Drama A |
|---|---|
| qitv-asr-tr-moonshine-mid | 11,9 % |
| mihu-v2 | 19,2 %-26,2 % (rango de los cuatro modelos comparados) |
| zipformer-asr-turkish-v1 | 19,2 %-26,2 % (rango de los cuatro modelos comparados) |
| ufakzeka-kulak | 19,2 %-26,2 % (rango de los cuatro modelos comparados) |
| balbal-v2 | 19,2 %-26,2 % (rango de los cuatro modelos comparados) |

El autor indica que en habla leida y noticias varios modelos abiertos turcos son mas precisos y que mihu-v2 es el mas exacto en ese dominio, pero no se proporcionan cifras concretas para esos escenarios. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con los ficheros ONNX int8 (142 MB encoder + 136 MB decoder) el modelo esta pensado para ejecutarse en CPU, no en GPU.
- GPU recomendadas: no se especifican; el diseno prioriza CPU. Para uso con Transformers en fp32 (951 MB de checkpoint) seria necesaria una GPU con al menos unos pocos GB de VRAM, pero no hay datos publicados.
- Cabe en CPU convencional: es el escenario principal, incluidos portatiles x86 sin VNNI, gracias al almacenamiento sin signo de los pesos int8.
- Opciones de despliegue: sherpa-onnx 2.0.1 (via `OfflineRecognizer.from_moonshine_v2`), Transformers 5.22.1 (`MoonshineStreamingForConditionalGeneration`), y el modelo de lenguaje LSTM int8 para busqueda por haces.
- Latencia y throughput: no disponibles; el autor solo indica que el modelo esta disenado para subtitulado en directo y ejecucion offline en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Drama A | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qitv-asr-tr-moonshine-mid | 238M | segmentos de ~25 s | 11,9 % | CC BY 4.0 | Hugging Face, ONNX + safetensors |
| mihu-v2 (mihuai/turkish-stt-66m-v2) | no disponible (nombre sugiere 66M) | no disponible | 19,2 %-26,2 % (rango comparado) | no disponible | Hugging Face |
| zipformer-asr-turkish-v1 | no disponible | no disponible | 19,2 %-26,2 % (rango comparado) | no disponible | no disponible |
| ufakzeka-kulak | no disponible | no disponible | 19,2 %-26,2 % (rango comparado) | no disponible | no disponible |
| balbal-v2 | no disponible | no disponible | 19,2 %-26,2 % (rango comparado) | no disponible | no disponible |

El autor senala que mihu-v2 es el mas preciso en habla leida y noticias, por lo que la eleccion depende del dominio: dialogo televisivo frente a lectura o informativos. Los datos de parametros, contexto y licencia de los modelos comparados no se detallan en la informacion disponible.

## Limitaciones y advertencias

- En habla leida y noticias, varios modelos abiertos turcos superan a este modelo en precision; mihu-v2 es el mas exacto en ese dominio segun el autor.
- En segmentos de audio muy largos (mas alla de unos 25 segundos) la decodificacion simple puede empezar a repetirse; se recomienda cortar en pausas con un detector de actividad de voz.
- El modelo esta orientado a turco con ingles como capacidad secundaria; no se documenta cobertura de otros idiomas.
- Los numeros se emiten en palabras, no en digitos; para mostrarlos como cifras hay que aplicar los scripts de conversion del proyecto.
- El vocabulario incluye tacos tal como se dicen, lo que puede requerir filtrado en aplicaciones familiares o infantiles.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es necesario cumplir la condicion de credito.
- No se documentan sesgos especificos, tasas de alucinacion ni evaluaciones fuera de los conjuntos del autor; los resultados de WER proceden de pruebas propias del desarrollador.
- El modelo se publico en noviembre de 2026 y cuenta con 150 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es aun limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ozankaraali/qitv-asr-tr-moonshine-mid
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-medium
- Repositorio del proyecto QiTV: https://github.com/ozankaraali/QiTV
- Scripts de entrenamiento y evaluacion: https://github.com/ozankaraali/qitv-asr
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo hermano pequeno: https://huggingface.co/ozankaraali/qitv-asr-tr-moonshine-small
- Modelo hermano FastConformer: https://huggingface.co/ozankaraali/qitv-asr-tr-conformer
- Modelo comparado mihu-v2: https://huggingface.co/mihuai/turkish-stt-66m-v2
- Revision anterior de los ficheros ONNX: https://huggingface.co/ozankaraali/qitv-asr-tr-moonshine-mid/tree/d81f33cbdc992b78b7dd9e4a949f2862bd47f62c/onnx
