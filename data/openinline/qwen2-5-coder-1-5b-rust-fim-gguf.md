# OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF es una cuantizacion en formato GGUF de un ajuste fino (LoRA) del modelo Qwen2.5-Coder-1.5B Base, especializado en generacion de codigo Rust mediante relleno en medio (fill-in-the-middle, FIM). Lo desarrolla OpenInline, un proyecto que publica una extension de VS Code para autocompletado inline local, y esta pensado para integrarse en editores como servidor local a traves de llama.cpp sin depender de servicios en la nube.

El modelo resuelve el caso de uso de autocompletado de codigo Rust en el editor: dado un prefijo y un sufijo de codigo alrededor del cursor, genera el fragmento intermedio. El ajuste se realizo sobre Qwen2.5-Coder-1.5B Base con un LoRA de rango 16 aplicado a las siete proyecciones de sus 28 capas, entrenado con el dataset OpenInline-FIM. El repositorio distribuye dos cuantizaciones GGUF (Q4_K_M y Q8_0) con licencia Apache 2.0.

Es relevante porque demuestra un flujo completo de especializacion vertical sobre un modelo pequeno (1.543.714.304 parametros) con metricas propias de evaluacion orientadas a la calidad de las decisiones del editor (OQS), no solo a benchmarks academicos, y porque ofrece despliegue local en CPU o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B), ajuste fino LoRA de rango 16 sobre 28 capas y siete proyecciones |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (986,0 MB) y Q8_0 (1,65 GB); el proyecto publica tambien BF16, MLX-8bit y MLX-4bit en repositorios separados |
| Idiomas soportados | no disponible (orientado a codigo Rust; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorios hermanos en BF16 y MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base (revision df3ce67c0e24480f20468b6ef2894622d69eb73b) y aplica un LoRA de rango 16 sobre las siete proyecciones de las 28 capas del transformer. El entrenamiento se realizo con el dataset OpenInline-FIM y el checkpoint seleccionado es RS2-B paso 320, tras 40 actualizaciones de calentamiento. Hasta ese checkpoint se procesaron 22.500 ejemplos, de los cuales 3.100 eran ejercicios originales.

La especializacion es funcional: el modelo consume marcadores FIM de Qwen (prefijo, sufijo y medio) para generar el codigo que falta en la posicion del cursor. La model card advierte de que el conjunto de evaluacion incluye propietarios de codigo fuente tambien presentes en el entrenamiento, por lo que las metricas de recuperacion deben interpretarse con cautela. No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de codigo Rust en modo fill-in-the-middle con marcadores FIM de Qwen.
- Autocompletado inline para editor: inserciones visibles y paradas correctas cuando no procede completar.
- Capacidad de silencio apropiado ante informacion faltante (el modelo puede abstenerse de completar).
- Edicion parcial y de sufijo sobre codigo existente.
- Conversacion y generacion de texto generica (pipeline text-generation, tag conversational).
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp via llama-server / llama-completion.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado en VS Code para Rust: el modelo se conecta a llama-server en el endpoint `/v1` con la plantilla `qwen` y la extension OpenInline envia prefijo y sufijo del archivo abierto; el modelo devuelve solo el fragmento intermedio, con latencia objetivo de 250 ms segun la metrica OQS-250.
- Servidor local de completado sin nube: al ejecutarse en llama.cpp con Q4_K_M (986 MB) o Q8_0 (1,65 GB), las peticiones de completado no salen de la maquina, lo que encaja en entornos con requisitos de confidencialidad de codigo.
- Generacion de expresiones y cuerpos de funcion en Rust: dado un encabezado de funcion y un cierre, el modelo completa el cuerpo, util para prototipado rapido de funciones auxiliares.
- Relleno de huecos en refactorizaciones guiadas: el modo FIM permite insertar llamadas o ramas faltantes entre codigo existente, y las pruebas de "edits" del proyecto (94/192 en v0.1.0 frente a 79/192 del base) miden esa capacidad.
- Integracion en pipelines de CI de calidad de sugerencias: los scripts de evaluacion del proyecto (720 prompts por build a traves de los filtros del editor) permiten comparar cuantizaciones Q4_K_M y Q8_0 antes de fijar una version en produccion.
- Asistencia en entornos de desarrollo con GPU de consumo: al caber en menos de 2 GB en Q8_0, puede desplegarse junto a otras herramientas en una estacion de trabajo o en un portatil con GPU integrada.
- Generacion de texto tecnico y conversacional: el modelo conserva la capacidad generativa del base Qwen2.5-Coder, aunque el ajuste esta orientado a FIM y la model card no documenta calidad conversacional.

## Benchmarks y rendimiento

La model card publica dos conjuntos de resultados propios, no benchmarks academicos estandar.

Comprobaciones de la descarga (720 prompts por build a traves de los filtros del editor con llama.cpp y cuantizaciones equivalentes):

| Ejecucion | Natural /240 | Hechos soportados /160 | Paradas intactas /240 | Paradas ausentes /80 |
|---|---:|---:|---:|---:|
| Base Q8_0 | 50 | 104 | 126 | 0 |
| Q8_0 | 75 | 116 | 187 | 0 |
| Base Q4_K_M | 52 | 103 | 129 | 0 |
| Q4_K_M | 75 | 118 | 199 | 0 |

Comparativa de desarrollo con MLX 8-bit sobre 2.256 casos Rust puntuados (OpenInline Quality Score v0.1, escala 0-100; OQS-250 exige decision correcta en menos de 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,9 |
| Rust v0.1.0 | 54,3 | 54,3 |

Desglose de tareas del panel de desarrollo:

| Medida | Qwen Base | v0.1.0 |
|---|---:|---:|
| Funcional /160 | 111 | 132 |
| Coincidencia exacta natural /512 | 135 | 194 |
| Hechos soportados /864 | 138 | 225 |
| Ediciones /192 | 79 | 94 |
| Paradas por informacion faltante /432 | 0 | 17 |
| Paradas intactas /96 | 66 | 86 |

La mejora de OQS es de +11,40 puntos (IC 95% de +8,27 a +14,62), con pesos por tarea de 35% pruebas funcionales, 25% coincidencia exacta natural, 15% hechos soportados, 15% ediciones parciales y de sufijo y 10% silencio apropiado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,0-1,2 GB para Q4_K_M y 1,7-2,0 GB para Q8_0, incluyendo margen para el contexto y el servidor.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; el modelo cabe en RTX 4090, A100, H100 y tambien en GPU integradas o en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo; en Q4_K_M incluso en equipos sin GPU dedicada mediante llama.cpp en CPU.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion), OpenInline para VS Code; el proyecto publica variantes MLX-8bit y MLX-4bit para Apple Silicon.
- Latencia y throughput: la metrica OQS-250 del proyecto mide decisiones correctas dentro de 250 ms en un Mac Studio con OpenInline 0.11.0 y oMLX 0.8.5, una peticion a la vez y sin cache; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Rust FIM 1.5B GGUF | 1,54 B | no disponible | FIM para Rust, ajuste LoRA | Apache 2.0 | GGUF, BF16, MLX, LoRA |
| Qwen2.5-Coder-1.5B Base | 1,54 B | no disponible en la informacion | Codigo general multilingue | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | no disponible en la informacion | Instrucciones y conversacion | Apache 2.0 | Hugging Face |

Frente al base, el ajuste de OpenInline mejora el OQS de 42,9 a 54,3 en el panel de desarrollo y multiplica por mas de tres las paradas correctas ante informacion faltante (de 0 a 17 sobre 432 casos). No hay datos comparativos con otros modelos FIM para Rust en la informacion disponible.

## Limitaciones y advertencias

- El modelo tiende a ofrecer codigo cuando falta un valor requerido; conviene verificar las expectativas de los tests con evidencia independiente.
- Una expresion repetida puede hacer pasar una asercion independientemente de su correccion; hay que revisar ediciones cerca de codigo existente y ejecutar las pruebas.
- En pruebas adicionales, algunas sugerencias sustituyeron rotaciones de bits por desplazamientos o silenciaron errores en lugar de propagarlos.
- La cuantizacion de 4 bits puede alterar los completados; se recomienda Q8_0 cuando la memoria lo permita.
- El conjunto de evaluacion incluye propietarios de codigo fuente presentes en el entrenamiento, por lo que las puntuaciones de recuperacion pueden estar sesgadas al alza.
- Las metricas provienen de un unico semilla de entrenamiento y un panel fijo de tareas, lo que limita la generalizacion.
- La model card no documenta el contexto maximo, los idiomas soportados ni el rendimiento en benchmarks academicos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales significativas, pero el modelo base Qwen2.5-Coder tiene su propia licencia que debe respetarse.
- El ajuste esta orientado a Rust y FIM; no debe esperarse calidad equivalente en otros lenguajes o en tareas conversacionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA/tree/v0.1.0
- MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit/tree/v0.1.0
- MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit/tree/v0.1.0
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF/blob/main/SHA256SUMS
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Documentacion: https://docs.openinline.dev/
- Guia de llama.cpp: https://docs.openinline.dev/providers/llama-cpp/
- GitHub: https://github.com/OpenInline/OpenInline
- Metodologia OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset: OpenInline/OpenInline-FIM
