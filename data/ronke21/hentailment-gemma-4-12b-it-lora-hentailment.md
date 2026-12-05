# ronke21/HEntailment-gemma-4-12B-it-lora-hentailment

## Resumen

HEntailment-gemma-4-12B-it-lora-hentailment es un adaptador LoRA desarrollado por Ron Keinan (usuario ronke21) sobre el modelo base google/gemma-4-12B-it, especializado en inferencia de lenguaje natural (NLI) en hebreo. El adaptador resuelve una tarea concreta: clasificar la relacion logica entre dos frases hebreas (premisa e hipotesis) en una de tres categorias (implicacion, contradiccion o neutralidad), devolviendo una unica palabra hebrea como etiqueta. Forma parte del trabajo de investigacion "Lost in Translation, Found in Other Benchmarks: Cross-Task Transfer for Natural Language Inference", presentado en EACL 2027.

El modelo es relevante porque aborda el NLI en hebreo, un idioma con recursos limitados en comparacion con el ingles, y lo hace reutilizando datos de tareas existentes (repurposing) en lugar de depender exclusivamente de benchmarks traducidos. El adaptador pesa solo 0,3 GB, lo que lo hace muy ligero frente al modelo base, y se distribuye bajo licencia Apache 2.0 (aunque los pesos del modelo base mantienen su propia licencia).

El adaptador es un LoRA (r 16, alpha 32, dropout 0.05) entrenado sobre 15.000 filas balanceadas por clase del dataset HEntailment, que agrupa cinco fuentes. La evaluacion se realiza mediante generacion greedy de 8 tokens nuevos seguida de normalizacion de la etiqueta, con el prompt envuelto en la plantilla de chat del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only (google/gemma-4-12B-it) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 12B segun su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se usa en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | hebreo (he) |
| Licencia | apache-2.0 (los pesos del modelo base se rigen por su propia licencia) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0,05 aplicado sobre el modelo google/gemma-4-12B-it, un transformer decoder-only de 12.000 millones de parametros. El entrenamiento uso tasa de aprendizaje 1e-4, hasta 3 epocas, optimizador paged AdamW de 8 bits, seleccion del mejor checkpoint por perdida de validacion y semilla 42. El dataset de entrenamiento es HEntailment, con las cinco fuentes agrupadas en 15.000 filas balanceadas por clase.

La innovacion principal del trabajo es el "cross-task transfer" o reutilizacion de datos: en lugar de entrenar solo con benchmarks de NLI traducidos, se agregan datos de otras tareas (resumen, parafrasis, QA semantica) reformulados como pares premisa-hipotesis. La evaluacion se realiza por generacion greedy de 8 tokens nuevos y posterior normalizacion de la etiqueta hebrea, lo que permite usar el modelo como clasificador de tres clases sin cabeza de clasificacion adicional. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Clasificacion de inferencia de lenguaje natural (NLI) en hebreo en tres clases: implicacion, contradiccion y neutralidad.
- Generacion de texto conversacional heredada del modelo base gemma-4-12B-it (aunque el adaptador esta especializado en NLI).
- Salida controlada: devuelve una unica palabra hebrea como etiqueta, lo que facilita el postprocesado y la normalizacion.
- Uso mediante la plantilla de chat del modelo base (chat template), lo que permite integrarlo en pipelines conversacionales.
- Capacidades multilingues del modelo base no evaluadas en este adaptador; el adaptador esta orientado exclusivamente al hebreo.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de pares de frases en hebreo para sistemas de verificacion de hechos: el adaptador determina si una hipotesis se sigue de una premisa, la contradice o es neutral, con macro-F1 de hasta 0,988 en el conjunto HeQ.
- Moderacion de contenido y deteccion de contradicciones: dado un par de afirmaciones, el modelo identifica si son incompatibles (clase "contradiccion"), util para detectar inconsistencias en foros o resenas.
- Enriquecimiento de datasets de NLI en hebreo: el adaptador puede etiquetar automaticamente pares premisa-hipotesis para ampliar corpus de entrenamiento, gracias a su bajo coste (0,3 GB de adaptador).
- Evaluacion de resumenes y parafrasis: los buenos resultados en HeSum (0,941) y Hebrew-Paraphrase (0,987) permiten usarlo para validar si un resumen es consistente con el texto fuente.
- Busqueda semantica y deduplicacion: la clase de implicacion bidireccional ayuda a detectar frases equivalentes en hebreo, util en motores de busqueda o sistemas de preguntas frecuentes.
- Investigacion en NLI multilingue: sirve como punto de comparacion y como ejemplo de transferencia entre tareas para estudiar el rendimiento en hebreo frente a benchmarks traducidos (HebNLI 0,727, LCHAIM 0,511).
- Asistencia en pipelines de QA en hebreo: el modelo puede verificar si una respuesta candidata esta respaldada por un pasaje de contexto, integrándose como paso de validacion en sistemas RAG.

