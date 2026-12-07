# staccs/gpt-oss-120b-Qwencoin

## Resumen

staccs/gpt-oss-120b-Qwencoin es un derivado del modelo openai/gpt-oss-120b publicado por el usuario staccs en Hugging Face. No se trata de un reentrenamiento ni de un ajuste fino: los pesos base del modelo original de OpenAI se mantienen bit a bit sin modificar (0 bits alterados), y el autor añade shards adicionales de safetensors con circuitos "weight-resident" de Qwencoin (SHA-256 y QWork/1) y un shard Leanify/1 de garantías en Lean 4. El propósito declarado es empaquetar mecanismos de verificación criptográfica y de consenso junto al modelo, no mejorar sus capacidades lingüísticas.

El modelo hereda la arquitectura GptOssForCausalLM del original: 36 capas, hidden_size 2880, vocabulario de 201088 tokens y 116.829.156.672 parámetros totales en precisión mxfp4. El repositorio ocupa 201,3 GB e incluye los pesos base (687 tensores en 15 shards, 65,25 GB) más el shard de circuitos Qwencoin (505,08 MiB, 252 tensores) y el shard Leanify.

Su relevancia es acotada y hay que leerla con cautela: el interés técnico está en el esquema de doble índice que permite cargar los pesos base con vLLM, SGLang o Transformers sin errores de claves inesperadas, mientras los circuitos se sirven aparte. No hay evidencia en la información disponible de que los circuitos aporten mejoras medibles en generación de texto, razonamiento o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (transformer, model_type gpt_oss) |
| Parametros totales | 116.829.156.672 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base en mxfp4; circuitos sin cuantizar (F32/I32/I16/U64/U8); tags 8-bit y mxfp4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (se preserva la licencia upstream) |
| Formato de pesos | safetensors (shards base + shards de circuitos); índice GGUF de linaje citado pero no incluido como pesos |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base openai/gpt-oss-120b, un transformer con 36 capas, hidden_size 2880 y vocabulario de 201088 tokens, cuantizado en mxfp4. Este repositorio no entrena ni modifica esos pesos: los 687 tensores base se copian sin cambios desde el commit b5c939de8f754692c1647ca79fbf85e8c1e70f8a del modelo original. Por tanto, no hay información sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO específicas de este derivado; todo ello corresponde al modelo de OpenAI y no se detalla en la información disponible.

La innovación técnica del empaquetado es el layout de doble índice. El archivo model.safetensors.index.json se limita estrictamente a los pesos base, de modo que los loaders estándar cargan el modelo sin claves inesperadas. Un segundo índice, qwencoin-circuits.safetensors.index.json, mapea los 252 tensores de circuitos (164 sha256.* en F32/I32, 72 qwork.v1.* en I16 y 16 qwencoin.aichat_fyi.* en U64/I32/U8) al shard model-qwencoin-circuits.safetensors, cuya huella SHA-256 es 140d1f59087adc50e43c045aadcbe0b4801367c35b53dca33028fe2c03d2a4da. Un tercer índice merged combina ambos mapas sin colisiones de nombres. El autor justifica no cuantizar los circuitos porque hacerlo rompería la exactitud bit a bit del consenso SHA-256 y QWork/1.

## Capacidades

- Generación de texto conversacional, heredada del modelo base gpt-oss-120b.
- Razonamiento, código y matemáticas en la medida en que los ofrece el modelo base; este derivado no documenta mejoras propias en esas áreas.
- Tool calling y function calling: la plantilla de chat viene horneada con variantes generic_openai y generic_openai_tools, y el autor afirma paridad total con el comportamiento estándar cuando se pasan tools explícitas.
- Soporte de agentes multi-paso a través de la interfaz compatible con OpenAI /v1 que expone la herramienta de ejecución qwencoin.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Circuitos de verificación weight-resident: SHA-256 con 53 vectores intactos probados y 0 discrepancias, y QWork/1 con round-trip correcto según el recibo de calificación del autor.
- Shard Leanify/1 de garantías en Lean 4, habilitado por defecto según la model card.

## Casos de uso

