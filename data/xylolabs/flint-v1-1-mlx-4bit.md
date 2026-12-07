# Xylolabs/flint-v1.1-MLX-4bit

## Resumen

Flint v1.1 MLX 4-bit es una cuantización del modelo base RecursiveSI/flint-v1.1, un transformer decoder-only de arquitectura mixture-of-experts (MoE) desarrollado por Recursive y orientado especificamente a agentes de codigo. El modelo original cuenta con 39.800 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, lo que permite un coste de inferencia bajo en relacion con su capacidad total. Esta version, publicada por Xylolabs, convierte el checkpoint BF16 original al formato MLX para su ejecucion en Apple Silicon mediante mlx-lm.

La relevancia de esta ficha radica en que es una de las pocas distribuciones de Flint v1.1 optimizadas para hardware de Apple, con un esquema de cuantizacion mixto: 4 bits para la mayoria de las proyecciones y 6 bits para las 167 proyecciones mas sensibles a la cuantizacion. El resultado es un paquete de 24,94 GB que cabe en un Mac Studio con 48 GB de memoria unificada y permite ventanas de contexto de hasta 256K tokens.

El modelo resuelve tareas de ingenieria de software asistida: exploracion de bases de codigo, correccion de errores, implementacion de funcionalidades y escritura de tests, con soporte de razonamiento y uso de herramientas multi-turno. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only mixture-of-experts (MoE) |
| Parametros totales | 39.785.285.888 (~39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | 256K tokens (segun tabla de hardware del autor para esta cuantizacion) |
| Tipos de cuantizacion | 4 bits mixto: 4-bit general + 6-bit en 167 proyecciones sensibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

Flint v1.1 es un transformer decoder-only con mezcla de expertos. La model card del modelo base indica 39,8B parametros totales y aproximadamente 2,5B activos por token (incluyendo la proyeccion de salida). Esta relacion de activacion reducida es la que hace viable ejecutar el modelo en hardware de consumo alto o estaciones de trabajo con memoria unificada, a pesar del tamano total. El checkpoint original se distribuye en BF16 junto con configuracion, tokenizer, plantilla de chat y un kit de servicio SGLang; las variantes cuantizadas se preparan por separado para NVIDIA y Apple Silicon.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base menciona que Flint 1.1 es una actualizacion de Flint que mejora el codigo agentico, el uso de herramientas y la generalizacion entre distintos arneses (harnesses) de agentes de codigo. Esta version MLX 4-bit aplica un esquema de cuantizacion selectiva: 4 bits en la mayoria de pesos y 6 bits en las 167 proyecciones identificadas como mas sensibles, lo que segun el autor preserva mejor la precision que una cuantizacion uniforme de 4 bits.

## Capacidades

- Generacion de texto y razonamiento: el modelo soporta modo de razonamiento explicito y generacion de texto en general.
- Codigo: disenado especificamente para investigar bases de codigo, corregir bugs, implementar funcionalidades y escribir tests.
- Uso de herramientas multi-turno (tool calling / function calling): soportado de forma nativa, con bajas tasas de errores en llamadas a herramientas segun el autor.
- Agentes de codigo multi-paso: generaliza entre distintos arneses (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex), con tasas de resolucion del 91,0% al 93,5% en tareas de codigo.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion).
- Capacidad especial: robustez a cuantizacion de 4 bits, con una caida de solo 1,2 puntos en tasa de resolucion frente a BF16 en la evaluacion del autor.

## Casos de uso

- Correccion automatica de bugs en repositorios reales: el modelo puede recibir un issue y el arbol del repositorio, localizar la causa y proponer un parche, gracias a su entrenamiento especifico en SWE-bench y su ventana de contexto de hasta 256K tokens.
- Implementacion de funcionalidades guiada por especificacion: con soporte de tool calling, puede leer archivos, ejecutar tests y iterar sobre el codigo hasta que la funcionalidad pasa las pruebas, integrándose en flujos tipo mini-swe-agent.
- Generacion de tests unitarios y de integracion: el modelo esta entrenado para escribir tests y verificar sus propias soluciones, lo que permite usarlo en pipelines de CI/CD para aumentar cobertura.
- Exploracion y comprension de bases de codigo grandes: la ventana de 256K tokens permite cargar modulos completos o varios archivos relacionados y responder preguntas sobre la arquitectura del proyecto.
- Agente de terminal y automatizacion de tareas: con 64,5% en Terminal-Bench 2.1, puede operar en entornos de linea de comandos para tareas de administracion y scripting.
- Asistente de codigo en local para equipos con Apple Silicon: al ejecutarse con mlx-lm en un Mac Studio con 48 GB de memoria unificada, permite desplegar un agente de codigo privado sin enviar codigo a servicios externos.
- Busqueda y recuperacion de informacion en repositorios (WideSearch, 66,6% Item F1): util para localizar definiciones, referencias y dependencias dentro de proyectos grandes.

