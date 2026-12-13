# ShubhamRasal/ministral3-8b-blender-bpy-v2

## Resumen

Ministral 3 8B for Blender bpy scripts, SFT v2 es un ajuste fino supervisado (SFT) del modelo multimodal `mistralai/Ministral-3-8B-Instruct-2512-BF16` de Mistral AI, especializado en la generacion de scripts de Python para Blender 4.5 usando el modulo `bpy`. Lo desarrolla ShubhamRasal en el contexto de la competicion White Circle Halo (pista de post-entrenamiento, categoria Mistral) y esta pensado para resolver un problema muy concreto: convertir una descripcion en lenguaje natural de una escena 3D en un script ejecutable en modo headless que construya esa escena desde cero.

El modelo parte de la arquitectura Mistral 3 multimodal (entrada image-text-to-text) con 8.918.026.240 parametros totales, y se distribuye como un unico checkpoint de pesos completos (no como adaptador LoRA separado): el autor fusiono un LoRA de rango 64 y alpha 128, aplicado a las proyecciones de atencion y MLP del modelo de lenguaje, sobre el modelo base. El repositorio ocupa 17,9 GB en safetensors.

Su relevancia es acotada pero clara: es un ejemplo reproducible de post-entrenamiento de un modelo de 8B para una tarea de generacion de codigo con verificacion automatica en un entorno real (Blender), con mejoras muy grandes respecto al modelo base en las comprobaciones de escena (de 0,222 a 0,992 en el conjunto de evaluacion original). El propio autor indica que este checkpoint es el punto de partida de una variante posterior entrenada con GRPO que obtiene mejores resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (image-text-to-text), ajuste fino sobre Mistral 3 8B Instruct |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors BF16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Mistral 3 8B Instruct en su variante multimodal image-text-to-text. El entrenamiento consistio en un SFT con LoRA (rango 64, alpha 128) aplicado a las proyecciones de atencion y MLP del modelo de lenguaje, posteriormente fusionado en los pesos del modelo base mediante el script `merge_peft_adapters.py` del proyecto Halo. No se documentan innovaciones arquitectonicas propias: el modelo hereda la arquitectura del base y solo cambia la distribucion de pesos tras el ajuste.

El dataset de entrenamiento, `ShubhamRasal/halo-blender-bpy-v2`, contiene 5.103 filas compuestas por 1.806 scripts generados por gpt-oss-120b (procedentes de la version 1), 2.282 scripts escritos por el propio modelo v1 (seleccionando el mas corto de 8 candidatos que superaron todas las comprobaciones de escena en Blender 4.5) y 1.015 scripts de referencia generados para tareas que la v1 nunca resolvio. Se entrenaron dos epocas, aproximadamente 620 pasos en 1.137 segundos sobre una GPU B200, con una perdida de evaluacion de 0,076. La receta esta publicada en `examples/sft/ministral3/ministral3-8b-blender-bpy-v2-lora.yaml`. No se menciona uso de RLHF ni DPO en esta version; el refinamiento con GRPO corresponde al modelo posterior.

## Capacidades

