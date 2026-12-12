# samar-ali/madar-qwen2.5-0.5b-lora

## Resumen

Madar dispatch QLoRA es un adaptador LoRA publicado por el usuario samar-ali sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros desarrollado por Alibaba Qwen. El adaptador esta especializado en una tarea concreta de "dispatch" en arabe: clasificar o enrutar peticiones generando una respuesta en JSON exacto, presumiblemente para un sistema de enrutamiento de tickets o peticiones.

La relevancia del adaptador no reside en su tamano, sino en el contraste medido que reporta su model card: sobre 108 filas de test, el modelo base obtiene 0,0 de precision de cola (queue accuracy) y 0,0 de JSON exacto con 108 JSON invalidos; el modelo base con un "rulebook" en el prompt sube a 0,9; y el adaptador afinado alcanza 93,5 de precision de cola y 93,5 de JSON exacto con 0 JSON invalidos. Es decir, el fine-tuning transforma un modelo practicamente inutil para la tarea en uno que acierta en mas del 93 % de los casos, con un conjunto de entrenamiento muy pequeno (176 ejemplos).

El adaptador se entreno con Unsloth, 5 epocas, r=16, alpha=16, dropout 0, cuantizacion 4-bit, max_seq_length 512 y learning rate 2e-4, y sustituye a un adaptador anterior de 1 epoca. El repo ocupa 0,2 GB y solo declara soporte de arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-0.5B-Instruct (transformer decoder-only) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 0,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrenamiento (max_seq_length); contexto del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | entrenamiento en 4-bit (QLoRA); pesos del adaptador en safetensors |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 16 |
| Dropout LoRA | 0 |
| Learning rate | 2e-4 |
| Epocas | 5 |
| Herramienta de entrenamiento | Unsloth |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16, sin dropout, aplicado sobre Qwen2.5-0.5B-Instruct. El entrenamiento se realizo con Unsloth en 4-bit (QLoRA) durante 5 epocas, con max_seq_length de 512 y learning rate 2e-4. El conjunto de entrenamiento se reconstruyo a partir de los mismos 176 ejemplos, con 40 filas de validacion y 108 filas de test. No se especifica en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si hubo RLHF o DPO (en un adaptador LoRA supervisado de este tipo, lo habitual es SFT, pero no se confirma).

La innovacion practica no es arquitectonica sino de evaluacion: la model card mide con la respuesta dorada eliminada de cada prompt, evitando fugas de informacion, y compara tres brazos (base, base con rulebook y adaptador afinado). El resultado muestra que el fine-tuning supera ampliamente al prompting con reglas y elimina por completo los JSON invalidos. El adaptador reemplaza a uno anterior de 1 epoca publicado la misma noche.

## Capacidades

- Generacion de texto y respuestas estructuradas en formato JSON exacto para la tarea de dispatch.
- Clasificacion o enrutamiento de peticiones (queue accuracy) en arabe.
- Seguimiento de instrucciones del modelo base Qwen2.5-0.5B-Instruct.
- Salida JSON valida en el 100 % de las 108 filas de test reportadas (0 JSON invalidos).
- Soporte de tool calling / function calling: no disponible de forma especifica para el adaptador (heredado del base, no verificado).
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: limitadas al arabe segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte en arabe: el adaptador recibe el texto de la peticion y devuelve un JSON con la cola o categoria asignada; con 93,5 de precision de cola en test es adecuado para preclasificar antes de la revision humana.
- Clasificacion de correos o formularios entrantes: integrado en un pipeline que valida el JSON de salida y deriva a la cola correspondiente, eliminando practicamente los errores de formato.
- Automatizacion de dispatch en mesas de ayuda: el modelo asigna la cola y el sistema enruta; al ser un adaptador de 0,5B, se puede desplegar en CPU o GPU modestas con baja latencia.
- Preprocesado en pipelines de datos: normalizar peticiones en arabe a un esquema JSON fijo antes de almacenarlas o analizarlas.
- Prototipado rapido de clasificadores de intencion: con solo 176 ejemplos de entrenamiento, sirve como plantilla para reproducir el flujo QLoRA + Unsloth en otras taxonomias.
- Filtrado y triaje en atencion al cliente: como primera capa que descarta o etiqueta peticiones, reduciendo la carga de agentes humanos.
- Experimentacion academica: ejemplo de como un fine-tuning LoRA barato sobre un modelo de 0,5B supera al prompting con reglas en una tarea estructurada.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 108 filas de test, con la respuesta dorada eliminada de cada prompt:

| Brazo | Precision de cola | JSON exacto | JSON invalido |
|---|---|---|---|
| Base | 0,0 | 0,0 | 108 |
| Base + rulebook | 0,9 | 0,9 | 106 |
| Fine-tuned (este adaptador) | 93,5 | 93,5 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un peso minimo (repo de 0,2 GB); el modelo base de 0,5B en 4-bit ocupa aproximadamente 0,4-0,5 GB, y en fp16 alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers + PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del base (0,5B) se espera baja latencia incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Madar dispatch QLoRA (este) | 0,5B (base) + LoRA r=16 | 512 (entrenamiento) | Fine-tuning LoRA para dispatch en arabe | no disponible | Hugging Face, 39 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en la informacion | Modelo generalista de instrucciones | no disponible en la informacion | Hugging Face |
| Base + rulebook (prompting) | 0,5B | 512 | Prompting con reglas, sin entrenamiento | no disponible | No es un modelo publicado |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con 176 ejemplos, puede reproducir los sesgos y la distribucion de ese conjunto.
- Riesgo de alucinacion: aunque el JSON de salida es valido en el 100 % de los casos de test, la cola asignada puede ser incorrecta en aproximadamente el 6,5 % de los casos (93,5 de precision), por lo que conviene mantener validacion o revision humana.
- Limitaciones de contexto: max_seq_length de entrenamiento de 512 tokens; peticiones mas largas pueden degradar el rendimiento.
- Limitaciones de idioma: solo declara arabe; el comportamiento en castellano u otros idiomas no esta verificado.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de produccion.
- Caveat de produccion: el adaptador sustituye a una version anterior de 1 epoca; conviene fijar la revision concreta del repo para reproducibilidad.
- El modelo base Qwen2.5-0.5B-Instruct es muy pequeno; tareas de razonamiento complejo quedan fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/samar-ali/madar-qwen2.5-0.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (libreria): https://github.com/huggingface/peft
