# unkno394/hydromat-qwen35-9b

## Resumen

Hydromat Qwen3.5-9B es un bundle experimental publicado por el usuario unkno394 que combina el checkpoint completo de Qwen/Qwen3.5-9B en la raiz del repositorio con un adaptador PEFT LoRA (denominado `hydromat-lora-v1`) orientado a la transcripcion de dibujos tecnicos, en particular planos hidraulicos y de ESKD (documentacion de diseno electronico). El pipeline declarado es `image-text-to-text`, por lo que el modelo recibe imagen y texto y genera texto.

El adaptador se entreno con QLoRA sobre 100 ejemplos de DraftForge y modifica unicamente las proyecciones q/v de la self-attention de lenguaje; el encoder visual no se altera. El repositorio ocupa 19.3 GB e incluye la licencia y la model card originales de Qwen. Se trata de un candidato experimental sin evaluacion independiente revisada por terceros, no de un modelo aprobado para produccion.

Su relevancia es acotada: sirve como ejemplo de adaptacion ligera de un modelo multimodal de ~9B para una tarea vertical de lectura de planos, pero las cifras de evaluacion son preliminares y el propio autor advierte de que las lecturas deben verificarse contra el dibujo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-9B; adaptador LoRA sobre proyecciones q/v de self-attention de lenguaje |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir el tamano de pesos a partir de el) |
| Parametros activos | No disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA durante el entrenamiento del adaptador; no se documentan cuantizaciones publicadas para inferencia |
| Idiomas soportados | No disponible |
| Licencia | No disponible para el adaptador; el modelo base se rige por la licencia upstream incluida en el repo |
| Formato de pesos | safetensors (checkpoint Transformers en la raiz) y adaptador PEFT LoRA en `hydromat-lora-v1/` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un modelo multimodal de la familia Qwen3.5 cargado mediante `Qwen3_5ForConditionalGeneration` y `AutoProcessor`. Sobre el se aplica un adaptador PEFT LoRA entrenado con QLoRA que afecta exclusivamente a las proyecciones q y v de la self-attention del modulo de lenguaje. El encoder visual permanece congelado, de modo que la adaptacion no introduce nueva capacidad de percepcion visual sino que reorienta la decodificacion del texto hacia el dominio de dibujos tecnicos.

El conjunto de entrenamiento fue de 100 ejemplos de DraftForge. El directorio del snapshot de entrenamiento se llamo `Qwen3.5-9B-c202236`, pero no se registro la revision completa upstream, por lo que la reproducibilidad exacta del checkpoint de entrenamiento no esta garantizada. No se documentan datos sobre numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline image-text-to-text): transcripcion de anotaciones y simbolos en dibujos tecnicos.
- Lectura de planos hidraulicos y de ESKD, con transcripcion normalizada de textos y simbolos de diametro.
- Conversacion multimodal basica, segun el tag `conversational`.
- Adaptacion especifica de dominio mediante LoRA, cargable y descargable de forma independiente sobre el modelo base.
- No consta soporte documentado de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni capacidades multilingues verificadas.

## Casos de uso

- Digitalizacion de planos hidraulicos: extraer etiquetas, cotas y simbolos de diametro de planos escaneados para poblar bases de datos de mantenimiento; el adaptador esta entrenado especificamente sobre ejemplos de este dominio.
- Revision asistida de documentacion ESKD: transcribir anotaciones de planos de diseno electronico para comprobar consistencia entre documento y pieza; en la evaluacion piloto se obtuvo transcripcion exacta en 9/13 ejemplos (11/13 contando variantes de simbolo de diametro).
- Control de calidad con verificacion humana: usar el modelo como primer paso de extraccion y validar cada lectura contra el dibujo original, dado que el autor advierte de que no es un modelo aprobado para produccion.
- Prototipado de pipelines multimodales: servir de plantilla para adaptar Qwen3.5-9B a otros dominios de dibujo tecnico mediante LoRA sobre q/v, con bajo coste de entrenamiento (100 ejemplos).
- Investigacion sobre adaptacion de dominio en modelos multimodales: comparar el efecto de un LoRA de bajo rango en las proyecciones q/v frente al modelo base en tareas de transcripcion.
- Filtrado de entradas no validas: aunque el adaptador devolvio texto inventado en los tres controles deliberadamente borrosos en lugar de `null`, el caso sirve para disenar y evaluar mecanismos de rechazo en pipelines de lectura documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas cifras son de evaluacion interna del autor:

| Prueba | Resultado |
|---|---|
| DraftForge, transcripcion normalizada exacta | 25/25 |
| ESKD, transcripcion normalizada exacta | 9/13 (11/13 contando variantes de simbolo de diametro) |
| Comprobacion separada de 15 fragmentos con adaptador | 12/15 transcripciones exactas |
| Controles borrosos intencionados (3) | Texto inventado en los 3 casos, en lugar de `null` |

No hay evaluacion independiente revisada por terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parametros del repo no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM. El repo completo ocupa 19.3 GB en disco.
- GPU recomendadas: no disponibles; el ejemplo de carga usa `device_map="auto"`, que reparte el modelo segun la memoria disponible.
- Encaje en GPU de consumo: no confirmado; depende del checkpoint Qwen3.5-9B real y de la cuantizacion aplicada, dato no documentado.
- Opciones de despliegue: carga mediante `transformers` (`Qwen3_5ForConditionalGeneration` y `AutoProcessor`) y `peft` (`PeftModel.from_pretrained` con `subfolder="hydromat-lora-v1"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoria (adaptaciones LoRA de modelos multimodales para lectura de dibujos tecnicos) ni cifras que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo declara candidato experimental, no modelo aprobado para produccion; todas las lecturas deben verificarse contra el dibujo original.
- Alucinacion en entradas degradadas: devolvio texto inventado en los 3 controles borrosos en lugar de `null`, lo que supone un riesgo serio en pipelines automaticos sin verificacion.
- Evaluacion limitada: 100 ejemplos de entrenamiento, conjuntos de prueba pequenos (25, 13 y 15 ejemplos) y sin revision independiente.
- Reproducibilidad incompleta: no se registro la revision completa del checkpoint upstream de entrenamiento.
- Licencia del adaptador no disponible: los terminos de redistribucion especificos del adaptador no quedaron registrados; solo se incluye la licencia upstream del modelo base, por lo que el uso comercial del adaptador debe aclararse antes de desplegarlo.
- Alcance de la adaptacion: solo se modifican las proyecciones q/v de la self-attention de lenguaje; el encoder visual no se adapta, lo que limita la mejora en percepcion visual.
- Contexto, idiomas y cuantizaciones no documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unkno394/hydromat-qwen35-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Informes de evaluacion citados en la model card (rutas del proyecto, sin URL publica): `tools/multimodal/QWEN_PILOT.md` y `tools/multimodal/QWEN_INDEPENDENT_CHECK.md`
