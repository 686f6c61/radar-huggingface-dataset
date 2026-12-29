# ReadyArt/Dark-Craving-30B-v3.0

## Resumen

Dark-Craving-30B-v3.0 es un ajuste fino (finetune) de 29.776.626.688 parametros (unos 29,8 mil millones) sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario ReadyArt en Hugging Face. Se trata de un modelo de generacion de texto orientado a conversacion, roleplay y contenido para adultos (etiquetado como NSFW, explicit y ERP en el Hub), con licencia Apache 2.0 y soporte declarado unicamente para ingles.

El modelo se presenta como "unaligned", es decir, sin las capas habituales de alineamiento de seguridad que aplican otros modelos instructivos, lo que lo hace relevante para investigadores que estudian comportamiento de modelos sin restricciones, para desarrolladores que construyen personajes conversacionales con memoria de contexto y para casos de uso creativos donde las politicas de contenido de los asistentes comerciales resultan limitativas. No resuelve una tarea tecnica nueva (razonamiento, codigo, vision), sino que especializa la base en un estilo conversacional concreto.

El checkpoint se publico el 29 de diciembre de 2026 y ocupa 59,6 GB en el repositorio, lo que corresponde a pesos en safetensors de precision alta (16 bits). La model card publicada dedica casi todo el espacio a presentacion en HTML/CSS y no aporta datos tecnicos de entrenamiento, longitud de contexto, cuantizaciones soportadas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo decodificacion (herencia del modelo base Muse-Glimmer-1.5-30B); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (unos 29,8 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en la informacion publicada; al ser safetensors de 16 bits, admitiria cuantizacion posterior con herramientas estandar, pero no se documenta |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 59,6 GB) |

## Arquitectura y entrenamiento

La informacion disponible solo indica que Dark-Craving-30B-v3.0 es un finetune del modelo meta-models/Muse-Glimmer-1.5-30B, con relacion base_model_relation: finetune. No se especifica si el modelo base usa atencion estandar, atencion lineal, Mixture of Experts o una arquitectura hibrida; tampoco se publica el tamano de la capa oculta, el numero de capas ni los cabezales de atencion. El pipeline declarado es text-generation y las etiquetas incluyen "conversational" e "instruct", lo que sugiere un ajuste orientado a instrucciones y dialogo.

No hay datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de preferencia. Tampoco se documenta si el ajuste se hizo mediante LoRA/QLoRA fusionado o por full finetune, ni si hubo una fase de system prompt o plantilla de chat personalizada. La version "v3.0" del nombre indica al menos dos iteraciones anteriores del autor, pero no se enlaza su historial ni sus cambios.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay y dialogos de personaje.
- Contenido explicito para adultos (NSFW/ERP) sin filtros de alineamiento declarados.
- Seguimiento de instrucciones ("instruct") y estilo conversacional ("conversational").
- Capacidades multilingues: no; el Hub solo declara ingles.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo de pensamiento: no disponible.
- Vision, audio o multimodalidad: no disponible.
- Capacidad de agente: no disponible.

## Casos de uso

