# Zesearch/Zevo-Law-L2

## Resumen

Zevo-Law-L2 es un adaptador LoRA de ajuste supervisado (SFT) para el modelo base Llama-3.1-8B-Instruct, especializado en tareas legales. Lo publica Zesearch mediante su sistema Zevo de evolucion autonoma de modelos en nivel de autonomia L2: el metodo de entrenamiento y el modelo base los especifica el usuario, mientras que Zevo elige de forma autonoma los datos de entrenamiento y los detalles de ejecucion. El resultado es un checkpoint seleccionado por validacion (iteracion 10 de la ejecucion) y liberado como adaptador PEFT.

El modelo cubre tareas de derecho evaluadas con MMLU-Law, MMLU-Pro-Law y CaseHOLD, con una media de suite del 60,26 % en test frente a un baseline inicial del 51,27 % y una referencia humana del 48,63 %. Su interes practico reside en que permite reproducir y auditar un experimento de evolucion autonoma de modelos con trazabilidad publica (journal de ejecucion, historial de entrenamiento y metadatos de evaluacion), no en que sea un asistente legal de produccion.

Al estar construido sobre Llama-3.1-8B-Instruct, hereda la arquitectura transformer decoder-only de 8.000 millones de parametros y una ventana de contexto de 128.000 tokens del modelo base, aunque la model card solo declara ingles como idioma soportado y no documenta cuantizaciones ni formatos adicionales al adaptador safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones en el modelo base; el adaptador LoRA no declara su numero de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens del modelo base (no se documenta un valor especifico para el adaptador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | Adaptador LoRA en safetensors (PEFT); requiere los pesos base de meta-llama/Llama-3.1-8B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Llama-3.1-8B-Instruct, un transformer decoder-only de 8.000 millones de parametros con atencion causal estandar, RoPE y ventana de contexto de 128.000 tokens. El adaptador se entrena con SFT (supervision directa) en la iteracion 10 de la ejecucion identificada como `a691a4f9-3a17-4a74-9519-b56da9ff1f03`. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; la model card indica unicamente que los datos de entrenamiento y los detalles de ejecucion los elige Zevo de forma autonoma dentro del nivel de autonomia L2.

El checkpoint liberado es el seleccionado por validacion, no necesariamente el ultimo entrenado, y los resultados de test se evaluaron de forma independiente sin usarse para la seleccion. El repositorio contiene solo el adaptador (0,7 GB), el tokenizer y los ficheros de configuracion y metadatos de evaluacion; excluye el estado del optimizador y los logs internos de ejecucion. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de Llama 3.1.
- Resolucion de preguntas legales de opcion multiple: la model card propone un prompt de sistema que pide identificar el principio juridico aplicable, aplicarlo brevemente a los hechos y terminar con una linea `Final Answer: X`.
- Razonamiento juridico basico orientado a benchmarks academicos (MMLU-Law, MMLU-Pro-Law, CaseHOLD).
- Soporte de conversaciones multi-turno mediante el chat template del modelo base.
- Capacidad de tool calling y function calling: no documentada en la model card (el modelo base la soporta, pero no se verifica para este adaptador).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Evaluacion academica de derecho: el modelo esta disenado para responder preguntas de opcion multiple de MMLU-Law, MMLU-Pro-Law y CaseHOLD con el formato de respuesta `Final Answer: X`, lo que permite reproducir la suite de evaluacion del paper.
- Investigacion sobre evolucion autonoma de modelos: sirve como caso de estudio reproducible de un experimento Zevo de nivel L2, con journal de ejecucion publico e historial de entrenamiento consultable.
- Analisis comparativo de adaptadores LoRA: al ser un adaptador de 0,7 GB sobre un base estandar, permite comparar el efecto del SFT frente al baseline inicial (51,27 % en test) y frente a una referencia humana (48,63 %).
- Generacion de explicaciones juridicas breves: con el prompt de sistema de la model card, genera una justificacion corta del principio legal aplicable antes de la respuesta final, util como borrador para revision humana.
- Prototipado de asistentes legales de investigacion: integrable en pipelines de transformers + PEFT para experimentar con preguntas legales en ingles, siempre con supervision de un profesional.
- Clasificacion de supuestos de hecho en tareas tipo CaseHOLD: el rendimiento de 87,93 % en test lo hace util para experimentos de recuperacion y seleccion de holdings judiciales en entornos de investigacion.
- Fine-tuning adicional: al ser un adaptador PEFT, puede combinarse o continuarse con otros adaptadores sobre el mismo base para experimentos de especializacion juridica.

## Benchmarks y rendimiento

| Metrica | Validacion (%) | Test (%) |
|---|---:|---:|
| Media de suite | 59,08 | 60,26 |
| MMLU-Law | 58,24 | 61,35 |
| MMLU-Pro-Law | 31,15 | 31,50 |
| CaseHOLD | 87,84 | 87,93 |

Comparaciones publicadas en la model card (test):

| Referencia | Score (%) |
|---|---:|
| Baseline inicial (comparacion del paper) | 51,27 |
| Referencia humana (Human Ref., comparacion del paper) | 48,63 |

Notas: las puntuaciones son porcentajes y la media de suite pondera por igual cada benchmark dentro de cada split. Validacion y test usan conjuntos distintos y no son intercambiables. El baseline inicial promedia las evaluaciones de referencia del modelo inicial compartido (excluyendo el baseline flagged de Medicine L2); Human Ref. denota un checkpoint de referencia entrenado por humanos, no precision humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,7 GB y se suma a los pesos base de 8.000 millones de parametros. En fp16/bf16 se estiman unos 16 GB de VRAM (pesos) mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB. Son estimaciones basadas en el tamano del modelo base, no datos publicados por el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para inferencia en bf16 con contexto largo; RTX 4090 (24 GB) suficiente para bf16 con contexto moderado.
- GPU consumer: cabe en RTX 4090, RTX 3090 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers + peft (ejemplo oficial de la model card), vLLM con soporte LoRA, TGI y llama.cpp/Ollama fusionando previamente el adaptador con el base. La model card no documenta despliegue concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Law-L2 | 8B (base) + LoRA | 128.000 tokens (base) | Derecho, SFT sobre Llama-3.1-8B-Instruct | llama3.1 | Adaptador publico en HF |
| Llama-3.1-8B-Instruct (base) | 8B | 128.000 tokens | Instrucciones generales | llama3.1 | Pesos completos en HF |
| Baseline inicial del paper (Zevo) | 8B (segun paper) | No disponible | Derecho, comparacion de referencia | No disponible | No disponible |
| Human Ref. del paper (Zevo) | No disponible | No disponible | Derecho, referencia humana | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables mas alla de las cifras agregadas del paper citadas en la model card (baseline inicial 51,27 % y Human Ref. 48,63 % en test frente al 60,26 % de Zevo-Law-L2).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; la model card advierte de que las salidas pueden ser incorrectas o sesgadas.
- Riesgo de alucinacion: explicito en la model card; las puntuaciones solo describen la suite de evaluacion reportada y no garantizan fiabilidad en entradas arbitrarias.
- No es sustituto del juicio legal profesional: uso previsto exclusivamente para investigacion sobre evolucion autonoma de modelos.
- Idioma: solo se declara ingles; no hay evaluacion multilingue.
- Contexto: aunque el base soporta 128.000 tokens, no se ha validado el comportamiento del adaptador con contextos largos.
- Licencia: sujeta a la Llama 3.1 Community License y a los terminos del modelo base; el acceso a meta-llama/Llama-3.1-8B-Instruct requiere aceptar las condiciones en Hugging Face. Es necesario revisar las restricciones de uso comercial de la licencia Llama 3.1.
- Dependencia del base: el repositorio no contiene los pesos base; hay que cargar exactamente meta-llama/Llama-3.1-8B-Instruct con el tokenizer y el chat template del repositorio.
- Reproducibilidad: los resultados de benchmarks requieren el protocolo de evaluacion de la ejecucion; el ejemplo de generacion de la model card es ilustrativo y no usa el presupuesto de salida especifico de los benchmarks.
- Madurez: 54 descargas y 0 likes en el momento de la consulta; proyecto de investigacion sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-Law-L2
- Paper: https://arxiv.org/pdf/2612.22933
- Ejecucion publica (journal e historial): https://console.zevoai.dev/runs/a691a4f9-3a17-4a74-9519-b56da9ff1f03?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
