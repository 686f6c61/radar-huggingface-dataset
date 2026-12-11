# queelius/gpt-oss-20b-self-harmony-mirage

## Resumen

GPT-OSS 20B Self Harmony Mirage es un ajuste fino (fine-tuning) del modelo GPT-OSS 20B de OpenAI, publicado por el desarrollador queelius (Alexander Richard Towell, Southern Illinois University Edwardsville) como checkpoint merged en BF16 para la competicion White Circle Halo. El modelo parte de la exportacion BF16 que Unsloth realizo del GPT-OSS 20B original y ha sido entrenado mediante LoRA SFT sobre 69 trazas Harmony autogeneradas y verificadas por el propio modelo base, sin intervencion de profesores externos. El objetivo es mejorar el razonamiento matematico y la generacion de codigo en tareas de puzzles sinteticos.

La relevancia del modelo es experimental y academica: demuestra que un ajuste fino con datos auto-generados y filtrados por verificacion automatica (el programa generado debe imprimir el entero oracle exacto) puede mejorar sustancialmente el rendimiento en un dominio acotado. Segun la model card, el modelo pasa de un 11,82% a un 24,44% en el conjunto de evaluacion global de 990 problemas, y de un 24,00% a un 35,33% en familias de puzzles no vistas durante el entrenamiento.

Se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la ficha, orientado a reproducir el experimento y a servir de referencia en la competicion citada, no a un uso general en produccion. La arquitectura subyacente es la de GPT-OSS 20B (transformer denso, licencia Apache 2.0), con 20.914.757.184 parametros totales y un repositorio de 41,9 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de GPT-OSS 20B de OpenAI) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en BF16; el modelo base admite cuantizaciones derivadas, pero no se documentan aqui) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del GPT-OSS 20B de OpenAI, un transformer denso de aproximadamente 20,9 mil millones de parametros. El ajuste se realizo sobre la exportacion BF16 de Unsloth (revision `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`) mediante LoRA SFT durante tres epocas con tasa de aprendizaje 8e-5 sobre una GPU H200, usando la receta `harmony_mirage/configs/sft_arm2_self_harmony_aws_retrain.yaml` del repositorio Halo. La opcion `merge_expert_lora_on_save: true` genero el checkpoint merged `checkpoint-27`, con revision `a5b7060dd0cd8540fee989e9270ea209d8d5b3cb`.

El dataset de entrenamiento (`queelius/harmony-mirage-gptoss-halo`) se construyo con el propio modelo base: para cada tarea de entrenamiento se generaron cuatro intentos y se conservo una traza de analisis y codigo solo cuando el programa imprimia el entero oracle exacto y la conversacion cabia en el limite de tokens de entrenamiento. Se retuvieron 69 trazas verificadas en formato Harmony, sin profesores externos (las ramas teacher usaron soluciones de DeepSeek-V4.1-Flash, pero no esta rama). No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de estas 69 trazas.

## Capacidades

- Generacion de texto conversacional en formato Harmony (etiquetas de canal propias del ecosistema GPT-OSS).
- Razonamiento matematico y resolucion de puzzles aritmeticos y combinatorios, dominio principal del ajuste.
- Generacion de codigo ejecutable orientado a resolver problemas con salida verificable (el programa debe imprimir un entero concreto).
- Razonamiento multi-paso con trazas de analisis y codigo encadenadas.
- Capacidad de autocorreccion implicita: el proceso de entrenamiento selecciona trazas que terminan en respuesta correcta.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades multimodales, de audio o vision: no disponibles.
- Modo thinking explicito: no documentado mas alla del formato Harmony heredado.

## Casos de uso

