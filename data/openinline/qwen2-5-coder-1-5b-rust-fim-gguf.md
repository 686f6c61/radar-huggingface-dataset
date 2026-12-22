# OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF es la version cuantizada en formato GGUF de un ajuste fino de Qwen2.5-Coder-1.5B especializado en generacion de codigo Rust con relleno de huecos (fill-in-the-middle, FIM). Lo desarrolla OpenInline, un proyecto que publica modelos y una extension de VS Code para autocompletado de codigo en local, sin depender de servicios en la nube. El modelo resuelve la tarea concreta de completar codigo Rust en el punto del cursor a partir de un prefijo y un sufijo, usando los marcadores FIM nativos de Qwen.

El checkpoint tiene 1.543.714.304 parametros (~1,5B) y se distribuye en dos cuantizaciones: Q4_K_M (986 MB) y Q8_0 (1,65 GB). La licencia es Apache 2.0 y los pesos estan en formato GGUF, pensados para ejecutarse con llama.cpp (llama-server, llama-completion) en hardware modesto, incluido un portatil o un Mac. Su relevancia radica en que ofrece un modelo pequeño, de baja latencia y ejecutable en local, afinado especificamente para FIM en Rust, una tarea que los modelos generalistas cubren peor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B), ajustado para FIM; detalles internos de capas y atencion no disponibles |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | no disponible (el modelo esta orientado a codigo Rust; el idioma natural de la base no se detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,6 GB; archivos: Q4_K_M de 986,0 MB y Q8_0 de 1,65 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only, y se ha ajustado mediante LoRA (existe un adaptador publicado como OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA) para la tarea de fill-in-the-middle en Rust. El dataset utilizado se identifica como OpenInline/OpenInline-FIM. La model card menciona un entrenamiento con una sola semilla y un conjunto fijo de tareas de evaluacion, lo que limita la generalizacion de las metricas.

La innovacion tecnica principal es la especializacion en FIM con los marcadores nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`), que permiten insertar codigo en el punto del cursor dados un prefijo y un sufijo. Los pesos GGUF son cuantizaciones del checkpoint BF16 (OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de codigo Rust con relleno de huecos (FIM): completa expresiones, funciones y fragmentos a partir de prefijo y sufijo.
- Ediciones parciales y de sufijo: la evaluacion del autor incluye tareas de edicion y de sufijo, no solo inserciones puras.
- Deteccion de informacion faltante: el modelo puede abstenerse (parada "silence") cuando falta un valor requerido, aunque de forma imperfecta (17 de 432 casos en la comparacion MLX 8-bit).
- Finalizacion correcta (stops intactos): capacidad de detener la generacion en el punto adecuado (86 de 96 casos en la comparacion MLX 8-bit).
- Integracion con herramientas: disenado para usarse via llama-server con endpoint `/v1` y plantilla `qwen`, compatible con la extension OpenInline para VS Code.
- Generacion de texto conversacional: la pipeline es text-generation y el repo tiene la etiqueta `conversational`, aunque el uso previsto es autocompletado.
- Tool calling, agentes, vision, audio y modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado en el editor (VS Code): el modelo se conecta a llama-server local y la extension OpenInline envia peticiones FIM con el prefijo y el sufijo del archivo Rust abierto; toda la peticion se queda en la maquina del desarrollador, sin nube ni suscripcion.
- Asistente de codigo en entornos air-gapped: al ejecutarse con llama.cpp y pesos GGUF de 986 MB a 1,65 GB, puede desplegarse en equipos sin acceso a internet, algo relevante en entornos con requisitos de confidencialidad.
- Relleno de funciones incompletas en revisiones de codigo: dado un esqueleto de funcion Rust, el modelo propone el cuerpo intermedio; util para prototipado rapido de funciones pequenas.
- Generacion de tests unitarios en Rust: el modelo puede completar bloques de `#[test]` a partir del contexto de la funcion bajo prueba, aunque el autor advierte de que conviene verificar las aserciones por posibles falsos positivos.
- Integracion en pipelines de CI para sugerencias de parche: con llama-completion en modo offline y temperatura 0, se pueden generar inserciones deterministas para tareas acotadas de codigo Rust dentro de un flujo automatizado.
- Formacion y experimentacion con FIM: al estar disponibles el LoRA, el BF16 y las versiones MLX, investigadores pueden reproducir el ajuste o estudiar el comportamiento de FIM en modelos de ~1,5B.
- Prototipado de plugins de editor propios: el endpoint `/v1` de llama-server y la plantilla `qwen` facilitan integrar el modelo en otras extensiones o herramientas de edicion.

## Benchmarks y rendimiento

La model card publica dos conjuntos de resultados. El primero es una verificacion por formato de descarga con 720 prompts por build, ejecutados a traves de los filtros del editor OpenInline con llama.cpp:

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base Q8_0 | 50 | 104 | 126 | 0 |
| Q8_0 | 75 | 116 | 187 | 0 |
| Base Q4_K_M | 52 | 103 | 129 | 0 |
| Q4_K_M | 75 | 118 | 199 | 0 |

El segundo es la comparativa de desarrollo en MLX 8-bit con 2.256 casos Rust puntuados, usando el OpenInline Quality Score v0.1 (OQS, de 0 a 100) y OQS-250 (decision correcta en menos de 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,9 |
| Rust v0.1.0 | 54,3 | 54,3 |

Desglose de tareas en la comparativa MLX 8-bit:

| Medida | Qwen Base | v0.1.0 |
|---|---:|---:|
| Functional /160 | 111 | 132 |
| Natural exact /512 | 135 | 194 |
| Supported facts /864 | 138 | 225 |
| Edits /192 | 79 | 94 |
| Missing information stops /432 | 0 | 17 |
| Intact stops /96 | 66 | 86 |

La mejora reportada es de +11,40 puntos de OQS (IC 95% de +8,27 a +14,62). Las pruebas se ejecutaron con OpenInline 0.11.0 y oMLX 0.8.5 sobre un Mac Studio, una peticion a la vez y con cache deshabilitada. El autor advierte de que los checkpoints se seleccionaron sobre ese mismo panel de desarrollo y que una sola semilla de entrenamiento limita la generalizacion. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB para Q4_K_M (986 MB de pesos mas overhead de contexto) y en torno a 2 GB para Q8_0 (1,65 GB de pesos mas overhead).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 2-4 GB de VRAM libre es suficiente, y tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (por ejemplo, RTX 3060 o superiores) y en Apple Silicon via MLX (existen builds MLX-8bit y MLX-4bit del mismo ajuste).
- Opciones de despliegue: llama.cpp (llama-server con endpoint `/v1` y plantilla `qwen`; llama-completion para uso directo), y la extension OpenInline para VS Code. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: OQS-250 iguala a OQS (54,3 en ambos), lo que indica que las decisiones correctas se completan en menos de 250 ms en el entorno de prueba (Mac Studio, MLX 8-bit, una peticion a la vez). No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Rust FIM 1.5B (GGUF) | ~1,5B | no disponible | OQS 54,3 (MLX 8-bit) | Apache 2.0 | Hugging Face (GGUF, BF16, LoRA, MLX) |
| Qwen2.5-Coder-1.5B Base | ~1,5B | no disponible | OQS 42,9 (MLX 8-bit) | Apache 2.0 | Hugging Face |
| Otros modelos FIM para Rust de ~1,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa publicada es frente a Qwen2.5-Coder Base, con una mejora de +11,40 puntos de OQS. No se proporcionan datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo tiende a ofrecer codigo cuando falta un valor requerido; conviene comprobar las expectativas de los tests contra evidencia independiente.
- Riesgo de aserciones tautologicas: una expresion repetida puede hacer pasar un test independientemente de su correccion.
- En pruebas adicionales del autor, algunas sugerencias sustituyeron una rotacion de bits por un desplazamiento o absorbieron errores en lugar de propagarlos.
- La cuantizacion a 4 bits puede alterar las completaciones; el autor recomienda Q8_0 cuando la memoria lo permita.
- La evaluacion se hizo con una sola semilla de entrenamiento y checkpoints seleccionados sobre el mismo panel de desarrollo, lo que limita la generalizacion de las metricas.
- La pantalla de verificacion incluye propietarios de codigo fuente tambien presentes en el entrenamiento, por lo que puede haber solapamiento con los datos de evaluacion.
- El modelo esta especializado en Rust; no hay informacion sobre su comportamiento en otros lenguajes o en tareas generales de texto.
- No se detallan sesgos conocidos, longitud de contexto ni restricciones adicionales de licencia (Apache 2.0 permite uso comercial).

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Documentacion de llama.cpp: https://docs.openinline.dev/providers/llama-cpp/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- GitHub: https://github.com/OpenInline/OpenInline
- Metodologia OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
