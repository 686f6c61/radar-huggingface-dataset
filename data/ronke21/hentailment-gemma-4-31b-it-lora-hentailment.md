# ronke21/HEntailment-gemma-4-31B-it-lora-hentailment

## Resumen

HEntailment-gemma-4-31B-it-lora-hentailment es un adaptador LoRA publicado por el usuario ronke21 (Ron Keinan, en el contexto del trabajo con Reut Tsarfaty) sobre el modelo base google/gemma-4-31B-it. Su proposito es resolver la inferencia de lenguaje natural (NLI) en hebreo, clasificando el par premisa-hipotesis en una de tres etiquetas: implicacion (היסק), contradiccion (סתירה) o neutralidad (ניטרלי). Se trata, por tanto, de un ajuste fino especializado y no de un modelo generalista.

El adaptador se entrena sobre el conjunto HEntailment, que agrupa cinco fuentes de datos en hebreo con 15.000 filas balanceadas por clase. El resultado es un modelo que no genera texto libre, sino que emite una unica palabra-etiqueta en hebreo, lo que lo hace adecuado para tareas de clasificacion NLI dentro de pipelines de evaluacion o moderacion semantica en hebreo.

Es relevante porque demuestra que un modelo grande (31B) con un adaptador LoRA ligero (0,6 GB de repositorio) puede alcanzar un macro-F1 cercano a 0,99 en varios conjuntos de prueba en hebreo, con un coste de entrenamiento y almacenamiento muy reducido respecto a un ajuste completo. El articulo asociado (EACL 2027) explora la transferencia entre tareas para NLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (gemma-4-31B-it) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 31B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | hebreo (he) |
| Licencia | apache-2.0 (se aplica tambien la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA con rango 16, alpha 32 y dropout 0,05, entrenado con tasa de aprendizaje 1e-4 durante hasta 3 epocas con paged AdamW de 8 bits, seleccionando el mejor checkpoint por perdida de validacion y semilla 42. El modelo base es un transformer decoder-only de 31B parametros (gemma-4-31B-it), sobre el que se inyectan las matrices de bajo rango. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de las cinco fuentes de HEntailment.

La innovacion principal no esta en la arquitectura sino en el enfoque de evaluacion: el modelo genera de forma greedy hasta 8 tokens nuevos y luego se normaliza la salida a una de las tres etiquetas hebreas. El prompt se envuelve en la plantilla de chat del modelo base. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre datos etiquetados de NLI.

## Capacidades

- Clasificacion de inferencia de lenguaje natural (NLI) en hebreo con tres etiquetas: implicacion, contradiccion y neutralidad.
- Generacion de texto restringida a una unica palabra-etiqueta (no es un modelo conversacional generalista).
- Procesamiento de pares premisa-hipotesis en hebreo.
- Evaluacion mediante generacion greedy y normalizacion de etiqueta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue mas alla del hebreo.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Evaluacion de sistemas de resumen en hebreo: el adaptador puede comprobar si un resumen se sigue logicamente de la fuente original, usando la etiqueta de implicacion como criterio de fidelidad, gracias a su macro-F1 de 0,971 en HeSum.
- Deteccion de contradicciones en bases de conocimiento en hebreo: dado un par de afirmaciones, el modelo clasifica si se contradicen, util para control de calidad de datos.
- Filtrado de pares de parafrasis en hebreo: con un F1 de 0,997 en Hebrew-Paraphrase, sirve para deduplicar o agrupar textos equivalentes.
- Validacion de respuestas en sistemas de pregunta-respuesta en hebreo: el modelo verifica si la respuesta se infiere de la evidencia (QASem, F1 0,952).
- Moderacion semantica de contenido en hebreo: clasificar si una afirmacion de usuario contradice una politica o un hecho de referencia.
- Investigacion en NLI y transferencia entre tareas: el adaptador sirve como punto de partida reproducible (semilla 42) para experimentos de cross-task transfer descritos en el articulo.
- Construccion de datasets de NLI en hebreo: uso del modelo para pre-etiquetar pares y reducir el coste de anotacion manual.

## Benchmarks y rendimiento

Resultados de macro-F1 en prueba, segun la model card:

| Conjunto de prueba | Este modelo (semilla 42) | Media ± SD del articulo (semillas 42/43/44) |
|---|---:|---:|
| HeQ | 0,993 | 0,993 ± 0,000 |
| QASem | 0,952 | 0,962 ± 0,008 |
| HeSum | 0,971 | 0,967 ± 0,006 |
| HebSummaries | 0,950 | 0,953 ± 0,003 |
| Hebrew-Paraphrase | 0,997 | 0,997 ± 0,001 |
| HebNLI (traducido) | 0,776 | 0,768 ± 0,029 |
| LCHAIM (traducido) | 0,551 | 0,535 ± 0,026 |

Los cinco primeros son conjuntos de prueba de HEntailment; HebNLI y LCHAIM son benchmarks traducidos, con rendimiento notablemente inferior.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB, pero requiere cargar el modelo base gemma-4-31B-it en memoria.
- VRAM estimada para inferencia en bfloat16: aproximadamente 62 GB solo para pesos del modelo base, mas overhead de activaciones y cache KV.
- GPU recomendadas: A100 80 GB, H100 80 GB, o multiples GPU con device_map="auto".
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en bfloat16; requeriria cuantizacion del modelo base (no documentada para este adaptador).
- Opciones de despliegue: transformers + peft (segun el ejemplo de la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el adaptador se evalua contra la media del articulo (mismas arquitecturas con distintas semillas), pero no se ofrecen comparaciones con otros adaptadores NLI en hebreo ni con modelos especializados alternativos.

| Modelo | Parametros | Contexto | Macro-F1 (HeQ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | 31B (base) + LoRA | no disponible | 0,993 | apache-2.0 | Hugging Face |
| Alternativas NLI en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en NLI en hebreo; no debe usarse como generador de texto general.
- Rendimiento bajo en benchmarks traducidos (LCHAIM 0,551), lo que sugiere poca robustez ante dominios o registros distintos al de entrenamiento.
- Riesgo de alucinacion: aunque la salida se restringe a tres etiquetas, la generacion greedy puede producir tokens fuera de vocabulario de etiquetas si el modelo base no sigue el formato; la model card recomienda normalizacion posterior.
- Sesgos: no se documentan analisis de sesgo; al entrenarse sobre cinco fuentes concretas, puede heredar sesgos de esos corpus.
- Restricciones de licencia: el adaptador es apache-2.0, pero se aplica tambien la licencia del modelo base gemma-4-31B-it, que debe revisarse para uso comercial.
- Dependencia del modelo base: requiere descargar y ejecutar un modelo de 31B, con el coste de hardware asociado.
- Solo se documenta hebreo; no hay garantias en otros idiomas.
- Los resultados con semilla 42 pueden no ser representativos; la variabilidad entre semillas se refleja en las desviaciones estandar del articulo.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/HEntailment-gemma-4-31B-it-lora-hentailment
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Articulo: https://arxiv.org/abs/2611.37176
- Repositorio GitHub: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
- Dataset: ronke21/HEntailment (referenciado en la model card)
