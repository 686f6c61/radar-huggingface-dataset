# ronke21/HEntailment-DictaLM-3.0-24B-Base-lora-hentailment

## Resumen

HEntailment-DictaLM-3.0-24B-Base-lora-hentailment es un adaptador LoRA publicado por el usuario ronke21 (Ron Keinan, en el contexto del trabajo con Reut Tsarfaty) sobre el modelo base dicta-il/DictaLM-3.0-24B-Base, un modelo de lenguaje de 24.000 millones de parámetros especializado en hebreo. El adaptador convierte el modelo base en un clasificador de inferencia de lenguaje natural (NLI) en hebreo, capaz de determinar si una hipótesis se deduce de una premisa (hisk / entailment), la contradice (setira / contradiction) o es neutral respecto a ella.

El problema que resuelve es la ausencia de modelos NLI de alto rendimiento y código abierto para hebreo. El adaptador se entrena sobre el conjunto HEntailment, que agrupa cinco fuentes de datos en hebreo (HeQ, QASem, HeSum, HebSummaries y Hebrew-Paraphrase) con 15.000 filas balanceadas por clase. El resultado es un clasificador que se invoca mediante generación de texto restringida a una palabra de etiqueta, con una macro-F1 muy alta en los conjuntos de prueba nativos.

El modelo es relevante porque demuestra que un adaptador LoRA ligero (0,4 GB de pesos) sobre un modelo base de 24.000 millones de parámetros puede igualar o superar el rendimiento de clasificadores NLI especializados en hebreo, y porque publica una comparativa honesta con benchmarks traducidos (HebNLI, LCHAIM) donde el rendimiento cae notablemente, lo que ayuda a interpretar correctamente los resultados. La licencia del adaptador es Apache 2.0, aunque los pesos del modelo base se rigen por su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo transformer decoder-only (DictaLM-3.0-24B-Base) |
| Parametros totales | 24.000 millones en el modelo base; el adaptador LoRA es una fracción (r 16, alpha 32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del modelo base DictaLM-3.0-24B-Base) |
| Tipos de cuantizacion | no disponible en la informacion (el adaptador se distribuye en safetensors; el base admite bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | hebreo (he) |
| Licencia | apache-2.0 para el adaptador; la licencia del modelo base aplica a sus pesos |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0,05, aplicado sobre el modelo base DictaLM-3.0-24B-Base. El entrenamiento usó una tasa de aprendizaje de 1e-4, hasta 3 épocas, optimizador paged AdamW de 8 bits y semilla 42, seleccionando el mejor checkpoint por pérdida de validación. El conjunto de entrenamiento es HEntailment, que agrupa las cinco fuentes citadas con 15.000 filas balanceadas por clase.

La innovación metodológica no está en la arquitectura sino en el enfoque de evaluación: el modelo se usa como generador autoregresivo restringido a 8 tokens nuevos con decodificación greedy, y la salida se normaliza a una de las tres etiquetas hebreas. El trabajo compara además el rendimiento en conjuntos de prueba nativos frente a benchmarks traducidos, mostrando que la traducción degrada sustancialmente la calidad de la evaluación NLI.

## Capacidades

- Clasificación de inferencia de lenguaje natural (NLI) en hebreo con tres etiquetas: היסק (entailment), סתירה (contradiction) y ניטרלי (neutral).
- Generación de texto restringida a etiquetas cortas mediante decodificación greedy.
- Evaluación sobre cinco conjuntos de prueba nativos de HEntailment y dos benchmarks traducidos.
- No soporta tool calling ni function calling (no documentado).
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al hebreo.
- No dispone de modo thinking ni capacidades de visión o audio.

## Casos de uso

- Verificación de hechos en hebreo: dado un par premisa-hipótesis extraído de una noticia, el modelo indica si la hipótesis se deduce, contradice o es neutral respecto a la premisa, útil en pipelines de fact-checking automatizado.
- Detección de contradicciones en resúmenes: comparar un resumen generado con el documento fuente para detectar afirmaciones que el original no respalda, aprovechando el alto rendimiento en HeSum y HebSummaries.
- Filtrado de pares pregunta-respuesta: en sistemas de QA en hebreo, validar que la respuesta generada es consistente con el contexto recuperado antes de mostrarla al usuario.
- Deduplicación semántica y detección de paráfrasis: usar la etiqueta de entailment para identificar pares de frases equivalentes en corpus hebreos, con el rendimiento casi perfecto observado en Hebrew-Paraphrase.
- Evaluación de modelos generativos en hebreo: emplear el adaptador como juez NLI para medir la fidelidad de resúmenes o respuestas generadas por otros modelos, sustituyendo métricas superficiales como ROUGE.
- Construcción de datasets NLI etiquetados: desplegar el modelo para preetiquetar grandes volúmenes de pares de frases en hebreo y reducir el coste de anotación humana.
- Moderación de contenido basada en consistencia: comprobar si una respuesta de un chatbot contradice las políticas o el contexto proporcionado, usando la etiqueta de contradiction como señal de alerta.

## Benchmarks y rendimiento

Macro-F1 en los conjuntos de prueba (semilla 42 frente a la media ± desviación típica del paper sobre las semillas 42/43/44):

| Conjunto de prueba | Este modelo (semilla 42) | Paper: media ± SD |
|---|---:|---:|
| HeQ | 0,992 | 0,992 ± 0,001 |
| QASem | 0,952 | 0,956 ± 0,004 |
| HeSum | 0,959 | 0,967 ± 0,007 |
| HebSummaries | 0,967 | 0,970 ± 0,005 |
| Hebrew-Paraphrase | 0,994 | 0,993 ± 0,002 |
| HebNLI (traducido) | 0,705 | 0,669 ± 0,050 |
| LCHAIM (traducido) | 0,490 | 0,449 ± 0,035 |

Los cinco primeros son conjuntos de prueba nativos de HEntailment; HebNLI y LCHAIM son benchmarks traducidos, con rendimiento notablemente inferior.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB, pero requiere cargar el modelo base de 24.000 millones de parámetros para inferencia.
- VRAM estimada para el modelo base en bfloat16: en torno a 48 GB, por lo que no cabe en GPU de consumo de gama alta sin cuantización.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con device_map="auto".
- En GPU de consumo (RTX 4090 con 24 GB) sería necesario cuantizar el modelo base, algo no documentado en la información disponible.
- Opciones de despliegue: transformers con PEFT (ejemplo oficial de la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento NLI hebreo | Licencia |
|---|---|---|---|---|
| Este adaptador (DictaLM-3.0-24B-Base + LoRA) | 24.000 M (base) + LoRA | no disponible | Macro-F1 0,49-0,99 según conjunto | apache-2.0 (adaptador) |
| DictaLM-3.0-24B-Base sin adaptador | 24.000 M | no disponible | no disponible | la del modelo base |
| Clasificadores NLI especializados en hebreo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento cae drásticamente en benchmarks traducidos (LCHAIM 0,490; HebNLI 0,705), lo que indica escasa robustez ante distribuciones distintas a las nativas de HEntailment.
- El modelo está especializado exclusivamente en NLI en hebreo; no es un modelo de propósito general.
- Riesgo de alucinación en la generación de etiquetas: si la salida no contiene ninguna de las tres palabras esperadas, la normalización devuelve None y requiere gestión explícita en producción.
- La evaluación depende de decodificación greedy con 8 tokens nuevos; cambios en los parámetros de generación pueden alterar los resultados.
- Solo soporta hebreo; no se ha validado para otros idiomas.
- La licencia Apache 2.0 cubre el adaptador, pero los pesos del modelo base DictaLM-3.0-24B-Base se rigen por su propia licencia, que debe verificarse antes de uso comercial.
- El adaptador tiene muy pocas descargas (16) y ningún like, por lo que su validación por la comunidad es aún limitada.
- No se documentan sesgos específicos del adaptador, pero hereda los del modelo base y del corpus HEntailment.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-DictaLM-3.0-24B-Base-lora-hentailment
- Modelo base: https://huggingface.co/dicta-il/DictaLM-3.0-24B-Base
- Dataset HEntailment: https://huggingface.co/datasets/ronke21/HEntailment
- Paper: https://arxiv.org/abs/2611.37176
- Repositorio GitHub: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
