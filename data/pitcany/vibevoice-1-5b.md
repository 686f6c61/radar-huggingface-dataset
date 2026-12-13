# pitcany/VibeVoice-1.5B

## Resumen

VibeVoice-1.5B es un modelo de texto a voz (TTS) orientado a la generacion de audio conversacional expresivo y de larga duracion, como podcasts o dialogos con multiples hablantes. Lo desarrolla Microsoft Research y esta publicado bajo licencia MIT; el repositorio de Hugging Face que nos ocupa (pitcany/VibeVoice-1.5B) es una redistribucion del modelo original. El modelo resuelve tres problemas clasicos de los sistemas TTS: la escalabilidad a secuencias muy largas, la consistencia de la identidad de cada hablante y el turn-taking natural entre interlocutores.

La arquitectura combina un LLM base (Qwen2.5-1.5B) que interpreta el contexto textual y el flujo del dialogo, con dos tokenizadores de voz continuos (acustico y semantico) que operan a una tasa de trama ultra baja de 7,5 Hz, y una cabeza de difusion que genera el detalle acustico de alta fidelidad. Esta combinacion permite sintetizar hasta 90 minutos de audio con hasta 4 hablantes distintos, superando el limite tipico de 1-2 hablantes de modelos anteriores.

El modelo es relevante ahora porque demuestra que un LLM de tamano moderado puede orquestar generacion de audio de largo alcance con calidad competitiva, abriendo la puerta a pipelines de podcasting automatizado y narracion multi-voz en codigo abierto. Su contexto de entrenamiento alcanza los 65.536 tokens y los pesos suman unos 2.700 millones de parametros en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Qwen2.5-1.5B) + tokenizadores acustico y semantico (sigma-VAE) + cabeza de difusion DDPM |
| Parametros totales | 2.704.021.985 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (entrenado con curriculum hasta 64K) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El nucleo del modelo es un LLM transformer, Qwen2.5-1.5B, que procesa el texto de entrada y modela el flujo del dialogo. Sobre sus estados ocultos se condiciona una cabeza de difusion ligera (4 capas, aproximadamente 123M de parametros) que predice caracteristicas acusticas mediante un proceso DDPM, con Classifier-Free Guidance (CFG) y DPM-Solver en inferencia. La representacion del audio corre a cargo de dos tokenizadores: un tokenizador acustico basado en una variante sigma-VAE (propuesta en LatentLM) con estructura encoder-decoder simetrica de 7 etapas de bloques transformer modificados y un downsample de 3200x desde 24 kHz, con unos 340M de parametros por componente; y un tokenizador semantico cuyo encoder replica esa arquitectura sin los componentes VAE y se entrena con una tarea proxy de ASR. Ambos operan a 7,5 Hz.

El entrenamiento se divide en dos fases: primero se preentrenan por separado los tokenizadores acustico y semantico, y despues se congelan mientras se entrenan unicamente el LLM y la cabeza de difusion, aplicando un curriculum de longitud de secuencia (4K, 16K, 32K, 64K). La innovacion principal es la tasa de trama ultra baja de 7,5 Hz, que reduce drasticamente el coste computacional de secuencias largas sin sacrificar fidelidad, junto con el esquema de next-token diffusion que separa la comprension semantica (LLM) de la sintesis acustica (difusion).

## Capacidades

- Sintesis de voz expresiva de larga duracion: hasta 90 minutos de audio continuo con contexto de 64K tokens.
- Generacion multi-hablante: hasta 4 voces distintas con consistencia de identidad a lo largo de la conversacion.
- Turn-taking natural en dialogos, adecuado para formatos tipo podcast o entrevista.
- Generacion de audio conversacional a partir de transcripciones de texto con marcas de hablante.
- Idiomas: ingles y chino exclusivamente.
- No soporta tool calling ni function calling (es un modelo TTS, no un LLM de proposito general).
- No soporta agentes ni razonamiento multi-paso mas alla del modelado del flujo del dialogo.
- No genera audio no vocal: sin musica, ambiente ni efectos Foley.
- No modela solapamiento de habla (overlapping speech).

