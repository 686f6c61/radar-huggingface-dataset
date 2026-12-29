# zenlm/zen-guard-8b

## Resumen
Zen Guard (Safety Classifier), publicado como `zenlm/zen-guard-8b`, es un clasificador de seguridad de contenido y guardrail de politicas de pesos abiertos, co-desarrollado por Hanzo AI y Zoo Labs Foundation dentro de la suite de especialistas de Zen LM. Aunque el nombre comercial indica "Safety Classifier", el repositorio se presenta con pipeline `text-generation` y arquitectura de tipo causal LM basada en Granite, pensada para moderacion previa y posterior a la generacion.

La ficha tecnica indica 5.779.996.672 parametros en los metadatos del Hub (aproximadamente 5,78 mil millones) y un tamano de repositorio de 11,6 GB en formato safetensors. Se distribuye bajo licencia Apache-2.0, con soporte declarado exclusivamente en ingles, lo que lo orienta a despliegues de moderacion en entornos angloparlantes y a su integracion en pipelines que ya usan `transformers`.

Su relevancia actual radica en la proliferacion de despliegues LLM donde se necesita un filtro dedicado, con pesos auditables, que separe la clase de seguridad del modelo generador principal y pueda ejecutarse como etapa independiente de pre- y post-generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Granite (familia declarada en tags) |
| Parametros totales | 5.779.996.672 (aprox. 5,78 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria `transformers`; repo de 11,6 GB) |

## Arquitectura y entrenamiento
La model card identifica el modelo como parte de la familia Granite, con pipeline de texto y carga mediante `AutoModelForCausalLM` y `AutoTokenizer` de `transformers`. Los metadatos del Hub confirman 5.779.996.672 parametros totales y un repositorio de 11,6 GB, coherente con pesos en safetensors en la precision habitual (bf16/fp16) para un modelo de ese tamano.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones especificas como decodificacion especulativa, atencion lineal o mecanismos hibridos. El modelo se posiciona como clasificador de moderacion con tags de `text-classification`, `safety`, `moderation` y `content-classification`, pero no se describe el esquema exacto de cabecera o prompt de clasificacion en la informacion disponible.

## Capacidades
- Clasificacion de seguridad de contenido y moderacion de politicas, con enfasis declarado en moderacion previa y posterior a la generacion.
- Deteccion de contenido sensible segun categorias de guardrail, dentro del ecosistema Zen Guard (existen variantes Zen Guard, Zen Guard Gen 8B y Zen Guard Stream).
- Generacion de texto mediante la interfaz de causal LM, aunque el proposito principal documentado es la clasificacion y no la generacion abierta.
- Soporte de conversaciones multi-turno en el formato del tokenizador (tag `conversational`), orientado al filtrado de turnos.
- Integracion con librerias estandar de Hugging Face (`transformers`) y compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso
- Moderacion previa de prompts en una API de chat: situar Zen Guard como etapa anterior al LLM principal para filtrar entradas que violen politicas de uso antes de invocar al generador, reduciendo coste de inferencia y exposicion a contenido no permitido.
- Moderacion posterior en pipelines de generacion: clasificar respuestas del modelo principal antes de mostrarlas al usuario, actuando como segunda capa de control junto a reglas heuristicas.
- Guardrail en plataformas UGC (comentarios, foros, reseñas): clasificar textos enviados por usuarios en ingles antes de su publicacion, con un modelo de ~5,8 mil millones de parametros desplegable en infraestructura GPU moderada.
- Filtrado de datasets de entrenamiento: pasar corpus en ingles por Zen Guard para eliminar muestras que vulneren politicas antes de usarlos en fine-tuning de otros modelos.
- Evaluacion de seguridad en red-teaming: etiquetar respuestas generadas por otros LLM durante pruebas adversarias para construir metricas de tasa de contenido nocivo detectado.
- Enrutado de politicas y severidad: usar la salida del clasificador para decidir entre permitir, marcar para revision humana o bloquear, integrándolo en un sistema de triage con colas de moderacion.
- Integracion en gateways compatibles con OpenAI: dado el tag `endpoints_compatible`, servir el modelo como endpoint HTTP detras de un gateway y aplicar la moderacion de forma centralizada a multiples aplicaciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 12-14 GB solo para pesos (~11,6 GB de pesos en disco), mas memoria de activaciones y KV cache segun longitud de secuencia.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 4-5 GB para pesos, si se dispone de build compatible (no documentada en la ficha; habria que generarla con herramientas tipo llama.cpp o AWQ/GPTQ).
- GPUs recomendadas para version completa en bf16: A100 40/80 GB, H100 80 GB, L40S 48 GB, A6000 48 GB.
- GPUs de consumo: en bf16 encaja con holgura en RTX 4090 (24 GB) y RTX 3090 (24 GB); en cuantizacion 4-8 bits podria ejecutarse en GPUs de 8-16 GB, sujeto a validacion.
- Opciones de despliegue: `transformers` es la ruta documentada oficialmente; vLLM, TGI, llama.cpp u Ollama no aparecen documentados en la informacion proporcionada, aunque son compatibles en principio con arquitecturas causales estandar si se dispone de configuracion de tokenizador y plantilla adecuadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen-guard-8b | 5,78 mil millones | No disponible | Moderacion y guardrails en ingles, base Granite | Apache-2.0 | Hugging Face |
| zenlm/zen-guard | No disponible | No disponible | Guardrail Zen LM (variante base) | No disponible | Hugging Face |
| zenlm/zen-guard-gen-8b | No disponible | No disponible | Variante generativa de guardrail | No disponible | Hugging Face |
| zenlm/zen-guard-stream | No disponible | No disponible | Guardrail orientado a streaming | No disponible | Hugging Face |