- Investigacion sobre modelos sin alineamiento: usar el checkpoint como caso de estudio para medir como cambia la tasa de rechazo, la toxicidad y la coherencia entre el modelo base Muse-Glimmer-1.5-30B y su finetune, con metricas automaticas sobre prompts estandarizados.
- Simulacion de personajes en narrativa interactiva: el ajuste conversacional permite mantener voces de personaje consistentes en turnos largos; sera util en juegos de texto o ficcion interactiva con contenido adulto, siempre que el despliegue aplique filtrado propio.
- Evaluacion de riesgos de finetunes abiertos: los equipos de seguridad pueden medir cuan facilmente una base relativamente neutra se desvia hacia contenido explicito con ajuste ligero, como evidencia para politicas de publicacion en el Hub.
- Prototipos de chat de rol para plataformas con control editorial propio: integrado via vLLM o llama.cpp detras de una capa de moderacion de salida, para entornos donde se acepta contenido para adultos y se exige trazabilidad de licencia Apache 2.0.
- Generacion de guiones y dialogos para medios de entretenimiento para adultos: el modelo puede usarse como borrador de dialogos en produccion creativa que luego se revisa humanamente.
- Pipeline de cuantizacion y benchmarking interno: al ser un safetensors de 59,6 GB y licencia permisiva, sirve como banco de pruebas para medir calidad tras cuantizar a 8/6/4 bits en un modelo de ~30 B.
- Estudio de degradacion de idiomas no ingleses: comparar la calidad en castellano de este finetune con el del modelo base permite cuantificar si el ajuste solo en ingles desplaza capacidades multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card del autor no incluye tablas de MMLU, HumanEval, GSM8K, MT-Bench, EQ-Bench ni evaluaciones de roleplay estandar. Tampoco se han encontrado comparaciones oficiales con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: unos 60 GB de pesos (29,8 B x 2 bytes) mas cache KV, por lo que se necesitan al menos 70-80 GB en GPU unica (A100 80 GB, H100 80 GB) o reparto en multiples GPU.
- En cuantizacion a 8 bits: aproximadamente 30-35 GB de VRAM; cabe en dos RTX 4090, A6000 48 GB o en una L40S 48 GB.
- En cuantizacion a 4 bits: aproximadamente 16-20 GB de VRAM; cabe en una RTX 4090 24 GB o RTX 3090 24 GB, con el cache KV segun la longitud de contexto real (no publicada).
- En consumer GPU de 12-16 GB: solo con cuantizacion agresiva (4 bits con cache KV reducido) y contexto corto; no es un caso recomendado sin datos de contexto.
- Opciones de despliegue: vLLM o TGI para GPU con fp16/8 bits; llama.cpp, Ollama y LM Studio si se convierte a GGUF y se cuantiza. Al no publicarse la plantilla de chat ni el contexto, sera necesario inspeccionar el tokenizer.json y la configuracion del repo antes de ponerlo en produccion.
- Latencia y throughput: no disponibles. En cuantizacion 4 bits sobre una RTX 4090, por experiencia general con modelos de ~30 B, cabria esperar decenas de tokens por segundo, pero la informacion publicada no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReadyArt/Dark-Craving-30B-v3.0 | 29,8 B | No disponible | Finetune de roleplay/NSFW sobre Muse-Glimmer-1.5-30B, solo ingles | Apache 2.0 | Hub de Hugging Face, 0 descargas, 1 like en el momento de la ficha |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30 B | No disponible | Modelo base instructivo; no se indica alineamiento de seguridad | No disponible en la informacion proporcionada | Hub de Hugging Face |
| Finetunes "unaligned" de modelos de ~30 B (comunidad) | 30 B | Variable | Roleplay/adulto | Variable, normalmente permisiva | Hub de Hugging Face |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada: no se han facilitado datos de benchmarks ni de contexto para establecer el modelo con el que comparar numericamente.

## Limitaciones y advertencias

- Contenido restringido: el modelo se publica con aviso "not-for-all-audiences" y etiquetas nsfw, explicit, adult-content y ERP. No debe desplegarse en productos accesibles a menores ni sin controles de edad y moderacion.
- Sin alineamiento: la etiqueta "unaligned" implica una tasa de rechazo muy baja y una mayor probabilidad de generar contenido danino, ilegal o sensible. Requiere una capa de moderacion en cualquier uso en produccion.
- Sesgos: al ser un finetune comunitario con 0 descargas y sin documentacion de dataset, no hay informacion sobre sesgos demograficos, ideologicos o culturales. Se debe asumir el riesgo propio de datasets de roleplay no auditados.
- Alucinacion: no hay evaluacion de fidelidad factica; el enfasis en roleplay suele reducir la precision en tareas factuales. No es recomendable para preguntas tecnicas o de actualidad sin verificacion posterior.
- Idioma: solo ingles declarado. El rendimiento en castellano no esta documentado y probablemente sea inferior al de la base.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero no exime al operador de las obligaciones legales sobre contenido para adultos, proteccion de datos ni filtros por jurisdiccion.
- Seniority del checkpoint: 0 descargas y 1 like, con una model card sin datos tecnicos, implican ausencia de validacion independiente. No hay plantilla de chat documentada ni longitud de contexto conocida, lo que dificulta integrarlo de forma fiable sin inspeccionar el repo.
- Tamano: 59,6 GB en el repositorio exige almacenamiento y ancho de banda considerables; la version 16 bits no cabe en GPU consumer de forma comoda, por lo que habra que cuantizar y evaluar la degradacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.0
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de referencia para cuantizacion del modelo base: no disponible
- Paper o blog del autor: no disponible
- Demos o espacios: no disponible
