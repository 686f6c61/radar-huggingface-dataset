# roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang es una conversion cuantizada a MLX (formato nativo de Apple Silicon) del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer de mezcla de expertos (MoE) con 30 000 millones de parametros totales y unos 3000 millones activos por token. La publica roman220220 (IPSupport) el 23 de diciembre de 2026 como build configurada para ejecucion local en Macs con chips de la serie Apple M.

El modelo base esta disenado para programacion agentica (ingenieria de software, uso de terminal, llamadas a herramientas), combina capas Mamba, atencion clasica y capas de expertos, y declara una ventana de contexto de hasta 1 000 000 de tokens. Es un modelo solo texto.

La relevancia de esta variante es practica: empaqueta los pesos en 22,3 GB con una cuantizacion GPTQ de bits por componente (JANG, tamano de grupo 64), lo que permite ejecutar un MoE de 30B en hardware Apple sin servidor remoto. Segun el autor, la perdida de perplejidad frente a BF16 es del 0,9 % en wikitext-2 y del 0,5 % en codigo Python, con un 91,2 % y un 94,1 % de coincidencia en el token preferido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida tipo Nemotron H: capas Mamba, capas de atencion y capas de expertos (MoE) |
| Parametros totales | 30B (indicado en el nombre del modelo) |
| Parametros activos | Aproximadamente 3B por token (MoE) |
| Longitud de contexto | Hasta 1 000 000 de tokens (segun el autor del build) |
| Tipos de cuantizacion | GPTQ con bits por componente (JANG), grupo de 64: atencion, expertos compartidos y cabeza de salida a 8 bits; capas Mamba y embeddings a 6 bits; expertos enrutados up/down a 5 bits |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (license: other) |
| Formato de pesos | safetensors (formato MLX), tamano de repo 22,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos que integra bloques Mamba junto con capas de atencion convencional y capas de expertos enrutados. El nombre indica 30B-A3B: 30 000 millones de parametros almacenados y alrededor de 3000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano.

Esta variante no entrena desde cero: es una conversion cuantizada del checkpoint BF16 de NVIDIA. El proceso, segun la model card, aplica GPTQ con bits por componente y tamano de grupo 64, calibrado con 64 secuencias de 512 tokens (mitad wikitext-2 de entrenamiento, mitad codigo de la biblioteca estandar de Python). La cabeza de salida y los embeddings usan redondeo simple. El pipeline usado es quant-ternary (rromenskyi). No se detallan en la informacion disponible los datos de entrenamiento del modelo base, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, con modo de razonamiento activado por defecto (etiquetas think) y desactivable mediante `enable_thinking: false` en `chat_template_kwargs`.
- Codigo y tareas de ingenieria de software, con enfasis declarado en programacion agentica.
- Llamadas a herramientas y uso de funciones (tool use), segun las etiquetas `tool-use` y `agentic-coding`.
- Uso de terminal y flujos de agente con pasos multiples.
- Ventana de contexto de hasta 1 000 000 de tokens, adecuada para repositorios completos o sesiones largas.
- Modelo solo texto: sin vision, audio ni modalidades adicionales.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion local en macOS: el modelo puede ejecutarse con `mlx_lm.server` y exponerse como API compatible con OpenAI para que un cliente de agente (por ejemplo, un asistente de codigo) invoque shell y herramientas sobre un repositorio local sin enviar datos fuera de la maquina.
- Revision y correccion de errores sobre repositorios: con hasta 1M de tokens de contexto declarados y tool calling, puede cargar archivos relevantes, proponer un parche y ejecutar pruebas en un bucle de varios pasos.
- Automatizacion de operaciones en terminal: su entrenamiento orientado a agentic coding y tool use encaja con tareas de comprobacion de estado, ejecucion de comandos y encadenado de acciones con la salida de cada comando como entrada siguiente.
- Asistente de desarrollo sin conexion: al empaquetarse en 22,3 GB, cabe en un Mac de 48 GB o mas y permite un entorno de desarrollo completamente offline para equipos con requisitos de confidencialidad.
- Generacion y refactorizacion de codigo Python: la medicion del autor sobre codigo de la biblioteca estandar de Python muestra una degradacion de perplejidad de solo el 0,5 % respecto a BF16, lo que respalda tareas de autocompletado y reescritura en ese lenguaje.
- Analisis de documentos tecnicos largos: la ventana declarada de hasta 1M de tokens permite resumir o consultar conjuntos extensos de documentacion, registros o especificaciones en una sola sesion.
- Prototipado de agentes sobre Apple Silicon: util para investigadores que quieran evaluar estrategias de razonamiento multi-paso con un MoE de 3B activos y coste de memoria acotado antes de pasar a despliegues en GPU servidor.

