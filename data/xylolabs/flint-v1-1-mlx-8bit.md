# Xylolabs/flint-v1.1-MLX-8bit

## Resumen

Flint v1.1 MLX 8-bit es la conversión a formato MLX con cuantización de 8 bits del modelo Flint v1.1 de Recursive, un transformer decoder-only de mezcla de expertos (MoE) orientado a agentes de programación. El modelo original cuenta con 39.800 millones de parámetros totales y aproximadamente 2.500 millones activos por token, y está diseñado específicamente para investigar bases de código, corregir errores, implementar funcionalidades y escribir tests. Esta variante, publicada por Xylolabs, empaqueta los pesos en 8 bits para su uso con la librería `mlx-lm` en hardware Apple Silicon.

La relevancia de esta conversión radica en que permite ejecutar un modelo MoE de casi 40.000 millones de parámetros en equipos Mac con memoria unificada, algo impracticable con el checkpoint BF16 original. Según la model card, el proceso de cuantización a 8 bits mantiene una divergencia KL media de 0,29 sobre WikiText-2 y un acuerdo top-1 del 87,07 % frente al modelo BF16, lo que supone una degradación contenida respecto a la alternativa de 4 bits.

El modelo base está especializado en uso agéntico con herramientas: soporta razonamiento multi-turno, llamadas a funciones y generalización entre distintos arneses de agentes de código, con resultados declarados de 76,6 % en SWE-bench Verified y 96,2 % en IFEval. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) |
| Parametros totales | 39,8 mil millones (modelo base) |
| Parametros activos | Aproximadamente 2,5 mil millones por token, incluida la cabeza de salida |
| Longitud de contexto | Hasta 256K tokens (segun memoria disponible; 124K con 64 GB unificados) |
| Tipos de cuantizacion | 8 bits (esta variante); 4 bits mixtos disponible en otro repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (8 bits) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con 49 capas: 2 capas densas seguidas de 47 capas MoE. La atención combina 35 capas de ventana deslizante (ventana de 513 tokens: el token actual más 512 precedentes) con 14 capas de atención completa, y emplea 32 cabezas de consulta frente a 4 cabezas de clave/valor. Esta configuración híbrida busca reducir el coste computacional en contextos largos manteniendo capacidad de atención global en capas seleccionadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card del modelo base menciona que preserva la precisión bajo cuantización de 4 bits y que reduce los errores de llamadas a herramientas en distintos arneses de agentes, lo que sugiere un entrenamiento orientado a uso agéntico, pero no se detallan los datos concretos. Esta variante MLX 8-bit es una conversión directa del checkpoint BF16, sin reentrenamiento.

## Capacidades

- Generación de texto y razonamiento: el modelo base soporta razonamiento explícito y conversación multi-turno.
- Programación y agentes de código: diseñado para investigar bases de código, corregir errores, implementar funcionalidades y escribir tests.
- Uso de herramientas (tool calling / function calling): soporte nativo de llamadas a funciones con baja tasa de errores no ejecutables (≤0,4 % según la model card del modelo base).
- Razonamiento multi-paso: orientado a tareas agénticas que requieren planificación y ejecución de varios pasos.
- Generalización entre arneses: funciona con Pi, Mini-SWE-Agent, Claude Code, Cline y Codex según los datos del autor.
- Capacidades multilingües: no disponible.
- Modo de razonamiento: el modelo base menciona soporte de razonamiento; no se detalla si emplea etiquetas think.

## Casos de uso

- Reparación automática de errores en repositorios: el modelo puede recibir un issue y el árbol del proyecto, localizar el fallo y proponer un parche, aprovechando su entrenamiento en SWE-bench y su ventana de contexto de hasta 256K tokens para manejar bases de código grandes.
- Implementación de funcionalidades guiada por especificación: integrado en un arnés de agente, el modelo lee la documentación, crea los ficheros necesarios y ejecuta los tests, con soporte de tool calling para invocar comandos de shell y editores.
- Generación de tests unitarios: dado un módulo existente, el modelo puede analizar la API pública y producir casos de prueba, tarea alineada con su especialización declarada en escritura de tests.
- Asistente de código en local para desarrolladores con Mac: gracias a la cuantización de 8 bits y al soporte de `mlx-lm`, se puede ejecutar en un Mac Studio con memoria unificada de 64 GB o superior, sin depender de servicios en la nube.
- Automatización de pipelines de CI/CD: el modelo puede actuar como agente que interpreta fallos de integración, consulta logs mediante herramientas y propone correcciones, con una tasa baja de errores de llamada a herramientas que reduce la necesidad de reintentos.
- Investigación de bases de código desconocidas: con 256K tokens de contexto, puede indexar y resumir repositorios completos, responder preguntas sobre la arquitectura y localizar dependencias entre módulos.
- Evaluación de agentes y arneses: útil como modelo de referencia para comparar el comportamiento de distintos frameworks de agentes de código, dado que el autor publica métricas de generalización entre arneses.

