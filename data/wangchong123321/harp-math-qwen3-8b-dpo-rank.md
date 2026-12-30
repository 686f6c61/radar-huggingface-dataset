# wangchong123321/HARP-Math-Qwen3-8B-DPO-Rank

## Resumen

HARP-Math-Qwen3-8B-DPO-Rank es un modelo de lenguaje de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) desarrollado por el usuario wangchong123321 como parte del proyecto HARP-Math. Se trata de un ajuste fino de Qwen/Qwen3-8B-Base mediante una cadena de entrenamiento que combina SFT sobre 25.021 ejemplos y una fase posterior de DPO con 1.500 pares de preferencia, orientada específicamente a la generación de problemas de matemáticas de instituto en chino.

El modelo resuelve una tarea muy concreta: la generación de enunciados de problemas matemáticos sujetos a cuatro restricciones simultáneas (punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH). No es un modelo de resolución general de matemáticas, sino un generador de problemas con formato estructurado (enunciado, análisis y respuesta, cerrado con la marca `【命题结束】`). Su relevancia actual radica en que documenta una variante de ablación concreta del pipeline DPO: en lugar de pares binarios, se emplea un ranking de siete dimensiones (C/K/D/R/M/S/U, con puntuaciones 0/1/2) sobre cinco candidatos por condición, tomando el primero como *chosen* y el quinto como *rejected*.

El modelo se distribuye en formato safetensors con pesos bf16 ya fusionados, listo para cargar directamente con `transformers`, bajo licencia Apache 2.0 y con soporte declarado únicamente para chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), pesos fusionados en bf16 tras LoRA + DPO |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-8B-Base declara 32.768 tokens en su model card original; este dato no figura en la ficha del autor) |
| Tipos de cuantizacion | No disponible en el repositorio (solo pesos bf16 fusionados); el entrenamiento DPO empleo LoRA r16 con cuantizacion 4-bit NF4 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado) |
| Tamano del repositorio | 16,4 GB |
| Modelo base | Qwen/Qwen3-8B-Base |
| Pipeline | text-generation |
| Libreria | transformers |
| Descargas / likes | 88 descargas, 0 likes (a 30-12-2026) |
| Fecha de creacion | 2026-12-08 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B-Base, un transformer decoder-only de 8.190.735.360 parámetros. Sobre esa base, el autor aplica una cadena de dos etapas: primero un SFT con 25.021 ejemplos del proyecto HARP-Math y después una fase DPO. En la fase DPO se emplea LoRA con rango 16 (r16), cuantizacion 4-bit NF4, beta = 0,1 y una sola época de entrenamiento, exactamente la misma configuracion que el metodo principal del proyecto; la unica variacion es el mecanismo de construccion de pares.

La innovacion de esta variante es el emparejamiento por ranking: para cada condición se generan cinco candidatos y un juez externo (denominado GPT-6.1 Sol en la model card) puntua cada candidato en siete dimensiones (C/K/D/R/M/S/U) con valores 0, 1 o 2. El candidato con mejor posición se usa como *chosen* y el quinto como *rejected*, generando 1.500 pares de preferencia. La model card indica que las puntuaciones completas de los cinco candidatos están publicadas en el repositorio de datos. Los pesos finales se han fusionado y exportado en bf16, de modo que el usuario no necesita aplicar adaptadores LoRA.

## Capacidades

- Generacion de enunciados de problemas de matematicas en chino, orientados a contenido de instituto.
- Generacion condicionada por cuatro restricciones simultaneas: punto de conocimiento, nivel de dificultad, competencia matematica (素养 matematica) y categoria de tarea MATH.
- Salida estructurada en tres secciones: enunciado (题干), analisis o desarrollo (解析) y respuesta (答案), cerrada con la marca `【命题结束】`.
- Generacion de texto conversacional con la plantilla de chat de Qwen.
- Aprendizaje por preferencias mediante DPO, que penaliza candidatos de baja calidad segun las siete dimensiones del juez.
- Longitud de generacion recomendada de hasta 4.096 tokens nuevos, con temperatura sugerida de 0,8.
- Capacidad de tool calling, agentes, razonamiento multi-paso, vision y audio: no disponible o no declarado en la ficha del autor.
- Capacidades multilingues: no declaradas; el modelo solo lista chino como idioma soportado.

## Casos de uso

