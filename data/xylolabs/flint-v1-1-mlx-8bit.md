# Xylolabs/flint-v1.1-MLX-8bit

## Resumen

Flint v1.1 MLX 8-bit es la conversion cuantizada a 8 bits en formato MLX del modelo Flint v1.1 de Recursive, un transformer decoder-only de arquitectura mixture-of-experts (MoE) disenado especificamente para agentes de codigo. El modelo original cuenta con 39,8 mil millones de parametros totales y aproximadamente 2,5 mil millones activos por token, con una ventana de contexto documentada de 262.144 tokens. Esta version ha sido preparada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm.

El modelo resuelve tareas de ingenieria de software agentica: exploracion de bases de codigo, correccion de bugs, implementacion de funcionalidades y escritura de tests, con soporte de razonamiento y uso de herramientas multi-turno. Su relevancia radica en que combina un rendimiento destacado en benchmarks de agentes de codigo (91,5% en SWE-bench Pro v2, 76,6% en SWE-bench Verified, 64,5% en Terminal-Bench 2.1) con una huella de parametros activos reducida, lo que facilita el despliegue en hardware mas modesto.

La cuantizacion a 8 bits en MLX ocupa 42,30 GB en disco y mantiene una divergencia KL media de 0,290489 frente al checkpoint BF16 original en WikiText-2, con una tasa de acuerdo top-1 del 87,07%. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only mixture-of-experts (MoE) |
| Parametros totales | 39,8 mil millones |
| Parametros activos | Aproximadamente 2,5 mil millones por token (incluyendo la cabeza de salida; cuerpo activo ~2,2 mil millones) |
| Longitud de contexto | 262.144 tokens (prompt y salida generada) |
| Tipos de cuantizacion | 8-bit (esta version); el modelo base dispone tambien de variante 4-bit mix de Xylolabs |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx-lm (soporte en main tras el tag v0.32.2) |
| Capas | 49 (2 densas seguidas de 47 capas MoE) |
| Atencion | 35 capas de ventana deslizante y 14 capas de atencion completa |
| Ventana deslizante | 513 tokens (token actual mas 512 precedentes) |
| Cabezas de atencion | 32 query heads y 4 key/value heads; dimension de cabeza 128 |
| Normalizacion de atencion | QK RMSNorm por cabeza y attention sinks aprendidos por cabeza |
| Codificacion posicional | RoPE en capas de ventana deslizante; sin codificacion posicional en capas de atencion completa |
| Expertos por capa MoE | 256 expertos enrutados, 6 seleccionados por token, mas un experto compartido siempre activo |
| Vocabulario | 150.144 tokens |
| Entrada / salida | Texto / texto |
| Corte de conocimiento declarado | Junio de 2026 |
| Tamano del repositorio | 42,3 GB |

## Arquitectura y entrenamiento

Flint v1.1 emplea una arquitectura transformer decoder-only con mezcla de expertos. Consta de 49 capas: las dos primeras son densas y las 47 restantes son capas MoE con 256 expertos enrutados cada una, de los cuales se seleccionan 6 por token, ademas de un experto compartido siempre activo. La atencion combina 35 capas de ventana deslizante de 513 tokens con 14 capas de atencion completa, lo que reduce el coste computacional en contextos largos mientras preserva capacidad de atencion global. Las capas de ventana deslizante usan RoPE, mientras que las capas de atencion completa no emplean codificacion posicional. Incorpora QK RMSNorm por cabeza y attention sinks aprendidos por cabeza.

El modelo soporta entrada y salida de texto, razonamiento y uso de herramientas multi-turno. La model card del modelo base indica que esta disenado para investigar bases de codigo, corregir bugs, implementar funcionalidades y escribir tests. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona una mejora en generalizacion entre harnesses de agentes de codigo y una mayor robustez frente a cuantizacion (la cuantizacion NVFP4 simulada en BF16 reduce la tasa de resolucion en 1,2 puntos frente a 3,4 puntos en la version anterior Flint).

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de razonamiento (etiquetas think) segun la model card del modelo base.
- Generacion y edicion de codigo en tareas agenticas: exploracion de codebases, correccion de bugs, implementacion de features y escritura de tests.
- Uso de herramientas y function calling multi-turno, con tasas de error de llamadas a herramientas inferiores al 0,4% en seis harnesses de agentes de codigo (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex).
- Razonamiento multi-paso y planificacion en entornos de agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el modelo es texto a texto.
- Contexto largo de hasta 262.144 tokens, adecuado para repositorios y conversaciones extensas.

## Casos de uso

