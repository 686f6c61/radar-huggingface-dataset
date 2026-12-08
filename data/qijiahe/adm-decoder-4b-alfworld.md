# QijiaHe/ADM-Decoder-4B-ALFWorld

## Resumen

ADM-Decoder-4B-ALFWorld es un adaptador LoRA de seleccion de acciones (Action Decision Model, ADM) construido sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla QijiaHe y resuelve un problema muy concreto: dado un estado textual del entorno ALFWorld y cinco acciones candidatas propuestas por un actor congelado (GiGPO-Qwen2.5-7B-Instruct-ALFWorld), el modelo elige cual de las cinco ejecutar. No genera la accion directamente ni interactua con el entorno; unicamente emite un indice de seleccion entre 1 y 5.

El modelo es relevante como pieza de investigacion en el area de action-decision-models y seleccion de acciones con LoRA sobre modelos pequenos. Su interes practico esta en demostrar que un selector de 4B con 65 M de parametros entrenables puede igualar a un selector basado en un modelo profesor mucho mayor (gpt-6.1-sol) en la tarea de ALFWorld, con una tasa de exito del 93,3% frente al 88,1% del actor greedy.

Se trata de un adaptador PEFT de aproximadamente 260 MB que requiere el modelo base Qwen3.5-4B (revision fijada 851bf6e) para funcionar. El repositorio no redistribuye los pesos del modelo base ni del actor. El entrenamiento se realizo con GiGPO y etiquetado pre-ejecucion por parte de un profesor, sobre un conjunto de 3.531 estados de entrenamiento y 410 de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 (Qwen3_5ForConditionalGeneration) |
| Parametros totales | Adaptador: 64.929.792 parametros entrenables (~260 MB); modelo base: 4B (no incluido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (cutoff de entrenamiento); inferencia historica con 32 tokens de salida |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones de Qwen3.5) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA); requiere modelo base Qwen3.5-4B |
| Rango LoRA | 32, alpha 64, dropout 0.05 |
| Modelo base | Qwen/Qwen3.5-4B, revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a |
| Actor congelado | langfeng01/GiGPO-Qwen2.5-7B-Instruct-ALFWorld, revision 895c9fe1db239ae6140ffec7801a51e157292f83 |
| Dataset | QijiaHe/ADM-ALFWorld-Data (3.531 train / 410 validacion) |
| Checkpoint seleccionado | checkpoint-350 (menor perdida de desarrollo) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer denso de 4B parametros. La capa LoRA anade 64.929.792 parametros entrenables con rango 32, alpha 64 y dropout 0.05, lo que supone aproximadamente el 1,6% del tamano del modelo base. El modelo se carga con `Qwen3_5ForConditionalGeneration` en bf16, atencion SDPA y decodificacion greedy con 32 tokens de salida. La salida esperada es un objeto JSON del tipo `{"selection": N}` con N entre 1 y 5.

El entrenamiento se realizo con GiGPO (Group-in-Group Policy Optimization) y etiquetado pre-ejecucion por parte del profesor gpt-6.1-sol. Se completaron 442 pasos de optimizacion en 2 epocas, con learning rate 1e-4 y batch efectivo de 16. El cutoff de entrenamiento fue de 32.768 tokens. El conjunto final utilizado contiene 3.531 estados de entrenamiento y 410 de validacion, aunque el directorio del modelo registra un objetivo inicial de 5.000/500. El checkpoint liberado es el de menor perdida de desarrollo (checkpoint-350), no el ultimo paso de optimizacion. Los 496 tensores del adaptador fueron verificados para valores finitos y se realizaron comprobaciones de round-trip del dataset y de los splits.

## Capacidades

- Seleccion de acciones: dado un estado textual y cinco candidatas, emite un indice de seleccion entre 1 y 5.
- Razonamiento de decision pre-ejecucion: evalua las opciones antes de que el actor ejecute una accion.
- Generacion de texto estructurado: salida en formato JSON (`{"selection": N}`).
- Integracion con pipelines de agentes: actua como modulo selector dentro de un bucle de agente con un actor separado.
- Procesamiento de observaciones textuales de ALFWorld con historial de dos pasos.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No soporta tool calling general, vision, audio ni modo thinking (la inferencia usa `enable_thinking=False`).

## Casos de uso

