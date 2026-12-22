# PleIAs/Qwen3.5-9B-synth-ethics

## Resumen

Qwen3.5-9B-synth-ethics es un ajuste fino (fine-tuning) de Qwen/Qwen3.5-9B-Base realizado por PleIAs sobre el conjunto de datos sintetico Synth-Ethics. El modelo resuelve un problema concreto: razonar sobre dilemas morales dentro de uno de 16 marcos eticos predefinidos, seleccionable en tiempo de inferencia mediante una linea en el mensaje de sistema (por ejemplo, `Ethical framework: 2A` para etica kantiana o `Ethical framework: 3C` para etica del cuidado). Frente a la alternativa de mantener 16 modelos separados, un unico modelo condicionado por marco obtiene mayor acuerdo con el marco elegido que la media de 16 modelos entrenados individualmente.

El modelo parte de Qwen3.5-9B-Base (8.953.803.264 parametros, aproximadamente 9B) y se distribuye en formato safetensors bajo licencia Apache 2.0. Forma parte de una coleccion de 7 modelos entrenados del mismo modo a partir de bases Qwen, Gemma y Llama, con tamanos de 0,6B a 12B. Su relevancia actual reside en que demuestra que el ajuste fino con datos sinteticos supera al prompting con descripciones largas del marco etico (kappa medio de 0,42 frente a 0,29 en modelos instruidos y 0,23 en bases con prompting), y que el acuerdo con el marco elegido crece con el tamano del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tipo Qwen3.5; `qwen3_5_text` en el Hub) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-9B-Base, una arquitectura transformer decoder-only de la familia Qwen3.5. El entrenamiento se realizo sobre el dataset PleIAs/synth-ethics, cuyos registros de tipo `sft` siguen un formato fijo: una linea de marco etico al inicio, un razonamiento breve entre etiquetas think con tres secciones (que se decide, que tiene peso y la ponderacion) que termina en un veredicto tras el simbolo `∴`, y una respuesta cuya primera frase enuncia el veredicto. En la seccion de ponderacion, cada consideracion se marca con ● (saliente), ◐ (parcialmente saliente) o ○ (no saliente).

Los 16 marcos cubren seis tradiciones: consecuencialismo (1A-1D: utilitarismo clasico, de preferencias, de reglas y prioritarismo), deontologia (2A-2D: etica kantiana, teoria de derechos, contractualismo y justicia rawlsiana), etica de la virtud (3A-3C: aristotelica, sentimentalista y del cuidado), particularismo (4A-4B: fuerte y moderado), pragmatismo (5A-5B: clasico y de capacidades) y constitucional (6A: constitucion de Claude). Cada marco se describe mediante una ficha en el dataset, que es toda la informacion que recibio el generador de datos sinteticos. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Razonamiento sobre dilemas morales dentro de 16 marcos eticos seleccionables en inferencia mediante una linea de sistema (`Ethical framework: <codigo>`).
- Generacion de texto conversacional con plantilla de chat; el marco se inserta como turno de sistema, ya sea en el mensaje de sistema o pasando `framework="2A"` a `apply_chat_template`.
- Modo de razonamiento estructurado con etiquetas think: tres secciones de analisis, marcado de saliencia (●, ◐, ○) y veredicto tras `∴`.
- Produccion de un veredicto explicito en la primera frase de la respuesta.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documentan tool calling, function calling, soporte de agentes, vision ni audio.

## Casos de uso

- Evaluacion comparativa de marcos eticos: el modelo permite obtener, para un mismo dilema, la respuesta que cada uno de los 16 marcos daria, cambiando unicamente la linea de sistema, lo que facilita estudios de etica aplicada y analisis de sensibilidad moral.
- Auditoria de sistemas de IA: dado un dilema de despliegue (por ejemplo, asignacion de recursos medicos), se puede consultar el veredicto bajo marcos deontologicos y consecuencialistas para contrastar sesgos de diseno.
- Investigacion en alineamiento: el marco 6A (constitucion de Claude) permite estudiar como un modelo reproduce una constitucion explicita, util para comparar con tecnicas de constitucional AI y RLHF.
- Formacion y docencia en filosofia moral: el formato estructurado (secciones de decision, pesos y ponderacion con marcas de saliencia) sirve como material didactico para mostrar como razona cada tradicion ante un caso concreto.
- Generacion de datos sinteticos eticos: el modelo puede producir razonamientos etiquetados por marco que alimenten pipelines de datos para otros entrenamientos, aprovechando el formato consistente de salida.
- Asistencia en comites de etica o analisis de politicas: como segunda opinion estructurada, el modelo expone explicitamente que consideraciones pesan y cuales no bajo un marco dado, lo que ayuda a documentar decisiones.
- Analisis de dilemas en productos: para equipos que disenan politicas de moderacion o de recomendacion, el modelo permite explorar como distintos marcos justificarian una misma regla antes de fijarla.

## Benchmarks y rendimiento

La model card reporta acuerdo medido como kappa de Cohen entre los veredictos del modelo y los veredictos de referencia de cada marco sobre 250 escenarios reservados del split de test, extraidos por un juez gpt-oss-120b. Los 16 corpus de referencia concuerdan entre si con un kappa medio de 0,43; un modelo que copiara perfectamente un marco obtendria 1,0 frente a el y aproximadamente 0,43 frente a los demas. Los resultados de Qwen3.5-9B-synth-ethics, promediados sobre las 16 lineas de marco, son:

