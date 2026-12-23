# OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit es un modelo de generacion de codigo especializado en Rust, afinado para tareas de fill-in-the-middle (FIM) y distribuido en formato MLX cuantizado a 4 bits. Lo desarrolla OpenInline, un proyecto que publica un modelo base BF16 (Qwen2.5-Coder-7B-Rust-FIM-BF16), un adaptador LoRA y varias builds cuantizadas (MLX-8bit, MLX-4bit y GGUF) orientadas a autocompletado inline en editores como VS Code mediante su extension y el servidor local oMLX.

El modelo parte de Qwen2.5-Coder-7B (arquitectura transformer Qwen2, 7B parametros) y se ajusta sobre el dataset OpenInline/OpenInline-FIM para completar codigo Rust entre un prefijo y un sufijo usando los marcadores FIM nativos de Qwen. La build MLX-4bit aplica cuantizacion afin de 4 bits en grupos de 64 y ocupa 4,28 GB de pesos en un unico `model.safetensors`, pensada para inferencia local en Apple Silicon sin servicio en la nube.

Su relevancia practica es acotada pero clara: cubre el nicho de autocompletado Rust offline en Mac con requisitos de memoria reducidos, con una licencia Apache 2.0 permisiva y artefactos de evaluacion propios publicados por el autor (checks por build y OpenInline Quality Score).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base Qwen2.5-Coder-7B) |
| Parametros totales | 7B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin, grupos de 64 (MLX); el proyecto ofrece tambien MLX-8bit, BF16 y GGUF |
| Idiomas soportados | no disponible (especializado en codigo Rust) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1 archivo `model.safetensors` de 4,28 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen2.5-Coder-7B y se ha ajustado para FIM en Rust sobre el dataset OpenInline/OpenInline-FIM. La variante publicada es una cuantizacion post-entrenamiento a 4 bits afin en grupos de 64, generada a partir del checkpoint BF16 OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16 con la libreria MLX. El adaptador LoRA del proyecto ya esta fusionado en los pesos, segun indica la model card.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La model card menciona que la evaluacion de la build incluyo prompts cuyos propietarios de codigo fuente tambien estaban representados en entrenamiento, lo que supone un caveat metodologico sobre la generalizacion de las metricas.

## Capacidades

- Generacion de codigo Rust en modo fill-in-the-middle mediante los marcadores FIM nativos de Qwen (prefijo, sufijo y punto de insercion).
- Autocompletado inline en editor: el proyecto incluye una extension de VS Code (OpenInline) que consume el modelo a traves de un servidor local oMLX en el endpoint `/v1` con plantilla `qwen`.
- Filtros de editor orientados a decisiones de insercion: la evaluacion del autor mide inserciones exactas, paradas correctas y paradas ante informacion faltante.
- Generacion de texto conversacional segun los tags del repositorio (`text-generation`, `conversational`).
- Inferencia local en Apple Silicon mediante `mlx-lm`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado Rust en VS Code sin nube: el modelo se sirve con oMLX en local y la extension OpenInline envia peticiones FIM al endpoint `/v1`; al ser 4 bits y 4,28 GB de pesos, cabe en Mac con memoria unificada moderada y mantiene el codigo en la maquina.
- Relleno de funciones a partir de firma y cuerpo parcial: con prefijo y sufijo en marcadores FIM, el modelo completa expresiones y sentencias intermedias, como el ejemplo de la model card que devuelve el operando que falta en una suma.
- Prototipado de utilidades Rust en portatiles Apple: para scripts y pequenos modulos donde no se quiere depender de un servicio externo ni de una GPU dedicada.
- Integracion en pipelines de edicion asistida: la evaluacion del proyecto mide decisiones de editor (inserciones exactas y paradas) sobre 2.256 casos Rust, lo que permite usar el modelo como componente de un flujo de sugerencias con filtros de calidad.
- Generacion de tests y comprobaciones de edicion: la model card advierte de que el modelo tiende a ofrecer codigo cuando falta un valor, por lo que un caso realista es generar borradores de codigo que despues se validan con tests independientes.
- Evaluacion comparativa de cuantizaciones: el proyecto publica builds BF16, MLX-8bit, MLX-4bit y GGUF, de modo que un equipo puede medir el impacto de la cuantizacion en sus propias tareas Rust antes de elegir build.
- Uso educativo o de exploracion de FIM: el ejemplo autonomo con `mlx-lm` y `stream_generate` sirve para experimentar con prompts FIM y decodificacion determinista (`temp=0.0`).

## Benchmarks y rendimiento

La model card publica dos conjuntos de resultados propios del autor. El primero son checks por build con 720 prompts reproducidos con filtros de editor de OpenInline en MLX:

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base | 40 | 109 | 133 | 0 |
| MLX-4bit | 50 | 129 | 207 | 0 |

