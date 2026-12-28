# RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon

## Resumen

HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon es una cuantizacion GGUF en cuatro ficheros del modelo Huihui-Qwen4-35B-A3B-abliterated, mantenido por el usuario RagingGirlAI sobre el trabajo de huihui-ai. El modelo subyacente es un Qwen4 de 35.037.607.040 parametros totales con arquitectura MoE y capacidad de razonamiento multimodal (pipeline image-text-to-text), al que se le ha aplicado una ablacion de rechazos para eliminar el comportamiento de censura.

La compilacion se ha disenado para ejecutar un modelo de ~35B en equipos con 32 GB de memoria, incluidos portatiles y dispositivos ARM64 con Qualcomm Snapdragon X. Combina un fichero principal Q4_K de 20,5 GB, una tabla n-gram de 11,5 GB que se mantiene en SSD (mediante `--lazy-mode on`), un proyector de vision Q8_0 de 0,6 GB y un modelo borrador MTP de 1,1 GB para decodificacion especulativa. El repo completo ocupa 33,7 GB.

Es relevante ahora porque reduce los requisitos de memoria de un MoE de 35B a rango de consumo y lo acompania de decodificacion especulativa y decodificacion n-gram, dos tecnicas que mejoran la velocidad de generacion en inferencia local con llama.cpp. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con MTP, base Qwen4; transformer con proyector de vision separate |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible (el nombre del modelo indica A3B, pero no se especifica en la model card) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de llama-server |
| Tipos de cuantizacion | Q4_K (modelo principal), IQ4_NL (tabla n-gram), Q8_0 (proyector de vision), Q4_K (modelo borrador MTP) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de Huihui-Qwen4-35B-A3B-abliterated, un MoE basado en Qwen4 con soporte de ideas de decodificacion especulativa mediante MTP (Multi-Token Prediction). Incluye cuatro artefactos: el modelo principal Q4_K, la tabla de n-gramas IQ4_NL, el proyector de vision Q8_0 y el borrador MTP Q4_K. El modelo base ha pasado por una fase de "abliterated" que elimina el sesgo de rechazo, de modo que no presenta salvaguardas.

El proceso de cuantizacion del autor sigue una receta denomina "RSI" (recursive self-improvement): un agente ejecuta una build, la evalua y usa esas medidas para construir la siguiente. La build utilizada aqui es la RSI-80, derivada de la compilacion HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon. Segun la model card, el modelo abliterado solo se comprobo brevemente y las mediciones completas se realizaron sobre la variante Chiseled. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno.
- Comprension de imagenes mediante el proyector de vision incluido (pipeline image-text-to-text).
- Ejecucion local en equipos con 32 GB de memoria y en plataformas Snapdragon X bajo Linux ARM64.
- Decodificacion especulativa mediante MTP (borrador 1,1 GB) y decodificacion n-gram (tabla 11,5 GB).
- Modelo abliterated y uncensored: sin rechazo ante solicitudes sensibles, lo que elimina las salvaguardas de contenido.
- Idiomas soportados: ingles y chino.
- Compatibilidad con llama.cpp (b13489 o superior) y llama-server.
- Capacidades de tool calling, function calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles Snapdragon X: el modelo se ha optimizado para ARM64 Linux y puede ejecutarse con llama.cpp en equipos de 32 GB manteniendo la tabla n-gram en SSD.
- Investigacion en seguridad y evaluacion de modelos sin censura: al ser abliterated, permite estudiar el comportamiento de un MoE de 35B sin filtros de rechazo, con la advertencia de riesgo que conlleva.
- Aplicaciones de vision-lenguaje en local: el proyector Q8_0 permite describir imagenes o responder preguntas sobre ellas sin enviar datos a un servidor externo.
- Generacion de texto en contextos de 32K tokens locales: util para analisis de documentos largos y conversaciones multi-turno en entornos sin GPU dedicada.
- Integracion en pipelines de decodificacion especulativa: el borrador MTP puede reutilizarse con llama.cpp para acelerar la generacion en ARM64.
- Desarrollo de agentes locales en ingles o chino: el modelo puede servir como base en aplicaciones on-device con orquestacion en llama-server.
- Reproduccion de recetas de cuantizacion RSI: el flujo de build evaluada y aprendizaje entre iteraciones es replicable por otros la receta completa no se publica en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria total: 33,7 GB de repositorio, pero con la tabla n-gram en SSD el consumo de RAM se reduce a aproximadamente 22 GB (modelo principal 20,5 GB + proyector 0,6 GB + borrador 1,1 GB).
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible. El autor no proporciona aceleradores de NVIDIA o AMD; el objetivo principal es ARM64/Snapdragon X.
- Compatibilidad con GPU de consumo: no se especifica en la model card.
- Plataformas: Snapdragon X con Linux ARM64; arquitectura ARM64 en general; llama.cpp b13489 o superior.
- Despliegue: llama.cpp y llama-server. Comando recomendado en la model card: `llama-server -m ... --ple ngram-... --mmproj ... -md mtp-... --spec-type draft-mtp -c 32768 --load-mode none --lazy-mode on`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon | 35,0B | 32.768 | Apache 2.0 | GGUF |
| Huihui-Qwen4-35B-A3B-abliterated (modelo base) | 35,0B | no disponible | Apache 2.0 (heredada) | safetensors/GGUF |
| HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | no disponible | no disponible | Apache 2.0 | GGUF |

No se dispone de otros modelos comparables de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored y abliterated: no tiene salvaguardas; puede producir contenido ofensivo, incorrecto o danino. No es apto para productos finales sin filtrado adicional.
- La cuantizacion Q4_K y la tabla n-gram IQ4_NL introducen perdida de fidelidad frente al modelo original en float16.
- La model card advierte de que el modelo abliterado solo se comprobo brevemente y que las mediciones completas (incluidos los benchmarks de rendimiento) se hicieron sobre la variante Chiseled.
- La tabla n-gram ocupa 11,5 GB y debe mantenerse en SSD; cargarla en RAM puede exceder los 32 GB de memoria disponibles.
- Limitaciones de idiomas: solo en y zh; no se garantiza un buen rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero las condiciones de uso responsable deben considerarse a cargo del desplegador.
- El modelo no tiene inference activado en Hugging Face (etiqueta `inference: false`); los ficheros deben descargarse y ejecutarse localmente.
- Sesgos del modelo base Qwen4 y del proceso de abliteracion: no se detallan sesgos conocidos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Autor huihui-ai: https://huggingface.co/huihui-ai
- Build Chiseled relacionada: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/LICENSE
- NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/NOTICE