- Generacion automatica de bancos de problemas para editoriales educativas: el modelo produzca enunciados de matemáticas de instituto ajustados a un punto de conocimiento y una dificultad determinados, con el formato de enunciado, análisis y respuesta ya resuelto, lo que evita trabajo editorial de reestructuracion.
- Creacion de conjuntos de entrenamiento para modelos de resolución matemática: el pipeline puede generar miles de problemas etiquetados por categoría MATH y nivel de dificultad, y los problemas resultantes sirven como datos sintéticos para entrenar o evaluar solucionadores.
- Evaluacion controlada por dificultad en plataformas de ejercicios adaptativos: al aceptar el nivel de dificultad como restricción explícita, el modelo permite generar items para alumnos con perfiles distintos sin pasar por un etiquetado manual posterior.
- Pruebas de estrés de pipelines de evaluacion matemática: la condición de "categoría de tarea MATH" permite producir items dirigidos a subdominios concretos (algebra, geometria, número, etc.) para comprobar la cobertura de un banco de evaluación existente.
- Investigacion en alineacion con preferencias: el modelo es un punto de comparacion util para estudiar el efecto de construir pares DPO por ranking de siete dimensiones frente a pares binarios, dado que el autor declara explicitamente que este repositorio es la línea base Rank.
- Generacion de borradores pedagogicos para docentes: el docente introduce el tema y la dificultad deseados y obtiene un problema con desarrollo y solucion, que después revisa y edita antes de publicarlo en aula.
- Analisis de sesgos del juez: comparando las puntuaciones de siete dimensiones publicadas en el dataset con las preferencias aprendidas, se puede estudiar hasta que punto el DPO hereda el sesgo del modelo juez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de calidad de generación de problemas. Tampoco se documentan comparaciones numericas frente al SFT base ni frente a otras variantes de emparejamiento DPO.

## Requisitos de hardware

- VRAM estimada en bf16 (pesos de ~16,4 GB más activaciones): del orden de 18-22 GB para inferencia con contexto corto y batch pequeño; no disponible una cifra oficial.
- VRAM estimada en cuantizacion de 8 bits: del orden de 10-12 GB; en 4 bits (NF4/GPTQ), del orden de 6-8 GB. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas para bf16: A100 40 GB, H100, L40S o RTX 6000 Ada; cabe con holgura en tarjetas de 24 GB como RTX 4090 siempre que se cuantifique o se limite la longitud de contexto.
- GPU de consumo: cabe en RTX 3090/4090 en 4 u 8 bits; en bf16 puede ser ajustado en 24 GB.
- Opciones de despliegue: `transformers` (metodo documentado por el autor), vLLM y TGI (la ficha incluye el tag `text-generation-inference` y `endpoints_compatible`), además de formatos derivados convertidos a GGUF para llama.cpp u Ollama si el usuario los genera.
- Latencia y throughput: no disponible; el autor solo recomienda `max_new_tokens 4096` y `temperature 0.8` sin ofrecer medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-DPO-Rank | 8.190 M | No disponible | Generacion de problemas de matematicas (zh) | Apache 2.0 | HF, 88 descargas |
| Qwen/Qwen3-8B-Base | ~8.190 M | 32.768 | Modelo base general | Apache 2.0 | HF, ampliamente distribuido |
| HARP-Math SFT (prefase del proyecto) | ~8.190 M | No disponible | Generacion de problemas de matematicas (zh) | Apache 2.0 (segun modelo base) | Referenciado en la ficha, repo no enlazado |
| Variante DPO con pares binarios del proyecto | ~8.190 M | No disponible | Generacion de problemas de matematicas (zh) | Apache 2.0 (segun modelo base) | No disponible |

La comparativa mas util es interna al proyecto: este repositorio es la linea base de ranking frente a otras variantes de construccion de pares. No se han encontrado modelos publicos comparables en la informacion disponible para la tarea concreta de generacion condicionada de problemas en chino.

## Limitaciones y advertencias

- El modelo esta destinado solo a generacion de problemas de matematicas de instituto en chino; no es un modelo general de resolucion matematica ni de generacion de texto en otros dominios.
- El entrenamiento se realizo sobre 25.021 ejemplos de SFT y 1.500 pares DPO; el conjunto es reducido y la especializacion es estrecha.
- El proceso de preferencias depende de un juez externo (GPT-6.1 Sol) con su propio ruido de puntuacion; la model card lo advierte explicitamente.
- Solo se declara soporte de chino; el comportamiento en castellano u otros idiomas no esta validado.
- No se documenta ningún benchmark de calidad ni de seguridad, por lo que no existe evidencia publicada del rendimiento real frente a la prefase SFT.
- La tarea de "按条件出题" exige respetar cuatro restricciones simultaneas; el modelo puede relajar alguna de ellas en condiciones dificiles.
- La salida depende de la marca `【命题结束】`; cualquier integracion en producción debe analizar y validar el formato en lugar de asumir que siempre se genera correctamente.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar los terminos del modelo base Qwen3-8B-Base, que también es Apache 2.0.
- El repositorio tiene 0 likes y 88 descargas, lo que sugiere que no ha sido validado por terceros; conviene realizar evaluaciones propias antes de producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-DPO-Rank
- Data set de pares de preferencia y puntuaciones de cinco candidatos en siete dimensiones: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
