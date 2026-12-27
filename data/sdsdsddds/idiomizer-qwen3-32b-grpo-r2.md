# sdsdsddds/Idiomizer-Qwen3-32B-GRPO-R2

## Resumen

Idiomizer-Qwen3-32B-GRPO-R2 es un adaptador LoRA de tipo PEFT que convierte al modelo base Qwen3-32B (en su variante cuantizada en 4 bits de Unsloth) en un reescritor hacia ingles idiomatico al estilo nativo. Lo desarrolla el usuario sdsdsddds y se distribuye con licencia Apache 2.0 bajo el pipeline de reinforcement-learning. Su proposito concreto es transformar texto no nativo o con calcos hacia un ingles natural sin emitir trazas de razonamiento: el modelo responde unicamente con la reescritura, con el modo de pensamiento desactivado (`enable_thinking=False`).

El entrenamiento se realizo con GRPO en dos rondas sobre el Qwen3-32B base, usando un sistema de auto-evaluacion compuesto por dos adaptadores LoRA de 8 de rango: uno que mide equivalencia semantica (`meaning_judge`) y otro que evalua idiomaticidad nativa sin acceso a la fuente (`nativeness_judge`). El repositorio incluye, ademas del adaptador de politica con LoRA de rango 16, los dos jueces y un JSON con los registros completos del entrenamiento y las metricas de evaluacion.

Su relevancia ahora es de nicho pero relevante para pipelines de normalizacion de texto: la combinacion de un modelo de 32B parametros con evaluacion dual en tiempo de entrenamiento y resultados medidos en benchmarks externos (JFLEG OOD incluido) ofrece un metodo reproducible de refinamiento de estilo sin necesidad de datos supervisados a gran escala. El tamano del repositorio es de 0,7 GB, coherente con adaptadores LoRA sobre un modelo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador causal con adaptadores LoRA (PEFT); base Qwen3-32B; adaptador de politica r=16, adaptadores juez r=8 |
| Parametros totales | 32B en el modelo base; no disponible el numero exacto de parametros del adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base cuantizado a 4 bits (`bnb-4bit`); adaptadores en safetensors PEFT; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles (los tags no incluyen lista de idiomas; la tarea es reescritura hacia ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT); subcarpetas `policy/`, `judge_adapters/nativeness_judge/` y `judge_adapters/meaning_judge/` |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango sobre Qwen3-32B que se aplica en inferencia mediante la libreria `peft`. El adaptador principal (`policy`, r=16) opera en modo de reescritura directa: no genera cadena de pensamiento y devuelve unicamente el texto reescrito. El entrenamiento se llevo a cabo con GRPO en dos rondas sobre el modelo base cuantizado `unsloth/Qwen3-32B-bnb-4bit`, empleando un esquema de auto-juez dual con dos LoRA de rango 8: `meaning_judge`, que evalua equivalencia semantica entre la entrada con su intencion y el candidato generado (95,83 % de exactitud binaria en validacion segun la model card), y `nativeness_judge`, que evalua idiomaticidad sin disponer del texto fuente (90,97 % de exactitud binaria en validacion). Este ultimo es una pieza interesante porque impide que el juez recompense la fidelidad al original y penaliza calcos o traducciones literales.

Los datos de entrenamiento concretos no estan documentados en la informacion disponible: no se especifica numero de tokens, composicion del dataset, ni si hubo fases adicionales de RLHF o DPO. Si se mencionan de forma explicita los logs de entrenamiento y un "shootout" adversarial de 64 candidatos en `train_qwen32b_r2_summary.json`, con una tasa de victoria top-1 del 93,8 % (15/16) frente a alucinaciones con fluidez incorrecta y calcos. La innovacion tecnica destacable es precisamente esa combinacion: un juez de significado y un juez de naturalidad que se implementan como adaptadores LoRA sobre el mismo modelo base, de forma que el sistema de recompensa se obtiene por destilacion/adversarialismo con el propio modelo.

## Capacidades

- Reescritura de texto hacia ingles idiomatico en un solo paso, sin cadena de pensamiento.
- Eliminacion de calcos y de estructuras no nativas (metrica de "calque elimination" medida).
- Preservacion de la intencion y equivalencia semantica mediante el juez `meaning_judge`.
- Evaluacion de naturalidad sin texto fuente mediante el juez `nativeness_judge` (utilizable como componente autonomo para filtrar candidatos).
- Preservacion de entidades y numeros (metricas de recall de entidades y numeros reportadas).
- Mejora de fluidez y correccion gramatical (medida con CoLA).
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes, vision, audio ni modo thinking (es explicitamente zero-thinking-trace).
- Capacidades multilingues: no disponibles; la informacion solo se refiere a reescritura al ingles.

## Casos de uso

- Normalizacion de texto generado por sistemas de traduccion automatica: el modelo se aplicaria como etapa posterior a un MT para convertir salidas literales o con calcos en ingles idiomatico, con la ventaja de no anadir trazas de razonamiento y mantener recall de entidades y numeros del 99,63 % en `test_v1_frozen`.
- Preprocesado de articulos tecnicos escritos por autores no nativos: se pasa cada parrafo por el adaptador `policy` y se verifica la equivalencia semantica con el juez `meaning_judge` antes de publicar.
- Generacion de corpus de reescrituras para entrenamiento de modelos de estilo o de deteccion de texto no nativo: la salida directa y el sistema de jueces permiten construir pares de alta calidad y filtrar los candidatos.
- Filtro de calidad en pipelines de contenido: usar `nativeness_judge` (exactitud binaria de validacion del 90,97 %) como clasificador para descartar textos que no suenan nativos dentro de un proceso de revision editorial.
- Reescritura de documentacion tecnica y bases de conocimiento: con la metrica de recall de entidades del 98,84 % en `test_v2_hard`, es adecuado para normalizar descripciones de producto sin perder identificadores ni cifras.
- Generacion de respuestas de asistente con registro nativo: si se integra el adaptador en un asistente, se puede aplicar en la ultima etapa para pulir la redaccion de la respuesta sin introducir razonamiento visible en la salida final.
- Evaluacion de sistemas de traduccion: comparar la salida de un MT contra su reescritura idiomatica y usar la diferencia entre ambas con los jueces como una metrica automatica adicional.

