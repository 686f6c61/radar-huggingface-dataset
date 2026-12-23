# OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA es un adaptador LoRA de PEFT publicado por OpenInline sobre el modelo base Qwen/Qwen2.5-Coder-7B de Alibaba Qwen. Su proposito es especializar el modelo base en autocompletado de codigo Rust en modalidad fill-in-the-middle (FIM), es decir, generar el fragmento de codigo que falta entre un prefijo y un sufijo delimitados por los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`).

El adaptador pesa 161,5 MB en `adapter_model.safetensors` y se carga sobre el modelo base sin modificar, fijado a una revision concreta, de modo que puede activarse o desactivarse segun el lenguaje del fichero abierto. Esta pensado para completado inline de baja latencia en un editor (extension de VS Code OpenInline) con servidor local, sin servicio en la nube. El autor publica tambien variantes BF16, MLX-8bit, MLX-4bit y GGUF, y una evaluacion propia (OQS) sobre 2.256 casos Rust.

Su relevancia actual es acotada: se trata de una especializacion de nicho, con 29 descargas y sin likes en el momento de la consulta, orientada a flujos de desarrollo Rust en local. No es un modelo generalista, sino un adaptador que hereda las capacidades del 7B base y anade el comportamiento FIM especifico de Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2ForCausalLM (transformer decoder-only del modelo base Qwen2.5-Coder-7B) |
| Parametros totales | No disponible para el adaptador (161,5 MB de pesos LoRA); el modelo base Qwen2.5-Coder-7B tiene 7.610 millones de parametros (dato del modelo base, no de la model card del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card del adaptador (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador en safetensors (BF16 segun el ejemplo de carga); el autor publica variantes del modelo fusionado en BF16, MLX-8bit, MLX-4bit y GGUF |
| Idiomas soportados | No disponible (la model card no declara idiomas; el dominio es codigo Rust) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); variantes adicionales en GGUF y MLX |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre Qwen/Qwen2.5-Coder-7B fijado a la revision `0396a76181e127dfc13e5c5ec48a8cee09938b02`. La carga se realiza con `PeftModel.from_pretrained` sobre `Qwen2ForCausalLM` en `torch.bfloat16`, sin modificar los pesos del base. El adaptador se entrena para la tarea fill-in-the-middle usando los marcadores FIM nativos del modelo Qwen, de forma que el prompt se construye como `<|fim_prefix|>{prefijo}<|fim_suffix|>{sufijo}<|fim_middle|>` y el modelo genera el codigo intermedio.

El dataset de entrenamiento declarado es `OpenInline/OpenInline-FIM`. La model card no detalla el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documenta la configuracion LoRA (rango, alpha, modulos objetivo) ni la duracion del entrenamiento. El autor indica que el adaptador puede desactivarse al cambiar de lenguaje, lo que sugiere un diseno de base compartida con adaptadores por lenguaje.

Como innovacion practica, el proyecto incluye una extension de VS Code (OpenInline) optimizada para completado inline con servidor local, con soporte de plantilla `qwen` y filtros de editor. La evaluacion se realiza con una metrica propia, OpenInline Quality Score (OQS), que mide decisiones correctas del editor en una mezcla ponderada de tareas, y OQS-250, que solo cuenta aciertos completados en menos de 250 ms.

## Capacidades

- Autocompletado de codigo Rust en modalidad fill-in-the-middle entre prefijo y sufijo.
- Generacion de texto y codigo heredada del modelo base Qwen2.5-Coder-7B.
- Integracion con editor mediante la extension OpenInline para VS Code, con seleccion de modelo por lenguaje.
- Ejecucion local con servidor compatible con endpoint `/v1` y plantilla `qwen`.
- Activacion y desactivacion del adaptador sobre una base compartida para alternar entre lenguajes.
- Decodificacion determinista en el ejemplo oficial (`do_sample=False`, `max_new_tokens=12`).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento en la model card del adaptador.

## Casos de uso

- Autocompletado inline en VS Code para proyectos Rust: el adaptador recibe el codigo antes y despues del cursor con marcadores FIM y genera la insercion; esta disenado para latencia baja (la metrica OQS-250 penaliza respuestas por encima de 250 ms) y ejecucion local sin nube.
- Asistencia de escritura de funciones Rust en un IDE con servidor local: el ejemplo oficial completa `fn add(a: i32, b: i32) -> i32` insertando la expresion `b` tras el `+`, lo que encaja en flujos de edicion donde la privacidad del codigo impide enviar contexto a servicios externos.
- Integracion en pipelines de desarrollo con base compartida multi-lenguaje: al cargar el adaptador sobre Qwen2.5-Coder-7B y poder desactivarlo al cambiar de lenguaje, un mismo servidor puede servir completado Rust y completado generico sin duplicar el modelo base.
- Revision asistida de codigo Rust en local: el modelo puede generar fragmentos a partir de contexto circundante; el autor advierte de revisar comparaciones booleanas, overrides explicitos y ediciones cerca de codigo existente, por lo que encaja como sugerencia que el desarrollador valida con tests.
- Prototipado de extensiones de editor: el proyecto publica documentacion, GitHub y una extension de VS Code, de modo que un equipo puede conectar su propio cliente al endpoint `/v1` con plantilla `qwen` y evaluar el comportamiento FIM en su editor.
- Evaluacion comparativa de adaptadores LoRA para codigo: el autor publica el OQS y tablas de aciertos por build (720 prompts por build), lo que permite reproducir un banco de pruebas de autocompletado Rust y comparar base frente a adaptador.
- Despliegue en Apple silicon con MLX: el autor publica variantes MLX-8bit y MLX-4bit y documenta el uso con oMLX, adecuado para equipos Mac Studio o portatiles Apple con inferencia local.

## Benchmarks y rendimiento

El autor publica dos evaluaciones propias. La primera es un recuento de 720 prompts por build a traves de los filtros del editor OpenInline con base MLX 8-bit, con y sin adaptador. Los valores son recuentos de inserciones visibles exactas o paradas correctas:

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
| --- | ---: | ---: | ---: | ---: |
| Base | 41 | 111 | 149 | 0 |
| LoRA | 49 | 129 | 220 | 0 |

La segunda es la comparativa de desarrollo con 7B MLX 8-bit sobre 2.256 casos Rust puntuados, usando OpenInline Quality Score (OQS) de 0 a 100 y OQS-250 (decision correcta completada en menos de 250 ms):

| Model | OQS | OQS-250 |
| --- | ---: | ---: |
| Qwen2.5-Coder Base | 57.6 | 51.7 |
| Rust v0.1.0 | 65.7 | 59.5 |

Notas del autor: la evaluacion se ejecuto con OpenInline 0.11.0 y oMLX 0.8.5 en un Mac Studio, una peticion a la vez y con cache desactivada; los checkpoints se seleccionaron sobre el mismo panel de desarrollo, con una sola semilla de entrenamiento y un conjunto fijo de tareas. El decodificador streaming de MLX omitio a veces un espacio inicial; una repeticion separada que preservaba ese espacio sobre los mismos tokens generados cambio los aciertos exactos naturales de 49 a 98 de 240. La tabla publicada refleja el stream original.

## Requisitos de hardware

- El adaptador LoRA ocupa 161,5 MB en disco; el requisito real lo marca el modelo base Qwen2.5-Coder-7B en BF16, no cuantificado en la model card del adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor documenta ejecucion en Apple silicon con MLX 8-bit y MLX-4bit mediante oMLX; no se citan GPU NVIDIA concretas.
- Cabe en GPU de consumo: no disponible como dato explicito; el autor publica variantes GGUF y MLX-4bit orientadas a inferencia local, pero no se detallan requisitos de VRAM.
- Opciones de despliegue: PEFT con `transformers` y `torch` (ejemplo oficial con `PeftModel`), oMLX en Apple silicon, y variantes GGUF para runtimes compatibles con GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: el autor reporta la metrica OQS-250 con umbral de 250 ms por decision en un Mac Studio, una peticion a la vez y sin cache; no se publican tokens por segundo ni latencia media.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA | Adaptador LoRA sobre base 7B | No disponible | OQS 65.7 / OQS-250 59.5 (2.256 casos Rust, MLX 8-bit) | apache-2.0 | Hugging Face, 29 descargas |
| Qwen/Qwen2.5-Coder-7B (base) | 7,6B (dato del base) | No disponible | OQS 57.6 / OQS-250 51.7 en la misma evaluacion | No disponible en la informacion proporcionada | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16 | Modelo fusionado sobre base 7B | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (enlazado desde la model card) |
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF | Modelo fusionado cuantizado | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (enlazado desde la model card) |

No se dispone de comparativas frente a otros modelos de autocompletado de codigo (por ejemplo, otros especializados en FIM) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo a menudo propone codigo cuando falta un valor requerido; el autor recomienda comprobar las expectativas de los tests contra evidencia independiente.
- Una expresion repetida puede hacer que una asercion pase independientemente de la correccion; hay que revisar las ediciones cerca de codigo existente y ejecutar tests.
- Riesgo de alucinacion en comparaciones booleanas y overrides explicitos, especialmente cuando un valor por defecto tambien esta visible en el contexto.
- El decodificador streaming de MLX usado en las comprobaciones omitio en ocasiones un espacio inicial; la indentacion debe verificarse en el runtime propio.
- La evaluacion se hizo con una sola semilla de entrenamiento, un conjunto fijo de tareas y seleccion de checkpoints sobre el mismo panel de desarrollo, lo que limita la generalizacion de las cifras.
- El adaptador depende de una revision concreta y no modificada del modelo base (`0396a76181e127dfc13e5c5ec48a8cee09938b02`); cambiar de revision puede alterar el comportamiento.
- La model card no declara idiomas soportados ni configuracion de entrenamiento (tokens, composicion del dataset, rango LoRA), lo que dificulta evaluar sesgos y cobertura.
- Licencia apache-2.0 para el adaptador; las condiciones del modelo base no se detallan en la informacion proporcionada y deben verificarse antes de uso comercial.
- El proyecto tiene un historial muy corto de adopcion (29 descargas, 0 likes) y la documentacion de evaluacion esta en un repositorio de entrenamiento con enlaces a commits concretos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Uso del LoRA con oMLX: https://docs.openinline.dev/providers/omlx/#use-the-lora-with-an-existing-base
- GitHub: https://github.com/OpenInline/OpenInline
- Definicion de OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
