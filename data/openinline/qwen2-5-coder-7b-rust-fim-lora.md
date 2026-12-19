# OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA es un adaptador LoRA de tipo PEFT (161,5 MB en `adapter_model.safetensors`) desarrollado por OpenInline que se aplica sobre el modelo base Qwen/Qwen2.5-Coder-7B para especializarlo en autocompletado de codigo Rust mediante la tarea de fill-in-the-middle (FIM). No es un modelo autonomo: requiere cargar el base Qwen2.5-Coder-7B sin modificar (revision fijada `0396a76181e127dfc13e5c5ec48a8cee09938b02`) y montar el adaptador encima con `peft`.

El adaptador anade capacidad de completado inline en Rust usando los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), y puede desactivarse cuando se cambia de lenguaje, lo que permite compartir un unico modelo base entre varios lenguajes con adaptadores separados. Su relevancia practica es que permite autocompletado local en el editor (extension VS Code OpenInline) sin servicio en la nube, con un peso adicional de solo 161,5 MB sobre el base de 7B.

La version publicada es v0.1.0, con 0 descargas y 0 likes en el momento de la consulta, entrenada sobre el dataset OpenInline/OpenInline-FIM y distribuida bajo licencia Apache 2.0. Existen variantes del mismo adaptador en BF16, MLX-8bit, MLX-4bit y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B |
| Parametros totales | 7B en el modelo base; adaptador LoRA de 161,5 MB (parametros exactos del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, MLX-8bit, MLX-4bit, GGUF (variantes publicadas del adaptador) |
| Idiomas soportados | no disponible (orientado a codigo Rust; idioma natural no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-Coder-7B, un transformer decoder-only de 7.000 millones de parametros. La especializacion se realiza mediante LoRA (Low-Rank Adaptation), que congela los pesos del base e introduce matrices de bajo rango entrenadas para la tarea de fill-in-the-middle en Rust. El prompt debe construirse con los marcadores FIM nativos del base: `<|fim_prefix|>` + codigo previo + `<|fim_suffix|>` + codigo posterior + `<|fim_middle|>`, y el modelo genera el fragmento intermedio.

El entrenamiento se realizo sobre el dataset OpenInline/OpenInline-FIM. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo tecnicas de RLHF o DPO. La model card indica que el adaptador puede desactivarse al cambiar de lenguaje, lo que sugiere un diseno de un base compartido con adaptadores por lenguaje. Se menciona un unico seed de entrenamiento y un conjunto fijo de tareas, lo que limita la generalizacion de las metricas reportadas.

## Capacidades

- Autocompletado de codigo Rust en modo fill-in-the-middle: dado un prefijo y un sufijo, genera el fragmento intermedio.
- Generacion de codigo Rust condicionada por contexto antes y despues del cursor.
- Soporte de los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`).
- Capacidad de detencion ante informacion faltante: en la evaluacion del autor, la variante LoRA produce 23 paradas por informacion ausente frente a 0 del base (sobre 432 casos).
- Edicion de codigo existente: 118 aciertos en 192 casos de edicion frente a 102 del base.
- Integracion con el editor VS Code OpenInline para completado inline local.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada (el adaptador esta orientado a completado de codigo).

## Casos de uso

- Autocompletado inline en VS Code para Rust: el adaptador se conecta al servidor local del editor (endpoint `/v1` con plantilla `qwen`) y genera el fragmento que falta entre el prefijo y el sufijo del cursor, manteniendo las peticiones en la maquina local sin servicio en la nube.
- Asistente de codigo en entornos con requisitos de privacidad: al ejecutarse sobre un base local con el adaptador montado, el codigo fuente no sale del equipo, adecuado para repositorios propietarios o entornos regulados.
- Relleno de funciones incompletas: dado un esqueleto de funcion Rust con el cuerpo parcialmente escrito, el modelo completa la expresion o sentencia que falta usando los marcadores FIM.
- Edicion asistida de codigo existente: el adaptador mejora la tasa de ediciones correctas (118/192 frente a 102/192 del base), util para refactorizaciones puntuales donde se conoce el contexto anterior y posterior.
- Deteccion de contexto insuficiente: el adaptador aprende a detenerse cuando falta informacion (23/432 paradas frente a 0 del base), lo que reduce inserciones erroneas en huecos ambiguos.
- Servidor multi-lenguaje con adaptadores intercambiables: al poder desactivar el adaptador de Rust, se puede compartir un unico base Qwen2.5-Coder-7B entre varios lenguajes cargando el adaptador correspondiente segun el fichero abierto.
- Integracion en pipelines de generacion de codigo Rust: el adaptador puede invocarse desde scripts Python con `transformers` y `peft` para completar plantillas de codigo en procesos automatizados.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor sobre la variante MLX 8-bit fusionada (2.256 casos Rust puntuados). OpenInline Quality Score (OQS) mide decisiones correctas del editor de 0 a 100; OQS-250 exige completar en menos de 250 ms.

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 57,6 | 51,7 |
| Rust v0.1.0 (LoRA) | 65,7 | 59,5 |

Desglose por tarea (Qwen Base frente a v0.1.0):

| Medida | Qwen Base | v0.1.0 |
|---|---:|---:|
| Functional /160 | 131 | 148 |
| Natural exact /512 | 194 | 240 |
| Supported facts /864 | 432 | 438 |
| Edits /192 | 102 | 118 |
| Missing information stops /432 | 0 | 23 |

Comprobaciones especificas de esta descarga (720 prompts por build, base MLX 8-bit con y sin adaptador):

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base | 41 | 111 | 149 | 0 |
| LoRA | 49 | 129 | 220 | 0 |

Nota del autor: el decodificador streaming MLX usado en estas comprobaciones omitio en ocasiones un espacio inicial; una repeticion separada que preservaba ese espacio cambio los aciertos exactos naturales de 49 a 98 sobre 240. La tabla reporta el stream original. Las metricas se obtuvieron con OpenInline 0.11.0 y oMLX 0.8.5 en un Mac Studio, una peticion a la vez y con cache desactivada.

## Requisitos de hardware

- El adaptador pesa 161,5 MB en safetensors; requiere cargar ademas el base Qwen2.5-Coder-7B (aproximadamente 14-15 GB en BF16).
- VRAM estimada para inferencia en BF16: en torno a 15-16 GB para el base mas el adaptador; en cuantizacion 8-bit aproximadamente 8-9 GB; en 4-bit aproximadamente 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o RTX 4090 para BF16; consumer GPU de 8-12 GB con cuantizacion 8-bit o 4-bit.
- Cabe en consumer GPU con cuantizacion (por ejemplo RTX 3060 12 GB en 8-bit, RTX 4070 o superiores).
- Opciones de despliegue: `transformers` + `peft` (ejemplo oficial en Python), oMLX en Apple silicon (con adaptador LoRA adjunto al base), y variantes GGUF para llama.cpp/Ollama.
- Latencia y throughput: el autor reporta OQS-250 de 59,5 en un Mac Studio con MLX 8-bit y cache desactivada, lo que indica que una parte de las decisiones se completan en menos de 250 ms; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Rust FIM LoRA (sobre Qwen2.5-Coder-7B) | 7B base + 161,5 MB LoRA | no disponible | OQS 65,7; OQS-250 59,5 | Apache 2.0 | Hugging Face, VS Code OpenInline |
| Qwen2.5-Coder-7B Base | 7B | no disponible | OQS 57,6; OQS-250 51,7 | Apache 2.0 | Hugging Face |
| Adaptadores FIM de otros lenguajes de OpenInline | 7B base + LoRA | no disponible | no disponible | Apache 2.0 | Hugging Face (variantes BF16, MLX, GGUF) |

La comparativa con modelos de codigo de otros proveedores (CodeLlama, DeepSeek-Coder, StarCoder) no esta disponible en la informacion proporcionada; la unica referencia directa es el base Qwen2.5-Coder-7B, sobre el que el adaptador mejora OQS en 8,1 puntos y OQS-250 en 7,8 puntos.

## Limitaciones y advertencias

- El modelo a menudo propone codigo cuando falta un valor requerido; el autor advierte de verificar las expectativas de los tests contra evidencia independiente.
- Una expresion repetida puede hacer pasar una asercion independientemente de su correccion; revisar ediciones cerca de codigo existente y ejecutar tests.
- Revisar comparaciones booleanas y overrides explicitos, especialmente cuando hay un valor por defecto visible.
- El decodificador streaming MLX usado en la evaluacion omitia a veces un espacio inicial, lo que afecta a la indentacion; comprobar la indentacion con el runtime propio.
- Las metricas se obtuvieron con un unico seed de entrenamiento y un conjunto fijo de tareas, lo que limita la generalizacion.
- El adaptador requiere el base Qwen2.5-Coder-7B en una revision concreta; no es un modelo autonomo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-Coder-7B tiene su propia licencia que debe respetarse.
- No se dispone de informacion sobre sesgos, idiomas naturales soportados ni longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16/tree/v0.1.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit/tree/v0.1.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit/tree/v0.1.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF/tree/v0.1.0
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- GitHub: https://github.com/OpenInline/OpenInline
- Repositorio de entrenamiento y evaluacion (OQS): https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
