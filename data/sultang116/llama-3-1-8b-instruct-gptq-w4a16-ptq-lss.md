# Sultang116/Llama-3.1-8B-Instruct-GPTQ-W4A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-GPTQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) en 4 bits enteros con activaciones en bfloat16 (esquema W4A16) generada con GPTQ mediante la libreria llm-compressor. El resultado se almacena en formato compressed-tensors `pack-quantized` y esta pensado para servirse con vLLM.

El modelo no introduce arquitectura nueva: hereda el transformer decoder-only denso de Llama 3.1 con 8.030.261.248 parametros y una ventana de contexto de 128.000 tokens. Su proposito declarado es servir como artefacto de investigacion para medir como la cuantizacion post-entrenamiento afecta al comportamiento de LLMs empleados en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento), comparandolo con la version bfloat16 de referencia.

Su relevancia es doble: por un lado demuestra una receta reproducible de cuantizacion GPTQ W4A16 con calibracion C4 y verificacion de integridad mediante hashes SHA-256; por otro, documenta el coste de calidad de la cuantizacion (aumento de perplejidad del 5,73% y recuperacion del 96,49% en MMLU). El autor advierte explicitamente de que no esta ajustado ni evaluado para otros usos distintos del estudio para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1), pesos cuantizados con GPTQ |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no se indica en la model card) |
| Tipos de cuantizacion | GPTQ W4A16: pesos int4, grupo de 128, simetrico, observer `memoryless_minmax`; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible (calibracion en ingles C4; el modelo base es multilingue) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` (repo de 5,7 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, sin mezcla de expertos. El checkpoint no se ha reentrenado; se ha obtenido aplicando cuantizacion post-entrenamiento GPTQ de solo pesos sobre la revision `0e9e39f249a16976918f6564b8830bc894c89659` del modelo base. Los pesos se almacenan como enteros de 4 bits con estrategia de grupo de tamano 128, simetricos, con observer `memoryless_minmax`; las activaciones permanecen en bfloat16 y la capa `lm_head` se excluye de la cuantizacion y se conserva en bfloat16.

Los hiperparametros GPTQ documentados son `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. La calibracion emplea 128 secuencias de 2048 tokens extraidas de C4 en ingles (`allenai/c4`, `en/c4-train.00000-of-01024.json.gz`), con ventanas aleatorias de 2048 tokens segun el cargador C4 del paper de GPTQ. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. Se uso llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verifico la carga y generacion con vLLM 0.25.0. El autor publica un fingerprint del checkpoint (`ckpt_sha`: `3b02a1a660d5ebcedb57f01672d11bd07b2ca0ac2a3547e42b3cb929504a09a4`) y hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.1 8B Instruct, con perdida acotada por la cuantizacion (recuperacion del 96,49% en MMLU).
- Generacion de codigo y matematicas propias del modelo base; no se han publicado evaluaciones especificas de este checkpoint cuantizado en esas tareas.
- Soporte de tool calling y function calling heredado del formato de chat de Llama 3.1 Instruct.
- Capacidad de razonamiento multi-turno y uso en agentes, limitada por el comportamiento del modelo base.
- Capacidades multilingues del modelo base; la calibracion se hizo solo en ingles, por lo que el deterioro en otros idiomas no esta medido.
- Modo de razonamiento explicito: no disponible.
- Vision y audio: no disponibles (modelo solo texto).
- Inferencia eficiente en memoria mediante pesos int4, con descompresion a bfloat16 en tiempo de ejecucion.

## Casos de uso

