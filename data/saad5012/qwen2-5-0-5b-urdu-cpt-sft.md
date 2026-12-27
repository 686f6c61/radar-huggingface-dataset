# saad5012/qwen2.5-0.5b-urdu-cpt-sft

## Resumen

`saad5012/qwen2.5-0.5b-urdu-cpt-sft` es un checkpoint bilingue urdu-ingles derivado de Qwen2.5-0.5B mediante un proceso de dos fases: entrenamiento continuo (continual pre-training, CPT) sobre un corpus mixto de urdu e ingles y, a continuacion, ajuste fino supervisado (SFT) con datos de instrucciones bilingues usando la plantilla de chat ChatML de Qwen. Lo publica el usuario saad5012 como proyecto universitario de semestre, con el objetivo de adaptar un modelo de 0,5B a funciones de asistente conversacional en urdu sin perder competencia en ingles.

El autor reporta mejoras sustanciales frente al modelo base en consistencia de idioma, calidad de traduccion y adherencia a instrucciones, medidas con metricas automaticas, perplejidad y evaluacion ciega con LLM como juez. El SFT se aplico mediante LoRA con rango 64 sobre el checkpoint de CPT, con los embeddings congelados.

Es relevante como ejemplo reproducible de adaptacion de bajo coste a un idioma de recursos medios, y como referencia de un modelo muy pequeno (0,5B) que cabe en cualquier GPU de consumo. Sus propios resultados lo sitúan en calidad conversacional media-alta dentro de la familia evaluada, pero el autor lo declara no apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | max_len de entrenamiento SFT: 1024 tokens (contexto nativo del base no informado) |
| Tipos de cuantizacion | no informado en la informacion disponible; el ejemplo de uso emplea `dtype="auto"` |
| Idiomas soportados | urdu (ur) e ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (libreria transformers); adaptador LoRA en la carpeta `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only de 0,5B parametros, y lo adapta en dos etapas. La primera es un continual pre-training con un corpus de texto limpiado en urdu (Wikipedia en urdu, un dataset de noticias en urdu y UFAL UrMonoCorp, segun el `sources.csv` del repositorio del proyecto) combinado con texto de replay en ingles procedente de `HuggingFaceFW/fineweb` (muestra CC-MAIN-2024-10). El autor evalua varias proporciones de urdu (identificadas como cpt_ur75, cpt_ur50 y cpt_ur95) y usa el checkpoint con un 75 % de urdu como inicializacion del SFT.

La segunda etapa es un SFT con LoRA de rango 64 y alpha 128, learning rate 2e-4, una epoca, max_len de 1024 tokens, batch por dispositivo de 4 con acumulacion de gradiente de 16, warmup del 3 % y semilla 4172026. Los datos de instruccion proceden de `nassimjp/urdu-instruct`, `Almanships/Urdu-Training-for-NLP` y `databricks/databricks-dolly-15k`. Un detalle tecnico relevante es que, al mantener los embeddings congelados, el modelo raramente emite el token de fin de turno `<|im_end|>`; el autor propone un `LogitsProcessor` (`EndOfTurn`) que fuerza el fin de turno cuando la probabilidad maxima de la siguiente distribucion cae por debajo de 0,02. La normalizacion del corpus de urdu (mapping de yeh/kaf arabes a formas urdu, eliminacion de ZWNJ y digitos en ASCII) condiciona las convenciones de salida.

## Capacidades

- Generacion de texto conversacional en urdu e ingles con plantilla de chat ChatML.
- Traduccion bidireccional urdu-ingles (metricas chrF++ reportadas para ur→en y en→ur).
- Respuesta a instrucciones y preguntas (QA), resumen y traduccion como categorias evaluadas.
- Mantenimiento de consistencia idiomatica: 1,00 en consistencia de idioma segun la tabla automatica del autor.
- No se informa de soporte de tool calling, function calling, modo agente, vision, audio ni razonamiento multi-paso extendido.
- No se informa de modo de razonamiento ni etiquetas think.

## Casos de uso

- Generacion de texto bilingue urdu-ingles en entornos educativos y demos de NLP: el modelo permite demostrar la adaptacion de un base de 0,5B sin infraestructura GPU relevante, con una receta reproducible (CPT + SFT con LoRA).
- Traduccion automatica urdu-ingles de frases cortas: el autor reporta chrF++ de 62,67 en ur→en y 26,74 en en→ur, tecnicamente suficiente para borradores o asistentes de consulta, no para traduccion profesional.
- Q&A documental en urdu con contexto limitado: con 1024 tokens de longitud de entrenamiento, encaja en resumenes y preguntas sobre fragmentos cortos; conviene trocear documentos largos antes de enviarlos.
- Asistencia de accesibilidad linguistica: integracion en chat de bajo consumo para hablantes de urdu, con salida controlada por el `LogitsProcessor` de fin de turno para evitar generaciones que no terminan.
- Investigacion sobre fine-tuning eficiente en idiomas de recursos medios: la carpeta `adapter/` permite reproducir o continuar el SFT sobre el checkpoint de CPT sin reentrenar el base.
- Cliente de inferencia local o embebida: dado su tamaño, puede ejecutarse en CPU o en GPU de gama baja para pruebas automaticas de templates, tokenizacion y control de generacion.

## Benchmarks y rendimiento

Metricas automaticas reportadas por el autor (consistencia de idioma global, chrF++, tasa de no parada):

| Modelo | Consistencia idioma | chrF++ ur→en | chrF++ en→ur | Tasa sin parada | Tokens nuevos (media) |
|---|---|---|---|---|---|
| base | 0,62 | 1,39 | 0,89 | 0,54 | 324,06 |
| instruct | 0,73 | 5,53 | 4,97 | 0,27 | 238,21 |
| sft_only | 0,98 | 70,50 | 31,35 | 0,11 | 111,38 |
| **cpt_sft** | **1,00** | **62,67** | **26,74** | **0,06** | **106,91** |

Perplejidad (menor es mejor):

| Modelo | english_validation | urdu_test | urdu_validation |
|---|---|---|---|
| base | 18,52 | 16,05 | 16,56 |
| instruct | 19,68 | 17,06 | 17,58 |
| cpt_ur75 | 18,19 | 7,35 | 7,31 |
| sft_only | 20,29 | 13,05 | 13,32 |
| **cpt_sft** | **19,88** | **9,59** | **9,66** |
| cpt_ur50 | 18,01 | 7,77 | 7,72 |
| cpt_ur95 | 18,68 | 7,09 | 7,05 |

Evaluacion ciega con LLM como juez (n=63, puntuaciones sobre 10 o sobre 5):

| Modelo | Global /10 (± s.e.) | Correcto /5 | Fluidez /5 | Instrucciones /5 | Halluc. rate |
|---|---|---|---|---|---|
| base | 2,56 ± 0,24 | 1,52 | 2,30 | 1,64 | 0,22 |
| instruct | 3,63 ± 0,35 | 2,03 | 3,37 | 2,27 | 0,35 |
| sft_only | 4,86 ± 0,30 | 2,46 | 4,05 | 3,32 | 0,44 |
| **cpt_sft** | **5,22 ± 0,33** | **2,67** | **4,32** | **3,44** | **0,32** |

Puntuacion global por categoria (cpt_sft): QA 4,71; resumen 4,79; traduccion 6,25; prompts en urdu 4,30; prompts en ingles 6,23. En comparacion directa cabeza a cabeza, sft_only gana a cpt_sft en 13 de 63 casos, cpt_sft gana en 22 y empatan 28.

## Requisitos de hardware

- VRAM estimada para inferencia: no evaluada en la informacion disponible. Un transformer de 0,5B ocupa del orden de 1 GB en FP16/BF16 (2 bytes por parametro mas buffers de atencion y KV cache), pero este dato es una inferencia aritmetica habitual, no un resultado medido por el autor.
- GPU recomendadas: el autor no especifica GPU de referencia. El modelo es de tamano suficiente para ejecutarse en GPU de consumo (una RTX 3090 o RTX 4090 lo contiene sobradamente si cabe esperar al menos ~1 GB de pesos en FP16/BF16), asi como en CPU para pruebas de baja latencia.
- Opciones de despliegue: la model card emplea `transformers` y el tag indica compatibilidad con text-generation-inference y endpoints_compatible; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no informados en la informacion disponible. Si se conoce el tamano del repo (1,1 GB, que incluye el adaptador y los pesos) pero no mediciones de velocidad.

## Comparativa con modelos similares

Comparativa con los modelos evaluados por el autor (mismo base, mismo protocolo de evaluacion):

| Modelo | Parametros | Contexto de entrenamiento | Global /10 | ChrF++ ur→en | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-0.5B base | 0,5B | no aplica | 2,56 | 1,39 | Apache-2.0 (base) |
| instruct (Qwen2.5-0.5B-Instruct) | 0,5B | no aplica | 3,63 | 5,53 | Apache-2.0 (base) |
| sft_only (variante del proyecto) | 0,5B | 1024 | 4,86 | 70,50 | no informada |
| **cpt_sft** | **0,5B** | **1024** | **5,22** | **62,67** | **CC BY-SA 4.0** |

No se dispone de comparativas con otros modelos de urdu de 0,5B en la informacion proporcionada; cualquier comparacion con modelos mayores (por ejemplo, Qwen2.5 de 7B o modelos multilingues de 3B-8B) queda fuera del alcance de los datos disponibles.

## Limitaciones y advertencias

- Tamano de 0,5B: el autor advierte de errores facticos, alucinaciones, alternancia de codigo (code-switching) ocasional y repeticion. En la evaluacion por LLM, la tasa de alucinacion de cpt_sft es 0,32 (frente a 0,22 del base y 0,44 de sft_only).
- Riesgo de generacion sin parada: los embeddings congelados durante el entrenamiento LoRA hacen que el modelo raramente emita `<|im_end|>`; sin el `EndOfTurn` logits processor la generacion se alarga hasta `max_new_tokens`. La tasa sin parada medida es 0,06.
- La normalizacion del corpus de urdu (mapping de yeh/kaf, eliminacion de ZWNJ, digitos ASCII) implica que las salidas siguen esas convenciones, lo que puede chocar con estilos editoriales de urdu que usan ZWNJ.
- El contexto de entrenamiento es de 1024 tokens, muy por debajo de los 32K nativos de muchos modelos Qwen2.5; conversaciones y documentos largos pueden degradarse.
- Cobertura de idioma limitada a urdu e ingles: no hay evaluacion en otros idiomas y no se garantiza multilingüismo.
- Licencia CC BY-SA 4.0: impone atribucion y CompartirIgual; ademas, los terminos ShareAlike de los datos de SFT (CC BY-SA 4.0 y CC BY-SA 3.0) pueden transmitirse a los derivados, por lo que conviene revisar las licencias antes de redistribuir o comercializar.
- El autor declara explicitamente que el modelo no es para produccion ni para uso factico.
- Es un proyecto de estudiante con 0 descargas y 0 likes en el momento de la consulta; no debe asumirse soporte, mantenimiento ni robustez de codigo de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saad5012/qwen2.5-0.5b-urdu-cpt-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Datasets mencionados: https://huggingface.co/datasets/HuggingFaceFW/fineweb ; https://huggingface.co/datasets/nassimjp/urdu-instruct ; https://huggingface.co/datasets/Almanships/Urdu-Training-for-NLP ; https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Repositorio del proyecto (referenciado en la model card): no disponible como URL directa en la informacion proporcionada
- Papers y blogs: no disponibles en la informacion proporcionada