## Benchmarks y rendimiento

Resultados reportados en la model card para tres conjuntos, todos en modo sin traza de pensamiento:

| Split | Eliminacion de calcos | Bi-NLI entailment | NLI contradiccion | Naturalidad 32B | Fluidez CoLA | Recall entidades/numeros |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `test_v1_frozen` (n=48) | 97,92 % | 86,11 % | 2,28 % | 87,15 % | 94,66 % | 99,63 % |
| `test_v2_hard` (n=48) | 93,75 % | 86,89 % | 0,24 % | 79,62 % | 90,94 % | 98,84 % |
| `JFLEG OOD` (n=50) | — | 90,96 % | 0,65 % | 85,91 % | 95,90 % | 92,86 % |

Resultados de los jueces en validacion segun la model card:

| Componente | Metrica | Valor |
|---|---|---|
| `nativeness_judge` (LoRA r=8) | Exactitud binaria de validacion | 90,97 % |
| `meaning_judge` (LoRA r=8) | Exactitud binaria de validacion | 95,83 % |
| Shootout adversarial de 64 candidatos | Top-1 | 93,8 % (15/16), 100 % frente a alucinaciones con fluidez incorrecta y calcos |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores son especificas de la tarea de reescritura idiomatica y provienen del propio autor, por lo que conviene tratarlas como autoinformadas.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-32B cargado en bf16 ronda los 64 GB de VRAM; la variante `bnb-4bit` referenciada en el modelo base reduciria la huella a aproximadamente 18-20 GB si se carga con cuantizacion de 4 bits, aunque el ejemplo de la model card carga el modelo base con `dtype=torch.bfloat16`, lo que implica la necesidad de memoria para la version sin cuantizar.
- GPU recomendadas: para bf16 completo, H100 80 GB, A100 80 GB o dos A100 40 GB; para la variante en 4 bits, A100 40 GB, L40S 48 GB o RTX 6000 Ada 48 GB.
- Consumer GPU: en 4 bits puede caber en GPU de 24 GB (RTX 4090, RTX 3090), con margen ajustado por los adaptadores y el contexto; en bf16 no cabe en ninguna consumer actual.
- Despliegue: la integracion documentada es `transformers` mas `peft` (carga del adaptador por subcarpeta). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para la combinacion base cuantizada mas adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de benchmarks comparativos directos con alternativas en la informacion proporcionada. La tabla siguiente recoge unicamente los elementos que se pueden contrastar a nivel de caracteristicas:

| Aspecto | Idiomizer-Qwen3-32B-GRPO-R2 | Base Qwen3-32B | Otros reescritores idiomaticos |
|---|---|---|---|
| Tamano | Adaptador sobre 32B (repo de 0,7 GB) | 32B | No disponible |
| Contexto | No disponible | No disponible en la informacion | No disponible |
| Tarea | Reescritura a ingles idiomatico sin traza de pensamiento | Generacion general | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible |
| Disponibilidad | Repositorio publico en Hugging Face, 0 descargas y 0 likes en el momento de la consulta | Publico en Hugging Face y Unsloth | No disponible |

## Limitaciones y advertencias

- Sesgos de idioma: la tarea es reescritura hacia ingles y no hay informacion sobre el tratamiento de otros idiomas de origen; el adaptador puede degradar textos que ya eran idiomaticos o traducciones que requieren terminologia tecnica especializada.
- Riesgo de alucinacion: aunque la model card reporta un 100 % de victorias frente a alucinaciones con fluidez incorrecta en un shootout adversarial de 64 candidatos, la metrica de contradiccion NLI sube al 2,28 % en `test_v1_frozen`, por lo que sigue habiendo casos de deriva semantica; conviene usar el juez `meaning_judge` como filtro.
- Tamano muestral reducido: los splits de evaluacion tienen n=48, n=48 y n=50; las tasas porcentuales tienen un intervalo de confianza amplio y las metricas son autoinformadas por el autor.
- Carga de memoria: el ejemplo de uso de la model card carga el modelo base en `bfloat16`, lo que exige mucha mas VRAM que la variante `bnb-4bit` referenciada en el modelo base; verificar compatibilidad si se pretende usar la version cuantizada.
- Licencia Apache 2.0: permite uso comercial, pero los terminos del modelo base Qwen3-32B deben respetarse por separado.
- Zero-thinking: el adaptador no produce traza de razonamiento, por lo que no es adecuado para tareas que requieran explicacion o verificacion del proceso de reescritura.
- Proyecto sin adopcion publica: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento posterior.
- No se documentan soportes de tool calling, agentes ni despliegue en servidores de inferencia habituales (vLLM, TGI, Ollama).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sdsdsddds/Idiomizer-Qwen3-32B-GRPO-R2
- Modelo base: https://huggingface.co/unsloth/Qwen3-32B-bnb-4bit
- Documentacion de PEFT (integracion de adaptadores): https://huggingface.co/docs/peft
- Fichero de logs de entrenamiento y benchmarks citado en la model card: `train_qwen32b_r2_summary.json` dentro del repositorio
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion disponible.
