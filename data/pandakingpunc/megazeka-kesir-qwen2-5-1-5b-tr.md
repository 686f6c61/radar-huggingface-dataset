# pandakingpunc/megazeka-kesir-qwen2.5-1.5b-tr

## Resumen

Megazeka-Kesir es un adaptador LoRA (QLoRA) entrenado sobre el modelo base unsloth/Qwen3.5-4B, especializado en la resolución de operaciones y problemas con fracciones en turco, con explicación paso a paso. Lo desarrolla el usuario pandakingpunc y su objetivo es concreto: que el modelo razone en voz alta en turco (lectura del enunciado, conversión de palabras a fracciones, elección de la operación, cálculo con mínimo común múltiplo y simplificación por algoritmo de Euclides) y termine siempre con una línea de resultado con formato fijo. La versión 2.0 sustituye el base Qwen2.5-1.5B-Instruct de la v1.0 por Qwen3.5-4B, manteniendo datos y ajustes de entrenamiento.

El modelo resuelve operaciones simbólicas con fracciones (sumas, restas, multiplicaciones, divisiones, comparaciones, fracciones impropias, divisiones por cero) y problemas verbales de una o dos fracciones. Su relevancia actual es que demuestra cómo un adaptador pequeño y un dataset sintético bien construido pueden llevar a un modelo de 4B a una precisión de valor final del 99,2 % en un examen ciego de 120 preguntas, con una sola respuesta que contiene igualdades intermedias incorrectas.

El repositorio pesa 0,2 GB y contiene únicamente el adaptador PEFT y su configuración, no los pesos completos. Está publicado con licencia Apache 2.0 y solo declara turco como idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | 4B en el modelo base; el adaptador no declara recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3.5-4B) |
| Idiomas soportados | turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base unsloth/Qwen3.5-4B |
| Tamano del repositorio | 0,2 GB |
| Libreria | peft |
| Dataset de entrenamiento | pandakingpunc/megazeka-kesir-tr-steps (18.000 preguntas) |
| Descargas / likes | 85 / 1 |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA acoplado a Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parámetros. No se modifica la arquitectura del base: el adaptador añade matrices de bajo rango sobre las proyecciones del transformer y se carga con la librería peft. El repositorio no incluye los pesos completos, solo el adaptador y su configuración.

El entrenamiento usó el dataset pandakingpunc/megazeka-kesir-tr-steps, compuesto por 18.000 preguntas con cadenas de razonamiento paso a paso en turco. La v2.0 se entrenó con el mismo número de pasos y los mismos hiperparámetros que la v1.0 (que partía de Qwen2.5-1.5B-Instruct); el único cambio es el modelo base. El formato de salida está fuertemente estructurado: el modelo escribe el planteamiento, busca el máximo común divisor mediante el algoritmo de Euclides mostrando las divisiones, opera y cierra con una línea "Sonuç: <fracción>". No se documentan fases de RLHF ni DPO, ni el número de tokens de entrenamiento.

La innovación destacable no es arquitectónica sino de datos y de formato: el dataset enseña explícitamente el procedimiento (lectura del enunciado, conversión de expresiones como "bir buçuk" a 3/2, elección de la operación, simplificación) y el examen de evaluación se congeló con un hash antes de ejecutar ninguno de los dos modelos, lo que da validez al protocolo ciego.

## Capacidades

- Resolución de operaciones aritméticas con fracciones: suma, resta, multiplicación, división, comparación y simplificación.
- Conversión entre fracciones impropias y números mixtos, y lectura en turco de expresiones como "eksi iki tam yirmide bir".
- Detección de casos especiales: división por cero devuelve "tanımsız".
- Resolución de problemas verbales de una o dos fracciones (parte de un total, suma de cantidades, resto restante).
- Razonamiento paso a paso en turco con explicación del mínimo común múltiplo y del algoritmo de Euclides.
- Salida con formato fijo y parseable mediante la línea "Sonuç:".
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking explícito según la información disponible.
- Capacidad multilingüe limitada al turco; el autor informa de cero respuestas en otro idioma en los dos exámenes.

## Casos de uso

- Tutor de fracciones en turco para educación primaria y secundaria: el modelo explica cada paso (común denominador, Euclides, simplificación), lo que permite al alumno seguir el razonamiento y detectar dónde se equivoca.
- Corrección automática de ejercicios: la línea "Sonuç:" con formato fijo permite extraer la respuesta con una expresión regular y compararla con la solución en un pipeline de evaluación.
- Generación de soluciones explicadas para bancos de problemas: dado un enunciado en turco, produce la resolución completa lista para revisión humana.
- Asistente de matemáticas en aplicaciones de mensajería: con 4B de parámetros puede servirse en una GPU de consumo y responder a consultas de fracciones con latencia baja.
- Detección de errores conceptuales en material docente: al mostrar la lectura del enunciado y la operación elegida, un revisor puede localizar si el fallo está en la interpretación del texto o en el cálculo.
- Preprocesamiento en pipelines educativos: normaliza expresiones verbales turcas ("dokuzda dördü") a fracciones simbólicas que otros sistemas pueden consumir.
- Evaluación comparativa de adaptadores: sirve como referencia de cómo el cambio de base (1.5B a 4B) afecta a problemas verbales manteniendo datos y pasos constantes.