## Benchmarks y rendimiento

Resultados de macro-F1 en test, comparando el modelo (semilla 42) con la media ± desviacion estandar del articulo sobre las semillas 42/43/44:

| Conjunto de test | Este modelo (semilla 42) | Articulo: media ± SD (42/43/44) |
|---|---:|---:|
| HeQ | 0,988 | 0,983 ± 0,009 |
| QASem | 0,942 | 0,928 ± 0,013 |
| HeSum | 0,941 | 0,907 ± 0,056 |
| HebSummaries | 0,934 | 0,893 ± 0,066 |
| Hebrew-Paraphrase | 0,987 | 0,979 ± 0,012 |
| HebNLI (traducido) | 0,727 | 0,730 ± 0,027 |
| LCHAIM (traducido) | 0,511 | 0,478 ± 0,030 |

Los cinco primeros conjuntos son conjuntos de test de HEntailment; HebNLI y LCHAIM son benchmarks traducidos. Los resultados en benchmarks traducidos son notablemente inferiores, lo que sugiere dificultades de generalizacion a dominios traducidos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,3 GB, pero requiere cargar el modelo base gemma-4-12B-it; en bfloat16 el modelo base necesita aproximadamente 24 GB de VRAM (estimacion estandar para 12B en bf16, no confirmada en la informacion disponible).
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer con 24 GB o mas (RTX 3090, RTX 4090) para el modelo base en bf16; con cuantizacion de 8 bits o 4 bits podria caber en GPUs de 16 GB o menos.
- Cabe en GPU consumer: si, en RTX 3090/4090 con 24 GB en bf16; en GPUs de 16 GB requeriria cuantizacion del modelo base.
- Opciones de despliegue: transformers + peft (segun el ejemplo de uso), y potencialmente vLLM, TGI o llama.cpp si se fusionan los pesos del adaptador con el modelo base y se convierten a los formatos correspondientes (no documentado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de NLI en hebreo (parametros, contexto, rendimiento, licencia y disponibilidad). El articulo referencia benchmarks como HebNLI y LCHAIM, pero no se incluyen resultados de otros modelos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEntailment-gemma-4-12B-it-lora-hentailment | Adaptador LoRA sobre 12B | no disponible | Macro-F1 0,511-0,988 segun conjunto | apache-2.0 | Hugging Face |
| Alternativas de NLI en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en NLI en hebreo; su uso fuera de esa tarea no esta validado y podria degradar las capacidades generales del modelo base.
- Rendimiento bajo en benchmarks traducidos: LCHAIM (0,511) y HebNLI (0,727) indican dificultades para generalizar a dominios traducidos, lo que puede provocar errores en produccion con ese tipo de datos.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir etiquetas fuera del conjunto esperado; el postprocesado con normalizacion de etiquetas es necesario (el ejemplo devuelve None si no encuentra coincidencia).
- Sesgos conocidos: no documentados en la informacion disponible; al entrenar sobre un dataset concreto, puede heredar sesgos de las cinco fuentes de HEntailment.
- Limitaciones de idioma: solo hebreo; no se evaluo el rendimiento en otros idiomas.
- Restricciones de licencia: el adaptador es apache-2.0, pero los pesos del modelo base google/gemma-4-12B-it se rigen por su propia licencia, que debe revisarse antes de uso comercial.
- El modelo se evalua con generacion greedy de 8 tokens; cambios en la plantilla de prompt o en el numero de tokens pueden alterar los resultados.
- Fecha de creacion (2026-11-20) y actualizacion (2026-11-30) segun la informacion de Hugging Face; el articulo esta fechado en EACL 2027.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-gemma-4-12B-it-lora-hentailment
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Articulo (arXiv): https://arxiv.org/abs/2611.37176
- Repositorio GitHub: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
