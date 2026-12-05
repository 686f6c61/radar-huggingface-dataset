# ronke21/HEntailment-Qwen3.6-27B-lora-hentailment

## Resumen

HEntailment-Qwen3.6-27B-lora-hentailment es un adaptador LoRA desarrollado por Ron Keinan (usuario ronke21) sobre el modelo base Qwen/Qwen3.6-27B. Su proposito es resolver la inferencia de lenguaje natural (NLI) en hebreo, una tarea que consiste en determinar la relacion logica entre una premisa y una hipotesis: implicacion (היסק), contradiccion (סתירה) o neutralidad (ניטרלי). El adaptador se entrena sobre el corpus HEntailment, que agrupa cinco fuentes de datos reempaquetadas para la tarea.

El modelo forma parte de un trabajo de investigacion aceptado en EACL 2027 titulado "Lost in Translation, Found in Other Benchmarks: Cross-Task Transfer for Natural Language Inference", de Keinan y Tsarfaty. La relevancia actual radica en que demuestra que un modelo generativo grande (27B parametros) puede adaptarse mediante LoRA a una tarea discriminativa clasica de PNL en un idioma de recursos medios como el hebreo, alcanzando resultados cercanos al estado del arte en varios conjuntos de prueba.

El adaptador es ligero (0,3 GB) y se distribuye bajo licencia Apache 2.0, aunque los pesos del modelo base conservan su propia licencia. No es un modelo autonomo: requiere cargar Qwen3.6-27B y aplicar el adaptador mediante PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3.6-27B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | apache-2.0 (adaptador); licencia del modelo base aplicable a sus pesos |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 16, alpha 32 y dropout 0,05, aplicado tanto a las proyecciones de atencion como a las proyecciones MLP del transformer Qwen3.6-27B. El entrenamiento uso tasa de aprendizaje 1e-4, hasta 3 epocas, optimizador paged AdamW de 8 bits, seleccion del mejor checkpoint por perdida de validacion y semilla 42.

Los datos de entrenamiento provienen de HEntailment, con las cinco fuentes agrupadas en 15.000 filas balanceadas por clase. La salida del modelo es una de tres palabras de etiqueta en hebreo, y la evaluacion se realiza mediante generacion codiciosa de 8 tokens nuevos seguida de una normalizacion de la etiqueta. Una innovacion destacable es el enfoque de reutilizacion de tareas: el adaptador aprovecha el conocimiento del modelo base y lo especializa en una tarea discriminativa mediante generacion de texto corto, en lugar de anadir una cabeza de clasificacion.

## Capacidades

- Inferencia de lenguaje natural (NLI) en hebreo: clasifica pares premisa-hipotesis en implicacion, contradiccion o neutralidad.
- Generacion de texto corto restringida a etiquetas de salida (8 tokens nuevos en evaluacion).
- Capacidad conversacional heredada del modelo base Qwen3.6-27B (pipeline text-generation).
- Soporte multilingue limitado al hebreo para la tarea objetivo; el modelo base puede tener capacidades adicionales no evaluadas en este adaptador.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de pares de frases en hebreo para sistemas de verificacion de hechos: el adaptador determina si una hipotesis se deduce de una premisa, lo que permite validar afirmaciones contra fuentes documentales en hebreo.
- Deteccion de contradicciones en bases de conocimiento: util para auditar articulos o registros y senalar inconsistencias logicas entre afirmaciones.
- Filtrado de pares de preguntas-respuestas en hebreo: en pipelines de generacion de datasets, el adaptador puede etiquetar si una respuesta es implicada, contradictoria o neutral respecto a la pregunta.
- Evaluacion de resumenes automaticos: comparar un resumen con el texto fuente para detectar si introduce contradicciones (uso similar a los conjuntos HeSum y HebSummaries del benchmark).
- Deteccion de parafrasis: el alto rendimiento en Hebrew-Paraphrase (0,994 de macro-F1) permite usarlo para identificar reformulaciones equivalentes en hebreo.
- Moderacion de contenido y coherencia en foros: verificar si las respuestas de usuarios contradicen las normas o afirmaciones previas en conversaciones en hebreo.
- Investigacion en PNL semitica: servir como linea base reproducible para experimentos de transferencia entre tareas en hebreo, dado que el codigo y los datos estan publicados.