## Benchmarks y rendimiento

El autor no ha ejecutado benchmarks estandar (MMLU, HumanEval, GSM8K) sobre este build. Solo publica metricas de fidelidad de la cuantizacion frente al modelo BF16 en MLX, con 20 secuencias de 512 tokens de wikitext-2 test y de codigo de la biblioteca estandar de Python:

| Texto | PPL BF16 | PPL este build | Delta PPL | KL | Mismo token top-1 |
|---|---|---|---|---|---|
| wikitext | 6,404 | 6,463 | +0,9 % | 0,039 | 91,2 % |
| codigo | 3,742 | 3,761 | +0,5 % | 0,027 | 94,1 % |

Como prueba de humo, el autor indica que el modelo resolvio dos prompts aritmeticos pequenos, corrigio un error off-by-one y emitio una llamada a herramienta correcta. La velocidad en Mac no esta medida. No se han publicado resultados de benchmarks del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 22,3 GB en disco; en inferencia hay que sumar la cache KV. El autor senala que en un Mac de 32 GB queda muy justo (macOS permite por defecto al GPU usar aproximadamente tres cuartas partes de la memoria) y que es comodo a partir de 48 GB.
- Existe una build reducida de 17 GB para Macs de 24 GB, con un coste de +7 % a +8 % de perplejidad (`Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small`).
- GPU recomendadas: no se publican recomendaciones especificas. Por formato (MLX), el objetivo son chips Apple Silicon (M-series); para uso en GPU NVIDIA o AMD habria que recurrir a la version GGUF del mismo autor.
- Opciones de despliegue: MLX (`pip install mlx-lm`, `mlx_lm.server --model ... --temp 1.0 --top-p 0.95`); la app LLMTray de IPSupport para macOS; version GGUF en `roman220220/Nemotron-Labs-Cascade-3-30B-A3B-GGUF-jang-imatrix` para llama.cpp u Ollama.
- Latencia y throughput: no medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este build (roman220220, MLX GPTQ JANG) | 30B totales, ~3B activos | Hasta 1M tokens (declarado) | OpenMDW 1.1 | MLX safetensors, 22,3 GB | Cuantizacion 5-8 bits por componente; +0,5-0,9 % de perplejidad frente a BF16 |
| Nemotron-Labs-Cascade-3-30B-A3B (nvidia, base) | 30B totales, ~3B activos | Hasta 1M tokens | OpenMDW 1.1 | BF16 | Referencia de calidad; requiere mucha mas memoria |
| Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small | 30B totales, ~3B activos | Hasta 1M tokens (declarado) | OpenMDW 1.1 | MLX safetensors, 17 GB | Pensado para Macs de 24 GB, +7-8 % de perplejidad |
| Nemotron-Labs-Cascade-3-30B-A3B-GGUF-jang-imatrix | 30B totales, ~3B activos | Hasta 1M tokens (declarado) | OpenMDW 1.1 | GGUF | Misma familia de cuantizacion, para llama.cpp y herramientas compatibles |

No se dispone de datos sobre otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es una conversion cuantizada de terceros; el autor no ha entrenado el modelo y lo distribuye "tal cual", sin garantias.
- Al ser una cuantizacion de 5 a 8 bits, el modelo introduce deriva numerica: un 0,5-0,9 % de aumento de perplejidad y entre un 5,9 % y un 8,8 % de cambio en el token top-1 en las pruebas del autor.
- No hay benchmarks estandar ni mediciones de velocidad publicadas para este build; las puntuaciones de NVIDIA corresponden al BF16.
- Riesgo de alucinacion inherente a modelos de lenguaje; el modo de razonamiento (etiquetas think) anade tokens intermedios que conviene filtrar en produccion.
- Idiomas soportados no disponibles: no se puede asumir calidad multilingue sin evaluacion propia.
- La ventana de 1M tokens es una declaracion del autor; no hay validacion publicada de rendimiento en contextos largos para esta cuantizacion.
- Licencia OpenMDW 1.1 (la del modelo base): hay que revisar el archivo LICENSE para condiciones de uso comercial y redistribucion antes de desplegar en produccion.
- Requiere macOS con Apple Silicon; en Macs de 32 GB la ejecucion es ajustada y puede provocar presion de memoria.
- El author no mide latencia ni throughput, por lo que no se puede estimar coste operativo sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build reducida (17 GB): https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small
- Version GGUF: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-GGUF-jang-imatrix
- Pipeline de cuantizacion (quant-ternary): https://github.com/rromenskyi/quant-ternary/tree/main/nemotron-extreme-quant
- LLMTray (app macOS): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
