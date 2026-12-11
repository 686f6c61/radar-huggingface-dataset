# SimpleTuner/Qwen-Image-2.1-training-assistant-v1

## Resumen

SimpleTuner/Qwen-Image-2.1-training-assistant-v1 es un adaptador LoRA experimental disenado para actuar como "asistente de entrenamiento" durante el ajuste fino de LoRAs de concepto sobre el modelo de difusion texto-a-imagen Qwen-Image-2.1. Lo desarrolla el proyecto SimpleTuner, el framework de entrenamiento de difusion open source, y no es un modelo generativo autonomo: es un componente auxiliar que se mantiene congelado y activo durante el entrenamiento de un LoRA downstream, y se desactiva en la inferencia final.

El adaptador se entrena desde cero durante 1.000 actualizaciones sobre un conjunto de 10.000 imagenes generadas por el propio Qwen-Image-2.1 a partir de captions largos de CC12M. Su proposito es reducir el "spillover" de concepto, es decir, que el LoRA de concepto que se esta entrenando contamine prompts no relacionados. La version v1 que aqui se describe corrige un error de coeficientes en el optimizador adamw_bf16 respecto a una iteracion anterior.

Es relevante ahora porque el ecosistema de ajuste fino de modelos de imagen carece de herramientas estandarizadas para mitigar la contaminacion de conceptos, y este adaptador propone un mecanismo concreto (asistente congelado durante el entrenamiento) integrado directamente en SimpleTuner. No obstante, el propio autor lo etiqueta como experimental y advierte que no ha demostrado una receta de aprendizaje de concepto exitosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el transformer de difusion Qwen-Image-2.1 |
| Parametros totales | 33.554.432 parametros entrenables (rango 32, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible; entrenado y distribuido en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar de rango 32 y alpha 32 aplicado sobre las proyecciones de atencion `to_q`, `to_k`, `to_v` y `to_out.0` del transformer de difusion de Qwen-Image-2.1. No modifica el VAE ni el codificador de texto del modelo base. Se entrena con precision BF16, optimizador `adamw_bf16` corregido, learning rate de `1e-4` constante tras 25 pasos de calentamiento, clipping de norma global a 1.0 y gradient checkpointing con intervalo 2. El entrenamiento se ejecuto en una unica GPU NVIDIA L40S durante 1.000 actualizaciones con batch 1 y sin acumulacion de gradientes.

El dataset de entrenamiento son 10.000 imagenes generadas por el Qwen-Image-2.1 base sin modificar, con 40 pasos de inferencia nativos, CFG 1 y BF16, producidas en ocho GPU H100. Las captions provienen del campo `long_caption` de CC12M; las imagenes originales de CC12M no se usaron como objetivos. Las imagenes se decodificaron con el VAE de fotograma completo y se almacenaron como PNG, y durante el entrenamiento se recodifican, por lo que los objetivos difieren de latentes de profesor almacenados directamente en cache. El conjunto cubre resoluciones base de 512, 1024, 1536 y 2048 en formatos cuadrado, retrato y paisaje. La correccion respecto a la version anterior afecta al calculo del termino estocastico del optimizador (`input + alpha * other`, frente al orden inverso de coeficientes previo), y tambien cambian el learning rate (de `1e-5` a `1e-4`) y el clipping (de valor individual a 0.01 a norma global de 1.0).

## Capacidades

- Modulacion del entrenamiento de LoRAs de concepto sobre Qwen-Image-2.1: se mantiene congelado y activo durante el ajuste fino downstream.
- Reduccion del spillover de concepto en prompts no relacionados, segun la comparacion preliminar del autor.
- Integracion nativa con SimpleTuner mediante los campos `assistant_lora_path`, `assistant_lora_weight_name`, `disable_assistant_lora`, `assistant_lora_strength` y `assistant_lora_inference_strength`.
- Compatibilidad con el metodo de destilacion `assistant_lora`, que genera un asistente mediante generacion online de profesor.
- Soporte de buckets de resolucion multiples (512, 1024, 1536, 2048) en orientaciones cuadrada, retrato y paisaje.
- No dispone de trigger word, no es un adaptador de personaje y no es un adaptador de generacion en pocos pasos.
- No se ha validado con versiones anteriores de Qwen Image.

## Casos de uso

- Entrenamiento de LoRAs de personaje con menor contaminacion: se activa el asistente congelado a fuerza 1.0 durante el ajuste del LoRA de concepto y se desactiva en cada validacion, de modo que el adaptador aprenda el concepto sin filtrarlo a prompts ajenos.
- Investigacion sobre spillover de concepto: el asistente permite montar experimentos controlados con semillas, pesos iniciales y estados RNG identicos entre ejecucion asistida y ejecucion de control, como hizo el autor con el concepto Domokun.
- Pipeline de ajuste fino en SimpleTuner: se incorpora al JSON de configuracion de concepto junto a `model_family: qwen_image` y `model_flavour: v2.1`, sin cambiar el flujo de entrenamiento habitual.
- Destilacion con profesor online: se usa como componente del metodo `distillation_method: assistant_lora` para generar un asistente a partir de generacion del profesor en linea.
- Experimentacion con adaptadores de bajo rango en modelos de difusion: su tamano reducido (33,5 M de parametros, repo de 0,1 GB) facilita iterar en una sola GPU de gama profesional como la L40S.
- Validacion de recetas de entrenamiento: sirve para comparar configuraciones de optimizador, learning rate y clipping manteniendo constante el resto del pipeline, gracias a la trazabilidad documentada en `training_details.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor aporta unicamente una evaluacion cualitativa de una comparacion downstream:

| Aspecto evaluado | Ejecucion de control | Ejecucion asistida |
|---|---|---|
| Prompt de playa con concepto Domokun | No produce Domokun de forma fiable; el sujeto principal sigue siendo una persona | No produce Domokun de forma fiable; el sujeto principal sigue siendo una persona |
| Prompt de bufanda roja con concepto Domokun | No produce Domokun de forma fiable | No produce Domokun de forma fiable |
| Prompt de zorro no relacionado | Introduce rasgos tipo Domokun: criatura rectangular marron con boca roja y dientes triangulares | Mantiene un zorro naranja reconocible leyendo un libro, con desplazamiento hacia ilustracion cartoon |
| Retrato de anciana no relacionado | Coherente | Coherente |

La comparacion uso adaptadores de concepto de rango 32 entrenados 1.000 actualizaciones a 2048 px sobre RareConcepts/Domokun, con trigger de emoji cuadrado marron, validacion a 40 pasos y CFG 1. El autor advierte que cubre una sola semilla, dos prompts de personaje y dos prompts no relacionados, y que no demuestra una receta exitosa ni un beneficio general de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el adaptador se carga junto al modelo base Qwen-Image-2.1 en BF16, por lo que el requisito dominante es el del modelo base completo.
- GPU de entrenamiento documentada: NVIDIA L40S para el adaptador; ocho H100 para la generacion del dataset de 10.000 imagenes.
- Entrenamiento downstream de referencia: adaptadores de concepto de rango 32 a 2048 px con batch 1 y gradient checkpointing, ejecutables en una sola GPU profesional.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende del modelo base y de la cuantizacion empleada.
- Opciones de despliegue: SimpleTuner con soporte de assistant-LoRA para Qwen Image 2.1; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/Qwen-Image-2.1-training-assistant-v1 | LoRA asistente de entrenamiento sobre Qwen-Image-2.1 | 33,5 M entrenables | no aplica | qwen-research | Hugging Face, 0 descargas |
| Qwen/Qwen-Image-2.1 | Modelo base texto-a-imagen | no disponible | no disponible | qwen-research | Hugging Face |
| LoRA de concepto estandar (control del autor) | Adaptador de concepto sin asistente | rango 32 | no aplica | segun autor | Entrenamiento local |

No se dispone de informacion sobre otros adaptadores asistentes de entrenamiento comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor declara explicitamente que no se ha demostrado un entrenamiento exitoso del concepto Domokun con este asistente.
- La evaluacion cubre una sola semilla, dos prompts de personaje y dos prompts no relacionados; no establece preservacion amplia de calidad.
- Persisten artefactos de geometria en bicicletas en las comprobaciones visuales del propio asistente a 1024 y 2048 px.
- No debe interpretarse la preservacion de sujetos no relacionados como evidencia de que el concepto nuevo se haya aprendido.
- No tiene trigger word, no es adaptador de personaje ni de generacion en pocos pasos.
- No se ha probado con versiones anteriores de Qwen Image.
- El run consume 1.000 imagenes muestreadas de un pool de 10.000; no completa una pasada sobre el dataset.
- La licencia qwen-research puede restringir el uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de usarlo en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-training-assistant-v1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Dataset de entrenamiento: https://huggingface.co/datasets/webshart/qwen-image-2.1-generated-images
- Detalles de entrenamiento: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-training-assistant-v1/blob/main/training_details.json
- Licencia: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-training-assistant-v1/blob/main/LICENSE