No se dispone de datos publicos en la informacion proporcionada para comparar Zen Guard 8B con clasificadores de moderacion externos (parametros, contexto, rendimiento o licencia). La comparativa se limita a las variantes de la propia coleccion Zen Guard.

## Limitaciones y advertencias
- El modelo esta declarado solo para ingles; textos en castellano u otros idiomas pueden degradar la precision de la clasificacion.
- No hay benchmarks publicados en la informacion disponible, por lo que no se puede verificar la calidad de deteccion ni la tasa de falsos positivos y negativos frente a alternativas.
- El pipeline declarado es `text-generation` mientras que los tags indican `text-classification`; el desarrollador debe revisar la model card y la configuracion del modelo para confirmar el formato exacto de prompt y salida antes de usar el modelo como clasificador.
- No se documentan sesgos conocidos, pero al ser un clasificador de politicas entrenado probablemente con datos angloparlantes, cabe esperar sesgos culturales y linguisticos en la decision de moderacion.
- Riesgo de alucinacion: al exponerse como modelo generativo, la salida no garantiza etiquetas estructuradas; conviene validar el formato de salida o anadir un parser estricto.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye un fichero `NOTICE` que puede contener condiciones adicionales que deben revisarse.
- No se documenta la longitud maxima de contexto, lo que impide garantizar el comportamiento en secuencias largas; habra que fijar limites conservadores.
- Las etiquetas de razonamiento internas, si existen en el tokenizador o en la plantilla de prompt, no deben exponerse al usuario en produccion; deben gestionarse en la capa de aplicacion.
- El modelo tiene bajo numero de descargas (178) y 0 likes en el momento de la consulta, lo que sugiere adopcion temprana y poca validacion comunitaria.
- La arquitectura base Granite no se acompana de una descripcion detallada de la cabecera de clasificacion, lo que complica su evaluacion precisa en pipelines estrictos de moderacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zenlm/zen-guard-8b
- Web de Zen LM: https://zenlm.io
- Documentacion de Zen LM: https://docs.zenlm.io
- Blog de Zen LM: https://blog.zenlm.io
- Papers de Zen LM: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Coleccion Zen Guard Classifier: https://huggingface.co/collections/zenlm/zen-3-guard-safety-classification
- Coleccion Zen Guard Content Moderation: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Zen Guard (variante base): https://huggingface.co/zenlm/zen-guard
- Zen Guard Gen 8B: https://huggingface.co/zenlm/zen-guard-gen-8b
- Zen Guard Stream: https://huggingface.co/zenlm/zen-guard-stream