## Benchmarks y rendimiento

Resultados del modelo base Flint 1.1 (BF16), segun la model card del autor. Temperatura 1,0, top-p 0,95, top-k 20. Terminal-Bench 2.1, SWE-bench Pro v2, SWE-bench Verified e IFEval reportan media pass@1 sobre 5 intentos.

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 64,5% |
| SWE-bench Pro v2 | 91,5% |
| SWE-bench Verified | 76,6% |
| MCP-Atlas (filtrado) | 66,8% |
| WideSearch (Item F1) | 66,6% |
| IFEval | 96,2% |

Precision de la cuantizacion MLX 4-bit frente a Flint v1.1 BF16 (chunks de 512 tokens de WikiText-2, chat y texto reservado):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit mixto | 24,94 GB | 0,812588 | 74,33% | 0,611345 | 80,43% | 0,765404 | 75,95% |
| MLX 8-bit | 42,30 GB | 0,290489 | 87,07% | 0,214646 | 89,98% | 0,276756 | 87,82% |

Robustez a cuantizacion del modelo base (promedio de seis arneses de codigo, 200 tareas cada uno): la cuantizacion NVFP4 simulada en BF16 reduce la tasa de resolucion 1,2 puntos en Flint 1.1 (92,0% a 90,8%), frente a 3,4 puntos en Flint (81,6% a 78,2%), con errores de llamada a herramienta cercanos a cero.

## Requisitos de hardware

- VRAM/memoria estimada: 24,94 GB para esta cuantizacion de 4 bits; 42,30 GB para la variante de 8 bits.
- Hardware recomendado por el autor: Mac Studio M5 Max con GPU de 40 nucleos y 48 GB de memoria unificada para la version 4-bit con contexto de 256K; Mac Studio M5 Ultra con 96 GB o mas para la version 8-bit con contexto de 256K.
- Cabe en GPU de consumo: no aplica directamente, ya que esta variante es para Apple Silicon con memoria unificada; no se proporcionan datos para GPU NVIDIA consumer.
- Opciones de despliegue: mlx-lm (requiere version posterior a la etiqueta v0.32.2, commit 2d4df8d9 y MLX 0.32.5). El modelo base dispone de kit de servicio SGLang para NVIDIA, pero esta variante MLX no lo incluye.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Flint v1.1 MLX 4-bit (esta ficha) | 39,8B | ~2,5B | 256K | Apache 2.0 | MLX safetensors |
| Flint v1.1 MLX 8-bit | 39,8B | ~2,5B | 256K (segun hardware) | Apache 2.0 | MLX safetensors |
| RecursiveSI/flint-v1.1 (base BF16) | 39,8B | ~2,5B | no disponible | Apache 2.0 | safetensors BF16 |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros desarrolladores de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo de codigo, puede producir APIs o funciones inexistentes, por lo que se recomienda validar el codigo generado con tests.
- Limitaciones de contexto o idioma: la ventana de contexto efectiva depende del hardware; con 48 GB de memoria unificada el autor indica 256K, pero en configuraciones menores puede reducirse. No se especifican idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el archivo LICENSE y las notas de conversion y cuantizacion en NOTICE.
- Caveats para produccion: esta variante esta pensada exclusivamente para MLX en Apple Silicon; requiere versiones concretas de mlx-lm y MLX. La precision top-1 frente a BF16 es del 74,33% en WikiText-2 y del 80,43% en chat, por lo que para tareas de alta precision puede ser preferible la variante de 8 bits. La cuantizacion de 4 bits introduce divergencia KL no despreciable (0,81 en WikiText-2).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Variante 8-bit: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio del motor local de Recursive: https://github.com/recursive-oss/rec
- Documentacion de Recursive: https://docs.recursive.com/getting-started
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
