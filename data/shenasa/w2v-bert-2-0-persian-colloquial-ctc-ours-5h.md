# shenasa/w2v-bert-2.0-persian-colloquial-ctc-ours-5h

## Resumen

w2v-BERT 2.0 + CTC para persa coloquial es un modelo experimental de reconocimiento automatico del habla (ASR) desarrollado por el autor de Hugging Face `shenasa` (Akhavanpour y Mahdi). Se trata de un ajuste fino del modelo multilingue `facebook/w2v-bert-2.0` sobre datos de radio persa verificados por consenso y un pequeno conjunto de enunciados leidos. Su proposito es servir como punto de comparacion en el estudio del efecto de la cantidad de datos de entrenamiento sobre el rendimiento en persa coloquial.

El modelo es una version intermedia de Shenasa-ASR-v1: emplea la misma arquitectura w2v-BERT 2.0 con cabecera CTC, pero se entrena con 5 horas de habla de radio verificada en lugar de las 15,8 horas del modelo principal. Cuenta con aproximadamente 605,7 millones de parametros y un repositorio de 1,2 GB en formato safetensors.

Es relevante en el contexto de la investigacion sobre adaptacion de modelos de voz multilingues a variedades dialectales o coloquiales con recursos limitados, y sobre las tecnicas de verificacion de etiquetas y normalizacion ortografica. El autor recomienda explicitamente usar Shenasa-ASR-v1 para aplicaciones reales, reservando este modelo para experimentos comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 con cabecera CTC (transformers) |
| Parametros totales | 605.747.076 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos almacenados en fp16; se indica llamar a `.float()` en CPU) |
| Idiomas soportados | persa (fa), incluyendo registro coloquial |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura w2v-BERT 2.0 de Facebook, un modelo de representacion de voz auto-supervisado que combina aprendizaje contrastivo con modelado enmascarado, al que se anade una cabeza de clasificacion CTC para la transcripcion directa de audio a texto. El ajuste fino parte de los pesos de `facebook/w2v-bert-2.0`.

El entrenamiento combina 130 enunciados leidos en persa coloquial (particion de prompts no vistos, repetidos 5 veces) con habla de radio verificada por consenso procedente del corpus Hamtech (`shenasa/persian-radio-verified-asr`), sumando aproximadamente 5 horas de radio mas los enunciados leidos. Los hiperparametros reportados son: tasa de aprendizaje 5e-5, batch de 8x2, 8 epocas. Las etiquetas de radio estan verificadas de forma automatica (6,9 % de WER frente a correccion humana en 300 clips), no por transcripcion humana directa. El modelo forma parte del articulo *Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian*.

## Capacidades

- Reconocimiento automatico del habla (ASR) en persa, con enfasis en registro coloquial.
- Transcripcion de audio a texto mediante decodificacion CTC.
- Manejo de habla leida, habla de radio y, en menor medida, habla espontanea.
- Compatible con la libreria `transformers` y con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.
- Capacidad multilingue limitada al persa (etiqueta de idioma `fa`).

## Casos de uso

- Investigacion comparativa sobre cantidad de datos: sirve como punto de referencia frente a Shenasa-ASR-v1 para medir el impacto de pasar de 5 h a 15,8 h de radio verificada en el WER.
- Transcripcion de emisiones de radio en persa coloquial: adecuado para audio de locucion con registro informal, donde el modelo principal esta disenado para produccion y este para analisis.
- Prototipado de pipelines ASR en `transformers`: integrable en scripts de evaluacion y en el repositorio de codigo del articulo para reproducir resultados.
- Estudio de normalizacion ortografica: las metricas reportadas con normalizacion basica y estandar permiten analizar el efecto de la ortografia en la evaluacion.
- Generacion de transcripciones de bajo coste en entornos de investigacion con licencia MIT, sin restricciones de uso comercial.
- Benchmark de modelos de voz multilingues adaptados a variedades dialectales: util como linea base en experimentos de adaptacion.

## Benchmarks y rendimiento

Resultados de WER en porcentaje (normalizacion basica / estandar), sobre referencias verificadas por humanos:

| Conjunto de evaluacion | WER basico | WER estandar |
|---|---|---|
| Test de habla leida | 10,6 | 9,3 |
| Test de radio | 22,0 | 20,5 |
| Habla espontanea | 30,2 | 27,9 |
| Common Voice | 36,8 | no disponible |

No se proporcionan comparaciones numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,2-1,5 GB de pesos mas overhead de activaciones; en CPU puede ejecutarse llamando a `.float()`.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente dado el tamano del modelo; A100 o H100 no son necesarias.
- Cabe holgadamente en GPU consumer, incluso en modelos con 8 GB o menos.
- Opciones de despliegue: `transformers` (libreria nativa), potencialmente `vLLM` no aplica (no es un modelo de lenguaje); `llama.cpp` y `Ollama` no estan orientados a este tipo de modelo; se puede servir mediante pipelines de `transformers` o `TGI` si se adapta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER persa coloquial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (5 h radio) | 605,7 M | no disponible | 30,2 / 27,9 (espontaneo) | MIT | Hugging Face |
| Shenasa-ASR-v1 (15,8 h radio) | no disponible | no disponible | mejor que este segun el autor (no se aportan cifras) | MIT (presumible) | Hugging Face |
| facebook/w2v-bert-2.0 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada; la comparacion con Shenasa-ASR-v1 se limita a la indicacion cualitativa del autor de que este ultimo es superior.

## Limitaciones y advertencias

- Entrenado con aproximadamente 16 h de radio mas 130 enunciados leidos; en conversacion espontanea queda por detras de modelos entrenados con corpus persas mucho mayores.
- El conjunto de test de habla leida es muy pequeno (30 enunciados); los intervalos de confianza se recogen en el articulo.
- Las etiquetas de radio estan verificadas de forma automatica (6,9 % de WER frente a correccion humana en 300 clips), no por transcripcion humana.
- Version de investigacion: el autor no garantiza su uso en produccion y recomienda Shenasa-ASR-v1 para aplicaciones.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, aunque es esperable en modelos ASR con datos limitados.
- Licencia MIT: permite uso comercial, pero sin garantias implicitas.
- Idiomas: unicamente persa; no se documenta soporte para otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shenasa/w2v-bert-2.0-persian-colloquial-ctc-ours-5h
- Modelo principal Shenasa-ASR-v1: https://huggingface.co/shenasa/shenasa-asr-v1
- Dataset de radio verificado: https://huggingface.co/datasets/shenasa/persian-radio-verified-asr
- Codigo y scripts de evaluacion: https://github.com/Alireza-Akhavan/asr_icee
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
