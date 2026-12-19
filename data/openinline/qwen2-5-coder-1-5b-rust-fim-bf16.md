# OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-1.5B de Alibaba, especializado en generacion de codigo Rust mediante la tarea de fill-in-the-middle (FIM), es decir, completar codigo insertando el fragmento que falta entre un prefijo y un sufijo dados. Lo desarrolla OpenInline, un proyecto que mantiene una extension de VS Code y un conjunto de herramientas para autocompletado de codigo en local, y lo publica como checkpoint BF16 autonomo con el adaptador LoRA ya fusionado en FP32 y redondeado una sola vez a BF16.

El modelo resuelve un problema muy concreto: la autocompletacion de codigo Rust de baja latencia en el editor, sin depender de servicios en la nube. Con 1.543.714.304 parametros (aproximadamente 1,5B) y un tamano de repositorio de 3,1 GB, esta pensado para ejecutarse en hardware modesto, incluidos equipos de escritorio con GPU consumer o Apple Silicon. La relevancia actual reside en que ofrece una alternativa local, con licencia Apache 2.0, a los asistentes de codigo propietarios para un lenguaje con poca cobertura en modelos pequenos especializados.

La ficha se basa en la model card del autor y en los metadatos del Hub; no se dispone de informacion sobre el dataset de entrenamiento, la longitud de contexto efectiva ni los idiomas soportados mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM, familia Qwen2) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repo); el autor publica ademas variantes MLX-8bit, MLX-4bit y GGUF; LoRA en FP32 |
| Idiomas soportados | No disponible (modelo orientado a codigo Rust; el modelo base Qwen2.5-Coder es multilingue en codigo, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico `model.safetensors` de 3,09 GB); existen variantes GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, cargado con `Qwen2ForCausalLM`. Sobre el checkpoint base Qwen2.5-Coder-1.5B se aplico un ajuste fino con LoRA orientado a la tarea de fill-in-the-middle en Rust, usando el dataset OpenInline/OpenInline-FIM. El checkpoint publicado fusiona el adaptador LoRA en precision FP32 y redondea el resultado una unica vez a BF16, lo que evita la perdida de precision de fusionar directamente en BF16 y elimina la necesidad de cargar un adaptador separado.

La inferencia se realiza con los marcadores FIM nativos de Qwen: el prompt se construye con `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`, y el modelo genera el fragmento intermedio. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor indica que la seleccion de checkpoints se hizo sobre un panel de desarrollo con una sola semilla de entrenamiento.

## Capacidades

- Generacion de codigo Rust en modo fill-in-the-middle: completa expresiones, sentencias y bloques entre un prefijo y un sufijo dados.
- Autocompletado inline para editores: disenado para integrarse en el flujo de VS Code mediante la extension OpenInline y un servidor local compatible con `/v1/completions`.
- Detencion controlada: el modelo aprende a no generar nada cuando falta informacion (stops apropiados), con 17 de 432 casos de "missing information stops" frente a 0 del modelo base en el panel de evaluacion del autor.
- Edicion parcial y de sufijo: cubre tareas de edicion de codigo existente, con 94 de 192 aciertos frente a 79 del base.
- Razonamiento sobre hechos soportados en el contexto: 225 de 864 aciertos frente a 138 del base.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el ajuste esta orientado a Rust.

## Casos de uso

- Autocompletado en VS Code para proyectos Rust: el modelo se sirve en local con un servidor compatible que acepte prompts FIM sin formato de chat, y la extension OpenInline lo conecta al endpoint `/v1` con la plantilla `qwen`. Es adecuado porque el modelo esta entrenado especificamente para insertar codigo entre prefijo y sufijo con baja latencia.
- Asistente de codigo sin conexion en entornos restringidos: al ejecutarse en local con 3,09 GB de pesos, permite completar codigo en maquinas sin acceso a Internet o con requisitos de confidencialidad, sin suscripciones ni servicios en la nube.
- Generacion de tests unitarios y aserciones: el modelo puede completar funciones de test a partir de la firma y el contexto; el autor advierte de que conviene verificar las expectativas de los tests contra evidencia independiente, porque el modelo a veces genera aserciones que pasan por construccion.
- Completado de expresiones y bucles en refactorizaciones: dado un bloque Rust con un hueco, el modelo rellena la expresion intermedia (por ejemplo, el cuerpo de una funcion o la condicion de un `match`), lo que acelera tareas repetitivas de edicion.
- Integracion en pipelines de revision de codigo: mediante llamadas al endpoint `/v1/completions` con prompts FIM, se pueden generar sugerencias de parche para fragmentos concretos y pasarlas por los tests del proyecto antes de aplicarlas.
- Prototipado educativo de Rust: en entornos de aprendizaje, el modelo sugiere la linea que falta en ejercicios guiados, siempre que el usuario revise el resultado, dado el riesgo documentado de sugerencias incorrectas en rotaciones de bits y manejo de errores.
- Servicio de completado en Apple Silicon: las variantes MLX-8bit y MLX-4bit permiten desplegar el modelo en Mac con el runtime oMLX, con latencia inferior a 250 ms en el panel del autor (OQS-250 = 54,3).

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados propios. El primero es una comprobacion de 720 prompts por build con filtros del editor OpenInline, ejecutada con MLX y precision equivalente; cuenta inserciones exactas visibles y paradas correctas:

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base | 30 | 102 | 125 | 0 |
| BF16 | 43 | 117 | 185 | 0 |

