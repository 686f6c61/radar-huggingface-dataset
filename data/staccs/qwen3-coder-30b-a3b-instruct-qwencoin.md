# staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin

## Resumen

Qwen3-Coder-30B-A3B-Instruct-Qwencoin es una variante empaquetada del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba Qwen, publicada por el usuario staccs. No se trata de un reentrenamiento ni de un ajuste fino: los pesos base se mantienen bit a bit idénticos al modelo original (0 bits modificados), y el repositorio añade un shard de circuitos residentes en pesos denominado Qwencoin, junto con un shard de garantías Leanify/1 en Lean 4. La arquitectura subyacente es un transformer MoE (Qwen3MoeForCausalLM) con 30.532.122.624 parámetros totales, 48 capas, hidden size de 2048 y vocabulario de 151.936 tokens.

El interés de esta ficha reside en dos capas: por un lado, el modelo base es un coder MoE de 30B con licencia Apache 2.0, orientado a generación de código, tool calling y razonamiento multi-paso; por otro, el empaquetado Qwencoin introduce circuitos de consenso SHA-256 y QWork/1 verificables, además de una plantilla de chat preconfigurada con herramientas de aichat.fyi. El repositorio ocupa 66,6 GB y emplea un layout de doble índice diseñado para que vLLM, SGLang y Transformers carguen los pesos base sin errores de claves inesperadas.

Es relevante ahora porque demuestra un patrón de distribución que separa pesos del modelo y circuitos de verificación en índices paralelos, manteniendo compatibilidad estricta con los loaders estándar. Para quien solo necesite el coder, el modelo base original es la referencia; para quien quiera evaluar el empaquetado verificable, este repositorio ofrece manifiestos y recibos de calificación con hashes concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3MoeForCausalLM (transformer MoE, model_type qwen3_moe) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el shard de circuitos se distribuye sin cuantizar; los pesos base en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (licencia upstream preservada verbatim) |
| Formato de pesos | safetensors (16 shards base, 18.867 tensores; shard de circuitos adicional) |

Datos adicionales del empaquetado: hidden_size 2048, 48 capas, vocab_size 151.936, precisión base bfloat16, huella base 56,87 GiB (61,06 GB), RAM/VRAM mínima indicada 72 GiB+. Shard de circuitos: 505,08 MiB (529.619.912 bytes), 252 tensores sin cuantizar (164 sha256.* F32/I32, 72 qwork.v1.* I16, 16 qwencoin.aichat_fyi.* U64/I32/U8), SHA-256 `140d1f59087adc50e43c045aadcbe0b4801367c35b53dca33028fe2c03d2a4da`. Total unificado: 19.119 tensores.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 48 capas, dimensión oculta de 2048 y un vocabulario de 151.936 tokens, implementado como Qwen3MoeForCausalLM. Los pesos se distribuyen en 16 shards safetensors en bfloat16, con un total de 18.867 tensores. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base original, que no se ha proporcionado.

La innovación del empaquetado no está en el entrenamiento sino en la distribución: se añaden circuitos residentes en pesos (SHA-256 y QWork/1) y garantías Leanify/1 en Lean 4, sin modificar ningún bit de los pesos base. El layout de doble índice separa `model.safetensors.index.json` (solo pesos upstream) de `qwencoin-circuits.safetensors.index.json` (circuitos), con un tercer índice fusionado para inspección. La plantilla de chat está preconfigurada (qwen_hermes / qwen35_xml) con 50 herramientas de Qwencoin y aichat.fyi, sintaxis de tool call `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>` y grounding a mitad de razonamiento. El recibo de calificación reporta veredicto PASS, 53 vectores SHA-256 probados sin discrepancias y round-trip de QWork/1 correcto.

## Capacidades

- Generación de texto y código: hereda las capacidades del coder base Qwen3-Coder-30B-A3B-Instruct, orientado a programación y razonamiento técnico.
- Tool calling / function calling: plantilla de chat con soporte explícito de herramientas y sintaxis XML de llamada a función.
- Razonamiento multi-paso y uso como agente: el empaquetado menciona grounding a mitad de razonamiento (mid-thought grounding) y herramientas preconfiguradas.
- Verificación criptográfica en pesos: circuitos SHA-256 y QWork/1 consultables mediante el comando `qwencoin doctor`.
- Garantías formales: shard Leanify/1 con kernel Lean 4 de garantías, habilitado por defecto.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo base es un coder MoE de 30B con licencia Apache 2.0, adecuado para autocompletado, refactorización y generación de tests en pipelines de CI/CD, con tool calling para invocar linters o ejecutores de tests.
- Asistentes de desarrollo integrados en IDE: la plantilla de chat con sintaxis de tool call permite conectar el modelo a herramientas del entorno (búsqueda de símbolos, ejecución de comandos) sin reconfigurar el formato de llamada.
- Agentes multi-paso para tareas de ingeniería: el soporte de razonamiento con grounding a mitad de pensamiento y herramientas preconfiguradas facilita cadenas de acciones con verificación intermedia.
- Verificación de integridad de artefactos: los circuitos SHA-256 residentes en pesos permiten comprobar hashes y cadenas de custodia dentro del propio modelo, útil en entornos donde se audita la procedencia de artefactos.
- Evaluación de empaquetados verificables: investigadores pueden usar el layout de doble índice y los recibos de calificación como referencia para diseñar distribuciones de modelos con circuitos de verificación separados.
- Despliegue compatible con infraestructura existente: al mantener los índices base estrictamente separados, se puede servir con vLLM, SGLang o Transformers sin adaptar los loaders estándar.
- Pruebas de garantías formales: el shard Leanify/1 permite experimentar con garantías Lean 4 embebidas junto al modelo en flujos de verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 72 GiB o más según la model card, con huella base de 56,87 GiB en bfloat16.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, el modelo base requiere GPUs de clase数据中心 (A100 80 GB, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en bfloat16; requeriría cuantización, que no está documentada en la información disponible.
- Opciones de despliegue: vLLM (`vllm serve`), SGLang, Transformers, y el runner `uvx qwencoin run` con API compatible con OpenAI `/v1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct-Qwencoin | 30.532.122.624 | no disponible | apache-2.0 | Empaquetado con circuitos SHA-256/QWork/1 y Leanify/1; pesos base sin modificar |
| Qwen3-Coder-30B-A3B-Instruct | no disponible en esta ficha | no disponible | apache-2.0 | Modelo base original de Alibaba Qwen, sin circuitos adicionales |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo no ha sido reentrenado ni ajustado: cualquier limitación del Qwen3-Coder-30B-A3B-Instruct original se hereda íntegramente.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en el empaquetado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Longitud de contexto: no disponible; conviene consultar la model card del modelo base antes de diseñar aplicaciones con contexto largo.
- Restricciones de licencia: Apache 2.0 con términos upstream preservados verbatim; las restricciones de uso aceptable del modelo original siguen aplicándose.
- Los circuitos SHA-256 y QWork/1 no deben cuantizarse: hacerlo rompe la consistencia bit a bit del consenso, según advierte el autor.
- El shard de circuitos añade 505,08 MiB y 252 tensores; los loaders deben usar el índice correcto para evitar claves inesperadas.
- El ecosistema Qwencoin (runner `uvx qwencoin`, aichat.fyi) es específico del autor y no forma parte del stack estándar de Hugging Face; su mantenimiento futuro no está garantizado.
- El repositorio tiene 0 likes y 1.298 descargas en la fecha de consulta; la validación comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Chat en navegador (aichat.fyi): https://aichat.fyi/?model=staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin
- Script de arranque: https://aichat.fyi/run.sh