## Casos de uso

- Produccion de podcasts automatizados: a partir de un guion con marcas de hablante, el modelo genera episodios completos de hasta 90 minutos con 4 voces consistentes, lo que permite crear contenido conversacional sin grabacion humana.
- Audiolibros y narracion multi-voz: para obras con varios personajes, se asigna una voz distinta a cada uno y se mantiene la consistencia a lo largo de capitulos largos gracias al contexto de 64K tokens.
- Prototipado de asistentes conversacionales: generar muestras de dialogo realistas para evaluar disenos de interaccion o entrenar sistemas de deteccion de turnos.
- Investigacion en sintesis de voz: el modelo sirve como banco de pruebas para estudiar tokenizadores de baja tasa de trama, difusion condicionada por LLM y consistencia de hablante en secuencias largas.
- Localizacion de contenido en ingles y chino: doblaje o versionado de guiones para audiencias en esos dos idiomas con voces sinteticas.
- Generacion de material de accesibilidad: convertir documentos largos en audio narrado con varios locutores para lectura asistida.
- Creacion de demos y contenido educativo: producir explicaciones dialogadas entre dos o mas voces sinteticas para cursos o tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan unos 5,4 GB en precision de entrenamiento; en fp16 se situarian en torno a 5,4 GB, y en cuantizaciones de 8 bits o 4 bits (si estuvieran disponibles) bajararian aproximadamente a 2,7 GB y 1,4 GB respectivamente, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: una GPU con 8-16 GB de VRAM (RTX 4070/4080/4090, A10, L4) deberia bastar para inferencia en fp16; para lotes grandes o generacion de 90 minutos conviene una A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 de 12 GB o superiores en fp16, y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Duracion max. | Hablantes | Idiomas | Licencia |
|---|---|---|---|---|---|---|
| VibeVoice-1.5B | ~2,7B | 64K | ~90 min | hasta 4 | en, zh | MIT |
| VibeVoice-Large | no disponible | 32K | ~45 min | no disponible | en, zh | MIT (deshabilitado) |
| VibeVoice-0.5B-Streaming | no disponible | no disponible | no disponible | no disponible | en, zh | MIT |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y caracteristicas declaradas.

## Limitaciones y advertencias

- Solo entrenado en ingles y chino; salidas en otros idiomas pueden ser ininteligibles u ofensivas.
- Hereda sesgos, errores y omisiones del modelo base Qwen2.5-1.5B.
- Riesgo alto de deepfakes y desinformacion: la calidad de la voz sintetica permite suplantacion si no se aplican controles.
- No genera audio no vocal (musica, ambiente, efectos) ni modela solapamiento de habla.
- La model card indica que el uso previsto es exclusivamente de investigacion y que no se recomienda su uso comercial o en produccion real, pese a la licencia MIT; conviene revisar esta tension antes de desplegarlo.
- Prohibido el uso para suplantacion de voz sin consentimiento explicito, desinformacion, conversion de voz en tiempo real o generacion de transcripciones.
- El repositorio es una redistribucion de terceros (pitcany) con 0 descargas y 0 likes; conviene verificar la integridad de los pesos frente al repositorio oficial de Microsoft.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia de alto rendimiento, lo que limita el despliegue en produccion.

## Enlaces

- Hugging Face (redistribucion): https://huggingface.co/pitcany/VibeVoice-1.5B
- Informe tecnico: https://arxiv.org/abs/2508.19205
- Paper LatentLM (sigma-VAE): https://arxiv.org/pdf/2412.08635
- Pagina del proyecto: https://microsoft.github.io/VibeVoice
- Codigo: https://github.com/microsoft/VibeVoice
- Modelo base LLM: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Modelo streaming oficial: https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B
