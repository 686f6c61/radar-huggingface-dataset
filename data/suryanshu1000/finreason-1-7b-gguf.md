# Suryanshu1000/finreason-1.7b-gguf

## Resumen

FinReason 1.7B es un ajuste fino del modelo Qwen/Qwen3-1.7B orientado al razonamiento numerico sobre documentos financieros. Lo desarrolla Suryanshu1000 y se distribuye en Hugging Face como adaptadores LoRA y como un GGUF cuantizado en 8 bits (finreason-q8_0.gguf) que puede ejecutarse en CPU con llama.cpp. La tarea objetivo es concreta: dado el texto y las tablas de una pagina de un informe financiero junto con una pregunta, el modelo genera un programa de calculo en el formato de FinQA (por ejemplo, subtract(5829, 5735), divide(#0, 5735)) que despues ejecuta un interprete propio para obtener la respuesta numerica.

El modelo se entrena en dos fases: primero con QLoRA supervisado sobre el split de entrenamiento de FinQA (menos un 10% reservado a validacion) y despues con GRPO usando una recompensa basada en la ejecucion del programa. La propuesta es relevante como estudio reproducible de fine-tuning y aprendizaje por refuerzo en modelos pequenos, no como modelo de produccion generalista. El contexto disponible no especifica la longitud de contexto del modelo base ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-1.7B) |
| Parametros totales | no disponible (el ID indica 1.7B, pero el recuento no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF de 8 bits); adaptadores LoRA en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA), GGUF (finreason-q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso, y se adapta mediante QLoRA (LoRA cuantizado). La primera fase es aprendizaje supervisado sobre el split de entrenamiento de FinQA, excluyendo un 10% para validacion. La segunda fase aplica GRPO (Group Relative Policy Optimization) con una recompensa discreta basada en la ejecucion del programa generado: 1.0 si la respuesta ejecutada es correcta, 0.1 si el programa es valido pero el resultado es incorrecto, y 0 si el programa no es valido o no se puede ejecutar.

La innovacion tecnica principal no esta en la arquitectura sino en el bucle de evaluacion: el modelo no responde con texto libre, sino con un programa de calculo en el DSL de FinQA que un interprete externo ejecuta. Esto convierte la exactitud de ejecucion (execution accuracy) en la metrica principal y permite usar esa misma senal como recompensa en RL. El repositorio incluye el prompt format y el interprete necesarios para reproducir el pipeline.

## Capacidades

- Generacion de programas de calculo en el DSL de FinQA a partir de texto y tablas de una pagina de informe financiero.
- Razonamiento numerico de varios pasos (operaciones encadenadas con referencias como #0).
- Aprendizaje por refuerzo con recompensa de ejecucion (GRPO) ademas del ajuste supervisado.
- Ejecucion en CPU mediante llama.cpp con el GGUF de 8 bits.
- Distribucion en dos variantes: adaptador SFT (lora-adapter) y adaptador SFT + GRPO (grpo-lora-adapter).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Extraccion de metricas de estados financieros: dado el texto y la tabla de una pagina de un 10-K o informe anual, el modelo genera el programa que calcula margenes, variaciones interanuales o ratios, y el interprete devuelve el valor numerico.
- Analisis de variaciones (variance analysis): comparar cifras entre dos periodos de una misma pagina mediante programas como subtract(5829, 5735), divide(#0, 5735) para obtener el porcentaje de cambio.
- Validacion de calculos en pipelines de reporting: integrar el modelo y su interprete como paso de verificacion de cifras derivadas antes de publicar un informe.
- Prototipado de asistentes de analisis financiero: el modelo sirve como componente de razonamiento numerico en demos y pruebas de concepto, con la advertencia de revisar cada respuesta contra la fuente.
- Investigacion en fine-tuning y RL para modelos pequenos: el repositorio publica codigo, entrenamiento y resultados, lo que permite reproducir el efecto de QLoRA y GRPO sobre un modelo de 1.7B.
- Ejecucion en entornos sin GPU: el GGUF Q8_0 corre en CPU con llama.cpp, adecuado para pruebas locales y entornos de desarrollo con recursos limitados.
- Evaluacion comparativa de tecnicas de RL: la recompensa por ejecucion (1.0 / 0.1 / 0) es un caso de estudio reutilizable para disenar recompensas en tareas de calculo verificable.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de FinQA (1.147 preguntas), metrica de execution accuracy:

| Modelo / configuracion | Execution accuracy |
|---|---|
| Qwen3-1.7B, 3-shot sin entrenamiento | 29.1% |
| FinReason SFT (lora-adapter, finreason-q8_0.gguf) | 65.0% |
| FinReason SFT + GRPO (grpo-lora-adapter) | 65.4% |

El salto principal proviene del ajuste supervisado (+35.9 puntos); GRPO anade una mejora marginal de +0.4 puntos. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el autor indica que el GGUF Q8_0 corre en CPU con llama.cpp. El tamano del repo es de 1.9 GB, lo que da una referencia aproximada del peso en disco del GGUF.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; el modelo base es de 1.7B y el GGUF de 8 bits, pero no hay datos verificados de VRAM.
- Opciones de despliegue: llama.cpp (CPU, con el GGUF Q8_0); el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FinQA execution accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinReason 1.7B (SFT) | no verificado (ID: 1.7B) | no disponible | 65.0% | Apache-2.0 | GGUF + LoRA en HF |
| FinReason 1.7B (SFT + GRPO) | no verificado (ID: 1.7B) | no disponible | 65.4% | Apache-2.0 | LoRA en HF |
| Qwen3-1.7B (base, 3-shot) | 1.7B | no disponible | 29.1% | Apache-2.0 | HF |
| Otros modelos de razonamiento financiero | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base sin entrenamiento. No hay datos de modelos alternativos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Procesa una sola pagina a la vez: no hay recuperacion (retrieval) sobre informes completos.
- Aproximadamente el 5% de las paginas de FinQA superan el presupuesto de contexto y se recortan, lo que puede degradar la respuesta en esos casos.
- Entrenado y evaluado sobre un unico dataset de presentaciones estadounidenses (FinQA, Chen et al., 2021); la generalizacion a otros formatos o paises no esta demostrada.
- Riesgo de alucinacion en cifras y programas: el propio autor recomienda verificar cada respuesta contra la fuente.
- No es asesoramiento financiero; uso previsto como demo y estudio de fine-tuning y RL.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero FinQA se distribuye bajo MIT por sus autores; conviene revisar las condiciones de los datos si se reutilizan.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del ID.
- Idiomas soportados no documentados; el entrenamiento se realiza sobre un dataset en ingles.
- El modelo esta orientado a generar programas en un DSL concreto; fuera de ese formato o tarea su utilidad no esta evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suryanshu1000/finreason-1.7b-gguf
- Codigo, entrenamiento y resultados: https://github.com/Suryanshu24052006/Finreason
- Ejemplos resueltos (Space): https://huggingface.co/spaces/Suryanshu1000/finreason
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset FinQA (Chen et al., 2021): no disponible como enlace en la informacion proporcionada
