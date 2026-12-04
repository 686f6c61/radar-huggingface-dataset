# NovusEdge/Qwen3.5-9B-banking77-LoRA

## Resumen

Qwen3.5-9B-banking77-LoRA es un adaptador LoRA publicado por NovusEdge que convierte el modelo base Qwen3.5-9B en un clasificador de intenciones para las 77 categorias del conjunto de datos BANKING77. El adaptador recibe un mensaje de un cliente bancario y devuelve una unica etiqueta de intencion, como `card_arrival` o `exchange_rate`, sin generar texto adicional. El problema que resuelve es concreto: la clasificacion de intenciones en dominios de atencion al cliente, donde un modelo generativo sin ajuste rinde peor que un clasificador especializado.

La relevancia de esta ficha es doble. Por un lado, demuestra una tecnica de ajuste eficiente: 29,1 millones de parametros entrenables (0,31% del total) sobre un modelo de 9B, con un entrenamiento de 662 segundos en una sola A100 40GB. Por otro, cuantifica la mejora frente al modelo base: 94,5% de accuracy en el conjunto de test oficial frente al 72,1% del mismo modelo con la lista de etiquetas en el prompt. Es un ejemplo reproducible de como un adaptador pequeno y barato supera ampliamente al prompting en una tarea de clasificacion cerrada.

El adaptador se distribuye como pesos PEFT (safetensors) y requiere cargar el modelo base Qwen3.5-9B por separado. La licencia es Apache-2.0, heredada del modelo base, y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B con capas de atencion hibridas (full-attention y Gated DeltaNet) |
| Parametros totales | 29,1 M entrenables en el adaptador (0,31% del modelo base); parametros del base no disponibles en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | el adaptador se entrena en bf16 sin cuantizacion; el base puede cuantizarse, pero no se especifican formatos |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), cargado con la libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer con atencion hibrida: 32 capas en total, de las cuales 8 son de full-attention y el resto usan Gated DeltaNet. Los modulos adaptados son los MLP `gate/up/down_proj` en las 32 capas y las proyecciones `q/k/v/o_proj` en las 8 capas de full-attention. Las capas Gated DeltaNet no se adaptan. La configuracion LoRA usa rango 16, alpha 16 y dropout 0, lo que da 29,1 millones de parametros entrenables.

El entrenamiento se hizo con supervised fine-tuning sobre 9.772 filas del split de entrenamiento de BANKING77 (231 reservadas para validacion), con la perdida calculada solo sobre los tokens de la etiqueta. Se usaron 3 epocas, learning rate 2e-4 con scheduler coseno y 5% de warmup, batch 16 y semilla 3407. El hardware fue una A100 40GB en modo spot, con 662 segundos de tiempo de pared y 27,8 GB de memoria pico. El software fue Unsloth 2026.11.13, transformers 5.17.0, peft 0.22.0 y torch 2.14.1. Todas las etiquetas de entrenamiento son etiquetas humanas de BANKING77; no se usaron etiquetas generadas por modelo.

Una innovacion practica destacable es el uso de un trie de prefijos para restringir la decodificacion a las 77 etiquetas validas, lo que elimina las respuestas invalidas. Segun la model card, este ajuste cambia la accuracy en +0,1 puntos para este adaptador, +0,7 para el adaptador de 1.001 ejemplos y nada para el modelo base. Tambien se documenta un detalle de integracion: el base debe cargarse con `AutoModelForImageTextToText`, no con `AutoModelForCausalLM`, porque este ultimo produce nombres de capa distintos y el adaptador no tiene efecto.

## Capacidades

- Clasificacion de intenciones bancarias en 77 categorias cerradas de BANKING77, devolviendo una unica etiqueta por mensaje.
- Generacion de texto condicionada al prompt de sistema de clasificacion; el adaptador no esta pensado para generacion libre.
- Modo thinking desactivado en entrenamiento y evaluacion (`enable_thinking=False`); no se documenta comportamiento con thinking activado.
- No soporta tool calling ni function calling de forma nativa en esta configuracion.
- No soporta razonamiento multi-paso ni comportamiento de agente; la tarea es de un solo turno y una sola salida.
- Capacidad multilingue limitada al ingles; no hay evaluacion en otros idiomas.
- No tiene vision ni audio, aunque el base se cargue con una clase `AutoModelForImageTextToText`.

## Casos de uso

- Enrutamiento de tickets en atencion al cliente bancaria: el adaptador clasifica cada mensaje entrante en una de las 77 intenciones y permite dirigirlo al equipo o flujo adecuado, con 94,5% de accuracy en el test oficial de BANKING77.
- Triaje en chat de soporte: integrado en un pipeline de conversacion, etiqueta el mensaje del usuario antes de que un agente humano o un sistema de respuesta lo procese, reduciendo el tiempo de espera.
- Analitica de motivos de contacto: procesar en lote historicos de conversaciones para agregar volumen por intencion (por ejemplo, `card_arrival` o `exchange_rate`) y detectar picos operativos.
- Clasificacion en tiempo casi real: con 44 mensajes por segundo en batch 32 sobre A100 40GB, es viable para volumenes moderados de produccion sin necesidad de infraestructura masiva.
- Filtrado previo a modelos generativos: usar el adaptador como primera etapa barata que etiqueta la intencion y luego invocar un modelo mayor solo para las intenciones que requieran respuesta generativa.
- Deteccion de intenciones en formularios o correo electronico: clasificar texto libre de clientes antes de poblar campos estructurados en un CRM.
- Evaluacion comparativa de estrategias de ajuste: sirve como referencia reproducible para medir LoRA frente a prompting en tareas de clasificacion cerrada, dado que la model card publica todos los hiperparametros y resultados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), todos sobre el split de test oficial de BANKING77 (3.080 mensajes), decodificacion greedy y thinking desactivado.

