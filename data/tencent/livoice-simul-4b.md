# tencent/LIVoice-Simul-4B

## Resumen

LIVoice-Simul-4B es un modelo de traduccion de voz a voz simultanea (streaming speech-to-speech translation) desarrollado por Tencent. Su proposito es traducir audio en tiempo real entre distintos idiomas mientras el hablante sigue hablando, sin esperar a que termine la frase, lo que lo hace adecuado para escenarios de interpretacion en directo como reuniones, videollamadas o retransmisiones.

El modelo se distribuye en Hugging Face con pipeline `audio-to-audio` y combina pesos en formato safetensors y ONNX. Segun los metadatos del Hub, el repositorio ocupa 15,1 GB y el total de parametros de los pesos es de 6.318.465.280 (aproximadamente 6,3 mil millones), aunque el nombre del modelo indica "4B" y los modelos base declarados son Qwen/Qwen3.5-4B, Qwen/Qwen3-0.6B y mistralai/Voxtral-Mini-4B-Realtime-2602, lo que sugiere una arquitectura compuesta por varios modulos.

Su relevancia actual radica en que aborda la traduccion simultanea de voz con latencia baja en cuatro idiomas (chino, ingles, japones y coreano), un caso de uso historicamente dificil por la necesidad de alinear reconocimiento, traduccion y sintesis en flujo continuo. La licencia Apache 2.0 facilita su adopcion comercial, si bien el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo compuesto con base en Qwen/Qwen3.5-4B, Qwen/Qwen3-0.6B y mistralai/Voxtral-Mini-4B-Realtime-2602; pipeline audio-to-audio |
| Parametros totales | 6.318.465.280 (segun metadatos del Hub); el nombre comercial indica 4B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion proporcionada. Los metadatos indican que el modelo se apoya en varios modelos base: Qwen/Qwen3.5-4B, Qwen/Qwen3-0.6B (tambien referenciado en su version cuantizada) y mistralai/Voxtral-Mini-4B-Realtime-2602. Esto es coherente con un sistema de traduccion de voz a voz que integra un modulo de comprension de audio (posiblemente derivado de Voxtral), un modulo de traduccion/razonamiento basado en Qwen y un modulo de sintesis de voz, aunque la asignacion exacta de cada componente no esta documentada en la informacion disponible.

Los tags del repositorio mencionan `streaming_si`, `simultaneous-translation`, `speech-to-speech-translation`, `streaming` y `audio-to-audio`, lo que confirma que el diseno esta orientado a traduccion simultanea en flujo continuo. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion de voz a voz simultanea (streaming) entre chino, ingles, japones y coreano.
- Procesamiento de audio en tiempo real con salida de audio traducido mientras el hablante continua.
- Soporte multilingue limitado a los cuatro idiomas indicados (zh, en, ja, ko).
- Inferencia en modo streaming, adecuada para aplicaciones de baja latencia.
- Distribucion en ONNX, lo que facilita el despliegue en entornos de produccion con runtime ONNX.
- No se documenta soporte de tool calling, function calling, agentes, vision, modo de razonamiento explicito ni otras capacidades adicionales en la informacion disponible.

## Casos de uso

- Interpretacion en videollamadas internacionales: el modelo traduce en tiempo real la voz de los participantes entre chino, ingles, japones y coreano, permitiendo conversaciones multi-participante sin intérprete humano gracias a su modo streaming.
- Subtitulado y doblaje en directo de retransmisiones: puede integrarse en pipelines de emision para generar una pista de audio traducida mientras se produce el evento original, reduciendo la latencia frente a enfoques por turnos completos.
- Atencion al cliente multilingue por voz: un sistema de soporte telefonico puede usar el modelo para traducir la voz del cliente al idioma del agente y viceversa en flujo continuo, con salida de audio natural.
- Reuniones corporativas transnacionales: integrado en herramientas de conferencia, permite que cada asistente escuche la intervencion en su idioma sin necesidad de esperar a la traduccion por frases completas.
- Accesibilidad en contenidos en directo: traduccion simultanea de conferencias, clases o eventos para audiencias que hablan otro idioma, con salida de audio en el idioma destino.
- Investigacion en traduccion simultanea de voz: el modelo sirve como linea base reproducible (licencia Apache 2.0) para experimentos de streaming speech-to-speech translation y evaluacion de latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 15,1 GB, por lo que el almacenamiento necesario para descargar los pesos completos es de al menos 15 GB.
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de aproximadamente 6,3 mil millones de parametros en precision fp16 requiere del orden de 12-13 GB de VRAM solo para pesos, mas memoria para el estado de streaming y los buffers de audio; en cuantizacion de 8 bits rondaria los 7-8 GB y en 4 bits unos 4-5 GB, aunque estos valores son estimaciones y no estan confirmados por la documentacion.
- GPU recomendadas: no disponibles de forma oficial. Por tamano, cabria esperar ejecucion comoda en GPUs de datacenter como A100 o H100 y, con cuantizacion, en GPUs consumer de gama alta como RTX 4090 o RTX 3090.
- No se confirma si cabe en GPUs consumer de gama media; depende de la cuantizacion y del runtime ONNX empleado.
- Opciones de despliegue: el repositorio incluye pesos ONNX, lo que sugiere despliegue mediante ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas oficiales en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Voxtral-Mini-4B-Realtime-2602 (Mistral AI) para la parte de audio en tiempo real y en Qwen3.5-4B / Qwen3-0.6B para la parte de lenguaje, pero no se han publicado metricas comparativas frente a alternativas de traduccion simultanea de voz.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LIVoice-Simul-4B (Tencent) | ~6,3B (metadatos) / 4B nominal | No disponible | zh, en, ja, ko | Apache 2.0 | Traduccion voz a voz streaming; acceso gated |
| Voxtral-Mini-4B-Realtime-2602 (Mistral AI) | 4B | No disponible | No disponible | No disponible | Modelo base de audio en tiempo real |
| Qwen3.5-4B | 4B | No disponible | No disponible | No disponible | Modelo base de lenguaje |

## Limitaciones y advertencias

- Cobertura linguistica limitada a cuatro idiomas (chino, ingles, japones y coreano); no se documenta soporte para otros idiomas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede afectar a la automatizacion de pipelines.
- No se han publicado benchmarks ni evaluaciones de calidad de traduccion, por lo que el rendimiento real en produccion no esta cuantificado.
- Riesgo de alucinacion y errores de traduccion inherente a los sistemas de traduccion automatica, especialmente en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan medidas especificas de mitigacion.
- La diferencia entre el nombre comercial (4B) y el total de parametros de los pesos (aproximadamente 6,3 mil millones) sugiere una arquitectura compuesta; conviene verificar el desglose de componentes antes de planificar el despliegue.
- No se documentan requisitos de hardware oficiales ni latencias medidas, lo que dificulta el dimensionamiento en produccion.
- Aunque la licencia es Apache 2.0, el acceso gated puede imponer condiciones adicionales que deben revisarse antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/LIVoice-Simul-4B
- Paper (referencia arXiv en tags): arXiv:2612.26159
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base mistralai/Voxtral-Mini-4B-Realtime-2602: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Web de Tencent: https://www.tencent.com/