- Agentes de codigo autonomos en produccion: el modelo puede integrarse en harnesses como Claude Code, Cline o Codex para resolver tareas de ingenieria de software de forma autonoma, con una tasa de resolucion del 91,0%-93,5% en tareas de codigo y errores de llamadas a herramientas inferiores al 0,4%.
- Correccion de bugs en bases de codigo existentes: gracias a su contexto de 262.144 tokens y su capacidad de exploracion de repositorios, puede localizar y corregir defectos en proyectos grandes con 76,6% en SWE-bench Verified.
- Implementacion de funcionalidades a partir de especificaciones: el modelo escribe codigo nuevo y tests asociados, con 91,5% en SWE-bench Pro v2, adecuado para pipelines de desarrollo asistido.
- Automatizacion de tareas de terminal y DevOps: con 64,5% en Terminal-Bench 2.1, puede ejecutar y supervisar comandos en entornos de terminal para tareas de despliegue, diagnostico o mantenimiento.
- Busqueda y sintesis de informacion tecnica: con 66,6% en WideSearch, puede emplearse en agentes de investigacion que consultan documentacion y repositorios para responder preguntas tecnicas.
- Atencion al cliente tecnica multi-turno: su soporte de conversacion multi-turno con contexto largo permite gestionar sesiones de soporte donde se acumula historial y se consultan herramientas internas.
- Generacion de tests y validacion de codigo: puede generar suites de tests y verificar instrucciones complejas (96,2% en IFEval) en pipelines de CI/CD.
- Despliegue local en Apple Silicon: la version MLX 8-bit permite ejecutar el modelo en equipos Mac con memoria unificada suficiente, sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

Resultados del modelo base Flint v1.1 (temperature 1.0, top-p 0.95, top-k 20):

| Benchmark | Resultado | Notas |
|---|---|---|
| Terminal-Bench 2.1 | 64,5% | Terminus 2; soluciones via web retrieval contadas como fallo; media pass@1 sobre 5 intentos |
| SWE-bench Pro v2 | 91,5% | mini-swe-agent; media pass@1 sobre 5 intentos |
| SWE-bench Verified | 76,6% | mini-swe-agent; media pass@1 sobre 5 intentos |
| MCP-Atlas (filtrado) | 66,8% | pass@0.75 sobre subconjunto filtrado 407/500 sin tareas rotas |
| WideSearch | 66,6% | Item F1 |
| IFEval | 96,2% | media pass@1 sobre 5 intentos |

Metricas de fidelidad de la cuantizacion MLX 8-bit frente a Flint v1.1 BF16 en MLX (chunks de 512 tokens de WikiText-2, chat y texto held-out):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 42,30 GB | 0,290489 | 87,07% | 0,214646 | 89,98% | 0,276756 | 87,82% |
| Xylolabs MLX 4-bit mix | 24,94 GB | 0,812588 | 74,33% | 0,611345 | 80,43% | 0,765404 | 75,95% |

Robustez a cuantizacion (promedio de seis harnesses de agentes de codigo, 200 tareas cada uno, intento unico): la cuantizacion NVFP4 de 4 bits simulada en BF16 reduce la tasa de resolucion en 1,2 puntos en Flint 1.1 (92,0% a 90,8%) frente a 3,4 puntos en Flint (81,6% a 78,2%), con errores de llamadas a herramientas cercanos a cero (0,1% BF16, 0,0% 4-bit).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 42,3 GB en disco con pesos de 8 bits; se necesita memoria unificada o VRAM equivalente o superior para cargar el modelo completo.
- El modelo base BF16 esta pensado para ejecutarse en una GPU B300 o H200 por replica con el kit de SGLang incluido en el repositorio base.
- Esta version MLX 8-bit esta orientada a Apple Silicon con mlx-lm; no cabe en GPUs de consumo convencionales de 24 GB como la RTX 4090 por el tamano de los pesos.
- Opciones de despliegue: mlx-lm (con MLX 0.32.5 y un commit especifico de mlx-lm main tras el tag v0.32.2) para Apple Silicon; SGLang para el modelo base en NVIDIA. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint v1.1 MLX 8-bit (Xylolabs) | 39,8B totales / ~2,5B activos | 262.144 tokens | SWE-bench Verified 76,6%; SWE-bench Pro v2 91,5%; Terminal-Bench 2.1 64,5% | Apache 2.0 | Hugging Face (MLX) |
| Flint v1.1 BF16 (RecursiveSI) | 39,8B totales / ~2,5B activos | 262.144 tokens | Mismos resultados que la version cuantizada | Apache 2.0 | Hugging Face (BF16, SGLang) |
| Flint (version anterior) | No disponible | No disponible | 81,6% tasa de resolucion media en harnesses de codigo (vs 92,0% en v1.1) | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (MoE para agentes de codigo) con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma especifica; como modelo generativo de texto, existe riesgo inherente en tareas de codigo y busqueda, aunque los benchmarks de agentes muestran tasas de exito altas.
- Limitaciones de contexto: la configuracion documentada es de 262.144 tokens incluyendo prompt y salida; las capas de ventana deslizante tienen una ventana de 513 tokens, lo que puede afectar la atencion a informacion muy localizada en contextos extremadamente largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribucion y aviso correspondientes; la conversion y cuantizacion estan registradas en el archivo NOTICE.
- Caveats para produccion: la version MLX requiere mlx-lm main tras el tag v0.32.2 (commit 2d4df8d9) y MLX 0.32.5; el codigo de modelado de Transformers no esta incluido todavia para el modelo base; el despliegue en NVIDIA requiere SGLang con una B300 o H200 por replica; los idiomas soportados no estan documentados.
- La cuantizacion 8-bit introduce una divergencia KL media de 0,290489 en WikiText-2 y una tasa de acuerdo top-1 del 87,07% frente al BF16, por lo que puede haber degradacion en tareas sensibles a la precision numerica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Variante 4-bit mix: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organizacion RecursiveSI en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentacion de Recursive: https://docs.recursive.com/getting-started
- Benchmarks detallados: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit/blob/main/BENCHMARKS.md
