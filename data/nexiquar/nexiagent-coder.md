# Nexiquar/NexiAgent-Coder

## Resumen

NexiAgent-Coder es un adaptador LoRA publicado por el usuario Nexiquar sobre el modelo base Qwen2.5-Coder-7B-Instruct (7.000 millones de parametros, licencia Apache-2.0). No es un modelo entrenado desde cero, sino un ajuste fino con QLoRA de 4 bits orientado a un comportamiento de "agente developer": generar codigo completo y testeable, interpretar tracebacks, corregir errores de forma iterativa tras ejecucion en sandbox y explicar en italiano sencillo.

El adaptador se distribuye como pesos PEFT (no como modelo completo), por lo que requiere cargar primero el modelo base y aplicar el adaptador, o bien fusionarlos mediante el script de merge incluido en el repositorio del proyecto. Los datos de entrenamiento son instrucciones de coding y depuracion del propio proyecto NexiAgent, con un dataset semilla descrito por el autor como pequeno.

Su relevancia es limitada pero ilustrativa: muestra el patron habitual de personalizacion de un modelo open source de 7B para tareas agenticas de programacion con hardware de consumo (una GPU CUDA de 16 GB o mas), y declara explicitamente sus limitaciones en lugar de presentarse como un modelo nuevo. El registro en Hugging Face no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct); adaptador LoRA sobre atencion y MLP |
| Parametros totales | 7B en el modelo base; el adaptador LoRA es un subconjunto adicional (rank 16, alpha 32, targets q/k/v/o/gate/up/down), numero exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador PEFT/LoRA (libreria `peft`); el modelo base en safetensors; GGUF no disponible |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-7B-Instruct es un transformer autoregresivo decoder-only de 7.000 millones de parametros. Sobre el se aplica un adaptador LoRA entrenado con QLoRA en precision 4-bit (formato NF4), con rango 16, alpha 32 y modulos objetivo q, k, v, o, gate, up y down. El entrenamiento se realizo con una sola GPU CUDA de al menos 16 GB de VRAM, segun indica la model card.

Los datos consisten en instrucciones originales de coding y depuracion del proyecto NexiAgent (`dataset/train.jsonl`), en formato chat con un system prompt especifico de NexiAgent. El script de entrenamiento (`training/train_lora.py`) y el de fusion del adaptador (`training/merge_and_push.py`) forman parte del repositorio del proyecto. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el autor advierte que el dataset semilla es pequeno y que la mejora frente al modelo base debe medirse con evaluacion basada en ejecucion antes de darla por confirmada.

## Capacidades

- Generacion de codigo completo y testeable, orientada a tareas de desarrollo.
- Interpretacion de tracebacks y correccion iterativa de bugs tras ejecucion en sandbox.
- Explicacion de codigo y errores en italiano sencillo, ademas de ingles.
- Comportamiento de agente developer en conversaciones multi-turno (generar, ejecutar, leer el error, corregir).
- Soporte de tool calling y function calling: no documentado de forma explicita en la model card (el modelo base lo soporta, pero el adaptador no lo detalla).
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: limitadas a italiano e ingles segun las etiquetas del modelo.

## Casos de uso

- Asistente de depuracion en bucle: el modelo recibe un traceback de Python, propone una correccion y, tras ejecutar el codigo en un sandbox, itera sobre el nuevo error. Su entrenamiento especifico en este flujo lo hace adecuado para pipelines de correccion automatica acotados.
- Generacion de codigo con explicacion en italiano: util para equipos italoparlantes que necesitan que el modelo justifique cada cambio en lenguaje sencillo, por ejemplo en documentacion tecnica o formacion interna.
- Integracion en un agente de desarrollo con ejecucion aislada: el adaptador encaja en arquitecturas donde un orquestador ejecuta el codigo generado en un contenedor y devuelve el resultado al modelo para la siguiente iteracion.
- Prototipado rapido de scripts y pruebas unitarias: el modelo puede generar funciones con tests asociados, siempre que se validen con ejecucion real antes de aceptarlos.
- Soporte a revisiones de codigo en entornos de desarrollo pequenos: con 7B de parametros y una GPU de 16 GB, puede desplegarse en una estacion de trabajo o servidor modesto para sugerencias de correccion.
- Educacion y tutoria de programacion en italiano: la capacidad de explicar errores en lenguaje sencillo resulta adecuada para materiales didacticos, con revision humana obligatoria.
- Experimentacion academica con LoRA: sirve como ejemplo reproducible de ajuste fino QLoRA de un modelo de 7B con scripts publicados, util para investigacion sobre agentes de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de evaluacion basada en ejecucion, y el propio autor senala que la mejora frente al modelo base debe medirse antes de afirmarla.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, el modelo base de 7B requiere aproximadamente 14-16 GB de VRAM; con cuantizacion de 4 bits puede bajar a unos 5-6 GB, aunque no se publican cuantizaciones GGUF del adaptador.
- GPU recomendadas: cualquier GPU CUDA con 16 GB o mas para entrenamiento (segun la model card); para inferencia en precision completa, A100, H100, RTX 4090 o RTX A6000.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16; en GPUs de 8-12 GB seria necesario cuantizar el modelo base a 4 u 8 bits.
- Opciones de despliegue: Transformers con `peft` (cargando el adaptador sobre el base), fusion del adaptador con `merge_and_push.py` y despliegue posterior con vLLM, TGI o llama.cpp una vez convertido a GGUF; Ollama no dispone de paquete oficial del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexiAgent-Coder (LoRA sobre Qwen2.5-Coder-7B-Instruct) | 7B + adaptador LoRA | No disponible | Agente developer en italiano e ingles | Apache-2.0 | Adaptador PEFT en Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | No disponible en la informacion | Codigo general, tool calling | Apache-2.0 | Modelo completo en Hugging Face |
| Qwen2.5-Coder-32B-Instruct | 32B | No disponible en la informacion | Codigo general de mayor capacidad | Apache-2.0 | Modelo completo en Hugging Face |
| CodeLlama-7B-Instruct | 7B | No disponible en la informacion | Codigo general | Licencia propia de Meta | Modelo completo en Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria, ya que no se dispone de datos de rendimiento del adaptador. Frente al modelo base, NexiAgent-Coder anade el comportamiento agentico y el idioma italiano, pero no se ha demostrado con benchmarks que supere al base en tareas generales de codigo.

## Limitaciones y advertencias

- Hereda todas las limitaciones del modelo base Qwen2.5-Coder-7B-Instruct, incluida la posibilidad de generar codigo incorrecto o inseguro.
- El autor recomienda explicitamente ejecutar siempre el codigo en sandbox y con tests; no debe confiarse en la salida sin validacion.
- El dataset de entrenamiento es pequeno y no se documenta su tamano ni su composicion, por lo que el riesgo de sobreajuste a las tareas del proyecto NexiAgent es alto.
- No hay evaluacion publicada que demuestre mejora frente al modelo base; el propio autor lo advierte.
- Cobertura linguistica limitada a italiano e ingles; el rendimiento en castellano no esta documentado.
- El adaptador debe combinarse con el modelo base; no es un modelo autonomo y su uso requiere gestionar dos artefactos (base y LoRA) o fusionarlos.
- Riesgo de alucinacion en explicaciones de errores y en APIs inexistentes, comun en modelos de 7B.
- Aunque la licencia declarada es Apache-2.0, conviene verificar que los datos de entrenamiento del proyecto no impongan restricciones adicionales para uso comercial.
- El registro tiene cero descargas y cero likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nexiquar/NexiAgent-Coder
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio del proyecto NexiAgent (scripts de entrenamiento y fusion): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles
