# Xylolabs/flint-v1.1-MLX-8bit

## Resumen

Flint v1.1 MLX 8-bit es la version cuantizada a 8 bits del checkpoint Flint v1.1 de Recursive, empaquetada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base es un Transformer decoder-only de mezcla de expertos (MoE) orientado a agentes de programacion: 39.8B parametros totales y unos 2.5B activos por token. Esta variante concreta aplica cuantizacion de 8 bits sobre ese checkpoint BF16 y ocupa 42.30 GB en disco, lo que la hace viable en equipos Mac con memoria unificada alta.

El proposito del modelo es asistir en tareas de ingenieria de software agente: explorar repositorios, localizar y corregir bugs, implementar funcionalidades y escribir tests, con soporte de razonamiento y uso de herramientas multi-turno. Frente a la generacion anterior, Flint v1.1 mejora el rendimiento en coding agente, el uso de herramientas y la generalizacion entre distintos harness de agentes, y la model card reporta 91.5% en SWE-bench Pro v2, 76.6% en SWE-bench Verified, 64.5% en Terminal-Bench 2.1 y 96.2% en IFEval.

Es relevante ahora porque permite ejecutar en local un MoE de 39.8B disenado para programacion con perdida acotada respecto al BF16: la cuantizacion 8-bit mantiene una divergencia KL media de 0.29 en WikiText-2 y un 87.07% de acuerdo top-1 frente al BF16. La licencia Apache 2.0 facilita su uso comercial y su integracion en flujos de trabajo de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) |
| Parametros totales | 39.8B (modelo base); ~2.2B en el cuerpo activo |
| Parametros activos | Aproximadamente 2.5B por token, incluyendo la cabeza de salida |
| Longitud de contexto | 262,144 tokens (prompt y salida generada) |
| Tipos de cuantizacion | 8 bits (MLX); el repositorio hermano MLX 4-bit mix ocupa 24.94 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (42.30 GB en el repositorio) |

Capas: 49 en total, 2 densas seguidas de 47 MoE. Atencion: 35 capas de ventana deslizante de 513 tokens y 14 capas de atencion completa. Cabezas: 32 de query y 4 de key/value, dimension de cabeza 128. Normalizacion: QK RMSNorm por cabeza y attention sinks aprendidos. Codificacion posicional: RoPE en las capas de ventana deslizante y sin codificacion posicional en las de atencion completa. Expertos: 256 expertos enrutados por capa MoE, con 6 seleccionados por token y un experto compartido siempre activo. Vocabulario: 150,144 tokens. Corte de conocimiento declarado: junio de 2026.

## Arquitectura y entrenamiento

Flint v1.1 es un Transformer MoE solo decoder con 49 capas, disenado especificamente para agentes de programacion. La combinacion de 35 capas de atencion de ventana deslizante (513 tokens) y 14 capas de atencion completa reduce el coste de memoria y computo de la atencion sobre contextos largos mientras preserva acceso global a la informacion en las capas completas. Cada capa MoE enruta cada token a 6 de sus 256 expertos, mas un experto compartido siempre activo, lo que limita los parametros activos a unos 2.5B pese al total de 39.8B.

En cuanto al entrenamiento, la informacion proporcionada no detalla el numero de tokens ni la composicion del dataset, ni si se empleo RLHF o DPO. Si se documentan los ajustes de evaluacion (temperatura 1.0, top-p 0.95, top-k 20) y resultados de robustez a cuantizacion: con cuantizacion NVFP4 simulada en BF16, la tasa de resolucion cae 1.2 puntos en Flint 1.1 (92.0% a 90.8%) frente a 3.4 puntos en Flint (81.6% a 78.2%), con errores de llamada a herramienta cercanos a cero (0.1% en BF16, 0.0% en 4 bits). El modelo base admite despliegue con un kit de SGLang y requiere una GPU B300 o H200 por replica.

La presente ficha documenta la variante MLX 8-bit de Xylolabs, que convierte los pesos BF16 a MLX safetensors para su uso con `mlx-lm`. El modelo card ofrece una tabla de precision frente al BF16 con KL media y acuerdo top-1 (ver seccion de benchmarks).

## Capacidades

- Generacion de texto y razonamiento en un solo modelo, con modo de razonamiento activado mediante etiquetas think.
- Programacion y tareas de ingenieria de software: exploracion de repositorios, localizacion de bugs, implementacion de funcionalidades y escritura de tests.
- Uso de herramientas y function calling multi-turno, con errores de llamada a herramienta muy bajos (<=0.4% segun la model card en seis harness de agentes).
- Soporte de agentes: ejecucion de tareas de programacion agente en distintos entornos (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex).
- Seguimiento de instrucciones complejas: 96.2% en IFEval.
- Busqueda y recuperacion de informacion en contexto: 66.6% en WideSearch (Item F1) y 66.8% en MCP-Atlas (subconjunto filtrado).
- Capacidad de razonamiento multi-paso y planificacion mediante tool calling.
- Contexto largo documentado de hasta 262,144 tokens.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de correccion de bugs en repositorios: el modelo explora el codigo, ejecuta busquedas y razona en multi-paso para localizar el defecto y proponer o aplicar un parche. Su 76.6% en SWE-bench Verified y 91.5% en SWE-bench Pro v2 lo respaldan como asistente en tareas de este tipo.
- Implementacion de funcionalidades en pipelines de desarrollo: integrado como agente de codigo en un harness como Cline o Claude Code, redacta cambios de codigo y tests, con errores de tool call inferiores al 0,4% que reduce fallos en ejecucion.
- Asistente de revision de codigo y escritura de tests: dado su contexto largo, puede analizar ficheros y dependencias extensas y generar tests con cobertura robusta.
- Automatizacion de tareas de terraforma y terminal: Terminal-Bench 2.1 (64.5%) muestra capacidad para resolver tareas de linea de comandos y operaciones de sistema.
- Agente de busqueda web y recopilacion de datos: WideSearch (66.6% Item F1) permite usar el modelo para investigar, sintetizar y estructurar informacion a partir de fuentes.
- Atencion al cliente tecnica con tool calling: su soporte de function calling y follow-up en varios turnos permite integrarlo en flujos de soporte que consultan sistemas internos.
- Ejecucion local en Mac con `mlx-lm`: para desarrolladores que necesitan un agente de programacion sin sacar los datos del equipo, la variante 8-bit (42,30 GB) puede cargarse en Equipos Apple Silicon con memoria unificada amplia.

