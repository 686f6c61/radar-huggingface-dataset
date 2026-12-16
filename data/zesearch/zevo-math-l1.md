# Zesearch/Zevo-Math-L1

## Resumen

Zevo-Math-L1 es un modelo de lenguaje especializado en matematicas desarrollado por Zesearch mediante un proceso de evolucion autonoma de modelos en nivel de autonomia L1. El modelo parte de Qwen/Qwen2.5-Math-7B y se afina con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, para mejorar el razonamiento matemático. Se trata de la iteracion 7 seleccionada por validacion del run `e99db796-ad30-4d47-ae7a-7f4052286a27`.

El modelo tiene 7.615.616.512 parametros y se distribuye en formato safetensors compatible con la libreria transformers. Su relevancia radica en que documenta un flujo de evolucion autonoma reproducible, con journal publico de entrenamiento y evaluacion independiente, y muestra mejoras sustanciales frente al baseline inicial en pruebas de matematicas (54.46% de media en test frente a 31.05% del baseline).

La ficha se basa exclusivamente en la model card y los metadatos del Hub; no se dispone de informacion adicional sobre datos de entrenamiento, arquitectura interna detallada ni requisitos de hardware especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Math-7B, familia qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos completos en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Zevo-Math-L1 es un ajuste fino (finetune) de Qwen/Qwen2.5-Math-7B, un modelo transformer denso de 7.6 mil millones de parametros de la familia Qwen2. La arquitectura concreta, el numero de capas, cabezas de atencion y dimensiones no se detallan en la informacion disponible.

El entrenamiento se realizo mediante GRPO (Group Relative Policy Optimization), un metodo de aprendizaje por refuerzo que optimiza respuestas comparando grupos de generaciones. El proceso forma parte de un flujo de evolucion autonoma de nivel L1: Zevo elige los detalles de ejecucion, mientras que el usuario especifica el modelo base, los datos de entrenamiento y el metodo. Se selecciono la iteracion 7 como checkpoint retenido por validacion, no necesariamente la ultima iteracion entrenada. No se dispone de datos sobre volumen de tokens, composicion del dataset ni uso de RLHF/DPO adicional.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos.
- Razonamiento matematico de varios pasos, orientado a problemas de competicion y aritmetica.
- Conversacional: la model card incluye ejemplo de carga con chat template y mensajes de sistema/usuario.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como caracteristica documentada; el entrenamiento con GRPO favorece el razonamiento multi-paso en matematicas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Resolucion de problemas aritmeticos y algebraicos: el modelo puede generar soluciones paso a paso para ejercicios de primaria y secundaria, aprovechando su ajuste especifico con GRPO para matematicas.
- Generacion de ejercicios y soluciones para plataformas educativas: sirve para producir problemas con solucion verificable en ingles, aunque requiere revision humana por el riesgo de alucinacion.
- Evaluacion comparativa de tecnicas de RL: investigadores pueden usar el checkpoint y su journal publico para reproducir o comparar metodos de evolucion autonoma y GRPO.
- Investigacion sobre evolucion autonoma de modelos: el run publico con historial de entrenamiento permite estudiar decisiones de seleccion de checkpoint y su impacto en benchmarks.
- Prototipado de tutoria matematica en ingles: integrable via transformers con chat template para responder consultas de usuarios sobre problemas concretos.
- Benchmarking de razonamiento matematico: util como referencia en suites internas que midan GSM8K, MATH500, Minerva, Olympiad, AIME y AMC23.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes sobre la suite de evaluacion del run. La validacion y el test usan conjuntos distintos y no son intercambiables.

| Metrica | Valor (%) |
|---|---:|
| Media suite validacion | 57.10 |
| Media suite test | 54.46 |
| Baseline inicial test (comparacion del paper) | 31.05 |
| Human Ref. test (comparacion del paper) | 49.88 |

Benchmarks de validacion:

| Benchmark | Valor (%) |
|---|---:|
| val-omni | 26.84 |
| val-hendrycks | 87.35 |

Benchmarks de test:

| Benchmark | Valor (%) |
|---|---:|
| gsm8k | 91.43 |
| math500 | 78.80 |
| minerva | 33.82 |
| olympiad | 42.96 |
| aime2426 | 22.22 |
| amc23 | 57.50 |

La model card advierte que la comparacion con baseline y Human Ref. sigue las tablas del paper, que los baselines se promedian entre evaluaciones de referencia y que las comparaciones pueden implicar modelos base distintos. Human Ref. denota un checkpoint de referencia disenado por humanos, no precision humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo denso de 7.6B en safetensors, la carga en bf16 requiere aproximadamente 15 GB de VRAM; en cuantizacion de 8 bits, alrededor de 8 GB; en 4 bits, alrededor de 4-5 GB. Estos valores son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de 24 GB (RTX 4090, A5000) en bf16 con margen limitado, y en A100/H100 de 40-80 GB sin problema.
- Cabe en consumer GPU: previsiblemente si en RTX 4090 con bf16 o cuantizacion; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles. No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Math-L1 | 7.6B | No disponible | GSM8K 91.43%, MATH500 78.80% | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B (base) | 7.6B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Human Ref. (paper) | No disponible | No disponible | Test medio 49.88% | No disponible | No disponible |

La comparativa se limita a los datos de la model card: el modelo base Qwen2.5-Math-7B y el checkpoint de referencia humano del paper. No se dispone de resultados de benchmarks de Qwen2.5-Math-7B en la informacion proporcionada para una comparacion directa.

## Limitaciones y advertencias

- Sesgos conocidos: la model card advierte que las salidas pueden ser incorrectas o sesgadas; no se detallan sesgos especificos.
- Riesgo de alucinacion: explicito en la model card; los resultados de la suite no garantizan fiabilidad en entradas arbitrarias.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0, pero sujeta a la licencia y terminos del modelo base Qwen/Qwen2.5-Math-7B.
- Caveats para produccion: el modelo se publica para investigacion sobre evolucion autonoma de modelos; el checkpoint retenido es el seleccionado por validacion, no necesariamente la ultima iteracion; la evaluacion de test fue independiente y no se uso para seleccionar el checkpoint; validacion y test no son intercambiables; el ejemplo de generacion usa una longitud ilustrativa, no el presupuesto especifico de benchmarks.
- El release contiene pesos de inferencia, tokenizer, configuracion y metadatos de evaluacion; excluye estado del optimizador y logs internos de ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-Math-L1
- Paper: https://arxiv.org/pdf/2612.22933
- Run publico: https://console.zevoai.dev/runs/e99db796-ad30-4d47-ae7a-7f4052286a27?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Math: https://huggingface.co/collections/Zesearch/zevo-math-6b14a9ed5aa894b8be7969f6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B