## Benchmarks y rendimiento

Resultados de macro-F1 en los conjuntos de prueba de HEntailment y en benchmarks traducidos, comparados con la media ± desviacion estandar del paper sobre las semillas 42/43/44:

| Conjunto de prueba | Este modelo (semilla 42) | Paper: media ± SD |
|---|---:|---:|
| HeQ | 0,992 | 0,993 ± 0,001 |
| QASem | 0,957 | 0,951 ± 0,006 |
| HeSum | 0,959 | 0,960 ± 0,004 |
| HebSummaries | 0,944 | 0,943 ± 0,019 |
| Hebrew-Paraphrase | 0,994 | 0,995 ± 0,000 |
| HebNLI (traducido) | 0,702 | 0,731 ± 0,042 |
| LCHAIM (traducido) | 0,465 | 0,517 ± 0,047 |

Los cinco primeros conjuntos son pruebas de HEntailment; HebNLI y LCHAIM son benchmarks traducidos. El rendimiento cae de forma notable en los conjuntos traducidos, lo que sugiere menor robustez ante dominios o registros distintos a los del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el adaptador anade solo 0,3 GB, pero requiere cargar el modelo base Qwen3.6-27B en bfloat16, lo que implica una huella de memoria elevada (del orden de decenas de GB, segun el modelo base).
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base, se requeririan GPU de clase A100 o H100 para carga completa en precision nativa.
- Cabe en GPU de consumo: no disponible; depende de las opciones de cuantizacion del modelo base, que no se documentan para este adaptador.
- Opciones de despliegue: Hugging Face PEFT con transformers (metodo documentado). vLLM no soporta este adaptador para esta arquitectura, segun la model card. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores NLI para hebreo en la informacion proporcionada. La comparacion mas directa es con las medias del paper sobre el mismo modelo base y datos:

| Referencia | Base | Contexto | Macro-F1 HeQ | Macro-F1 HebNLI | Licencia |
|---|---|---|---:|---:|---|
| Este adaptador (semilla 42) | Qwen3.6-27B | no disponible | 0,992 | 0,702 | apache-2.0 |
| Media del paper (3 semillas) | Qwen3.6-27B | no disponible | 0,993 | 0,731 | apache-2.0 |

No se conocen modelos alternativos comparables en la informacion disponible.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en NLI en hebreo; no debe usarse como modelo generativo general sin el modelo base.
- Rendimiento bajo en benchmarks traducidos (LCHAIM 0,465; HebNLI 0,702), lo que indica poca generalizacion fuera del dominio de HEntailment.
- La evaluacion depende de generacion codiciosa y normalizacion de etiquetas; cambios en el prompt o en la decodificacion pueden alterar los resultados.
- vLLM no aplica correctamente el adaptador a esta arquitectura, lo que limita opciones de despliegue de alto rendimiento.
- Riesgo de alucinacion inherente al modelo base generativo; la salida debe validarse contra las tres etiquetas permitidas.
- Sesgos del modelo base no evaluados en esta ficha; no se documentan analisis de sesgo para hebreo.
- La licencia Apache 2.0 cubre el adaptador, pero los pesos del modelo base Qwen3.6-27B tienen su propia licencia, que debe revisarse para uso comercial.
- Solo 22 descargas y 0 likes en el momento de la consulta; ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/HEntailment-Qwen3.6-27B-lora-hentailment
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Paper (arXiv): https://arxiv.org/abs/2611.37176
- Repositorio GitHub: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
- Dataset HEntailment: https://huggingface.co/datasets/ronke21/HEntailment