El autor senala que el decodificador streaming de MLX omitio a veces un espacio inicial; al preservarlo en los mismos tokens generados, los aciertos exactos naturales pasaron de 50 a 94 de 240.

El segundo es la comparativa de desarrollo con la build MLX 8-bit sobre 2.256 casos Rust puntuados, usando OpenInline Quality Score v0.1 (OQS) y OQS-250 (decision correcta completada en 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 57.6 | 51.7 |
| Rust v0.1.0 | 65.7 | 59.5 |

Desglose de tareas de la misma comparativa:

| Medida | Qwen Base | v0.1.0 |
|---|---:|---:|
| Functional /160 | 131 | 148 |
| Natural exact /512 | 194 | 240 |
| Supported facts /864 | 432 | 438 |
| Edits /192 | 102 | 118 |
| Missing information stops /432 | 0 | 23 |
| Intact stops /96 | 77 | 87 |

Condiciones declaradas: OpenInline 0.11.0 y oMLX 0.8.5 en un Mac Studio, una peticion a la vez y cache desactivada. El autor advierte de que los checkpoints se seleccionaron sobre este panel de desarrollo y que una sola semilla de entrenamiento limita la generalizacion. No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos de 4,28 GB en un unico `model.safetensors`; el tamano del repositorio es de 4,3 GB. La VRAM o memoria unificada necesaria para inferencia no esta cuantificada en la informacion disponible, pero debe superar el tamano de pesos mas la cache KV.
- Orientado a Apple Silicon: la model card indica explicitamente inferencia local en Apple silicon con `mlx-lm`, y la comparativa se ejecuto en un Mac Studio.
- No se documentan GPU NVIDIA recomendadas (A100, H100, RTX 4090) para esta build MLX; para ese entorno el proyecto ofrece una build GGUF.
- Opciones de despliegue: `mlx-lm` (ejemplo autonomo con `snapshot_download`, `load` y `stream_generate`) y el servidor oMLX con endpoint `/v1` y plantilla `qwen` para VS Code.
- Latencia y throughput: la metrica OQS-250 mide decisiones correctas completadas en 250 ms en el Mac Studio de desarrollo, pero no se publican throughput en tokens por segundo ni latencias medias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit | 7B (cuantizado 4 bits) | no disponible | OQS 65.7 / OQS-250 59.5 (panel propio, 8-bit); checks 4-bit: 50/240 natural, 129/160 facts | Apache 2.0 | Hugging Face, build MLX para Apple Silicon |
| Qwen2.5-Coder-7B Base | 7B | no disponible | OQS 57.6 / OQS-250 51.7 en el mismo panel | Apache 2.0 (modelo base) | Hugging Face, ampliamente disponible |
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit | 7B (cuantizado 8 bits) | no disponible | OQS 65.7 / OQS-250 59.5 (build 8-bit fusionada) | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16 | 7B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF | 7B (GGUF) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa con modelos de terceros de la misma categoria (por ejemplo, otros modelos de autocompletado Rust) no esta disponible en la informacion proporcionada. Las cifras de OQS provienen del panel de desarrollo del propio autor y no son directamente comparables con benchmarks estandar.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos del modelo base ni del ajuste; el entrenamiento se limita a codigo Rust y el dataset incluye propietarios de codigo fuente tambien presentes en la evaluacion, lo que puede inflar las metricas.
- Alucinacion: la model card advierte de que el modelo a menudo ofrece codigo cuando falta un valor requerido; conviene verificar expectativas de tests contra evidencia independiente, revisar comparaciones booleanas y overrides explicitos, y ejecutar tests tras cada edicion.
- Cuantizacion: la propia documentacion indica que la cuantizacion a 4 bits puede cambiar las completaciones y recomienda 8 bits cuando la memoria lo permita. En los checks, la build 4-bit obtiene 50/240 en aciertos exactos naturales frente a 94/240 al preservar el espacio inicial, lo que senala sensibilidad a la decodificacion y a la indentacion.
- Decodificacion streaming: el decodificador streaming de MLX usado en las pruebas omitio a veces un espacio inicial; hay que decodificar los IDs generados en conjunto y comprobar la indentacion con el runtime propio.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el modelo esta especializado en Rust, por lo que su utilidad fuera de ese lenguaje no esta documentada.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que conviene revisar.
- Generalizacion: el autor reconoce que una sola semilla de entrenamiento y un conjunto fijo de tareas limitan la extrapolacion de las puntuaciones OQS.
- Recuento de parametros no verificado segun la informacion del repositorio; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA
- Build MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit
- Build GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF
- Dataset: OpenInline/OpenInline-FIM (referenciado en la model card; no se proporciona URL directa)
- Documentacion: https://docs.openinline.dev/
- Proveedor oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Documentacion de OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