- Investigacion en auto-entrenamiento: reproducir el experimento de destilacion auto-generada con verificacion automatica para estudiar como escala el rendimiento con el numero de trazas verificadas.
- Generacion de codigo para puzzles verificables: usar el modelo para producir programas que resuelvan problemas aritmeticos con salida comprobable, integrándolo en un harness que ejecute y valide la salida antes de aceptar la respuesta.
- Evaluacion comparativa de tecnicas de filtrado de datos: servir como brazo de referencia (self-trained) frente a brazos con profesores externos en experimentos de destilacion.
- Benchmark de razonamiento sintetico: emplear el modelo y el harness de evaluacion publicado para medir mejoras en familias de puzzles no vistas.
- Docencia e ilustracion de limitaciones: mostrar en cursos de IA como un ajuste fino estrecho mejora mucho en el dominio entrenado y falla en tareas vecinas (por ejemplo, sumas ponderadas de polinomios, donde obtuvo 0/120).
- Reproducibilidad de pipelines LoRA SFT: usar la receta publicada como plantilla para ajustar otros modelos GPT-OSS con `merge_expert_lora_on_save`.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 330 problemas retenidos, tres semillas, limite de generacion de 3.072 tokens y tres segundos de ejecucion por programa:

| Ambito | GPT-OSS base | Self Harmony |
|---|---:|---:|
| Global | 117/990 (11,82%) | 242/990 (24,44%) |
| En familia | 18/375 (4,80%) | 64/375 (17,07%) |
| Familias no vistas | 72/300 (24,00%) | 106/300 (35,33%) |
| Mezcla fresca | 27/315 (8,57%) | 72/315 (22,86%) |

El modelo alcanzo el limite de tokens en 596 ocasiones y obtuvo 0/120 en sumas ponderadas de polinomios. Estos resultados cubren exclusivamente esta suite de puzzles y una sola semilla de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 48-80 GB.
- En cuantizacion de 8 bits: en torno a 21-24 GB, viable en una RTX 4090 de 24 GB con margen ajustado.
- En cuantizacion de 4 bits: en torno a 12-14 GB, cabe en GPUs consumer de 16 GB o superiores (RTX 4080, 4090, etc.).
- GPU recomendadas para BF16: H100, H200 (la usada en entrenamiento), A100 80 GB.
- Despliegue: transformers (formato nativo del checkpoint); para cuantizacion, vLLM, TGI o llama.cpp con conversion previa a GGUF (no se publican GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la suite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS 20B Self Harmony Mirage | 20,9 B | no disponible | 24,44% global | Apache 2.0 | Hugging Face |
| GPT-OSS 20B (base) | 20,9 B | no disponible | 11,82% global | Apache 2.0 | Hugging Face |
| Ramas teacher con DeepSeek-V4.1-Flash (code only) | no disponible | no disponible | 12,42% | no disponible | no disponible |
| Ramas teacher con razonamiento comprimido | no disponible | no disponible | 14,55% | no disponible | no disponible |

La comparacion con alternativas de proposito general (por ejemplo, otros modelos de ~20 B en tareas estandar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste es muy estrecho: mejora en la suite de puzzles de la competicion, pero falla por completo en tareas vecinas como las sumas ponderadas de polinomios (0/120).
- El modelo alcanzo el limite de 3.072 tokens en 596 de las generaciones evaluadas, lo que indica tendencia a trazas largas y posible truncamiento.
- Los resultados provienen de una sola semilla de entrenamiento y una unica suite de evaluacion; la generalizacion a otros dominios no esta demostrada.
- Riesgo de alucinacion en dominios fuera del entrenamiento, ya que el ajuste se realizo sobre datos auto-generados y verificados solo por ejecucion de codigo.
- Sesgos conocidos: no documentados, pero hereda los del GPT-OSS 20B base.
- Idiomas soportados: no documentados; el entrenamiento se realizo presumiblemente en ingles.
- El codigo generado no debe ejecutarse en sistemas de produccion sin aislamiento (la propia model card lo advierte).
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin validacion en produccion y con cero adopcion registrada.
- El contenido de la model card incluye referencias a modelos y fechas no verificables de forma independiente (por ejemplo, Codex `gpt-6.2-astra` o `gemini-4-neon-high`); tratarlas con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/gpt-oss-20b-self-harmony-mirage
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/queelius/harmony-mirage-gptoss-halo
- Receta de entrenamiento (repositorio Halo): https://github.com/queelius/halo/blob/work-gptoss/harmony_mirage/configs/sft_arm2_self_harmony_aws_retrain.yaml
- Writeup y explorador (Space): https://huggingface.co/spaces/queelius/gptoss-harmony-mirage-arena
- ORCID del autor: https://orcid.org/0000-0001-6443-9897
