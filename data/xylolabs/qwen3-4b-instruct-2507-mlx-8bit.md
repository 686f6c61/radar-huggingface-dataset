# Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple. El modelo base es un transformer denso de 4.022 millones de parametros (4,02 B) afinado para instrucciones, y esta version preserva la licencia Apache 2.0 del original. Su relevancia radica en que permite ejecutar un modelo de 4 B en hardware Apple Silicon con una fidelidad muy alta respecto al BF16 de referencia.

El trabajo de Xylolabs no es un simple redondeo de pesos: la model card documenta una evaluacion comparativa frente a las cuantizaciones de 3, 4 y 6 bits del mismo autor, midiendo divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out. Los resultados sitúan a la variante de 8 bits practicamente a la par del BF16 (KL de 0,000614 y top-1 del 98,63% en WikiText-2), lo que la convierte en la opcion de referencia cuando la fidelidad prima sobre el ahorro de memoria.

El paquete ocupa 4,3 GB y esta pensado para Macs con memoria unificada amplia, con una ventana de contexto declarada de 32K tokens. La libreria recomendada es mlx-lm 0.32.2. No se han publicado datos de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas documentadas son de fidelidad de cuantizacion, no de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507), cuantizado en 8 bits para MLX |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica tambien 3, 4 y 6 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 4,3 GB |
| Libreria de inferencia | mlx-lm 0.32.2 |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507: un transformer denso de 4,02 B de parametros afinado para seguir instrucciones, sin mezcla de expertos. Sobre esa base, Xylolabs aplica una cuantizacion de 8 bits orientada al runtime MLX de Apple, que explota la memoria unificada de los chips de la serie M. La model card no detalla el algoritmo de cuantizacion mas alla de la etiqueta 8-bit y la referencia a su pipeline tensix-bfp-gptq en GitHub.

En cuanto a entrenamiento, la informacion disponible no incluye datos sobre tokens de preentrenamiento, composicion del dataset ni etapas de RLHF o DPO del modelo base; esos detalles corresponden a la model card original de Qwen y no se reproducen aqui. La innovacion documentada por Xylolabs es la evaluacion de fidelidad: compara cada nivel de cuantizacion contra el BF16 de referencia con divergencia KL y acuerdo top-1 en tres conjuntos (WikiText-2, chat y held-out), lo que permite elegir el tamano de archivo en funcion del error aceptable.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo instruct de Qwen3.
- Razonamiento y matematicas a nivel de modelo de 4 B, segun las capacidades del base (sin benchmarks publicados en esta ficha).
- Generacion de codigo, sujeta a las limitaciones de un modelo de 4 B.
- Seguimiento de instrucciones en formato chat.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Modo thinking: no confirmado en la informacion disponible para esta variante.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx_lm.generate` en un Apple Silicon para validar prompts y flujos conversacionales sin depender de la nube, gracias a los 4,3 GB de pesos y la integracion con mlx-lm.
- Sustituto de alta fidelidad del BF16: cuando se necesita un comportamiento practicamente identico al modelo original (top-1 del 98,63% en WikiText-2) pero con un archivo mas manejable, esta variante de 8 bits es la opcion indicada frente a las de 4 o 6 bits.
- Asistentes de documentacion y resumen: con 32K tokens de contexto se pueden procesar documentos largos y generar resumenes o respuestas sobre ellos en local.
- Generacion de codigo en entornos de desarrollo con Apple Silicon: integrar el modelo en editores o scripts de automatizacion mediante mlx-lm para autocompletado y explicacion de fragmentos.
- Educacion e investigacion: estudiar el efecto de la cuantizacion comparando esta variante con las de 3, 4 y 6 bits del mismo autor usando las metricas KL y top-1 publicadas.
- Chatbot de soporte interno: desplegar un asistente conversacional en una maquina de sobremesa Apple para consultas internas, sin coste de API y con datos que no salen del equipo.
- Evaluacion de pipelines MLX: usar el modelo como banco de pruebas para medir latencia y throughput en distintas configuraciones de memoria unificada antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente al BF16 de referencia (no benchmarks de tarea):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,000614 | 98,63% | 0,000708 | 98,69% | 0,000567 | 98,96% |
| Xylolabs MLX 6-bit | 3,366 GB | 0,002537 | 97,09% | 0,002420 | 97,57% | 0,002365 | 97,41% |
| Xylolabs MLX 4-bit | 2,318 GB | 0,061853 | 87,951% | 0,051801 | 88,941% | 0,055271 | 88,922% |
| Xylolabs MLX 3-bit | 2,039 GB | 0,115213 | 85,83% | 0,116386 | 85,57% | 0,104573 | 86,02% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 4,3 GB para los pesos en 8 bits; anadir el espacio de activaciones y cache KV para el contexto usado (hasta 32K tokens).
- Hardware objetivo: Apple Silicon con memoria unificada. La model card lista configuraciones de 128 GB, 256 GB y 512 GB, todas con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma nativa por MLX; para CUDA habria que recurrir a otras cuantizaciones del modelo base.
- Cabe en consumer hardware Apple: si, en equipos con memoria unificada suficiente; el autor no documenta el minimo exacto.
- Despliegue: mlx-lm 0.32.2 (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507 MLX 8-bit | 4,02 B | 32K | Apache 2.0 | safetensors (MLX) | Top-1 98,63% vs BF16 en WikiText-2 |
| Xylolabs Qwen3-4B-Instruct-2507 MLX 6-bit | 4,02 B | 32K | Apache 2.0 | safetensors (MLX) | 3,37 GB; top-1 97,09% |
| Xylolabs Qwen3-4B-Instruct-2507 MLX 4-bit | 4,02 B | 32K | Apache 2.0 | safetensors (MLX) | 2,32 GB; top-1 87,95% |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,02 B | no disponible | Apache 2.0 | safetensors | Referencia de fidelidad |

No se dispone de datos de benchmarks de tarea para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo MLX: los pesos estan empaquetados para mlx-lm y no son directamente utilizables en CUDA, vLLM o llama.cpp sin conversion.
- El modelo base es de 4 B: capacidad limitada en razonamiento complejo, matematicas avanzadas y codigo de gran escala frente a modelos mayores.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base Qwen3.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de veracidad para esta variante.
- Idiomas soportados: no disponibles en la informacion proporcionada; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- La cuantizacion introduce una pequena perdida de fidelidad (KL de 0,000614 en WikiText-2), despreciable frente a las variantes de 4 y 6 bits pero no nula.
- La model card no documenta tool calling, modo thinking ni etiquetas think para esta variante; no asumir su disponibilidad.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los archivos LICENSE y NOTICE del repositorio.
- El autor no especifica el minimo de memoria unificada necesario; las configuraciones listadas (128, 256 y 512 GB) son conservadoras y no implican que no funcione en equipos menores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
