# OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit es una cuantizacion en 4 bits (MLX) de un modelo derivado de Qwen2.5-Coder-1.5B, ajustado especificamente para generacion de codigo Rust con entrenamiento fill-in-the-middle (FIM). Lo publica el usuario OpenInline y esta pensado para inferencia local en Apple silicon mediante la libreria MLX, con pesos de 868,6 MB en un unico fichero `model.safetensors`.

El modelo resuelve un caso muy concreto: autocompletado inline de Rust en el editor (extension VS Code OpenInline), donde se le pasan fragmentos de codigo antes y despues del cursor usando las etiquetas FIM de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`). Es relevante porque permite completado de codigo sin nube ni suscripcion, ejecutandose en portatiles Apple con memoria unificada.

Al ser un modelo de 1.5B en 4 bits, prioriza latencia y huella de memoria sobre capacidad de razonamiento general; la model card reporta un OQS (OpenInline Quality Score) de 54,3 frente a 42,9 del Qwen2.5-Coder base, medido sobre 2.256 casos Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 1.5B (heredados del base Qwen2.5-Coder-1.5B; el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine, grupos de 64 (MLX); existen variantes BF16, MLX-8bit, LoRA y GGUF |
| Idiomas soportados | No disponible (orientado a codigo Rust; el base Qwen2.5 soporta multiples lenguajes naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 1 fichero `model.safetensors` de 868,6 MB |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Qwen2, con 1.5B parametros. El modelo parte de `OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16`, que a su vez deriva de Qwen2.5-Coder-1.5B, y se ha cuantizado en 4 bits con cuantizacion affine en grupos de 64 para MLX. Existe un adaptador LoRA asociado (`OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA`) y la model card indica que el adaptador ya esta fusionado en esta build.

El ajuste se realizo sobre el dataset `OpenInline/OpenInline-FIM` con entrenamiento fill-in-the-middle especifico para Rust: el modelo recibe codigo antes y despues del cursor y predice el fragmento intermedio. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. La model card advierte que el panel de evaluacion incluye propietarios de codigo fuente tambien presentes en entrenamiento, lo que limita la generalizacion de las metricas.

## Capacidades

- Generacion de codigo Rust en modo fill-in-the-middle mediante las etiquetas FIM de Qwen.
- Autocompletado inline orientado a editor (integracion con VS Code via extension OpenInline y servidor oMLX).
- Generacion de texto y conversacion segun `pipeline_tag: text-generation` y tag `conversational`.
- Parada controlada en inserciones intactas: la build reporta 155/240 paradas intactas y 0/80 paradas perdidas en la evaluacion interna.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el uso previsto es Rust.

## Casos de uso

- Autocompletado Rust en VS Code: el modelo recibe prefijo y sufijo alrededor del cursor con las etiquetas FIM y devuelve la insercion; encaja porque esta entrenado especificamente para ese formato y tamano.
- Servidor local de completado sin nube: con oMLX en Apple silicon se expone un endpoint `/v1` compatible con la extension, manteniendo el codigo en la maquina del desarrollador.
- Relleno de cuerpos de funcion a partir de firma y tests existentes: el sesgo FIM permite inferir implementaciones a partir del contexto posterior (por ejemplo, aserciones).
- Prototipos rapidos en portatiles Apple: la huella de 868,6 MB y la cuantizacion 4-bit permiten cargar el modelo en memoria unificada sin GPU dedicada.
- Completado de expresiones en pipelines de edicion asistida: la parada controlada (155/240 paradas intactas) ayuda a no sobreinsertar codigo cuando el modelo debe detenerse.
- Evaluacion comparativa de cuantizaciones: al existir builds BF16, 8-bit, 4-bit y GGUF del mismo ajuste, sirve para medir el impacto de la cuantizacion en calidad de completado (la card recomienda 8-bit si hay memoria).

## Benchmarks y rendimiento

La model card reporta una evaluacion interna por build (720 prompts por build, filtros del editor OpenInline con MLX):

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base | 27 | 54 | 104 | 0 |
| MLX-4bit | 42 | 113 | 155 | 0 |

Nota de la card: el decodificador streaming de MLX omitio a veces un espacio inicial; un replay preservando ese espacio cambio los aciertos exactos naturales de 42 a 79 de 240.

Comparativa de desarrollo (build MLX 8-bit fusionada, 2.256 casos Rust puntuados):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,9 |
| Rust v0.1.0 | 54,3 | 54,3 |

Desglose parcial v0.1.0: Functional 132/160 (base 111/160) y Natural exact 194/512 (base 135/512). Medicion con OpenInline 0.11.0 y oMLX 0.8.5 en un Mac Studio, una peticion a la vez y cache desactivada. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pesos de 868,6 MB en 4-bit; con overhead de contexto y runtime, el consumo real no esta publicado, pero cabe holgadamente en memoria unificada de Apple silicon.
- GPU recomendadas: Apple silicon (MLX no soporta CUDA); la evaluacion se hizo en un Mac Studio con oMLX 0.8.5.
- Consumer GPU: si, en equipos Apple con memoria unificada; no aplica a GPU NVIDIA/AMD con esta build MLX (para esas plataformas existe la variante GGUF).
- Despliegue: `mlx-lm` (ejemplo oficial con `load` y `stream_generate`), servidor oMLX con endpoint `/v1`, extension VS Code OpenInline; variante GGUF para llama.cpp/Ollama segun la lista de builds enlazadas.
- Latencia y throughput: OQS-250 reporta 54,3, lo que indica que las decisiones correctas se completan dentro de 250 ms en el entorno de evaluacion; no se publican tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Rust FIM MLX-4bit | 1.5B | No disponible | OQS 54,3 (v0.1.0 8-bit) | Apache 2.0 | MLX, safetensors |
| Qwen2.5-Coder-1.5B (base) | 1.5B | No disponible en esta ficha | OQS 42,9 | Apache 2.0 | Multiples formatos |
| OpenInline Rust FIM MLX-8bit | 1.5B | No disponible | OQS 54,3 (build 8-bit) | Apache 2.0 | MLX |
| OpenInline Rust FIM GGUF | 1.5B | No disponible | No disponible | Apache 2.0 | GGUF |

La comparativa directa con otros modelos FIM de Rust de 1.5B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo hacia Rust: el ajuste FIM es especifico de Rust; el comportamiento en otros lenguajes no esta documentado.
- Riesgo de alucinacion en codigo: la card advierte que el modelo a menudo propone codigo cuando falta un valor requerido, que expresiones repetidas pueden hacer pasar aserciones sin ser correctas y que en pruebas adicionales algunas sugerencias sustituyeron rotaciones de bits por desplazamientos o tragaron errores en lugar de propagarlos.
- Cuantizacion 4-bit: puede alterar completados respecto a BF16/8-bit; la recomendacion del autor es usar 8 bits cuando la memoria lo permita.
- Memoria de entrenamiento: un ejemplo intacto reprodujo un patron de estilizado de terminal de 49 unidades presente en un proyecto de entrenamiento con licencia MIT, lo que plantea riesgo de reproduccion literal de codigo de terceros.
- Decodificacion streaming: el decodificador MLX usado en las pruebas omitio a veces un espacio inicial; hay que verificar indentacion con el runtime propio.
- Generalizacion limitada: un unico seed de entrenamiento y un conjunto fijo de tareas; el panel de evaluacion incluye propietarios de codigo presentes en entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero las salidas pueden reproducir fragmentos de codigo de terceros con sus propias licencias.
- Longitud de contexto e idiomas soportados no disponibles en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit
- GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF
- Documentacion: https://docs.openinline.dev/
- GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Proveedor oMLX: https://docs.openinline.dev/providers/omlx/
- Inicio rapido: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Definicion de OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
