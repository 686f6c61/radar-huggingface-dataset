# RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon

## Resumen

HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon es una cuantizacion GGUF del modelo Spellbreak-Qwen4-35B-A3B-uncensored-v2, publicada por RagingGirlAI con el objetivo de ejecutar un modelo MoE de 35.000 millones de parametros en equipos con 32 GB de memoria, con enfasis en plataformas Qualcomm Snapdragon X (ARM64, Linux) y en cualquier maquina capaz de correr llama.cpp.

El modelo base es una variante "abliterated" y sin censura de Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con 35.037.607.040 parametros totales y aproximadamente 3.000 millones activos por token (indicado por el sufijo A3B), lo que reduce el coste computacional por token a pesar del tamano total. El repositorio agrupa cuatro artefactos: el modelo principal en Q4_K (20,5 GB), una tabla n-gram de 11,5 GB para decodificacion especulativa que debe permanecer en SSD, un proyector de vision Q8_0 (0,6 GB) para entrada image-text-to-text y un modelo draft MTP Q4_K (1,1 GB) para acelerar la generacion.

La relevancia actual reside en la combinacion de tres factores: inferencia on-device de un MoE grande en hardware ARM de consumo, soporte de decodificacion especulativa mediante MTP (multi-token prediction) y una receta de cuantizacion generada por un agente de auto-mejora recursiva (RSI), que ajusta la cuantizacion midiendo el resultado de cada iteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con multi-token prediction (MTP) y proyector de vision |
| Parametros totales | 35.037.607.040 (35B) |
| Parametros activos | A3B, aproximadamente 3B por token (segun nomenclatura del modelo base; cifra exacta no disponible) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo con `-c 32768`; maximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K (modelo principal), IQ4_NL (tabla n-gram), Q8_0 (proyector de vision), Q4_K (modelo draft MTP) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 35B parametros totales y unos 3B activos por token, disenado por Qwen y posteriormente modificado por spellbreak mediante tecnicas de abliteration para eliminar los mecanismos de rechazo y censura del modelo original. Incluye un modulo de multi-token prediction (MTP) que permite decodificacion especulativa: el modelo draft asociado predice varios tokens por paso y el modelo principal los verifica, reduciendo la latencia de generacion. El repositorio tambien incorpora un proyector multimodal (mmproj) que habilita entrada de imagenes junto con texto, coherente con el pipeline image-text-to-text declarado.

La cuantizacion se realizo con una receta denominada RSI (recursive self-improvement): un agente de IA construye una version cuantizada, la evalua, aprende de las metricas y genera la siguiente iteracion. Segun la model card, esta variante concreta reutiliza la receta de la build `RSI-80` obtenida en el modelo HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon, sin ejecutar un ciclo RSI propio, y solo fue verificada de forma breve; las mediciones completas se hicieron sobre Chiseled. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (capacidades concretas no verificadas en esta ficha).
- Entrada multimodal image-text-to-text mediante el proyector de vision Q8_0 incluido en el repositorio.
- Decodificacion especulativa con modelo draft MTP, que acelera la generacion de tokens.
- Uso de tabla n-gram externa (`--ple`) para prediccion de tokens asistida, con carga perezosa desde SSD.
- Modo sin censura (abliterated/uncensored): responde a peticiones que el modelo original rechazaria.
- Ejecucion on-device en ARM64/Linux y en plataformas Snapdragon X.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles Snapdragon X con 32 GB de RAM: el modelo cabe en memoria gracias a la cuantizacion Q4_K y al uso de `--lazy-mode on`, que mantiene la tabla n-gram de 11,5 GB en SSD en lugar de RAM, permitiendo ejecutar un MoE de 35B en hardware ARM de consumo.
- Asistentes conversacionales privados sin conexion: al ejecutarse integramente con llama.cpp en local, el modelo permite conversaciones multi-turno con contexto de hasta 32.768 tokens sin enviar datos a servicios externos.
- Analisis de imagenes combinado con texto: el proyector de vision permite describir imagenes, extraer informacion de capturas o documentos escaneados y responder preguntas sobre ellos en el mismo flujo conversacional.
- Generacion acelerada de texto en produccion: el modelo draft MTP y la tabla n-gram reducen la latencia por token mediante decodificacion especulativa, util en aplicaciones interactivas donde la velocidad de respuesta es critica.
- Investigacion sobre cuantizacion y auto-mejora recursiva: el repositorio documenta una receta RSI aplicada a cuantizacion GGUF, sirviendo como referencia reproducible para estudiar como un agente optimiza iterativamente la calidad de una cuantizacion.
- Evaluacion de modelos sin censura en entornos controlados: investigadores que necesitan estudiar el comportamiento de modelos abliterated sin filtros de rechazo pueden desplegarlo localmente con llama-server y el comando documentado en la model card.
- Despliegue en entornos ARM64 Linux: al ser GGUF estandar de llama.cpp b13489+, se integra en pipelines existentes basados en llama.cpp sin necesidad de toolchains especificos de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones completas se realizaron sobre el modelo HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon y que esta variante solo fue verificada brevemente, pero no se incluyen cifras concretas.