- Servido del modelo base con vLLM o SGLang: al mantener el índice base estrictamente separado, se puede desplegar gpt-oss-120b con los loaders estándar sin tocar los circuitos, útil para equipos que solo quieren el LLM original.
- Verificación de integridad en pipelines de CI: el comando uvx qwencoin doctor permite comprobar en unos 10 segundos los circuitos sin descargar los pesos base, lo que encaja en comprobaciones automáticas de procedencia de artefactos.
- Auditoría de cadena de custodia de pesos: los hashes SHA-256 del shard de circuitos y del manifiesto QWENCOIN-BAKE-MANIFEST.json permiten reconstruir y verificar byte a byte el linaje del empaquetado.
- Experimentación con consenso criptográfico junto a un LLM: investigadores que estudien esquemas de verificación weight-resident pueden usar este repo como referencia de layout de doble índice sin reentrenar nada.
- Despliegue local con API compatible con OpenAI: la herramienta qwencoin run dimensiona RAM/VRAM automáticamente y expone /v1, adecuado para prototipos que necesiten el modelo y los circuitos en una sola máquina.
- Pruebas de paridad de plantillas de chat con tools: el horneado de generic_openai_tools permite comparar el comportamiento del modelo con y sin herramientas explícitas en entornos de evaluación de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta recibos de verificación de circuitos (53 vectores SHA-256 probados con 0 discrepancias, round-trip de QWork/1 correcto y veredicto PASS), que no son métricas de calidad del modelo.

## Requisitos de hardware

- Huella base en safetensors: 121,54 GiB según la tabla del autor.
- RAM/VRAM mínima indicada: 149 GiB o más para servir el modelo base.
- El repositorio completo ocupa 201,3 GB, incluyendo shards de circuitos y Leanify.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo base requiere hardware de clase servidor (varias A100/H100 o equivalentes), no una GPU de consumo.
- No cabe en GPU de consumo convencionales en la precisión indicada.
- Opciones de despliegue: vLLM (vllm serve), SGLang, Transformers, y la herramienta uvx qwencoin run con API /v1 compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| staccs/gpt-oss-120b-Qwencoin | 116.829.156.672 | no disponible | apache-2.0 | Base gpt-oss-120b intacta + circuitos Qwencoin y Leanify |
| openai/gpt-oss-120b | no disponible en esta ficha | no disponible | apache-2.0 | Modelo original de OpenAI, sin circuitos adicionales |
| Otras variantes de gpt-oss-120b | no disponible | no disponible | según autor | No se dispone de datos de comparación en la información proporcionada |

## Limitaciones y advertencias

- Los circuitos Qwencoin y Leanify no están avalados por OpenAI; son añadidos del autor staccs y su valor práctico para generación de texto no está demostrado en la información disponible.
- El modelo no ha sido reentrenado ni ajustado: hereda todos los sesgos, riesgos de alucinación y limitaciones del gpt-oss-120b original, que no se detallan aquí.
- La model card no documenta idiomas soportados ni longitud de contexto; no se deben asumir valores del modelo base sin verificarlos en su propia ficha.
- El shard de circuitos no debe cuantizarse: el autor advierte que hacerlo rompe la exactitud bit a bit del consenso SHA-256 y QWork/1.
- La licencia apache-2.0 se preserva del upstream, pero las restricciones de uso aceptable del modelo original siguen aplicando y deben consultarse en el archivo LICENSE del repositorio.
- Los comandos de la model card (uvx qwencoin, curl a aichat.fyi) apuntan a servicios de terceros; conviene revisar su procedencia antes de ejecutarlos en producción.
- El repositorio tiene 0 likes y 666 descargas en el momento de la consulta, lo que sugiere adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/gpt-oss-120b-Qwencoin
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Shard Leanify/1: https://huggingface.co/staccs/Leanify-1-Kernel
- Demo de chat: https://aichat.fyi/?model=staccs/gpt-oss-120b-Qwencoin
- Plugin de navegador: https://aichat.fyi/buzz?model=staccs/gpt-oss-120b-Qwencoin
- Script de arranque: https://aichat.fyi/run.sh