## Benchmarks y rendimiento

Resultados del modelo base Flint v1.1 (BF16) según la model card del autor, con temperatura 1.0, top-p 0.95 y top-k 20:

| Benchmark | Resultado | Metodología |
|---|---:|---|
| Terminal-Bench 2.1 | 64,5 % | Terminus 2, pass@1 medio sobre 5 intentos |
| SWE-bench Pro v2 | 91,5 % | mini-swe-agent, pass@1 medio sobre 5 intentos |
| SWE-bench Verified | 76,6 % | mini-swe-agent, pass@1 medio sobre 5 intentos |
| MCP-Atlas (filtrado) | 66,8 % | pass@0.75 sobre subconjunto filtrado de 407/500 |
| WideSearch | 66,6 % | Item F1 |
| IFEval | 96,2 % | pass@1 medio sobre 5 intentos |

Métricas de fidelidad de la cuantización 8-bit MLX frente al BF16 (chunks de 512 tokens de WikiText-2, chat y texto reservado):

| Conjunto | Divergencia KL media | Acuerdo top-1 |
|---|---:|---:|
| WikiText-2 | 0,290489 | 87,07 % |
| Chat | 0,214646 | 89,98 % |
| Texto reservado | 0,276756 | 87,82 % |

La variante de 4 bits mixtos del mismo autor obtiene peores métricas de fidelidad (KL de 0,81 en WikiText-2, acuerdo top-1 del 74,33 %), lo que sitúa a la versión de 8 bits como la opción de mayor calidad dentro de las conversiones MLX.

## Requisitos de hardware

- VRAM / memoria unificada: el repositorio ocupa 42,3 GB, por lo que se necesita al menos 48 GB de memoria unificada para cargar los pesos con margen para el contexto.
- Equipos recomendados según la model card: Mac Studio M5 Max con 64 GB (contexto de 124K), Mac Studio M5 Ultra con 96 GB o más (contexto de 256K), y configuraciones de 128 a 512 GB para contexto completo.
- GPU consumer: no aplica directamente, ya que el formato MLX está pensado para Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD en esta variante.
- Despliegue: `mlx-lm` en la rama principal posterior a la etiqueta v0.32.2 (commit `2d4df8d9`), con MLX 0.32.5. Comandos disponibles: `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponible en la información proporcionada.
- Alternativa de menor huella: la variante de 4 bits mixtos (24,9 GB) permite contexto de 256K en un Mac Studio M5 Max de 48 GB, a costa de menor fidelidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / runtime |
|---|---|---:|---:|---|---|
| Flint v1.1 MLX 8-bit (esta ficha) | 39,8B | ~2,5B | Hasta 256K | Apache 2.0 | MLX 8 bits |
| Flint v1.1 MLX 4-bit mix | 39,8B | ~2,5B | Hasta 256K | Apache 2.0 | MLX 4 bits mixtos |
| Flint v1.1 BF16 (base) | 39,8B | ~2,5B | No disponible | Apache 2.0 | Safetensors BF16, SGLang |

No se dispone de datos de benchmarks de modelos de terceros en la información proporcionada para establecer comparaciones adicionales.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; se recomienda evaluar el comportamiento en dominios sensibles antes de un despliegue en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo, puede producir código o explicaciones incorrectas, por lo que conviene validar las salidas con tests automatizados.
- Idiomas soportados: no disponible; el modelo base está orientado a código y agentes, sin que se detallen capacidades multilingües.
- La cuantización de 8 bits introduce una degradación medible: divergencia KL de 0,29 y acuerdo top-1 del 87,07 % frente al BF16, lo que puede afectar a tareas de alta precisión.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a GPU NVIDIA sin reconversión.
- El contexto máximo práctico depende de la memoria unificada disponible: con 64 GB se limita a 124K tokens, no a los 256K máximos.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el fichero NOTICE con el registro de conversión y cuantización.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño en VRAM a partir de él, sino del tamaño real de los pesos (42,3 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Variante 4 bits mixtos: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit
- Organización Recursive en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentación de Recursive: https://docs.recursive.com/getting-started
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
