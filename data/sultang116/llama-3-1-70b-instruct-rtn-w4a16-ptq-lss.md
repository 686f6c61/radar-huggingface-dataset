# Sultang116/Llama-3.1-70B-Instruct-RTN-W4A16-PTQ-LSS

## Resumen

Llama-3.1-70B-Instruct-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-70B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos con precision de 4 bits para los pesos y 16 bits para las activaciones (W4A16), aplicada mediante el metodo RTN (round-to-nearest, sin calibracion). El checkpoint forma parte de una coleccion controlada denominada PTQ-LSS, construida para estudiar como la cuantizacion afecta al comportamiento de modelos de lenguaje usados en simulacion social.

El modelo base es el Llama 3.1 70B Instruct de Meta, un transformer denso con 70 mil millones de parametros y una ventana de contexto de 128.000 tokens. Esta version cuantizada reduce el espacio de almacenamiento a aproximadamente 39,5 GB en el repositorio, lo que facilita su despliegue en infraestructura mas modesta que la requerida por el modelo en bfloat16.

Su relevancia es fundamentalmente metodologica: no es un modelo afinado para produccion, sino una celda de un diseno experimental en el que la cuantizacion se trata como variable independiente. La model card reporta explicitamente una degradacion de perplejidad del +49,98% frente al modelo base en bfloat16, un dato critico para cualquiera que considere usar este checkpoint fuera del contexto de investigacion para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), pesos cuantizados W4A16 |
| Parametros totales | 11.193.820.256 (segun safetensors del repo cuantizado); el modelo base tiene 70B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 70B Instruct) |
| Tipos de cuantizacion | W4A16: pesos int4 con group size 128, simetrico, observer memoryless_minmax; activaciones en bfloat16; lm_head excluida (bf16) |
| Idiomas soportados | No disponible en la model card (el modelo base Llama 3.1 soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors en formato compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 70B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y RoPE, entrenado por Meta con un corpus multimillonario de tokens y posteriormente alineado mediante RLHF y DPO. El checkpoint aqui descrito no introduce cambios arquitectonicos: es una conversion de pesos del modelo base a 4 bits mediante RTN, aplicada capa a capa con cuantizacion simetrica por grupos de 128 elementos y sin datos de calibracion. La capa `lm_head` se mantiene en bfloat16 para preservar la calidad de la proyeccion final.

La receta de cuantizacion es identica a la del resto de checkpoints de la coleccion PTQ-LSS: misma revision del modelo base (`1605565b47bb9346c5515c34102e054115b4f98b`), mismos datos de calibracion y mismas versiones de herramientas (llm-compressor 0.14.0.1, compressed-tensors 0.19.0). El unico factor que varia entre celdas de la coleccion es el metodo (RTN, GPTQ o AWQ), el numero de bits (8 o 4) y el modelo base. El checkpoint fue verificado para cargar y generar con vLLM 0.25.0 usando el kernel Marlin, y en el estudio original se ejecuto con paralelismo de pipeline (PP=2) sobre dos maquinas NVIDIA GB10 con Ray.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del Llama 3.1 70B Instruct base.
- Generacion de codigo y resolucion de problemas matematicos, con la degradacion esperable por la cuantizacion agresiva a 4 bits.
- Soporte de tool calling y function calling, tal como el modelo base.
- Capacidad de razonamiento multi-paso y uso en flujos de agente, aunque no evaluada especificamente en este checkpoint.
- Capacidades multilingues heredadas del modelo base (8 idiomas oficiales), no verificadas en la model card de esta version cuantizada.
- Modo de razonamiento explicito no disponible en Llama 3.1 (no incorpora etiquetas think).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre cuantizacion: medir el impacto de RTN W4A16 en tareas de simulacion social, como prediccion de respuestas a encuestas y estimacion de efectos de tratamiento, comparando con el modelo bf16 y con otras celdas de la coleccion PTQ-LSS.
- Reproducibilidad experimental: servir como checkpoint de referencia para replicar los resultados del estudio PTQ-LSS con la receta exacta documentada en `recipe.yaml` y verificar la integridad mediante `ckpt_sha`.
- Despliegue en hardware limitado para pruebas: el peso de 39,5 GB permite ejecutar un modelo de la familia 70B en GPUs con menos memoria que la requerida por bf16, util para prototipado interno.
- Analisis de robustez ante cuantizacion: estudiar la degradacion de perplejidad (+49,98% en WikiText-2) como caso extremo de PTQ sin calibracion y compararla con GPTQ y AWQ.
- Evaluacion de pipelines de vLLM: validar la carga de checkpoints compressed-tensors con el kernel Marlin en vLLM 0.25.0 y configuraciones de paralelismo de pipeline.
- Generacion de texto en entornos de investigacion controlados: tareas de redaccion o resumen donde la calidad no sea critica y se priorice el ahorro de memoria, siempre dentro de los usos permitidos por la licencia Llama 3.1.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw, ventanas de 2048) | Incremento de PPL |
|---|---|---|
| Llama-3.1-70B-Instruct (bf16) | 3,778 | — |
| Llama-3.1-70B-Instruct-RTN-W4A16-PTQ-LSS | 5,666 | +49,98% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de calidad reportado es la perplejidad de tokens en WikiText-2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 GB para los pesos cuantizados, mas overhead de KV cache y activaciones; con contexto largo la KV cache crece de forma significativa.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con paralelismo de pipeline; en el estudio se uso PP=2 sobre dos NVIDIA GB10.
- Cabe en GPU de consumo: no de forma holgada en una unica GPU de 24 GB; seria necesario repartir el modelo entre varias GPUs o usar contexto reducido.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor); otros backends no documentados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (RTN W4A16) | 70B (base) | 128k | int4 grupo 128, sin calibracion | 5,666 | Llama 3.1 Community |
| Llama-3.1-70B-Instruct (bf16) | 70B | 128k | ninguna | 3,778 | Llama 3.1 Community |
| Otras celdas PTQ-LSS (GPTQ / AWQ, 4 y 8 bits) | 70B (base) | 128k | GPTQ / AWQ | No disponible en esta ficha | Llama 3.1 Community |

La comparativa con alternativas de otros autores (por ejemplo, cuantizaciones GPTQ o AWQ de Llama 3.1 70B publicadas por terceros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad severa: el incremento de perplejidad del +49,98% frente a bf16 es muy alto para estandares de cuantizacion a 4 bits, consecuencia de usar RTN sin calibracion.
- Modelo de investigacion: la model card indica explicitamente que no esta afinado ni evaluado para otros usos distintos del estudio de simulacion social.
- Riesgo de alucinacion: previsiblemente elevado por la perdida de precision, aunque no cuantificado en la informacion disponible.
- Sesgos: heredados del modelo base Llama 3.1, no evaluados en esta version cuantizada.
- Idiomas: no verificados en esta version; las capacidades multilingues del modelo base pueden degradarse de forma desigual tras la cuantizacion.
- Licencia: Llama 3.1 Community License, con restricciones de uso comercial y obligacion de cumplir la Acceptable Use Policy de Meta; requiere revisar `LICENSE`, `USE_POLICY.md` y `NOTICE`.
- Integridad: conviene verificar los archivos con `SHA256SUMS` y el fingerprint `ckpt_sha` antes de usarlo en experimentos, dado que el repositorio es de un autor individual con pocas descargas.
- Incoherencia de parametros: el recuento de safetensors (11.193.820.256) no coincide con los 70B del modelo base, lo que refleja el empaquetado de pesos cuantizados y no debe interpretarse como un modelo de 11B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-70B-Instruct-RTN-W4A16-PTQ-LSS
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