- Estudio de cuantizacion en simulacion social: replicar experimentos de prediccion de respuestas a encuestas y de efectos de tratamiento comparando este checkpoint W4A16 con el base bfloat16, que es el uso para el que fue creado.
- Evaluacion comparativa de metodos de cuantizacion: servir como punto GPTQ 4 bits dentro de un banco de pruebas junto a variantes RTN y AWQ a 8 y 4 bits, midiendo perplejidad en WikiText-2 y MMLU 5-shot.
- Despliegue de bajo coste en vLLM: usar `vllm serve` para exponer un endpoint compatible con la API de OpenAI con menor huella de VRAM que el modelo bfloat16, adecuado para entornos de prototipado.
- Generacion de codigo asistida en pipelines internos: integrar el endpoint en herramientas de autocompletado o revision, aceptando la ligera perdida de calidad a cambio de menor memoria.
- Atencion al cliente y chat multi-turno: aprovechar la ventana de contexto larga de Llama 3.1 para conversaciones con historial extenso en escenarios de demo o investigacion.
- Canalizacion de agentes con tool calling: construir flujos de razonamiento por pasos que invoquen funciones externas, siempre que se validen las salidas por la mayor tasa de error esperable frente al modelo sin cuantizar.
- Banco de pruebas de infraestructura: validar configuraciones de compressed-tensors y vLLM 0.25.0 antes de mover cargas a produccion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (perplejidad de tokens en WikiText-2 raw test con ventanas no solapadas de 2048 tokens y exactitud MMLU 5-shot):

| Modelo | Token PPL | Aumento de PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (GPTQ W4A16) | 7,629 | +5,73% | 0,6587 | 96,49% |

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB solo para pesos int4; con cache KV y overhead de vLLM, un despliegue realista parte de unos 8-10 GB para contextos moderados, y crece con la longitud de contexto hasta decenas de GB en contextos cercanos a 128.000 tokens.
- GPU recomendadas: A100 40/80 GB o H100 para contextos largos y alto throughput; L40S o A10G para servicio de contexto medio.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) para contextos cortos o medios; en 8 GB el margen es muy ajustado.
- Opciones de despliegue: vLLM 0.25.0 es el runtime verificado por el autor (`vllm serve`); el formato compressed-tensors requiere soporte de esta libreria, por lo que llama.cpp, Ollama y TGI no estan confirmados para este checkpoint concreto.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (GPTQ W4A16) | 8,03 B | 128k (heredado) | int4 pesos / bf16 activaciones | 0,6587 | Llama 3.1 Community | Hugging Face, 24 descargas |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8,03 B | 128k | ninguna | 0,6827 | Llama 3.1 Community | Hugging Face, ampliamente usado |
| Variantes AWQ / RTN 4 bits del mismo base | 8,03 B | 128k | int4 | no disponible | Llama 3.1 Community | no disponible |
| Gemma 2 9B Instruct | 9,24 B | 8k | bf16 / int4 | no disponible en esta ficha | Gemma Terms | Hugging Face |

La comparacion directa mas fiable es contra el modelo base bfloat16, del que este checkpoint pierde 2,4 puntos de MMLU y gana en huella de memoria. No se dispone de datos de benchmarks de las alternativas cuantizadas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica que no esta ajustado ni evaluado para usos distintos del estudio de cuantizacion en simulacion social.
- Perdida de calidad medible: +5,73% de perplejidad y 96,49% de recuperacion en MMLU respecto al base bfloat16; en tareas sensibles a errores finos el deterioro puede ser mayor.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion; requiere validacion en produccion.
- Calibracion solo en ingles: el comportamiento en castellano u otros idiomas no esta medido y puede degradarse mas que en ingles.
- Sesgos: no documentados especificamente para este checkpoint; hereda los del modelo base de Meta.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones, obligacion de incluir el aviso "Built with Llama" y de respetar la Acceptable Use Policy; no es una licencia open source OSI.
- Runtime restringido: el formato compressed-tensors limita el despliegue a stacks con soporte verificado (vLLM 0.25.0); otras herramientas pueden no cargarlo.
- Trazabilidad limitada: 24 descargas y 0 likes en el momento de la consulta; conviene verificar los hashes SHA-256 antes de usarlo en cualquier entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- Dataset de calibracion C4: https://huggingface.co/datasets/allenai/c4
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
