# sbdhkfl/code-qwen-tiny

## Resumen

Code Qwen Tiny es un adaptador LoRA (biblioteca PEFT) publicado por el usuario sbdhkfl sobre el modelo base Qwen/Qwen2.5-Coder-0.5B-Instruct de Alibaba. Su proposito es ofrecer un modelo de generacion de codigo Python de escala minima, pensado para ejecutarse en portatiles sin GPU CUDA (el autor indica un Intel i7-1260P con 16 GB de RAM). Forma parte del proyecto Laptop AI Suite, una coleccion de 10 modelos diminutos entrenados en ese mismo equipo.

El ajuste es deliberadamente de demostracion: 32 pasos de entrenamiento LoRA sobre 64 pares prompt/solucion de HumanEval, con rango LoRA 16 y 8.798.208 parametros entrenables. El repo ocupa 0.0 GB, lo que confirma que solo se distribuyen los pesos del adaptador, no el modelo base completo. La licencia declarada es Apache 2.0.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de flujo PEFT/LoRA en CPU y como modelo para tareas de generacion de funciones Python cortas en entornos con recursos muy limitados. No debe confundirse con un modelo de codigo de proposito general: el propio autor lo califica como "demo-scale".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5-Coder-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador de 8.798.208 parametros entrenables; tamano del modelo base no indicado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el autor no publica variantes GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere el modelo base Qwen/Qwen2.5-Coder-0.5B-Instruct) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre Qwen/Qwen2.5-Coder-0.5B-Instruct, un transformer causal de 0,5B de parametros especializado en codigo y con formato conversacional. La innovacion tecnica del repo no esta en la arquitectura, sino en el procedimiento: entrenamiento PEFT en CPU, sin CUDA, con 32 pasos, learning rate 0,0003 y 64 filas de entrenamiento (pares prompt/solucion de HumanEval). El entrenamiento completo duro 562,3 segundos.

Las metricas reportadas por el autor son final_loss 0,4819 y mean_last_8_loss 0,311. No se documentan datos de RLHF, DPO, ni composicion detallada del dataset mas alla de los 64 pares de HumanEval. El codigo de entrenamiento, generadores de datos y evaluaciones estan en el repositorio del autor (laptop-ai-suite).

## Capacidades

- Generacion de texto y de codigo Python, orientada a funciones cortas.
- Formato conversacional heredado del modelo base Instruct (plantilla de chat aplicada con `apply_chat_template`).
- Generacion de funciones simples: el autor incluye ejemplos como suma de cuadrados de los primeros n enteros o fusion de dos listas ordenadas.
- Integracion con el ecosistema Hugging Face Transformers y PEFT mediante `AutoPeftModelForCausalLM`.
- Ejecucion en CPU sin GPU CUDA, segun el diseno declarado del proyecto.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Generacion de funciones Python de una linea o pocas lineas en entornos de desarrollo con recursos minimos: el adaptador puede cargarse en un portatil sin GPU y completar prompts del estilo "escribe una funcion que...".
- Asistencia basica en notebooks locales: autocompletado de utilidades sencillas (sumas, ordenaciones, transformaciones de listas) sin depender de API externas.
- Prototipado rapido de pipelines PEFT: sirve como referencia reproducible para aprender a entrenar y desplegar un adaptador LoRA sobre un modelo de codigo.
- Pruebas de infraestructura de inferencia en CPU: util para validar flujos con Transformers + PEFT antes de escalar a modelos mayores.
- Educacion y talleres sobre fine-tuning: el repositorio del autor incluye codigo de entrenamiento, datos y metricas, lo que facilita reproducir el proceso de 32 pasos.
- Evaluacion comparativa de adaptadores: como baseline diminuto en estudios sobre el efecto de LoRA de bajo rango en modelos de codigo de 0,5B.
- Generacion de snippets en documentacion tecnica: completar ejemplos de codigo Python cortos en guias o READMEs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta metricas de entrenamiento (final_loss 0,4819, mean_last_8_loss 0,311, 32 pasos, 562,3 segundos) y dos ejemplos cualitativos de evaluacion. No hay MMLU, HumanEval pass@k ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible numericamente; el adaptador de 8.798.208 parametros entrenables es muy ligero, pero la inferencia requiere cargar el modelo base Qwen2.5-Coder-0.5B-Instruct. Por el tamano del base (0,5B), la inferencia en precision completa deberia caber en varios GB de memoria, aunque la informacion no aporta cifras concretas.
- GPU recomendadas: no disponibles en la informacion; el proyecto declara entrenamiento e inferencia en CPU (Intel i7-1260P, 16 GB de RAM, sin CUDA).
- Cabe en GPU de consumo: el modelo base de 0,5B es compatible con GPU de consumo, pero no hay datos oficiales ni cuantizaciones publicadas.
- Opciones de despliegue: Transformers + PEFT (`AutoPeftModelForCausalLM`), segun el ejemplo de uso de la model card. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Code Qwen Tiny (sbdhkfl) | Adaptador LoRA de 8.798.208 sobre base de 0,5B | No disponible | Codigo Python, demo en CPU | Apache 2.0 | Hugging Face + GitHub del autor |
| Qwen/Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | No disponible en esta ficha | Codigo + instrucciones | Apache 2.0 | Hugging Face |
| Alternativas de 0,5B para codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Code Qwen Tiny frente a su modelo base ni frente a otros modelos de tamano similar. Cualitativamente, el ajuste se realizo sobre solo 64 ejemplos, por lo que su comportamiento fuera de ese dominio no esta caracterizado.

## Limitaciones y advertencias

- Entrenado sobre solo 64 pares prompt/solucion de HumanEval y 32 pasos LoRA: es un artefacto de demostracion, no un modelo de produccion.
- El propio autor advierte que sirve para funciones cortas y no para razonamiento sobre multiples archivos.
- Riesgo alto de alucinacion y de codigo incorrecto fuera del dominio de HumanEval; no hay evaluaciones cuantitativas que lo mitiguen.
- Requiere cargar el modelo base Qwen/Qwen2.5-Coder-0.5B-Instruct; no es un modelo autonomo.
- No se documentan sesgos, idiomas soportados ni longitud de contexto.
- No se publican cuantizaciones GGUF ni integraciones con motores de inferencia habituales.
- Aunque la licencia declarada es Apache 2.0, la licencia del modelo base y de los datos de entrenamiento debe verificarse antes de uso comercial.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sbdhkfl/code-qwen-tiny
- Repositorio del proyecto (entrenamiento, datos y evaluaciones): https://github.com/sbdhkfl/laptop-ai-suite
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