El autor senala que el decodificador en streaming de MLX omitio a veces un espacio inicial; al preservarlo en los mismos tokens generados, los aciertos exactos naturales pasaron de 43 a 77 de 240. La tabla reporta el stream original.

El segundo es la comparativa de desarrollo con MLX 8-bit sobre 2.256 casos Rust puntuados, con la metrica OpenInline Quality Score v0.1 (OQS, de 0 a 100, donde OQS-250 exige decision correcta en menos de 250 ms), ejecutada en un Mac Studio con OpenInline 0.11.0 y oMLX 0.8.5, una peticion a la vez y cache desactivada:

| Model | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,9 |
| Rust v0.1.0 | 54,3 | 54,3 |

Desglose de tareas del panel (Qwen Base frente a v0.1.0): Functional /160: 111 frente a 132; Natural exact /512: 135 frente a 194; Supported facts /864: 138 frente a 225; Edits /192: 79 frente a 94; Missing information stops /432: 0 frente a 17; Intact stops /96: 66 frente a 86. Los pesos del OQS son 35% tests funcionales, 25% coincidencia exacta natural, 15% hechos soportados, 15% ediciones parciales y de sufijo, y 10% silencio apropiado. Los intervalos de confianza se calculan con 10.000 remuestreos pareados por cluster de los mismos casos. El autor advierte de que una sola semilla de entrenamiento y un conjunto fijo de tareas limitan la generalizacion.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, mas memoria para el contexto y la cache KV; el repo ocupa 3,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 con contexto moderado; en el panel del autor se ejecuto en un Mac Studio con MLX. No se especifican modelos concretos como A100, H100 o RTX 4090 en la model card.
- Cabe en GPU consumer: si, con 8 GB de VRAM o mas en BF16; las variantes MLX-4bit y GGUF reducen aun mas el requisito, aunque no se publican cifras exactas de VRAM para esas variantes.
- Opciones de despliegue: transformers con `Qwen2ForCausalLM` y safetensors; servidor local compatible con el contrato de OpenInline (`/v1/completions` con prompts FIM sin formato de chat); variantes GGUF para llama.cpp u Ollama; variantes MLX para Apple Silicon con oMLX; el tag `text-generation-inference` y `endpoints_compatible` aparece en los metadatos del Hub.
- Latencia y throughput: en el panel del autor, OQS-250 = 54,3 indica que las decisiones correctas se completan en menos de 250 ms en un Mac Studio, una peticion a la vez con cache desactivada. No se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Rust FIM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16 | 1,54B | No disponible | OQS 54,3 (panel del autor) | Apache 2.0 | Hugging Face, variantes BF16, MLX-8bit, MLX-4bit, GGUF y LoRA |
| Qwen/Qwen2.5-Coder-1.5B (base) | 1,54B | No disponible | OQS 42,9 (mismo panel) | Apache 2.0 | Hugging Face |
| Modelos de autocompletado Rust de mayor tamano (por ejemplo, variantes de 7B de la familia Qwen2.5-Coder) | No disponible | No disponible | No disponible | Apache 2.0 en la familia Qwen2.5-Coder | Hugging Face |

La comparativa se limita al modelo base y a la familia Qwen2.5-Coder, unicos datos presentes en la informacion proporcionada. No hay resultados publicados frente a otros modelos especializados en Rust FIM.

## Limitaciones y advertencias

- Riesgo de alucinacion en codigo: el autor advierte de que el modelo a menudo ofrece codigo cuando falta un valor requerido; en pruebas adicionales, algunas sugerencias sustituyeron una rotacion de bits por un desplazamiento o se tragaron errores en lugar de propagarlos.
- Tests enganosos: una expresion repetida puede hacer que una asercion pase independientemente de la correccion; hay que verificar las expectativas de los tests contra evidencia independiente y ejecutar las pruebas.
- Ediciones cerca de codigo existente: conviene revisar manualmente los cambios propuestos junto a codigo ya presente.
- Espacio inicial e indentacion: el decodificador en streaming de MLX usado en las comprobaciones omitio a veces un espacio inicial; el autor recomienda comprobar la indentacion con el runtime propio.
- Generalizacion limitada: los resultados del panel se obtuvieron con una sola semilla de entrenamiento y un conjunto fijo de tareas, y algunos propietarios de codigo fuente del panel tambien estan representados en el entrenamiento.
- Contexto e idiomas: no se documenta la longitud de contexto efectiva ni el soporte multilingue; el ajuste esta orientado a Rust.
- Licencia: Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni terminos de uso aceptable especificos del autor.
- Uso en produccion: el modelo esta pensado para autocompletado asistido con revision humana; no se recomienda aplicarlo de forma automatica sin pasar tests y revision.
- El modelo no incluye adaptador separado: el checkpoint BF16 ya lo lleva fusionado; si se necesita el adaptador, existe el repo LoRA del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16
- Checksums del checkpoint: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16/blob/main/SHA256SUMS
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA/tree/v0.1.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit/tree/v0.1.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit/tree/v0.1.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF/tree/v0.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Documentacion de OpenInline: https://docs.openinline.dev/
- Contrato de API de servidores compatibles: https://docs.openinline.dev/providers/compatible/#api-contract
- Guia de inicio con VS Code: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes adicionales: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub de OpenInline: https://github.com/OpenInline/OpenInline
- Documento de evaluacion OQS v0.1: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension en VS Code Marketplace: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