## Benchmarks y rendimiento

Resultados del modelo base (Flint v1.1) reportados en la model card, con temperatura 1.0, top-p 0.95 y top-k 20:

| Benchmark | Flint v1.1 |
|---|---|
| Terminal-Bench 2.1 (Terminus 2, pass@1) | 64.5% |
| SWE-bench Pro v2 (media pass@1) | 91.5% |
| SWE-bench Verified (mini-swe-agent, pass@1) | 76.6% |
| MCP-Atlas (filtered, pass@0.75) | 66.8% |
| WideSearch (Item F1) | 66.6% |
| IFEval | 96.2% |

Precision de la variante MLX 8-bit frente al BF16 de Flint v1.1 (chunks de 512 tokens de WikiText-2, chat y texto reservado):

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 42.30 GB | 0.290489 | 87.07% | 0.214646 | 89.98% | 0.276756 | 87.82% |
| MLX 4-bit mix | 24.94 GB | 0.812588 | 74.33% | 0.611345 | 80.43% | 0.765404 | 75.95% |

No se han publicado en la material disponible resultados comparativos de benchmarks frente a modelos de otras familias; los datos anteriores son frente al propio BF16 del modelo base.

## Requisitos de hardware

- La cuantizacion 8-bit ocupa 42.30 GB en disco; la carga en memoria requiere una cantidad de memoria unificada compatible con ese tamano mas las estructuras de ejecucion (KV cache, etc.). No se proporciona una estimacion exacta de VRAM para la variante MLX.
- Al ser una build de MLX, el despliegue previsto es Apple Silicon con `mlx-lm` en Mac; se recomienda un equipo con memoria unificada alta (los datos orientan a 64 GB o mas, pero no se confirma en la informacion disponible).
- El modelo base BF16 se sirve con un kit de SGLang y se indica que corre en una GPU B300 o H200 por replica.
- Opciones de despliegue de la variante: `mlx-lm` (requiere la rama main posterior a la etiqueta v0.32.2, commit `2d4df8d9`, y MLX 0.32.5). No se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) para esta variante MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay en la informacion disponible datos de modelos comparables de otras familias con especificaciones y benchmarks equiparables. La unica comparativa documentada es interna, entre la variante MLX 8-bit y la MLX 4-bit mix del mismo modelo base:

| Variante | Tamano | WikiText-2 KL | Acuerdo top-1 | Licencia |
|---|---:|---:|---:|---|
| MLX 8-bit (esta ficha) | 42.30 GB | 0.290489 | 87.07% | Apache 2.0 |
| MLX 4-bit mix | 24.94 GB | 0.812588 | 74.33% | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos: no se han publicado analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: los modelos MoE de generacion de texto pueden producir contenido incorrecto; la tasa de alucinacion no se cuantifica en la documentacion.
- Contexto e idioma: el contexto documentado es de 262,144 tokens, pero los idiomas soportados no estan disponibles; el rendimiento multilingue no esta garantizado.
- Dependencia de la version de `mlx-lm`: la integracion de Flint solo esta en la rama main posterior a la etiqueta v0.32.2 (commit `2d4df8d9`) y requiere MLX 0.32.5; versiones estables anteriores no lo soportan.
- Cuantizacion: la 8-bit introduce degradacion respecto al BF16 (KL 0.29, 87.07% de acuerdo top-1 en WikiText-2); para tareas sensibles a la precision conviene validar antes de usar en produccion.
- Licencia Apache 2.0 con NOTICE: revisar las obligaciones de atribucion al redistribuir.
- Rendimiento de agentes medido con harness y parametros concretos (temperatura, top-p, top-k, modelos evaluadores); las tasas pueden variar fuera de esas condiciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Variante MLX 4-bit mix: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/flint-v1.1-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Recursive (motor local): https://github.com/recursive-oss/rec
- Documentacion de Recursive: https://docs.recursive.com/getting-started
- Pagina de RecursiveSI en Hugging Face: https://huggingface.co/RecursiveSI
- Repositorio Xylolabs tensor bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de benchmarks referenciada en la model card: BENCHMARKS.md (sin URL directa disponible)
- Licencia Apache 2.0 y NOTICE: archivos del repositorio (sin URL directa disponible)
