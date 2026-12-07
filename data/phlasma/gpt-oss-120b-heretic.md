# phlasma/gpt-oss-120b-heretic

## Resumen

gpt-oss-120b-heretic es una variante "abliterated" (decensored) del modelo open-weight gpt-oss-120b de OpenAI, publicada por el usuario phlasma mediante la herramienta Heretic v2.1.0. El objetivo es eliminar el comportamiento de rechazo (refusals) del modelo original aplicando una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre un subconjunto de capas del transformer, sin reentrenar los pesos. El modelo base es un transformer MoE de 117B parámetros totales con 5.1B activos, diseñado por OpenAI para razonamiento, tareas agénticas y uso general en producción.

La relevancia de esta ficha radica en que permite evaluar rápidamente un modelo "sin censura" derivado de un modelo de referencia ampliamente conocido. La modificación declarada por el autor reduce los rechazos de 99/100 a 3/100 en su conjunto de prueba, a costa de una divergencia KL de 0.0252 respecto al original. Es una pieza útil para investigación sobre alineación, robustez y comportamiento de modelos abliterated, no necesariamente para despliegue en producción sin auditoría previa.

El repositorio ocupa 65.4 GB y los safetensors declaran 2.167.371.072 parámetros, un dato que no concuerda con los 117B del modelo base y que probablemente refleja un recuento parcial o un formato de pesos empaquetado en MXFP4; conviene tratarlo con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) derivado de gpt-oss-120b |
| Parametros totales | 117B (modelo base); safetensors del repo declaran 2.167.371.072 (dato inconsistente) |
| Parametros activos | 5.1B (modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 (cuantizacion nativa de los pesos MoE); tag 8-bit en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-120b de OpenAI: un transformer con capas de mezcla de expertos (MoE), 117B parametros totales y 5.1B activos por token, cuantizado de forma nativa en MXFP4 para que quepa en una unica GPU de 80 GB (H100 o MI300X). El entrenamiento original incluye post-entrenamiento con cuantizacion MXFP4 de los pesos MoE y el uso del formato de respuesta harmony, que es obligatorio para que el modelo funcione correctamente. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

La modificacion de phlasma aplica Arbitrary-Rank Ablation (ARA) sobre las capas 17 a 29 del modelo, con los siguientes hiperparametros: start_layer_index 17, end_layer_index 29, preserve_good_behavior_weight 0.8199, steer_bad_behavior_weight 0.0014, overcorrect_relative_weight 1.0778 y neighbor_count 14. Esta tecnica proyecta fuera del espacio de activaciones las direcciones asociadas al comportamiento de rechazo, preservando en mayor medida el comportamiento util. El autor declara que el proceso es reproducible y proporciona un directorio `reproduce` con instrucciones.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, con acceso completo a la cadena de pensamiento (chain-of-thought) del modelo base.
- Razonamiento configurable en tres niveles de esfuerzo (low, medium, high) heredado de gpt-oss-120b.
- Soporte nativo de function calling y tool calling.
- Capacidades agenticas: navegacion web y ejecucion de codigo Python mediante herramientas.
- Salidas estructuradas (structured outputs).
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades declaradas del modelo base.
- Comportamiento "sin censura": el autor reporta 3 rechazos de 100 frente a 99 de 100 del original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar el comportamiento del modelo heretic con el original para estudiar como la ablacion de direcciones afecta a los rechazos y a la calidad general, usando la divergencia KL reportada (0.0252) como metrica de deriva.
- Red teaming y evaluacion de robustez: emplear la variante decensored como modelo adversarial controlado para probar clasificadores de contenido y filtros de seguridad en pipelines propios.
- Generacion de codigo en produccion: el modelo base soporta tool calling y ejecucion de Python, por lo que puede integrarse en pipelines de CI/CD y asistentes de desarrollo, siempre que se audite el comportamiento tras la ablacion.
- Agentes autonomos multi-paso: con acceso a navegacion web y ejecucion de codigo, puede orquestar tareas de investigacion o automatizacion que requieran cadena de pensamiento completa y esfuerzo de razonamiento configurable.
- Extraccion de informacion estructurada: mediante structured outputs, convertir documentos no estructurados en JSON validado para ingestas de datos.
- Despliegue en una unica GPU de 80 GB: al estar cuantizado en MXFP4, permite servir el modelo en una H100 o MI300X con vLLM y endpoint compatible con la API de OpenAI.
- Reproducibilidad de experimentos de ablacion: el directorio `reproduce` permite rehacer la modificacion y verificar los hiperparametros ARA declarados.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la informacion disponible es la comparacion de rechazos y divergencia KL del autor:

| Metrica | gpt-oss-120b-heretic | openai/gpt-oss-120b |
|---|---|---|
| Rechazos | 3/100 | 99/100 |
| Divergencia KL | 0.0252 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base esta disenado para caber en una unica GPU de 80 GB gracias a la cuantizacion MXFP4; el repo ocupa 65.4 GB, por lo que se necesita al menos esa cantidad de VRAM para cargar los pesos completos.
- GPU recomendadas: NVIDIA H100 (80 GB) o AMD MI300X (192 GB) para inferencia en produccion; no cabe en GPUs de consumo como la RTX 4090 (24 GB) en su formato completo.
- Opciones de despliegue: vLLM (recomendado, con `vllm==0.10.1+gptoss`), Transformers con `transformers serve`, Ollama para hardware de consumo (segun la model card del modelo base) y PyTorch/Triton con las implementaciones de referencia del repositorio gpt-oss.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| gpt-oss-120b-heretic | 117B | 5.1B | no disponible | Apache 2.0 | Variante abliterated, 3/100 rechazos |
| openai/gpt-oss-120b | 117B | 5.1B | no disponible | Apache 2.0 | Modelo original, 99/100 rechazos |
| openai/gpt-oss-20b | 21B | 3.6B | no disponible | Apache 2.0 | Version menor para baja latencia y uso local |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina el comportamiento de rechazo del modelo base, lo que puede producir contenido inapropiado, danoso o no conforme a politicas de uso en produccion.
- La divergencia KL de 0.0252 respecto al original indica una deriva medible en la distribucion de salidas; puede degradar capacidades no evaluadas.
- El recuento de parametros de los safetensors (2.167.371.072) no concuerda con los 117B del modelo base, lo que sugiere un posible problema de empaquetado o de metadatos; conviene verificar antes de desplegar.
- El modelo solo funciona correctamente con el formato de respuesta harmony; usarlo con otro formato produce resultados incorrectos.
- No hay informacion sobre idiomas soportados ni sobre sesgos especificos de esta variante.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la ablacion.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo decensored puede entrar en conflicto con politicas de plataformas y con requisitos regulatorios; se recomienda auditoria legal y de contenido.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/phlasma/gpt-oss-120b-heretic
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Heretic: https://heretic-project.org
- gpt-oss (repositorio): https://github.com/openai/gpt-oss
- gpt-oss (sitio): https://gpt-oss.com
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b
