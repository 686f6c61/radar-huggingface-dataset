# RockTheBoat/DataDecide-300M-OPRD-D50-output-200

## Resumen

DataDecide-300M-OPRD-D50-output-200 es un modelo experimental de destilacion de conocimiento (knowledge distillation) del tipo OPRD, desarrollado por el usuario RockTheBoat y construido sobre el checkpoint allenai/DataDecide-dolma1_7-300M de AI2. El modelo parte del paso 42500 del entrenamiento original (semilla por defecto) y aplica una fase de destilacion con un profesor correspondiente al paso 45787, con pesos convertidos a la arquitectura Llama.

Se trata de una variante de investigacion de aproximadamente 371,5 millones de parametros en precision completa, orientada a evaluar tecnicas de destilacion sobre el banco de pruebas DataDecide, que estudia como afectan las decisiones sobre datos de entrenamiento al rendimiento de modelos de lenguaje de escala pequena. Su relevancia es metodologica: permite comparar la perdida de entropia cruzada (NLL) en el conjunto reservado Dolma antes y despues de la destilacion, en un entorno reproducible y documentado.

El resultado reportado por el autor es una mejora marginal pero medible: NLL final de 2,3594903 frente a 2,3606719 del modelo de partida. No es un modelo pensado para produccion, sino un artefacto de experimento con instrucciones minimas de entrenamiento (batch de 64, LR pico de 2e-05) y sin ficha de licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (padding attention), pesos convertidos desde el checkpoint original |
| Parametros totales | 371.491.840 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUFs publicados) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 0,7 GB |
| Modelo base | allenai/DataDecide-dolma1_7-300M |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion causal y RoPE, compatible con Llama (configuracion con `attention_bias` y demas campos del formato Llama), al que se han convertido los pesos del modelo base de AI2. El checkpoint de partida corresponde al paso 42500 con semilla por defecto del entrenamiento DataDecide sobre Dolma 1.7; el profesor empleado para la destilacion es el mismo modelo en el paso 45787 con la misma semilla. El commit de codigo de entrenamiento enlazado apunta a una implementacion llamada "olmicro" dentro del repositorio OPRD-Link.

Los detalles de la funcion de perdida de la destilacion OPRD no se han hecho publicos en la model card, pero el experimento reporta el efecto final sobre la perdida (NLL) en el conjunto reservado Dolma: 2,3594903 frente a 2,3606719 del modelo inicial, lo que supone una reduccion de aproximadamente 0,0012 puntos. El entrenamiento se realizo con batch de 64 y LR pico de 2e-05. No se especifican datos de RLHF, DPO ni composicion adicional del dataset; se asume que el corpus destilado y el de evaluacion derivan de Dolma, segun el nombre del modelo base.

## Capacidades

- Generacion de texto y modelado de lenguaje estadistico, en el sentido de modelo base (no instruido).
- Modelado de probabilidad de secuencias (perplexidad/NLL), que es la metrica principal usada para evaluar el experimento.
- No dispone de fine-tuning de instrucciones ni de alineacion; no es un chat modelo.
- Soporte de tool calling, function calling y agentes: no disponible; no se ha entrenado para ello.
- Capacidades multilingues: no declaradas; los datos de Dolma 1.7 son predominantemente en ingles.
- Razonamiento de multiples pasos, matemáticas y código: solo en la medida en que un modelo base de 371M preentrenado sobre Dolma pueda generalizar, sin fine-tuning especifico ni benchmarks publicados.
- No incluye vision, audio, modo de "pensamiento" ni etiquetas think.

## Casos de uso

- Investigacion en destilacion de conocimiento: reproducir el experimento OPRD y comparar curvas de NLL frente al modelo base allenai/DataDecide-dolma1_7-300M, para validar la metodologia en un modelo de 300M.
- Benchmark de pipelines de evaluacion: servidor de referencia en DataDecide para medir el impacto de variaciones de datos y de pasos de entrenamiento sobre NLL reservado.
- Estudio de la relacion profesor-alumno a distintas etapas de un mismo entrenamiento: util como ejemplo controlado donde el profesor es un checkpoint posterior del propio alumno (42500 vs 45787).
- Desarrollo de tecnicas de destilacion de bajo coste: servir de plantilla para adaptar el codigo "olmicro" a otros tamanos y comparar LR, batch y pasos de destilacion.
- Experimentos academicos con modelos pequenos en investigacion universitaria: un modelo de 371M en safetensors (0,7 GB) cabe en una GPU de consumo y permite pruebas rapidas sin necesidad de infraestructura grande.
- Analisis de deriva de distribucion entre checkpoints: estudiar si la destilacion desde un checkpoint posterior estabiliza o modicica la probabilidad de tokens en tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida en el conjunto reservado Dolma:

| Metrica | Modelo inicial | Modelo destilado |
|---|---|---|
| Held-out Dolma NLL | 2,3606719 | 2,3594903 |

No se han reportado MMLU, HumanEval, GSM8K, HellaSwag ni otras evaluaciones de tareas descendentes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,75 GB para pesos, mas overhead de activaciones y cache KV (del orden de 1 a 1,5 GB para ventanas cortas).
- VRAM estimada en fp32: aproximadamente 1,5 GB para pesos.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; por ejemplo RTX 3060, RTX 4090, L4, T4, A10, A100 u H100 para entrenamiento.
- Cabe en GPU de consumo: si, sobradamente, en tarjetas de 4 GB o mas con cuantizacion en bf16; incluso en GPU de 2 GB o CPU.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama tras convertir a GGUF (no hay conversiones publicadas por el autor).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos/entrenamiento | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D50-output-200 | 371,5M | no disponible | DataDecide Dolma 1.7 + destilacion OPRD | no disponible | NLL 2,3595 (Dolma held-out) |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~300M (segun nomenclatura) | no disponible | Dolma 1.7 | no disponible en la informacion | NLL 2,3607 en el checkpoint de partida |
| Otros modelos DataDecide de 300M (segun nombre del proyecto) | 300M | no disponible | Dolma 1.7 con distintos presupuestos de datos | no disponible | no disponible |
| Modelos base equivalentes como GPT-2 small | 124M | 1024 | WebText | MIT (por confirmar) | benchmarks publicos estandar, pero no comparables aqui |

La comparativa directa mas informativa es contra el propio checkpoint original, que es el unico punto de referencia con un numero publicado. No se han proporcionado comparaciones con modelos externos al proyecto DataDecide.

## Limitaciones y advertencias

- Es un experimento academico sin licencia declarada; el uso comercial no esta autorizado explicitamente y debe consultarse con el autor y con las condiciones del modelo base (allenai/DataDecide-dolma1_7-300M).
- Modelo base (no instruido): puede generar texto incoherente con instrucciones y no esta alineado; no es apto para chat sin fine-tuning posterior.
- Riesgo de alucinacion alto en tareas de conocimiento, dado el tamano (371M) y la ausencia de alineacion.
- La mejora reportada en NLL es muy pequena (menos de 0,001 puntos); la significancia estadistica no se ha analizado en la model card.
- Idiomas no declarados; el corpus Dolma es predominantemente ingles, por lo que el rendimiento en castellano es previsiblemente bajo.
- No se documentan datos de sesgos, toxicidad ni evaluacion de seguridad.
- Las instrucciones de entrenamiento son minimas (batch 64, LR 2e-05); la reproducibilidad exacta de la curva no esta garantizada sin los datos del profesor.
- Los conversores a GGUF no estan publicados, aunque al ser formato Llama son compatibles con las herramientas estandar.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que valide el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D50-output-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
