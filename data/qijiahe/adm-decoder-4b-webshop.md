# QijiaHe/ADM-Decoder-4B-WebShop

## Resumen

ADM-Decoder-4B-WebShop es un adaptador LoRA de tipo action decision model (ADM) desarrollado por QijiaHe para el entorno WebShop, un benchmark de compra de productos en navegador simulado. El modelo no genera acciones directamente, sino que actua como arbitro entre cinco acciones candidatas propuestas por un actor congelado (GiGPO-Qwen2.5-7B-Instruct-WebShop), seleccionando cual de ellas ejecutar mediante una salida estructurada `{"selection": N}`.

El modelo se construye sobre Qwen/Qwen3.5-4B mediante PEFT con rango LoRA 32, y se entrena con 5.000 estados de entrenamiento y 500 de validacion etiquetados por GPT-6.1 Sol antes de la ejecucion. Forma parte del trabajo *Action Decision Models for Computer Use* (arXiv:2612.11711), que propone separar la propuesta de acciones de la decision final como estrategia para mejorar agentes de uso de computador.

Su relevancia radica en que introduce un patron arquitectonico de "decoder separado" para agentes: en lugar de pedir a un unico modelo que razone y actue, se desacopla la generacion de candidatos de la seleccion final, lo que permite usar modelos mas pequenos y especializados en la fase critica de decision. La licencia Apache 2.0 facilita su reutilizacion, aunque el modelo base y el actor conservan sus terminos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre transformer decoder Qwen3.5; salida estructurada de seleccion 1-5 |
| Parametros totales | 4B en el modelo base (Qwen3.5-4B); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-4B; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 para inferencia; el adaptador se distribuye en safetensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (modelo base y actor con terminos upstream propios) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el modelo base Qwen/Qwen3.5-4B @ 851bf6e8 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado sobre Qwen/Qwen3.5-4B (revision 851bf6e8), un transformer decoder con soporte multimodal segun el procesador `Qwen3_5ForConditionalGeneration`. La cabeza funcional no es generativa libre: el modelo recibe el historial de mensajes del entorno WebShop (estado, observacion, cinco acciones candidatas propuestas por el actor GiGPO-Qwen2.5-7B-Instruct-WebShop) y emite un JSON con el indice de la accion a ejecutar, con `enable_thinking=False` en el template de chat.

El entrenamiento usa el dataset QijiaHe/ADM-WebShop-Data con 5.000 estados de train y 500 de validacion, etiquetados por GPT-6.1 Sol antes de la ejecucion (es decir, con la accion optima conocida a priori). Se optimiza con learning rate 1e-4 durante 2 epocas y se conserva el checkpoint con menor perdida de validacion. La innovacion principal es el desacople actor-decisor: el actor propone cinco candidatos y el ADM elige, lo que reduce el espacio de decision y permite especializar un modelo pequeno en la fase critica.

## Capacidades

- Seleccion de acciones entre cinco candidatas en entornos WebShop, con salida JSON `{"selection": N}` (N entre 1 y 5).
- Razonamiento sobre estado de navegacion y observaciones de la pagina para elegir la accion mas adecuada.
- Integracion con un actor externo (GiGPO-Qwen2.5-7B-Instruct-WebShop) mediante un protocolo fijo de mensajes y orden de candidatos.
- Soporte de inferencia determinista (`do_sample=False`) para reproducibilidad en evaluacion.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se declaran capacidades de tool calling, agentes multi-paso autonomos, vision o audio mas alla de lo que herede del modelo base.

## Casos de uso

- Evaluacion de agentes WebShop: usar el ADM como capa de decision sobre un actor congelado para medir la tasa de exito en tareas de compra simulada, comparando la seleccion del ADM con la del actor solo.
- Investigacion en desacople actor-decisor: replicar el patron de ADM para estudiar si un modelo pequeno (4B) puede igualar o superar a un actor grande (7B) en la fase de seleccion de accion.
- Pipeline de agentes de uso de computador: integrar el ADM como modulo de arbitraje entre candidatos generados por un LLM mayor, reduciendo el coste de la fase de decision.
- Generacion de datos de preferencia: usar las selecciones del ADM para etiquetar trayectorias y entrenar actores con RL o DPO.
- Prototipado rapido de entornos de e-commerce: adaptar el formato de mensajes y candidatos para entornos con estructura similar (seleccion entre N opciones con observacion textual).
- Benchmarking de robustez: evaluar como varia la seleccion del ADM ante perturbaciones en el orden de candidatos o en la observacion, al ser un modelo pequeno y determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B en bfloat16 requiere aproximadamente 8-9 GB de VRAM; el adaptador LoRA anade una cantidad marginal (repo de 0.3 GB).
- GPU recomendadas: A100 40GB, H100 80GB o RTX 4090 24GB para inferencia en bfloat16 sin cuantizar.
- Cabe en GPU consumer: si, en RTX 4090 (24GB) y potencialmente en RTX 3090 (24GB) o GPUs de 16GB con cuantizacion del modelo base (no documentada en la model card).
- Opciones de despliegue: Transformers + PEFT 0.18.1 o superior con soporte Qwen3.5; vLLM, llama.cpp u Ollama no estan documentados para este adaptador.
- Latencia y throughput: no disponibles; la generacion esta limitada a `max_new_tokens=32` y `do_sample=False`, lo que sugiere latencias bajas por paso, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADM-Decoder-4B-WebShop | 4B (base) + LoRA | no disponible | Seleccion entre 5 acciones WebShop | apache-2.0 | Hugging Face |
| GiGPO-Qwen2.5-7B-Instruct-WebShop (actor) | 7B | no disponible | Generacion de acciones candidatas | upstream Qwen | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Generacion general | upstream Qwen | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo emite una seleccion entre cinco candidatas; no genera acciones libres ni texto abierto, por lo que su utilidad esta acotada al protocolo actor-decisor de WebShop.
- Depende criticamente del actor GiGPO-Qwen2.5-7B-Instruct-WebShop y del orden de candidatos; alterar el formato de mensajes o el orden invalida la seleccion.
- Entrenado exclusivamente en ingles y sobre el entorno WebShop; no se garantiza generalizacion a otros dominios o idiomas.
- Riesgo de alucinacion en la seleccion si el estado u observacion difieren de la distribucion de entrenamiento (5.000 estados etiquetados por GPT-6.1 Sol).
- Las etiquetas de entrenamiento provienen de un modelo profesor (GPT-6.1 Sol) y pueden heredar sus sesgos o errores.
- La licencia apache-2.0 cubre el adaptador, pero el modelo base Qwen3.5-4B y el actor conservan sus terminos upstream; verificar antes de uso comercial.
- No se documentan capacidades de tool calling, agentes multi-paso ni vision propias; cualquier capacidad de ese tipo depende del modelo base y no esta validada en este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/QijiaHe/ADM-Decoder-4B-WebShop
- Dataset: https://huggingface.co/datasets/QijiaHe/ADM-WebShop-Data
- Paper: https://arxiv.org/abs/2612.11711
- Codigo: https://github.com/RAIVNLab/action-decision-models
- Coleccion: https://huggingface.co/collections/zixianma/action-decision-models-6b131876ae64dcd96c2f4982
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Actor GiGPO: https://huggingface.co/langfeng01/GiGPO-Qwen2.5-7B-Instruct-WebShop
- Documentacion Qwen3.5 en Transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