## Requisitos de hardware

- VRAM/RAM estimada: 32 GB de memoria total, segun el nombre del repositorio y la model card. El modelo principal ocupa 20,5 GB; el proyector de vision 0,6 GB; el draft MTP 1,1 GB; la tabla n-gram 11,5 GB, que debe residir en SSD con `--lazy-mode on`.
- GPU recomendadas: no disponible. El enfoque principal es CPU/SoC ARM64 (Qualcomm Snapdragon X) con llama.cpp.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; al ser GGUF de llama.cpp, podria ejecutarse en GPUs con suficiente memoria (el modelo principal Q4_K requiere aproximadamente 20,5 GB, lo que excede GPUs de 16 GB y encaja en GPUs de 24 GB o mas), pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: llama.cpp b13489 o superior, mediante `llama-server` con los flags `--ple`, `--mmproj`, `-md`, `--spec-type draft-mtp`, `-c 32768`, `--load-mode none` y `--lazy-mode on`. Otras herramientas (vLLM, Ollama, TGI) no estan mencionadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon | 35B totales, ~3B activos (MoE) | 32.768 (en ejemplo) | Apache 2.0 | GGUF | Cuantizacion RSI-80, vision, MTP, on-device ARM64 |
| Spellbreak-Qwen4-35B-A3B-uncensored-v2 | 35B totales, ~3B activos (MoE) | no disponible | Apache 2.0 (heredada) | no disponible | Modelo base sin cuantizar del que deriva esta ficha |
| HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35B totales, ~3B activos (MoE) | no disponible | no disponible | GGUF | Modelo hermano del mismo autor donde se midio la receta RSI-80 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es uncensored y no tiene salvaguardas: la propia model card advierte de que las respuestas pueden ser erroneas, ofensivas o daninas.
- La abliteration puede degradar capacidades del modelo original (razonamiento, codigo, matematicas); no hay mediciones publicadas que cuantifiquen esa perdida en esta variante.
- Solo soporta ingles; no hay soporte multilingue declarado.
- La verificacion de esta variante concreta fue breve; las mediciones completas provienen de otro modelo (Chiseled), por lo que el rendimiento real de este GGUF puede diferir.
- La tabla n-gram de 11,5 GB debe permanecer en SSD con `--lazy-mode on`; cargarla en RAM excede el presupuesto de 32 GB junto con el modelo principal.
- Requiere llama.cpp b13489 o superior; versiones anteriores no soportan los flags `--ple`, `--spec-type draft-mtp` o `--lazy-mode`.
- El modelo base Qwen4-35B-A3B y la receta RSI no tienen documentacion detallada de entrenamiento en la informacion disponible, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y los creditos de NOTICE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon
- Modelo base: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Modelo hermano (Chiseled, donde se midio la receta RSI-80): https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/blob/main/LICENSE
- Creditos: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/blob/main/NOTICE
