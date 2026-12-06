# positron-ai/Qwen_Qwen3-4B-Instruct-2507-ingest-best-gptq

## Resumen

Este repositorio contiene una compilación cuantizada del modelo Qwen3-4B-Instruct-2507, publicada por Positron AI. Se trata de una versión en GPTQ de 4 bits del modelo instructivo de Qwen, empaquetada específicamente para el runtime propietario `tron` de Positron, orientado a servir inferencia sobre hardware FPGA. No es, por tanto, un modelo nuevo ni un ajuste fino: es el mismo conjunto de pesos de Qwen3-4B-Instruct-2507 transformado para un entorno de despliegue concreto.

El modelo base pertenece a la familia Qwen3 de Alibaba, con 4.022.468.096 parámetros totales según los safetensors del repositorio, y está pensado para generación de texto conversacional. La compilación de Positron mantiene la licencia Apache 2.0 del original y aplica cuantización simétrica de pesos a 4 bits con tamaño de grupo 64, sin cuantizar activaciones y sin `desc_act`.

Su relevancia es acotada pero específica: sirve como artefacto de despliegue para infraestructura FPGA de Positron, no como alternativa generalista a otras cuantizaciones. La propia model card advierte de que la fidelidad del runtime y la desplegabilidad en FPGA se priorizan sobre la portabilidad a GPU convencionales, y recomienda comparar con el modelo original antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits, grupo 64, simetrica, sin `desc_act`, activaciones sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ), libreria transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF o DPO en el modelo original; esos datos corresponden a la model card de Qwen y no se incluyen en este repositorio.

Lo que si documenta esta compilacion es el proceso de cuantizacion posterior: GPTQ con pesos a 4 bits, cuantizacion simetrica, tamano de grupo 64, sin ordenacion descendente de activaciones (`desc_act: false`) y con un porcentaje de amortiguacion (`damp percent`) de 0,05. El conjunto de calibracion fue un "conjunto universal de dominio mixto" de 256 muestras con longitud de secuencia 4096. La cadena de herramientas empleada fue GPTQModel 5.8.0, transformers 4.57.6, torch 2.9.1 y CUDA 12.8. El objetivo declarado es el runtime `tron` sobre FPGA, no la inferencia convencional en GPU.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instructivo base.
- Razonamiento e instrucciones generales, en la medida en que las conserva el modelo original tras la cuantizacion.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, aunque no se aportan metricas que la verifiquen en esta compilacion.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta compilacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no confirmado en esta compilacion.
- Vision o audio: no soportados (el pipeline declarado es text-generation).

## Casos de uso

- Despliegue en infraestructura FPGA de Positron: es el caso de uso principal y el unico para el que el artefacto esta disenado. Se usaria cargando los pesos GPTQ en el runtime `tron` para servir peticiones de generacion de texto sobre hardware FPGA.
- Evaluacion comparativa de fidelidad de cuantizacion: util para medir cuanto se degrada un modelo de 4B al pasar a GPTQ 4 bits en un runtime no convencional, comparando contra el modelo original.
- Servicio de chat interno de bajo coste energetico: si la infraestructura FPGA de Positron esta disponible, el modelo puede atender conversaciones multi-turno con un consumo distinto al de GPU.
- Prototipado de pipelines de text-generation con la API de transformers: al declarar `transformers` como libreria y `endpoints_compatible`, puede integrarse en flujos que esperen ese contrato.
- Generacion de texto en entornos con restricciones de memoria: los 2,8 GB del repositorio permiten alojar el artefacto en nodos con poca capacidad de almacenamiento y memoria.
- Base para experimentos de cuantizacion adicional o conversion de formato: al ser un artefacto GPTQ documentado con todos sus hiperparametros, sirve como punto de partida reproducible para pruebas de recompresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no reporta metricas de rendimiento ni de calidad (ni divergencia KL, ni exactitud, ni perplejidad) y que la validacion se gestiona internamente en Positron AI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia aritmetica, 4.022 millones de parametros a 4 bits suponen aproximadamente 2 GB de pesos, mas overhead de activaciones y cache KV que la model card no cuantifica.
- GPU recomendadas: no disponibles. El destino declarado es FPGA con el runtime `tron`, no GPU.
- Compatibilidad con GPU de consumo: no confirmada. El autor advierte de que la portabilidad a GPU de proposito general no es el objetivo de esta compilacion y recomienda comparar con el modelo original y otros formatos cuantizados antes de desplegar.
- Opciones de despliegue: runtime `tron` de Positron sobre FPGA. El uso con vLLM, llama.cpp, Ollama o TGI no esta documentado ni confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/Qwen_Qwen3-4B-Instruct-2507-ingest-best-gptq | 4.022 M | no disponible | GPTQ 4 bits, grupo 64 | Apache 2.0 | Hugging Face, runtime `tron` sobre FPGA |
| Qwen/Qwen3-4B-Instruct-2507 (original) | ~4.000 M | no disponible en esta ficha | FP16/BF16 | Apache 2.0 | Hugging Face, GPU convencionales |
| Otras cuantizaciones GPTQ/AWQ/GGUF del mismo base | ~4.000 M | no disponible | 4-8 bits | Apache 2.0 | Hugging Face, ecosistema GPU/CPU estandar |

La comparacion relevante no es de calidad, sino de idoneidad de despliegue: el original y las cuantizaciones estandar estan pensadas para GPU y toolchains ampliamente soportadas, mientras que esta compilacion esta atada al runtime `tron` y a FPGA. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Ausencia total de metricas: no hay perplejidad, divergencia KL ni evaluaciones de exactitud, por lo que la degradacion introducida por la cuantizacion a 4 bits no esta cuantificada publicamente.
- Dependencia de runtime propietario: el artefacto esta optimizado para `tron` sobre FPGA; su comportamiento en vLLM, llama.cpp, TGI u Ollama no esta garantizado ni documentado.
- Portabilidad limitada: el propio autor advierte de que se prioriza la fidelidad del runtime sobre la portabilidad a GPU de proposito general.
- Riesgo de alucinacion: inherente a los modelos de 4.000 millones de parametros; no se aportan evaluaciones que lo acoten.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3-4B-Instruct-2507.
- Idiomas: no se especifica la cobertura linguistica de esta compilacion.
- Contexto: la longitud de ventana no se indica en el repositorio, lo que impide planificar cargas con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero siguen aplicando las restricciones del modelo original de Qwen, segun indica la propia model card.
- Madurez: 70 descargas y 0 likes en el momento de la consulta; ecosistema de usuarios practicamente inexistente, sin issues ni validacion de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/positron-ai/Qwen_Qwen3-4B-Instruct-2507-ingest-best-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Paper, blog, repositorio de codigo o demo de Positron AI: no disponibles en la informacion proporcionada.
