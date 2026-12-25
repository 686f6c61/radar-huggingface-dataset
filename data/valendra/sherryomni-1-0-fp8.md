# valendra/sherryomni-1.0-fp8

## Resumen

SherryOmni 1.0 FP8 es un asistente de voz conversacional multilingue desarrollado por Valendra (Jerez de la Frontera, Espana) que combina un codificador acustico con un modelo de lenguaje de 35B de parametros totales y 3B activos, construido sobre Qwen4-35B-A3B. El modelo recibe voz o texto directamente —el audio entra en el LLM a traves de un codificador acustico, sin transcripcion intermedia— y responde tanto en texto como en voz sintetizada, con capacidad de empezar a hablar antes de terminar de generar la respuesta completa. Resuelve el problema de construir asistentes de voz nativos de baja latencia sin encadenar ASR, LLM y TTS como piezas separadas.

Es relevante porque integra en un unico modelo de tipo any-to-any las capacidades de razonamiento nativo (con etiquetas think y niveles `low`, `high`, `xhigh` y `none`), function calling desde voz, conversaciones duplex con deteccion de interrupciones y seis voces sintetizadas. Esta variante FP8 reduce el tamano del snapshot a 70,08 GB y esta pensada para servirse con vLLM-Omni. El contexto de modelo es de 32.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con codificador acustico, modulo de sintesis de voz (SherryTalker) y Code2Wav |
| Parametros totales | 35B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | FP8 (expertos enrutados y tabla n-gram en FP8); SherryTalker y Code2Wav se mantienen en BF16 en el perfil mixto |
| Idiomas soportados | Espanol, ingles, portugues, frances, italiano y aleman (espanol e ingles con mayor cobertura de pruebas de dialogo) |
| Licencia | MIT y Apache 2.0 (campo `license: other`, `license_name: mit-and-apache-2.0`) |
| Formato de pesos | safetensors (snapshot de 70,08 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B-FP8, un transformer de mezcla de expertos con 35B de parametros totales y 3B activos. Sobre ese modelo base, Valendra ha adaptado las proyecciones del lenguaje e integrado un codificador acustico que proyecta el audio directamente al espacio del LLM, mas dos modulos de sintesis: SherryTalker y Code2Wav, que producen audio PCM a 24 kHz mono en 16 bits. La variante FP8 combina las proyecciones adaptadas y los componentes de voz del modelo BF16 con los expertos enrutados y la tabla n-gram en FP8 del modelo base Qwen4, con las actualizaciones acusticas ya fusionadas.

La decodificacion es por etapas (streaming inference) con batching, cacheado y cancelacion gestionados por vLLM-Omni. El razonamiento nativo se separa del habla mediante etiquetas think y puede configurarse en cuatro niveles. El modelo soporta contexto multi-turno de texto y audio. No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento (numero de tokens, composicion, tecnicas de alineacion como RLHF o DPO). Las referencias a papers son los identificadores arXiv 2509.17765 y 2612.40932.

## Capacidades

- **Entrada de voz directa:** comprende audio continuo sin transcripcion intermedia.
- **Salida de texto y voz:** responde en texto y puede emitir sintesis de voz en streaming antes de completar la respuesta.
- **Multilingue:** comprension de voz en espanol, ingles, portugues, frances, italiano y aleman; pruebas de dialogo mas extensas en espanol e ingles.
- **Razonamiento nativo:** niveles `low`, `high`, `xhigh` y `none`, con el razonamiento separado del habla.
- **Function calling:** solicita funciones desde voz o texto; la aplicacion ejecuta la funcion y devuelve el resultado.
- **Conversaciones duplex:** un cliente compatible puede seguir escuchando durante la reproduccion, detectar interrupciones y cancelar una respuesta (el comportamiento duplex depende del client: captura de audio, deteccion de turno y control de reproduccion).
- **Seis voces:** Dave, Alba, Bruno, Clara, Mateo y Piper.
- **Inferencia en streaming:** inferencia por etapas con vLLM-Omni.
- **Historial de conversacion:** contexto multi-turno de texto y audio con ventana de 32K tokens.

## Casos de uso

- **Atencion al cliente automatizada:** el modelo mantiene conversaciones multi-turno con contexto de texto y audio de hasta 32K tokens, responde en voz en el idioma del cliente y puede cancelar una respuesta si el usuario interrumpe, gracias al modo duplex.
- **Asistente de informacion con function calling:** el ejemplo de la model card —pedir el tiempo en Madrid, ejecutar la busqueda externa y leer la respuesta— demuestra el flujo de voz a funcion y vuelta a voz; la pregunta de seguimiento "¿Y en Bilbao?" aprovecha el historial de conversacion.
- **Integracion con API compatible con OpenAI:** el servidor vLLM-Omni expone `/v1` con el cliente `openai`, con `--enable-auto-tool-choice`, parser `qwen3_xml`, `--reasoning-parser qwen3` y formato de contenido `openai`, lo que permite sustituir un asistente de texto por uno de voz en codigo existente.
- **Recepcion telefonica o comunicacion de voz en tiempo real:** la entrada directa de audio y la precuela de sintesis (empezar a hablar mientras se genera el resto) reducen la latencia de respuesta frente a cadenas ASR + LLM + TTS.
- **Accesibilidad y lectura de contenidos:** el modelo puede leer respuestas generadas en voz con seis voces distintas en espanol, ingles, portugues, frances, italiano y aleman, adecuado para interfaces de lectura o asistencia por voz.
- **Razonamiento combinado con voz:** los niveles de razonamiento permiten activar razonamiento profundo (`high`, `xhigh`) antes de responder en voz, util para consultas tecnicas o calculos resueltos por voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El perfil de evaluacion apunta a una GPU RTX PRO 6000 Blackwell de 96 GB, con 32.768 posiciones de contexto y 40 grupos de expertos en GPU.
- La tabla n-gram FP8 ocupa por si sola unos 19,1 GiB en disco, ademas del resto del snapshot FP8 de 70,08 GB.
- Conviene reservar memoria de host adicional para los buffers de ejecucion.
- El perfil mixto mantiene SherryTalker y Code2Wav en BF16.
- Se requiere un driver NVIDIA compatible con CUDA 13.2 para el build de vLLM-Omni indicado (vllm 0.35.0, transformers 5.22.0, Python 3.12).
- Despliegue: vLLM-Omni es la via recomendada para esta variante FP8; Transformers y SGLang-Omni solo se han validado con BF16.
- No se dispone en la informacion proporcionada de datos de latencia ni throughput; tampoco de confirmacion de que el modelo entre en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| SherryOmni 1.0 FP8 | 35B totales / 3B activos | 32K | Audio y texto entrada; texto y voz salida | MIT y Apache 2.0 | Variante FP8, servida con vLLM-Omni |
| SherryOmni 1.0 BF16 | 35B totales / 3B activos | 32K | Audio y texto entrada; texto y voz salida | MIT y Apache 2.0 | Validado tambien con Transformers y SGLang-Omni |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible en la informacion proporcionada | Texto | no disponible en la informacion proporcionada | Modelo base cuantizado en FP8, sin componentes de voz |
| Alternativas conversacionales de voz en FP8 de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El comportamiento duplex requiere captura de audio, deteccion de turno y control de reproduccion en el cliente; es distinto de la Realtime API basada en turnos.
- Es obligatorio mantener `--chat-template-content-format openai`: la deteccion automatica puede reordenar el audio por delante de instrucciones y ejemplos previos.
- La variante FP8 solo esta validada con vLLM-Omni; Transformers y SGLang-Omni solo estan validados con BF16.
- El recuento de parametros del repo no ha sido verificado; los datos de tamano de pesos y VRAM no deben inferirse de el.
- Las pruebas de dialogo se concentran en espanol e ingles; la cobertura en portugues, frances, italiano y aleman es menor.
- La licencia es compuesta (MIT y Apache 2.0) bajo el campo `other`; conviene revisar el archivo LICENSE antes de uso comercial.
- Riesgo de alucinacion y sesgos: no se dispone de informacion sobre evaluaciones de sesgo ni de tasas de alucinacion en la documentacion proporcionada.
- La instalacion requiere un build desarrollo de vLLM-Omni (PR #12975) y un driver compatible con CUDA 13.2; el soporte en versiones estables puede no estar disponible.
- El modelo requiere acceso autenticado (`hf auth login` con una cuenta con acceso) y descargar todos los archivos, incluida la carpeta `speech_tokenizer/`.

## Enlaces

- [Hugging Face: valendra/sherryomni-1.0-fp8](https://huggingface.co/valendra/sherryomni-1.0-fp8)
- [Hugging Face: valendra/sherryomni-1.0 (BF16)](https://huggingface.co/valendra/sherryomni-1.0)
- [Hugging Face: Qwen/Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)
- [Valendra](https://valendra.tech)
- [QDivZero](https://qdiv0.com)
- [vLLM-Omni PR #12975](https://github.com/vllm-project/vllm-omni/pull/12975)
- [Transformers PR #52381](https://github.com/huggingface/transformers/pull/52381)
- [arXiv 2509.17765](https://arxiv.org/abs/2509.17765)
- [arXiv 2612.40932](https://arxiv.org/abs/2612.40932)
