# Paras178/cybernexa-final-adapter-v2

## Resumen

`Paras178/cybernexa-final-adapter-v2` es un adaptador LoRA publicado en Hugging Face por el usuario Paras178, entrenado mediante ajuste supervisado (SFT) sobre el modelo base cuantizado `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`. No se trata de un modelo completo con pesos propios, sino de un conjunto de matrices de adaptacion de bajo rango que deben cargarse sobre el modelo base para funcionar.

El modelo base subyacente es Qwen2.5-3B-Instruct, un transformer decoder-only de aproximadamente 3.090 millones de parametros desarrollado por Alibaba Qwen, con soporte nativo de contexto largo y capacidad conversacional. El adaptador hereda esas caracteristicas, pero no anade capacidades nuevas documentadas: la model card publicada es la plantilla por defecto de Hugging Face sin rellenar, con todos los campos marcados como "[More Information Needed]".

La relevancia de esta ficha es limitada desde el punto de vista tecnico: el repositorio tiene 0 descargas y 0 likes, ocupa 0,1 GB y no incluye licencia, idiomas, datos de entrenamiento ni evaluacion. Se documenta aqui como ejemplo de adaptador LoRA minimalista y para advertir de los riesgos de usar artefactos sin documentar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base tiene aproximadamente 3.090 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens nativos y 131.072 con RoPE scaling |
| Tipos de cuantizacion | Modelo base en 4 bits (bitsandbytes, sufijo `bnb-4bit`); el adaptador se distribuye en safetensors en precision de entrenamiento |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el modelo base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` |
| Libreria | PEFT 0.22.0 |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-26 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que modifica los pesos del modelo base mediante matrices de bajo rango entrenables, manteniendo congelados los pesos originales. Segun las etiquetas del repositorio, el entrenamiento se realizo con SFT (supervised fine-tuning) usando las librerias TRL y Unsloth sobre el checkpoint cuantizado en 4 bits de Qwen2.5-3B-Instruct. No se especifica el rango (r), el alfa, los modulos objetivo ni la tasa de aprendizaje.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, la duracion del entrenamiento ni si se aplicaron tecnicas adicionales como DPO o RLHF. La model card no documenta hiperparametros, regimen de precision, hardware utilizado ni impacto ambiental. La unica referencia tecnica incluida es la cita del calculador de impacto de Lacoste et al. (2019), que forma parte de la plantilla por defecto y no implica que se haya usado.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat, siempre que el adaptador no haya degradado estas capacidades (no hay evaluacion que lo confirme).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible en el adaptador; el modelo base Qwen2.5-3B-Instruct lo soporta, pero no hay garantia de que el adaptador lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no aplica a Qwen2.5-3B-Instruct, que no es un modelo de razonamiento explicito.
- Vision y audio: no soportados.

## Casos de uso

- Prototipado de asistentes conversacionales especializados: el adaptador puede cargarse sobre el modelo base en 4 bits para experimentar con un estilo de respuesta concreto ("cybernexa") en entornos de desarrollo con GPU de gama media.
- Experimentos academicos de comparacion de tecnicas LoRA: sirve como ejemplo de adaptador SFT generado con Unsloth y TRL, util para reproducir pipelines de ajuste eficiente en memoria.
- Investigacion sobre personalizacion ligera de modelos de 3.000 millones de parametros: permite estudiar el coste y el efecto de un adaptador de 0,1 GB frente al modelo base completo.
- Despliegue en entornos con VRAM limitada: al combinarse con el base en 4 bits, el conjunto puede ejecutarse en GPUs consumer de 8-12 GB, lo que facilita pruebas locales.
- Evaluacion de riesgos de artefactos sin documentar: el repositorio es un caso practico para ilustrar por que conviene exigir model cards completas antes de adoptar adaptadores de terceros.
- Base para ajuste adicional: si se confirma la calidad del adaptador, podria servir como punto de partida para un SFT posterior con datos propios, aunque la ausencia de licencia lo desaconseja para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 2-3 GB de pesos; con el adaptador LoRA (0,1 GB) y overhead de activaciones y KV cache, se estima un consumo de 4-6 GB para contextos moderados. Para contextos largos cercanos a 32.768 tokens, la KV cache puede elevar el consumo por encima de 8 GB.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10G, L4 o superiores. Una GPU de 8 GB puede ser suficiente para contextos cortos.
- Cabe en GPU consumer: si, en GPUs con al menos 8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: transformers con PEFT y bitsandbytes para cargar el adaptador sobre el base cuantizado; vLLM y TGI requieren fusionar el adaptador con el modelo base o usar soporte LoRA dinamico; llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF, paso no documentado.
- Latencia y throughput estimados: no disponibles. El modelo base Qwen2.5-3B-Instruct en 4 bits suele generar decenas de tokens por segundo en GPUs consumer, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Paras178/cybernexa-final-adapter-v2 | Adaptador LoRA sobre base de ~3.090 M | No disponible (base: hasta 131.072 con RoPE scaling) | No disponible | Hugging Face, 0 descargas | Model card sin rellenar, sin evaluacion |
| Qwen2.5-3B-Instruct (modelo base) | ~3.090 M | 32.768 nativos, 131.072 con RoPE scaling | Apache 2.0 | Hugging Face, ampliamente usado | Documentacion completa, benchmarks publicados |
| Qwen2.5-1.5B-Instruct | ~1.540 M | 32.768 nativos | Apache 2.0 | Hugging Face | Alternativa mas ligera para GPUs pequenas |
| Llama-3.2-3B-Instruct | ~3.210 M | 131.072 | Llama 3.2 Community License | Hugging Face | Alternativa comparable en tamano con licencia restrictiva para grandes empresas |

## Limitaciones y advertencias

- Model card vacia: todos los campos relevantes (autoria, datos de entrenamiento, licencia, idiomas, evaluacion) figuran como "[More Information Needed]". No es posible auditar el origen de los datos ni el proposito del ajuste.
- Licencia no disponible: sin licencia explicita, no se puede asumir permiso para uso comercial ni redistribucion. El modelo base Qwen2.5-3B-Instruct es Apache 2.0, pero el adaptador no declara su propia licencia.
- Riesgo de alucinacion: no hay evaluacion que mida la tasa de alucinacion del adaptador; el ajuste SFT puede incrementar o reducir este riesgo depending del dataset, que se desconoce.
- Sesgos conocidos: no documentados. Al heredar el modelo base, puede presentar los sesgos de Qwen2.5-3B-Instruct, pero no hay analisis especifico.
- Degradacion potencial: un adaptador SFT mal ajustado puede degradar capacidades del base (tool calling, multilingue, codigo) sin que haya benchmarks que lo detecten.
- Repositorio sin traccion: 0 descargas y 0 likes, creado y actualizado el mismo dia, sin historial que permita valorar estabilidad.
- Requiere modelo base especifico: la dependencia de `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` limita la portabilidad y exige bitsandbytes en el entorno de inferencia.
- Sin datos de entrenamiento: no se puede determinar si el adaptador fue entrenado con datos con derechos de autor o con contenido sensible.
- Nombre del repositorio ("cybernexa"): no hay informacion sobre el dominio de especializacion; no asumir que el adaptador esta orientado a ciberseguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Paras178/cybernexa-final-adapter-v2
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Modelo Qwen2.5-3B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Paper de Qwen2.5 (referencia del modelo base): https://arxiv.org/abs/2412.15115
- Paper de referencia sobre PEFT/LoRA: https://arxiv.org/abs/2106.09685
- Articulo de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
