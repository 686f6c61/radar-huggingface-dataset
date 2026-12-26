# sameerkharel/3D-RepairCritic-4B-v1.1

## Resumen

3D-RepairCritic-4B-v1.1 es un adaptador LoRA publicado por el usuario sameerkharel sobre el modelo base unsloth/Qwen3.5-4B. Se distribuye como un repositorio de PEFT de 0,3 GB, lo que corresponde al peso de los adaptadores y no a los pesos completos del modelo, que deben descargarse por separado desde el repositorio del modelo base. La ficha de modelo no documenta el dominio de entrenamiento real, pero el nombre sugiere un modelo orientado a criticar o evaluar reparaciones en el contexto de modelado 3D.

El modelo se entrenó mediante SFT (supervised fine-tuning) con adaptadores LoRA usando el stack de Unsloth, TRL y Transformers. La model card está prácticamente vacía: no incluye información sobre datos de entrenamiento, hiperparámetros, licencia, idiomas ni evaluación. Por tanto, cualquier uso en producción requiere validación propia.

Su relevancia es limitada pero directa para quien necesite un ajuste ligero y de bajo coste de un modelo de 4B para una tarea concreta de crítica técnica. El hecho de que se publique como adaptador PEFT facilita integrarlo sobre el modelo base sin duplicar pesos, aunque también implica una dependencia fuerte de la versión exacta de Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5-4B, con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; numero exacto de parametros del adaptador no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible; al ser un adaptador PEFT, la cuantizacion aplica al modelo base |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | adapter_model (safetensors) del repositorio PEFT; no se distribuyen pesos completos |

## Arquitectura y entrenamiento

Se trata de un modelo derivado de unsloth/Qwen3.5-4B, una arquitectura transformer de aproximadamente 4.000 millones de parametros. El ajuste se realizo mediante LoRA (low-rank adaptation) con entrenamiento SFT supervisado, usando las librerias Unsloth, TRL y Transformers. El repositorio contiene unicamente los adaptadores, con un tamano de 0,3 GB, lo que es coherente con un ajuste LoRA de rango reducido sobre un modelo de 4B.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, el rango y el alfa del LoRA ni los hiperparametros de entrenamiento. Tampoco se documentan innovaciones tecnicas especificas. El modelo cita el paper de Lacoste et al. (2019) unicamente como referencia generica para estimar emisiones de carbono, no como base tecnica del modelo.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta conversational del repositorio.
- Critica o evaluación de reparaciones en el contexto de modelado 3D, segun el nombre del modelo; el dominio real no esta documentado.
- Hereda las capacidades del modelo base Qwen3.5-4B, que no se detallan en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada, depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible; depende del modelo base.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion automatica de reparaciones en mallas 3D: el modelo puede recibir una descripcion textual de una malla defectuosa y una propuesta de reparacion, y devolver una crítica. Adecuado si se ha entrenado especificamente para ello, cosa que no esta confirmada.
- Revision de pipelines de reparacion de mallas en herramientas CAD o de impresion 3D: integrado como componente de evaluacion textual para priorizar intervenciones.
- Prototipado rapido de asistentes tecnicos de dominio: al ser un LoRA ligero, permite experimentar con ajustes especificos sin reentrenar el modelo completo de 4B.
- Generacion de informes textuales sobre calidad de modelos 3D: si el ajuste cubre ese dominio, podria redactar resumenes de defectos.
- Aprendizaje y docencia sobre fine-tuning: el repositorio sirve como ejemplo minimo de un adaptador LoRA entrenado con Unsloth y TRL.
- Evaluacion comparativa de adaptadores: al ser PEFT, se puede cargar y descargar rapidamente para comparar variantes sobre el mismo modelo base.
- Base para experimentos de destilacion o evaluacion automatica de criticos: util como punto de partida, no como sistema de produccion sin validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base Qwen3.5-4B en BF16/FP16: aproximadamente 8-10 GB solo para pesos, mas overhead de contexto y cache KV.
- VRAM estimada en cuantizacion 4-bit (GGUF Q4 o AWQ): aproximadamente 3-4 GB de pesos, con overhead adicional segun contexto.
- GPU recomendadas para el modelo base: NVIDIA A100, H100, L40S, RTX 4090, RTX 3090; tambien GPUs consumer de 16 GB o 24 GB en cuantizacion 4-bit.
- Caben en GPU consumer: si, con cuantizacion y contexto moderado, en GPUs con 8-16 GB (por ejemplo RTX 4070, RTX 3080, RTX 4090).
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y Transformers con PEFT; los adaptadores LoRA se cargan sobre el modelo base y son compatibles con vLLM y Transformers. Ollama y llama.cpp requieren fusionar los adaptadores con el modelo base antes de convertirlos a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sameerkharel/3D-RepairCritic-4B-v1.1 (adaptador LoRA) | 4B base | no disponible | no disponible | Hugging Face (PEFT) |
| unsloth/Qwen3.5-4B (modelo base) | 4B | no disponible | no disponible | Hugging Face |
| Adaptadores LoRA SFT genericos sobre Qwen3.5-4B | 4B base | no disponible | variable | Hugging Face |
| Modelos de critica 3D especificos | no disponible | no disponible | no disponible | no disponible |

No hay models comparables con especificaciones publicas en la informacion disponible para hacer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre datos de entrenamiento, dominio real, sesgos ni evaluacion.
- Riesgo de alucinacion alto por falta de evaluacion publicada; no se conocen tasas de error.
- El adaptador solo funciona correctamente si se carga sobre la version exacta del modelo base unsloth/Qwen3.5-4B; cambios de version pueden degradar el comportamiento.
- La licencia no esta especificada, por lo que no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue en produccion.
- No se documentan idiomas soportados; no asumir buen rendimiento en castellano u otros idiomas distintos del que se uso en el entrenamiento.
- La longitud de contexto no esta disponible y depende del modelo base.
- Al ser un adaptador LoRA, el despliegue requiere cargar el modelo base completo; no es un modelo autonomo.
- No se dispone de informacion sobre sesgos demograficos ni tecnicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v1.1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Referencia de estimacion de emisiones citada en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact
