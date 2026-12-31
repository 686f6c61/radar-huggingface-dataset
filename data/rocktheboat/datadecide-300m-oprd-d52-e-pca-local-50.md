# RockTheBoat/DataDecide-300M-OPRD-D52-E-pca-local-50

## Resumen

DataDecide-300M-OPRD-D52-E-pca-local-50 es un modelo experimental de tipo transformer con arquitectura Llama, desarrollado por el usuario RockTheBoat y derivado del checkpoint `allenai/DataDecide-dolma1_7-300M` de AI2. Se trata de un modelo base de aproximadamente 371 millones de parametros, entrenado originalmente sobre el corpus Dolma 1.7 y posteriormente sometido a un proceso de destilacion de conocimiento (knowledge distillation) con un profesor denominado `step45787-seed-default`.

El modelo forma parte de una ablacion experimental (`d52_ablation_pca-local`) dentro de la linea de investigacion OPRD (Online Policy Refinement Distillation, segun los tags de la model card). El checkpoint publicado corresponde al paso 50 de entrenamiento, con un batch de 64 y un learning rate pico de 2e-05, partiendo del checkpoint `step42500-seed-default`.

Es relevante ahora por su caracter de artefacto de investigacion reproducible: documenta una mejora medible en la perdida de validacion sobre Dolma (NLL de 2.3577204 frente a 2.3606719 del modelo de partida), lo que lo convierte en una referencia util para estudiar tecnicas de destilacion en modelos pequenos. No obstante, no es un modelo listo para produccion ni para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a arquitectura Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa tipo Llama, con los pesos convertidos desde el formato original de DataDecide a la arquitectura Llama. Con 371 millones de parametros, se situa en la categoria de modelos pequenos, disenados habitualmente para experimentacion controlada sobre datos y tecnicas de entrenamiento mas que para despliegue real.

El entrenamiento consistio en una fase de destilacion de conocimiento (knowledge distillation) sobre el corpus Dolma 1.7. El proceso partio del checkpoint `step42500-seed-default` y utilizo como profesor el checkpoint `step45787-seed-default`. Se aplico un batch de 64 y un learning rate pico de 2e-05 en una ablacion etiquetada como `d52_ablation_pca-local`, que sugiere el uso de alguna variante de proyeccion PCA local en la senal de destilacion. El resultado publicado es una NLL de validacion en Dolma de 2.3577204, ligeramente inferior a la del modelo de partida (2.3606719). El codigo de entrenamiento esta disponible en el repositorio `OPRD-Link` de GitHub, rama `62fa848`, directorio `olmicro`.

## Capacidades

- Generacion de texto basica en modelos de lenguaje de 371M de parametros.
- Modelado de lenguaje autoregresivo (perplejidad/NLL), su proposito principal como modelo base.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingue especifica.
- No se ha documentado modo thinking, vision, audio ni otras capacidades especiales.
- Al ser un modelo base (no instruido), no se espera comportamiento conversacional ni alineamiento por RLHF/DPO.

## Casos de uso

- Investigacion sobre destilacion de conocimiento: el modelo sirve como punto de comparacion reproducible frente al checkpoint `step42500-seed-default`, permitiendo medir el efecto de la ablacion `pca-local` sobre la NLL de validacion en Dolma.
- Experimentacion en modelos pequenos: con 371M de parametros y un repo de 0.7 GB, es adecuado para estudiar arquitecturas Llama a pequena escala en entornos academicos con recursos limitados.
- Ablaciones de datos y tecnicas de entrenamiento: el linaje DataDecide esta disenado para comparar recetas de datos; este checkpoint puede integrarse en barridos de hiperparametros (batch, learning rate) sobre el mismo corpus.
- Baseline en pipelines de evaluacion de perplejidad: util para validar implementaciones de evaluacion de NLL sobre Dolma antes de escalar a modelos mayores.
- Estudio de conversion de formatos: al ser pesos convertidos a arquitectura Llama, sirve para verificar pipelines de conversion y carga con `transformers`.
- Docencia y formacion: ejemplo real de un modelo experimental con trazabilidad completa (checkpoint de partida, profesor, hiperparametros y metrica final) para explicar flujos de destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la NLL de validacion en Dolma:

| Metrica | Valor |
|---|---|
| NLL de validacion en Dolma (modelo final) | 2.3577204 |
| NLL de validacion en Dolma (modelo de partida, step42500-seed-default) | 2.3606719 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.74 GB en fp32 (371M parametros), unos 0.37 GB en fp16/bf16 y del orden de 0.2 GB en cuantizacion de 4 bits (estimacion a partir del numero de parametros; no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090 o superiores, asi como en A100/H100 si se integra en infraestructura existente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: carga directa con `transformers` (formato safetensors, arquitectura Llama); conversion a GGUF para llama.cpp/Ollama es posible pero no esta documentada por el autor; vLLM y TGI son viables aunque sobredimensionados para este tamano.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D52-E-pca-local-50 | 371M | no disponible | no disponible | Checkpoint experimental de destilacion, paso 50 |
| allenai/DataDecide-dolma1_7-300M | ~300M (segun nombre) | no disponible | no disponible | Modelo base de AI2 del que deriva |
| Modelos Llama de ~360M (p. ej. variantes TinyLlama-like) | ~360M | no disponible | no disponible | Alternativas de la misma escala, no directamente comparables en entrenamiento |

La comparativa con alternativas de la misma categoria es limitada porque el autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K) ni datos de contexto o licencia. La comparacion mas directa y documentada es frente a su propio modelo de partida, con la mejora de NLL ya indicada.

## Limitaciones y advertencias

- Modelo experimental: la model card lo etiqueta explicitamente como `experimental`; no esta pensado para uso en produccion.
- Modelo base sin instruir: no se ha aplicado RLHF ni DPO, por lo que no responde a instrucciones ni mantiene conversaciones de forma fiable.
- Sesgos conocidos: no documentados, pero al entrenarse sobre Dolma 1.7 hereda los sesgos del corpus web.
- Riesgo de alulcinacion: alto en generacion libre, como corresponde a un modelo base de 371M entrenado con un objetivo de modelado de lenguaje.
- Limitaciones de contexto e idioma: no disponibles; el entrenamiento en Dolma es predominantemente en ingles.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede asumirse uso comercial sin verificar el repositorio original.
- Caveat de produccion: el checkpoint corresponde al paso 50 de una ablacion y el propio autor reporta solo una mejora marginal de NLL (0.003), insuficiente para justificar su uso fuera de investigacion.
- Trazabilidad: depende de checkpoints y codigo externos (`OPRD-Link`, rama `62fa848`); la reproducibilidad requiere acceso a esos artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D52-E-pca-local-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