- Seleccion de acciones en entornos ALFWorld: el modelo recibe el estado textual y las cinco propuestas del actor GiGPO y devuelve el indice de la accion mas prometedora, mejorando la tasa de exito del 88,1% al 93,3%.
- Investigacion en action-decision-models: sirve como referencia reproducible para estudiar selectores LoRA sobre modelos pequenos frente a selectores basados en profesores grandes.
- Destilacion de profesores en agentes: el etiquetado pre-ejecucion de gpt-6.1-sol se transfiere a un adaptador de 65 M de parametros, lo que permite estudiar la fidelidad de la destilacion en tareas de decision secuencial.
- Evaluacion de politicas de agente: se puede usar como componente de seleccion en comparaciones controladas entre politicas greedy y de multiples candidatas.
- Baseline para experimentos de GiGPO: integrado con el actor congelado, permite medir el impacto de un selector aprendido frente a heuristicas.
- Prototipado de bucles de agente texto-a-accion: el formato de mensajes sistema/usuario con cinco candidatas ordenadas facilita la integracion en pipelines propios mediante `inference.py`.

## Benchmarks y rendimiento

Evaluacion historica sobre 134 tareas oficiales no vistas, maximo 50 acciones por tarea, semilla 42, observaciones solo texto e historial de dos pasos. El selector compara cinco muestras del actor GiGPO a temperatura 0,7 y top-p 0,9.

| Metodo | Tareas exitosas | Tasa de exito |
|---|---:|---:|
| Actor GiGPO greedy | 118/134 | 88,1% |
| GiGPO + selector Sol | 125/134 | 93,3% |
| GiGPO + este ADM | 125/134 | 93,3% |

El autor advierte que son comparaciones controladas de selectores y que los presupuestos de candidatas difieren entre la seleccion greedy y la de cinco candidatas; no reproducen el protocolo original del paper de GiGPO.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B en bf16 requiere aproximadamente 8-9 GB; con el adaptador LoRA anadido, en torno a 9-10 GB. Con cuantizacion de 8 bits o 4 bits del base, la huella baja a unos 5-7 GB, aunque el adaptador se distribuye en safetensors y no se han publicado cuantizaciones especificas.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y previsiblemente en GPUs de 12-16 GB con cuantizacion del base.
- Opciones de despliegue: Transformers con PEFT 0.18.1 o superior y soporte de Qwen3.5, atencion SDPA y decodificacion greedy. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles. La inferencia historica genera 32 tokens con decodificacion greedy, lo que mantiene la latencia por decision baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito (ALFWorld) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADM-Decoder-4B-ALFWorld (este) | 65 M entrenables sobre base 4B | 32.768 | 93,3% (125/134) | No disponible | Hugging Face |
| GiGPO + selector Sol (gpt-6.1-sol) | Profesor propietario | No disponible | 93,3% (125/134) | Propietaria | No publico |
| Actor GiGPO greedy (Qwen2.5-7B-Instruct) | 7B | 16.384 | 88,1% (118/134) | No disponible en esta ficha | Hugging Face |

La comparativa se limita al ecosistema del propio experimento; no se dispone de datos de otros selectores de acciones comparables publicados.

## Limitaciones y advertencias

- El modelo solo emite un indice de seleccion; no ejecuta acciones ni interactua con el entorno. Requiere un actor externo (GiGPO-Qwen2.5-7B-Instruct-ALFWorld) para funcionar.
- Depende de una revision concreta del modelo base (851bf6e) y de PEFT 0.18.1 o superior; otras versiones pueden alterar el comportamiento.
- Entrenado exclusivamente en ingles y sobre el dominio ALFWorld; no se espera generalizacion a otros entornos sin reentrenamiento.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial. El modelo base y el actor conservan sus terminos upstream.
- Riesgo de alucinacion en la seleccion: el modelo puede elegir un indice no valido o incoherente con el estado; el parseo de la salida debe validarse.
- El conjunto de validacion es reducido (410 estados) y la evaluacion se realizo sobre 134 tareas con semilla unica, por lo que la varianza estadistica no esta cuantificada.
- El autor advierte que la comparacion con el selector Sol no reproduce el protocolo del paper original de GiGPO y que los presupuestos de candidatas difieren.
- No se han publicado cuantizaciones ni integraciones con motores de inferencia de alto rendimiento; el despliegue se limita a Transformers + PEFT.
- El repositorio no incluye los pesos del modelo base ni del actor, solo el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QijiaHe/ADM-Decoder-4B-ALFWorld
- Dataset: https://huggingface.co/datasets/QijiaHe/ADM-ALFWorld-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Actor congelado: https://huggingface.co/langfeng01/GiGPO-Qwen2.5-7B-Instruct-ALFWorld
- Documentacion de Qwen3.5 en Transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