## Benchmarks y rendimiento

Los datos proceden de dos exámenes ciegos del autor (gercek4 y gercek5), con 120 preguntas cada uno y 24 preguntas puramente simbólicas. El examen gercek5 fue escrito por una sesión de IA distinta al generador del dataset y congelado antes de ejecutar los modelos.

| Métrica | v1.0 (Qwen2.5-1.5B) | v2.0 (Qwen3.5-4B) |
|---|---:|---:|
| Valor final correcto, examen nuevo (120) | 103/120 | 119/120 (99,2 %) |
| Valor final correcto excluyendo 7 preguntas solapadas con el entrenamiento (113) | 97/113 | 112/113 |
| Valor final correcto en las 24 simbólicas del examen nuevo | 22/24 | 24/24 |
| Respuestas con al menos una igualdad intermedia errónea (examen nuevo) | 14 | 1 |
| Valor final correcto, examen anterior (120) | 103/120 | 115/120 (95,8 %) |
| Valor final correcto en las 24 simbólicas del examen anterior | 21/24 | 23/24 |
| Respuestas con al menos una igualdad intermedia errónea (examen anterior) | 20 | 2 |
| Problemas verbales de combinación de dos cantidades | 4/10 | 10/10 |
| Problemas verbales de cantidad restante | 6/10 | 10/10 |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero la inferencia requiere cargar el base Qwen3.5-4B completo.
- En FP16/BF16 el base ocupa aproximadamente 8 GB de VRAM; en cuantización de 4 bits, alrededor de 2,5-3 GB.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 en FP16; en 4 bits también en GPUs de 8 GB.
- Para servicio concurrente se recomiendan A100 40 GB o H100, con vLLM o TGI y el adaptador LoRA cargado en caliente.
- Opciones de despliegue: transformers + peft (referencia), vLLM con soporte LoRA, TGI, llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Megazeka-Kesir v2.0 | 4B (base) + LoRA | no disponible | Fracciones en turco paso a paso | Apache 2.0 | Hugging Face (adaptador) |
| Megazeka-Kesir v1.0 | 1,5B (base) + LoRA | no disponible | Fracciones en turco paso a paso | Apache 2.0 | GitHub, etiqueta v1.0 |
| Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | no disponible en la información | Hugging Face (unsloth/Qwen3.5-4B) |
| Qwen2.5-1.5B-Instruct (base de v1.0) | 1,5B | no disponible en la información | Modelo generalista | no disponible en la información | Hugging Face |

La comparación directa solo es posible contra la v1.0 del mismo autor, que obtiene 103/120 frente a 119/120 en el examen nuevo. Frente a modelos generalistas del mismo tamaño no hay datos de benchmarks publicados en la información disponible.

## Limitaciones y advertencias

- Dominio muy restringido: está entrenado exclusivamente para fracciones y problemas verbales en turco; no debe usarse como modelo generalista.
- Riesgo de alucinación en enunciados fuera de distribución: el autor documenta que la v1.0 leyó "yüzmede" como "yüz = 100"; la v2.0 corrige ese caso, pero el riesgo persiste en problemas verbales no vistos.
- Aunque solo 1 de 120 respuestas del examen nuevo contiene una igualdad intermedia errónea, el valor final puede ser correcto con pasos intermedios dudosos; conviene validar el razonamiento, no solo la línea "Sonuç:".
- El examen de evaluación lo escribió otra IA y fue revisado manualmente, pero no es un benchmark independiente ni auditado por terceros.
- Solo turco: no se garantiza calidad en otros idiomas y no hay datos de rendimiento multilingüe.
- El repositorio contiene solo el adaptador; es obligatorio descargar el base unsloth/Qwen3.5-4B y respetar su licencia, que no se detalla en la información disponible.
- La licencia Apache 2.0 del adaptador permite uso comercial, pero la licencia del modelo base debe verificarse por separado antes de desplegar en producción.
- No hay información sobre longitud de contexto, cuantizaciones validadas, latencia ni throughput; estos datos deben medirse en el entorno de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-kesir-qwen2.5-1.5b-tr
- Model card de referencia: https://huggingface.co/pandakingpunc/megazeka-kesir-tr
- Dataset: https://huggingface.co/datasets/pandakingpunc/megazeka-kesir-tr-steps
- Repositorio GitHub (v2.0): https://github.com/pandakingpunc/megazeka-kesir/tree/v2.0
- Versión v1.0: https://github.com/pandakingpunc/megazeka-kesir/tree/v1.0
- Salidas del examen nuevo (gercek5): https://github.com/pandakingpunc/megazeka-kesir/blob/v2.0/reports/tahminler/v2-gercek5.jsonl
- Salidas del examen anterior (gercek4): https://github.com/pandakingpunc/megazeka-kesir/blob/v2.0/reports/tahminler/v2-gercek4.jsonl
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
