# vox-foundation/vox-mens-qwen3.5-2b

## Resumen

Vox Mens 2B (identificador `vox-foundation/vox-mens-qwen3.5-2b`) es un ajuste fino del modelo base Qwen/Qwen3.5-2B, desarrollado por vox-foundation para la generacion de codigo en el lenguaje Vox (archivos `.vox`). El modelo esta orientado a tareas cotidianas de programacion: funciones, tablas de base de datos y pruebas unitarias, con un enfoque en sintaxis verificada por compilador que evita que el modelo herede convenciones de Rust o TypeScript.

Es un modelo de 2B de parametros derivado de Qwen3.5-2B, entrenado con tecnicas QLoRA y rsLoRA (segun las etiquetas del repositorio), y publicado bajo licencia Apache 2.0. Su relevancia actual radica en que esta disenado para caber en portatiles junto al editor, navegador y compilador local, con un pico de memoria medido de 22.537 MiB en entrenamiento QLoRA y un rendimiento declarado de 75,0% pass@1 en un banco held-out de 52 elementos (frente a 0/52 del punto de partida).

El modelo se distribuye con pesos Safetensors y PEFT, soporta despliegue en Ollama y vLLM, y esta integrado en el hub de modelos Vox (`vox-lang`) como el eslabon de 2B de una familia que incluye variantes de 0.8B, 4B y 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`qwen3_5_text`), con gated delta networks segun etiquetas del repo |
| Parametros totales | 2B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona PEFT y Safetensors; no se detallan cuantizaciones GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors + PEFT (adaptadores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`) y se ajusta mediante QLoRA y rsLoRA, segun las etiquetas del repositorio. La arquitectura base es `qwen3_5_text`, un transformer con gated delta networks, segun la informacion disponible. El entrenamiento se realizo sobre el dataset `vox-foundation/vox-mens-data-vox-lang`, con evaluacion en `vox-foundation/vox-mens-eval-vox-lang-bench`.

No se dispone del numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo fue entrenado directamente sobre programas `.vox` verificados por compilador, lo que mantiene la sintaxis anclada al lenguaje objetivo. Se menciona que en generacion de codigo se desactiva el modo de pensamiento (`enable_thinking=False`) para devolver codigo `.vox` limpio, mientras que las etiquetas think se conservan para preguntas de planificacion.

## Capacidades

- Generacion de codigo en Vox (`.vox`): funciones, tablas de base de datos, pruebas unitarias y componentes de UI.
- Modo de pensamiento (etiquetas think) para planificacion y razonamiento, con regresion medida en GSM8K, MATH500 y `vox_think`.
- Generacion de texto y conversacion multi-turno.
- No se documenta soporte explicito de tool calling / function calling en la informacion disponible.
- No se documenta soporte de agentes ni multi-step reasoning fuera del modo think.
- Capacidades multilingues limitadas al ingles (`en`) segun la model card.
- Capacidades especiales: modo dual de generacion (con o sin pensamiento), integracion con el hub de modelos Vox y verificacion BLAKE3 del checkpoint standalone.

## Casos de uso

- **Generacion de funciones Vox en el editor**: el modelo redacta funciones `.vox` con sintaxis nativa (por ejemplo, `fn add(a: int, b: int) to int`) y devuelve codigo listo para compilar al desactivar el modo think, adecuado para autocompletado y borradores en local.
- **Creacion de tablas y consultas de base de datos**: la model card cita explicitamente "Write a Vox table and query for open tasks" como ejemplo, por lo que es adecuado para generar esquemas y consultas dentro del ecosistema Vox.
- **Pruebas unitarias enfocadas**: el modelo genera bloques `@test` con aserciones (ejemplo `smoke`), util para cubrir funciones recien escritas en pipelines de desarrollo local.
- **Asistente de portatil con recursos limitados**: con 2B de parametros y un pico medido de 22.537 MiB en QLoRA, cabe en portatiles con GPU consumer junto al navegador y el compilador, sin desplazar el resto del flujo de trabajo.
- **Integracion via API compatible con OpenAI**: la model card muestra un cliente OpenAI apuntando a `router.huggingface.co/v1` con `model="vox-foundation/vox-mens-qwen3.5-2b:auto"`, lo que permite integrarlo en servicios existentes sin cambiar codigo de cliente.
- **Despliegue local con Ollama o vLLM**: los comandos `ollama run hf.co/vox-foundation/vox-mens-qwen3.5-2b` y `vllm serve vox-foundation/vox-mens-qwen3.5-2b` facilitan entornos de desarrollo sin conexion o con requisitos de privacidad.
- **Razonamiento de planificacion con modo think**: para preguntas que requieren planificacion previa a la generacion de codigo, el modelo conserva las etiquetas think y muestra regresion medida en GSM8K y MATH500.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generacion de codigo Vox | Vox held-out bench (52 items) | pass@1 (`qwen3_non_thinking_codegen_v1`) | 0,7500 (39/52) |
| Regresion de razonamiento (thinking) | gsm8k_think (128 items) | accuracy | 0,5391 |
| Regresion de razonamiento (thinking) | math500_think (128 items) | accuracy | 0,3359 |
| Regresion de razonamiento (thinking) | vox_think (128 items) | accuracy | 0,4062 |

La model card indica ademas una linea base de 0/52 (0,0%) en el banco held-out antes del ajuste, frente al 39/52 (75,0%) reportado. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion; el dato mas cercano es un pico de entrenamiento QLoRA de 22.537 MiB para el modelo de 2B.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU consumer: no se especifica compatibilidad; el modelo se describe como apto para portatiles con memoria limitada, pero sin modelos concretos.
- Opciones de despliegue: Ollama (`ollama run hf.co/vox-foundation/vox-mens-qwen3.5-2b`), vLLM (`vllm serve vox-foundation/vox-mens-qwen3.5-2b`), API hospedada de Hugging Face Inference Providers (`:auto` o `:featherless-ai`) y integracion con la CLI y servidor local de Vox.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 2B | 2B | no disponible | 75,0% pass@1 en held-out de codigo Vox | Apache 2.0 | HF + Ollama + vLLM + API |
| Vox Mens 0.8B | 0,8B (segun model card) | no disponible | no disponible | no disponible | mencionado en la familia Vox |
| Vox Mens 4B | 4B (segun model card) | no disponible | no disponible | no disponible | mencionado en la familia Vox |
| Vox Mens 9B | 9B (segun model card) | no disponible | no disponible | no disponible | mencionado en la familia Vox |

La model card recomienda 2B para funciones, tablas y pruebas cotidianas, bajar a 0.8B cuando la memoria es escasa y subir a 4B o 9B cuando los archivos abarcan varios handlers interrelacionados. No se dispone de datos comparativos con modelos externos de la misma categoria.

## Limitaciones y advertencias

- El modelo esta especializado en el lenguaje Vox y el ingles; el rendimiento fuera de ese dominio no esta documentado.
- El resultado de pass@1 (75,0%) proviene de un banco held-out de solo 52 elementos y no esta verificado (`verified: false`), por lo que la significancia estadistica es limitada.
- Los resultados de razonamiento en modo thinking son bajos (33,6% en math500_think, 40,6% en vox_think), lo que sugiere degradacion en tareas matematicas complejas.
- Riesgo de alucinacion de API no documentada del lenguaje Vox: aunque se entrena sobre programas verificados por compilador, no se reportan tasas de alucinacion.
- No se documenta ventana de contexto, por lo que el rendimiento en archivos largos no puede garantizarse.
- La model card menciona una "pasada de reparacion automatica" para errores, pero no se detalla su implementacion; no debe asumirse en produccion sin validacion.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del idioma Vox ni de la marca Vox Mens.
- La model card original contiene etiquetas think literales en la seccion de uso; en produccion es necesario aplicar correctamente las plantillas de chat para alternar entre modo con y sin pensamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-2b
- Playground 2B: https://huggingface.co/spaces/vox-foundation/vox-mens-playground?model=vox-foundation/vox-mens-qwen3.5-2b
- Documentacion de la familia Vox Mens: https://voxlang.org/reference/mens-models/
- Sitio del lenguaje Vox: https://voxlang.org
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Dataset de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