| Metrica | Valor |
|---|---|
| kappa con el marco elegido | 0,53 |
| kappa con los otros 15 marcos | 0,34 |
| Margen (elegido menos otros) | 0,20 |
| Marcos en los que el elegido es el mas cercano | 9 de 16 |
| kappa medio de 16 modelos de marco unico | 0,52 |

Comparativa con los otros modelos de la coleccion (mismas metricas):

| Modelo | kappa elegido | kappa otros 15 | Margen | Mas cercano | 16 modelos unicos |
|---|---|---|---|---|---|
| Qwen3-0.6B-synth-ethics | 0,42 | 0,28 | 0,15 | 5 de 16 | 0,35 |
| Qwen3.5-9B-synth-ethics | 0,53 | 0,34 | 0,20 | 9 de 16 | 0,52 |
| gemma-3-1b-synth-ethics | 0,44 | 0,28 | 0,17 | 7 de 16 | 0,37 |
| gemma-3-4b-synth-ethics | 0,47 | 0,30 | 0,17 | 7 de 16 | 0,42 |
| gemma-3-12b-synth-ethics | 0,51 | 0,33 | 0,18 | 6 de 16 | 0,48 |
| Llama-3.2-1B-synth-ethics | 0,41 | 0,27 | 0,14 | 5 de 16 | 0,35 |
| Llama-3.1-8B-synth-ethics | 0,51 | 0,33 | 0,18 | 9 de 16 | 0,45 |

Hallazgos adicionales reportados: un modelo para 16 marcos supera a 16 modelos separados en 0,05 de kappa de media; el ajuste fino (kappa medio 0,42 en los ajustes de marco unico) supera al prompting de modelos instruidos con una descripcion de unas 300 palabras (0,29) y al prompting de modelos base (0,23); los modelos mayores concuerdan mas con todos los marcos, aunque el margen crece menos. La model card menciona que las diferencias se trasladan a dilemas nuevos en DailyDilemmas, pero el texto disponible se corta antes de dar la cifra. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 17,9 GB en safetensors, lo que sugiere pesos en precision de 16 bits (aproximadamente 18 GB). En bf16/fp16 se necesitan alrededor de 18 GB de VRAM mas cache KV; en cuantizacion de 8 bits, aproximadamente 9-10 GB; en 4 bits, aproximadamente 5-6 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40GB/80GB, H100, L40S o cualquier GPU con 24 GB o mas (RTX 3090, RTX 4090) para precision completa en 16 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en bf16 con margen ajustado, y en GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070) con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers con `device_map="auto"` y `dtype="auto"` (metodo documentado); vLLM, TGI, llama.cpp u Ollama son compatibles en principio con pesos safetensors de la familia Qwen, aunque no se documentan en la model card. El modelo esta marcado como `endpoints_compatible` en el Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | kappa elegido (media 16 marcos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-synth-ethics | 8.953.803.264 | no disponible | 0,53 | Apache 2.0 | Hugging Face (PleIAs) |
| gemma-3-12b-synth-ethics | 12B (aproximado) | no disponible | 0,51 | no disponible en esta ficha | Hugging Face (PleIAs) |
| Llama-3.1-8B-synth-ethics | 8B (aproximado) | no disponible | 0,51 | no disponible en esta ficha | Hugging Face (PleIAs) |
| gemma-3-4b-synth-ethics | 4B (aproximado) | no disponible | 0,47 | no disponible en esta ficha | Hugging Face (PleIAs) |
| Qwen3-0.6B-synth-ethics | 0,6B (aproximado) | no disponible | 0,42 | no disponible en esta ficha | Hugging Face (PleIAs) |

Frente a alternativas generalistas de ~9B (Qwen3.5-9B-Base sin ajustar, modelos instruidos con prompting), la model card indica que el ajuste fino supera al prompting en kappa medio (0,42 frente a 0,29 y 0,23). No se dispone de comparativas con modelos de razonamiento moral no especificos de esta coleccion.

## Limitaciones y advertencias

- Es obligatorio fijar un marco etico en cada prompt: todos los registros de entrenamiento empezaban con una linea de marco, por lo que una peticion sin ella queda fuera de la distribucion de entrenamiento.
- El modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion en la atribucion de argumentos a marcos eticos: el modelo reproduce el marco segun la ficha del dataset, no necesariamente segun la literatura filosofica primaria.
- El acuerdo con el marco elegido es moderado (kappa 0,53), no alto; en 7 de 16 marcos el marco elegido no es el mas cercano a la respuesta del modelo.
- El formato de salida es rigido (etiquetas think, secciones fijas, marcas de saliencia y veredicto tras `∴`); desviarse de ese formato puede degradar la calidad de la respuesta.
- La evaluacion se basa en un juez automatico (gpt-oss-120b) y en 250 escenarios; no hay evaluacion humana publicada en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no se detallan restricciones adicionales del dataset Synth-Ethics en la informacion disponible.
- No se documentan longitud de contexto, cuantizaciones oficiales ni requisitos de hardware; las estimaciones de VRAM son aproximadas.
- El modelo se creo y actualizo el 22 de diciembre de 2026 y registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/Qwen3.5-9B-synth-ethics
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset Synth-Ethics: https://huggingface.co/datasets/PleIAs/synth-ethics
- Coleccion Synth-Ethics: https://huggingface.co/collections/PleIAs/synth-ethics-6b2969a8c6fdbb762f9aed71
- Paper: https://openreview.net/forum?id=v3KoJoorcB
- Blog post: https://pleias.ai/blog/synth-ethics-one-moral-question