- Generacion de codigo Python para Blender 4.5 usando el modulo `bpy`, en formato de un unico bloque de codigo.
- Construccion de escenas 3D desde un escenario vacio (sin cubo, camara ni luz por defecto), en metros y con escala de unidad por defecto.
- Ejecucion headless: los scripts estan pensados para lanzarse con `blender -b --python`.
- Interpretacion de descripciones de escena en lenguaje natural ("Task: <the scene>") y traduccion a operaciones de modelado, materiales, iluminacion y camara.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque el ajuste se centra en texto a codigo.
- Formato de respuesta controlado: se le instruye a responder exactamente con un bloque `python` y nada mas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Generacion automatica de escenas de prueba en Blender: dado un enunciado de escena, el modelo produce un script ejecutable que la construye desde cero, lo que permite crear baterias de escenas sinteticas para tests de render, iluminacion o pipelines de assets.
- Prototipado rapido de scripts `bpy`: un artista o TD describe la escena que necesita y obtiene un punto de partida ejecutable que luego puede refinar a mano, reduciendo el tiempo de escritura de la API de Blender.
- Automatizacion de tareas de render headless: integrado en un pipeline CI/CD que lanza `blender -b --python`, el modelo puede generar los scripts de configuracion de escena para renders por lotes sin intervencion manual.
- Docencia y ejemplos de API: sirve para producir ejemplos canonicos de uso de `bpy` (creacion de objetos, materiales, camaras) a partir de descripciones en lenguaje natural, utiles en materiales formativos.
- Evaluacion de modelos de codigo en entornos verificables: al tener comprobaciones de escena objetivas en Blender, es un banco de pruebas realista para medir generacion de codigo con feedback del entorno, no solo similitud textual.
- Base para post-entrenamiento propio: al estar licenciado bajo apache-2.0 y publicarse la receta y el dataset, sirve como punto de partida para SFT o GRPO sobre dominios graficos similares (otros DCC, motores de render).
- Generacion de variaciones de escena a partir de plantillas: el modelo puede adaptar scripts existentes a nuevas descripciones manteniendo la estructura de ejecucion headless, util para generar datasets de escenas parametrizadas.

## Benchmarks y rendimiento

Los unicos datos publicados son las comprobaciones de escena superadas (media de la proporcion de checks pasados, 3 semillas):

| Conjunto de prueba | Modelo base | SFT v2 |
|---|---|---|
| Evaluacion original (240 tareas) | 0,222 | 0,992 |
| Reformulaciones reservadas (240 tareas) | 0,056 | 0,943 |
| Escenas escritas a mano (20) | 0,030 | 0,779 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 18 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para uso comodo.
- GPU recomendadas: B200 (usada en entrenamiento), A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen ajustado.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; para reducir VRAM habria que cuantizar manualmente, lo que puede degradar la precision del codigo generado.
- Despliegue: transformers (libreria declarada), con posibilidad de servir mediante vLLM o TGI si se valida compatibilidad con la arquitectura Mistral 3; no se documenta soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el unico dato de rendimiento es el entrenamiento (620 pasos en 1.137 s en una B200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B Blender bpy SFT v2 | 8,9 B | no disponible | Codigo Blender bpy (SFT) | apache-2.0 | Hugging Face |
| Ministral 3 8B Blender bpy GRPO (mismo autor) | no disponible | no disponible | Codigo Blender bpy (SFT + GRPO) | no disponible | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | 8,9 B aprox. | no disponible | Instruct multimodal general | no disponible | Hugging Face |

El autor indica explicitamente que la variante GRPO obtiene mejores resultados y recomienda usarla frente a este checkpoint. No se dispone de datos de benchmarks comparativos con otros modelos especializados en generacion de codigo para Blender.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado exclusivamente a scripts `bpy` para Blender 4.5 en escenas vacias; fuera de ese dominio el rendimiento puede degradarse respecto al modelo base.
- El propio autor recomienda usar la variante GRPO en lugar de este checkpoint, lo que sugiere que esta version queda como paso intermedio.
- Riesgo de alucinacion de API: puede generar llamadas a funciones de `bpy` inexistentes o con firmas incorrectas; la verificacion en Blender es imprescindible en produccion.
- Rendimiento no perfecto en entradas fuera de distribucion: 0,779 en escenas escritas a mano frente a 0,992 en el conjunto original, lo que indica sensibilidad a la formulacion del prompt.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue; el prompt de referencia esta en ingles.
- No hay informacion sobre cuantizaciones, contexto maximo ni latencia, lo que complica planificar despliegues en produccion.
- Licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Mistral 3 y del dataset utilizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShubhamRasal/ministral3-8b-blender-bpy-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Variante GRPO del mismo autor: https://huggingface.co/ShubhamRasal/ministral3-8b-blender-bpy-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/ShubhamRasal/halo-blender-bpy-v2
- Proyecto Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