| Ejecucion | Datos de entrenamiento | Accuracy | Macro-F1 | Error de calibracion | Etiquetas invalidas |
|---|---|---|---|---|---|
| Base, lista de etiquetas en el prompt | ninguno | 72,1% | 0,707 | 0,155 | 1,6% |
| LoRA, 1.001 ejemplos | 10% del split de train | 87,7% | 0,883 | 0,029 | 1,9% |
| LoRA, 9.772 ejemplos (este adaptador) | train menos validacion | 94,5% | 0,946 | 0,025 | 0,4% |

El error de calibracion es el expected calibration error sobre 10 bins de igual anchura; la confianza se calcula como el producto de las probabilidades de los tokens de la etiqueta generada. Las etiquetas invalidas son respuestas fuera de las 77 etiquetas: el modelo base tiende a parafrasear una etiqueta real (por ejemplo, `get_virtual_card` en lugar de `getting_virtual_card`), mientras que el adaptador de 1.001 ejemplos tiende a inventar una plausible. El trie de prefijos elimina las respuestas invalidas y cambia la accuracy en +0,1 puntos para este adaptador, +0,7 para el de 1.001 ejemplos y nada para el base. El adaptador clasifica 44 mensajes por segundo en batch 32 con Unsloth sobre A100 40GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base Qwen3.5-9B en bf16 requiere aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV. El adaptador anade unos 58 MB en bf16 (29,1 M parametros).
- GPU recomendadas: A100 40GB es la unica configuracion documentada para entrenamiento (27,8 GB de memoria pico). Para inferencia, una GPU con 24 GB o mas (RTX 4090, A10G, L40S) deberia ser suficiente en bf16, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16, y en GPUs de 16 GB si se cuantiza el base; no hay confirmacion en la model card.
- Opciones de despliegue: transformers + peft es el camino documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador; la carga requiere `AutoModelForImageTextToText` y `PeftModel.from_pretrained`.
- Latencia y throughput: 44 mensajes por segundo en batch 32 sobre A100 40GB con Unsloth. No se documenta latencia por peticion individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy BANKING77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-banking77-LoRA | 29,1 M adaptador sobre 9B | no disponible | 94,5% | Apache-2.0 | Hugging Face (29 descargas) |
| Qwen3.5-9B base con prompt de etiquetas | 9B | no disponible | 72,1% | Apache-2.0 | Hugging Face |
| Adaptador LoRA de 1.001 ejemplos (mismo autor) | 29,1 M adaptador | no disponible | 87,7% | no disponible | no disponible como artefacto separado |
| Clasificadores especializados de BANKING77 (referencias del dataset) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparacion con clasificadores dedicados como Dual Sentence Encoders de PolyAI ni con otros modelos de la misma categoria. Los unicos puntos de comparacion publicados son el modelo base con prompting y la version con menos datos de entrenamiento.

## Limitaciones y advertencias

- El adaptador siempre responde con una de las 77 intenciones de BANKING77. No existe clase "other", por lo que un mensaje fuera de ese conjunto recibe igualmente una etiqueta bancaria.
- Solo ingles y un unico dominio. Todos los resultados son sobre el test oficial de BANKING77; la accuracy y la calibracion en trafico real no estan medidas.
- Riesgo de alucinacion de etiquetas: aunque el adaptador completo reduce las etiquetas invalidas al 0,4%, sigue generando respuestas fuera del conjunto en una fraccion de casos. El trie de prefijos lo corrige, pero anade complejidad al despliegue.
- La carga con `AutoModelForCausalLM` en lugar de `AutoModelForImageTextToText` hace que el adaptador no tenga efecto; es un error de integracion documentado y facil de cometer.
- El adaptador se entreno con thinking desactivado; no hay datos sobre su comportamiento con thinking activado.
- Licencia Apache-2.0 permite uso comercial, pero el dataset BANKING77 es CC-BY-4.0 y requiere atribucion a PolyAI segun la cita de la model card.
- El modelo tiene 29 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados declarados.
- No se documentan sesgos especificos, pero al entrenarse solo con datos de BANKING77 puede heredar los sesgos de ese corpus y generalizar mal a dominios o variedades del ingles no representadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovusEdge/Qwen3.5-9B-banking77-LoRA
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77
- Codigo de entrenamiento y evaluacion (repositorio del autor): https://github.com/NovusEdge/finetune-lifeboat
- Paper de BANKING77: Casanueva, Temcinas, Gerz, Henderson y Vulic, "Efficient Intent Detection with Dual Sentence Encoders", NLP4ConvAI 2020: https://arxiv.org/abs/2003.04807
