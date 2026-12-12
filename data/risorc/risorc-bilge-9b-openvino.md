# risorc/risorc-Bilge-9B-OpenVINO

## Resumen

risorc-Bilge-9B-OpenVINO es una cuantización no oficial del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación en informática y electrónica del consejo científico y tecnológico de Turquía). El modelo original es un transformer decoder-only de aproximadamente 9.000 millones de parámetros, entrenado principalmente para turco e inglés, y esta versión lo convierte al formato OpenVINO IR para su ejecución optimizada en CPU, GPU y NPU de Intel.

El trabajo lo firma el usuario risorc, que no ha realizado entrenamiento ni ajuste fino: solo ha llevado a cabo la conversión de formato y la compresión de pesos mediante NNCF. Se ofrecen dos variantes, int4 (5,28 GB) e int8 (9,06 GB), generadas con optimum-intel 2.4.0, OpenVINO 2026.5.1 y NNCF 3.5.0. Es relevante porque permite desplegar un modelo de casi 9B en hardware Intel sin GPU dedicada, con requisitos de memoria relativamente modestos.

Al tratarse de un modelo base (no instruct), no dispone de plantilla de chat: su función es continuar texto, no mantener conversaciones. Cualquier uso de tipo pregunta-respuesta requiere few-shot prompting. La licencia es la TÜBİTAK Bilge Community License (bilge-community-1.0), basada en Apache-2.0 con términos adicionales de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base, sin plantilla de chat) |
| Parametros totales | aproximadamente 9.000 millones (9B, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (compresion de pesos NNCF, 5,28 GB) e int8 (9,06 GB); el modelo original esta en BF16 |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, Apache-2.0 con terminos adicionales) |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel); el original en BF16 |
| Tamano del repo | 14,3 GB |
| Libreria | openvino (optimum-intel) |
| Tokens especiales | BOS `<|im_start|>` (id 0), EOS `<|im_end|>` (id 1) |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura interna del modelo original más allá de identificarlo como un modelo base de tipo text-generation. No se dispone de información sobre el número de capas, la dimensión oculta, el mecanismo de atención ni la composición del dataset de entrenamiento. Tampoco se documentan procesos de RLHF, DPO u otras fases de alineación; el hecho de que sea un modelo base sugiere que no se aplicó ajuste por preferencias.

Lo que sí está documentado es el proceso de cuantización: conversión a OpenVINO IR y compresión de pesos con NNCF (4 bits e 8 bits) usando optimum-intel 2.4.0, OpenVINO 2026.5.1 y NNCF 3.5.0. No hubo entrenamiento ni fine-tuning; los ficheros solo se modificaron por conversión de formato y cuantización. La model card advierte que la penalización por repetición de 1.1 (sugerida para texto libre) degrada gravemente el rendimiento en tareas numéricas: en GSM8K-TR la puntuación cayó de 57,5 a menos de 1 al aplicarla, por lo que recomienda desactivarla para números, código y formatos few-shot.

## Capacidades

- Generación y continuación de texto en turco e inglés, al ser un modelo base.
- Razonamiento matemático básico, medido en GSM8K-TR (ver sección de benchmarks).
- Respuesta a preguntas mediante few-shot prompting (no dispone de plantilla de chat).
- Ejecución en CPU, GPU y NPU de Intel gracias al formato OpenVINO IR.
- Dos niveles de cuantización para equilibrar memoria y precisión (int4 e int8).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Continuación de texto en turco en entornos con CPU Intel: el modelo puede generar texto libre a partir de un prefijo, útil para redacción asistida o generación de borradores, con la ventaja de ejecutarse sin GPU dedicada.
- Preguntas y respuestas con few-shot prompting: incluyendo varios ejemplos en el prompt se puede adaptar el modelo base a tareas de extracción o clasificación textual en turco e inglés.
- Procesamiento por lotes en servidores sin GPU: la variante int4 (5,28 GB) permite desplegar el modelo en máquinas con unos 7,5 GB de RAM, adecuado para pipelines de generación de texto a gran escala con requisitos moderados de latencia.
- Prototipado y experimentación local: la variante int4 cabe en equipos de sobremesa con memoria suficiente, lo que facilita pruebas de concepto sin infraestructura especializada.
- Evaluación comparativa de cuantizaciones: los datos publicados (GSM8K-TR) y el repositorio de benchmarks permiten estudiar el impacto de int4 frente a int8 en tareas numéricas.
- Investigación sobre modelos turcos: sirve como punto de partida para estudiar el comportamiento de un modelo base de 9B en turco bajo cuantización, aunque sin garantías de soporte oficial.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de la propia cuantización sobre GSM8K-TR (turco), no comparaciones con otros modelos:

| Variante | Tamano (GB) | Generacion (tok/s, EPYC 7C13, maquina cargada) | GSM8K-TR (primeros 100 problemas) |
|---|---:|---:|---:|
| OpenVINO-int4 | 5,28 | 5,78 | 53,00 (n=100) |
| OpenVINO-int8 | 9,06 | 2,17 | 71,43 (n=28) |
| BF16 (referencia) | no disponible | no disponible | 57,54 (conjunto completo de 1.319 problemas) |

El autor advierte que el subconjunto de 100 problemas es una prueba de humo y no una comparación precisa: la ejecución int8 se interrumpió al apagarse la máquina (n=28) y la cifra BF16 corresponde al conjunto completo, por lo que no son directamente comparables. No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

## Requisitos de hardware

- RAM estimada: aproximadamente el tamaño del fichero más 2 GB (int4 ≈ 7,5 GB; int8 ≈ 11 GB).
- GPU: el formato OpenVINO IR está pensado para CPU, GPU y NPU de Intel; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090).
- Cabe en equipos de consumo con memoria suficiente para la variante int4 (unos 7,5 GB de RAM); la int8 requiere unos 11 GB.
- Despliegue mediante optimum-intel (`OVModelForCausalLM`) con OpenVINO 2026.5.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento medido: 5,78 tok/s (int4) y 2,17 tok/s (int8) en un EPYC 7C13 con la máquina muy cargada, por lo que son cotas inferiores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| risorc-Bilge-9B-OpenVINO | ~9B | no disponible | OpenVINO IR (int4/int8) | bilge-community-1.0 | Hugging Face (cuantizacion no oficial) |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | BF16 | bilge-community-1.0 | Hugging Face (original) |
| Otras cuantizaciones de Bilge-9B de risorc | ~9B | no disponible | varios (ver coleccion del autor) | bilge-community-1.0 | Hugging Face |

No se dispone de datos sobre modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización no oficial: no está creada, probada, respaldada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Es un modelo base sin plantilla de chat: no mantiene conversaciones; para preguntas y respuestas hay que usar few-shot prompting.
- La penalización por repetición de 1.1 degrada el rendimiento numérico de forma drástica (GSM8K-TR de 57,5 a menos de 1); debe desactivarse para números, código y few-shot.
- Los benchmarks publicados son pruebas de humo con tamaños de muestra reducidos (n=100 y n=28) y no permiten comparaciones precisas.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo base, el riesgo de generación de contenido incorrecto es inherente.
- Idiomas limitados a turco e inglés; no se garantiza un buen rendimiento en castellano.
- La licencia bilge-community-1.0 incluye términos de uso aceptable adicionales a Apache-2.0; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM y solo puede usarse para identificar el origen del modelo.
- No se documenta soporte para GPU NVIDIA ni para frameworks distintos de OpenVINO/optimum-intel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-OpenVINO
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Colección de cuantizaciones del autor: https://huggingface.co/risorc
- Datos y scripts de benchmarks: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Sitio del autor: https://risorc.com
