# voodooquant/Flint-1.1-INT4

## Resumen

Flint 1.1 INT4 es una cuantización de pesos en INT4 del modelo Flint 1.1 desarrollado por RecursiveSI, publicada por el usuario voodooquant. El modelo original es un transformer de tipo mezcla de expertos (MoE) orientado a generación de texto, programación y uso de herramientas, con 39.800 millones de parámetros totales y 2.500 millones activos por token. Esta versión cuantizada reduce el checkpoint a aproximadamente 20.518 millones de parámetros almacenados y 22,1 GB de repositorio, pensada para servir en cuatro GPU AMD MI100 mediante un fork específico de vLLM.

La relevancia de esta release es doble. Por un lado, demuestra un flujo de cuantización W4A8 (pesos INT4, activaciones INT8) con granularidad de grupo de 128 y escalas FP16, aplicado directamente sobre los pesos BF16 originales sin reentrenamiento PTQR. Por otro, está empaquetada para hardware AMD con ROCm, un nicho con menos tooling que el ecosistema NVIDIA, lo que la convierte en una referencia práctica para despliegues en MI100.

Conviene subrayar que se trata de un artefacto de cuantización de un modelo base del que no se dispone de model card detallada en la información proporcionada. Los datos de arquitectura, entrenamiento y benchmarks del Flint 1.1 original no están disponibles aquí; esta ficha se limita a lo que la model card del checkpoint cuantizado documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con proyecciones densas, compartidas y enrutadas |
| Parametros totales | 39.800 millones (modelo original); 20.518.391.584 parametros almacenados en el checkpoint cuantizado |
| Parametros activos | 2.500 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con activaciones INT8 (W4A8), grupo de 128, escalas y puntos cero FP16; componentes no cuantizados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (36.439 matrices INT4 empaquetadas con escalas y puntos cero FP16; puertas de enrutamiento, normalizacion, attention sinks, embeddings y cabeza de salida en BF16) |

## Arquitectura y entrenamiento

El modelo base Flint 1.1 es un transformer con arquitectura MoE: 39.800 millones de parámetros totales con 2.500 millones activos por token, lo que implica un enrutamiento disperso sobre expertos. La model card menciona proyecciones de atención, densas, compartidas y enrutadas, además de puertas de enrutamiento, normalización, attention sinks, embeddings de tokens y cabeza de salida. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta release es el proceso de cuantización. El conversor ajusta los pesos BF16 originales directamente a una rejilla afín INT4, donde cada grupo de 128 pesos de entrada comparte una escala y un punto cero en FP16 elegidos para minimizar el error de reconstrucción. Los kernels de servicio usan activaciones INT8. Esta publicación contiene el ajuste de pesos one-shot, antes del reentrenamiento PTQR. El error relativo medio de reconstrucción de pesos oscila entre el 9,18 % en las proyecciones gate y up enrutadas y el 9,59 % en la proyección MLP densa muestreada.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como conversational y conserva el tokenizer y la plantilla de chat originales.
- Programación: la model card describe Flint como un modelo de texto para coding.
- Uso de herramientas: soporte declarado de tool use, aunque la model card no detalla el formato exacto de function calling.
- Razonamiento multi-turno: heredado del modelo base, sin datos específicos publicados.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente de programación en producción: el modelo puede integrarse en un IDE o pipeline de revisión de código aprovechando su especialización declarada en coding y su plantilla de chat, siempre que se valide la pérdida de calidad introducida por la cuantización INT4.
- Servicio conversacional multi-turno: adecuado para chatbots con historial de conversación, manteniendo el tokenizer y la plantilla originales para preservar el comportamiento del modelo base.
- Agentes con tool calling: puede conectarse a APIs externas o funciones locales en flujos de automatización, dado su soporte declarado de tool use.
- Despliegue en infraestructura AMD existente: pensado para organizaciones con clústeres de MI100 que quieran servir un MoE de 39,8 mil millones de parámetros sin migrar a NVIDIA, usando el fork int8-vllm y ROCm.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible para estudiar el impacto de W4A8 con grupo de 128 sobre un MoE, con informes de divergencia KL y error de reconstrucción incluidos.
- Prototipado de bajo presupuesto en GPUs de 32 GB: al reducir el checkpoint a unos 22 GB, permite probar el modelo en cuatro MI100 en lugar de requerir el checkpoint BF16 completo.
- Evaluación comparativa de kernels: útil para medir throughput y latencia de kernels INT4/INT8 en ROCm frente a alternativas en CUDA.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye una comparación de calidad frente al checkpoint BF16 de referencia:

| Comparacion con BF16 | Resultado |
|---|---:|
| Divergencia KL mediana en posiciones comparadas | 0,0446 |
| Coincidencia exacta en los primeros 40 caracteres generados | 0 / 52 prompts |
| Error relativo medio de pesos (gate y up enrutadas) | 9,18 % |
| Error relativo medio de pesos (MLP densa muestreada) | 9,59 % |

La prueba se realizó con generación greedy sobre 52 prompts en cuatro MI100, comparando las probabilidades top-20 del siguiente token en 7.515 posiciones con solapamiento de tokens. La coincidencia exacta nula en los primeros 40 caracteres indica que la cuantización altera la salida desde etapas tempranas, aunque la divergencia KL mediana sea moderada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 22,1 GB en safetensors; el despliegue documentado usa cuatro AMD MI100 (32 GB HBM2 cada una), es decir, 128 GB de VRAM agregada.
- GPU recomendadas: AMD Instinct MI100 con ROCm y XGMI activado entre las cuatro tarjetas, según la receta oficial.
- Compatibilidad con GPU de consumo: no documentada; el modelo está empaquetado para el fork int8-vllm en MI100 y no se indica soporte para GPUs de consumo.
- Opciones de despliegue: fork `curvedinf/int8-vllm` (rama Flint 1.1) junto con el checkout hermano `int8-aiter`; el script `scripts/mi100-serve.sh` con variables `FLINT_TARGET=w4a8`, `SPEC=0`, `MI100_RECIPE=flint`, `MI100_CARDS=4` y `MI100_XGMI=on`. No se mencionan llama.cpp, Ollama, TGI ni vLLM estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del Flint 1.1 original ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo orientativo estructural:

| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint 1.1 INT4 (este) | 39,8 B (20,5 B almacenados) | 2,5 B | no disponible | Apache 2.0 | Hugging Face, formato safetensors INT4 |
| Flint 1.1 BF16 (base) | 39,8 B | 2,5 B | no disponible | Apache 2.0 | Hugging Face, checkpoint BF16 |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: divergencia KL mediana de 0,0446 y cero coincidencias exactas en los primeros 40 caracteres frente al BF16 en 52 prompts. No debe asumirse paridad de calidad con el modelo original.
- El checkpoint contiene el ajuste one-shot sin reentrenamiento PTQR; es probable que exista una versión posterior con mejor calidad, pero no está documentada aquí.
- El error relativo de pesos cercano al 9-10 % es alto para estándares de cuantización; conviene validar tareas sensibles (código, matemáticas) antes de producción.
- Requiere un fork específico de vLLM y hardware AMD MI100; no es portable a stacks estándar sin trabajo adicional.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor original es RecursiveSI y esta release es una cuantización de terceros; verificar la procedencia y los términos del modelo base antes de desplegar.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su funcionamiento.
- La model card marca `inference: false`, aunque incluye una receta de servicio; interpretar con cautela.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/voodooquant/Flint-1.1-INT4
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Checkpoint BF16 de referencia: https://huggingface.co/RecursiveSI/flint-v1.1/tree/db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469
- Conversor BF16 a W4A8: https://github.com/curvedinf/int8-vllm/blob/1dcfedfde720901886356b61626c92484b7b64e9/scripts/convert_flint_bf16_to_w4a8.py
- Implementación del probe KL: https://github.com/curvedinf/int8-vllm/blob/1dcfedfde720901886356b61626c92484b7b64e9/scripts/kld_probe_v2.py
- Receta de instalación y servicio: https://github.com/curvedinf/int8-vllm/blob/1dcfedfde720901886356b61626c92484b7b64e9/docs/recipes/flint.md
- Repositorio int8-vllm: https://github.com/curvedinf/int8-vllm
- Resultados de calidad: ./quality.json (relativo al repositorio del modelo)
- Informe de reconstrucción de pesos: ./conversion_report.json (relativo al repositorio del modelo)
