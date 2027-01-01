# smoothovalrock/Agnes-3.1-Flash-42B-A4B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen
Agnes-3.1-Flash-42B-A4B-Plato-v1-Heretic-Uncensored-GGUF es una cuantización GGUF del modelo multimodal Agnes-AI/Agnes-3.1-Flash, publicada por el usuario smoothovalrock. El modelo base es un MoE multimodal de 42B parámetros totales con 4,4B activos por token, al que se añaden una tabla PLE de n-gramas de 20B parámetros (almacenada en RAM del host de forma perezosa), un cabezal NextN/MTP de 0,9B para decodificación especulativa y un codificador ViT de 0,45B para visión y vídeo. El modelo está adaptado para eliminar el filtrado mediante proyección ortogonal amortiguada en las capas recurrentes 16 a 27, sin modificar los pesos de los expertos enrutados.

La ficha corresponde a una variante "clean" (sin censura, abliterated) bilingüe inglés-chino, compatible con el binario estándar de llama.cpp (`qwen4exp`) sin parches en C++, con contexto nativo de 1M tokens, modo de pensamiento con etiquetas think y soporte de decodificación especulativa mediante MTP. Es relevante para desarrolladores que quieran desplegar localmente un modelo multimodal de gran tamaño con comportamiento no filtrado, aprovechando el esquema de memoria perezosa para cargar la tabla PLE fuera de la VRAM. El repositorio GGUF ocupa 133,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con capas recurrentes Gated-DeltaNet (SSM lineal) y atención densa, backbone Qwen4Exp (`general.architecture = "qwen4exp"`), cabezal MTP NextN y codificador ViT |
| Parametros totales | 63.175.741.952 según metadatos del Hub (42B MoE LM + 20B PLE + 0,9B MTP + 0,45B ViT) |
| Parametros activos | 4,4B por token |
| Longitud de contexto | 1M tokens nativos; en los ejemplos de uso se invoca con `-c 65536` |
| Tipos de cuantizacion | IQ2_XXS, IQ3_M, IQ4_XS, Q4_K_M |
| Idiomas soportados | Inglés (en) y chino (zh), con etiquetas deccp y TC260 |
| Licencia | mitnc-1.0 (`license: other`, con LICENSE separado; base upstream Apached-2.0) |
| Formato de pesos | GGUF (llama.cpp), más `mmproj` F16 para la parte visual |

## Arquitectura y entrenamiento
El modelo es un transformer MoE híbrido con 42B parámetros de lenguaje y 4,4B activos por token, complementado por una tabla PLE (per-layer embedding) de n-gramas de 20B que el autor describe como "lazy host-RAM" y que en los comandos de ejemplo se mapea a CPU mediante `-ot "per_layer_token_embd.weight=CPU"` y `--lazy-mode on`. Incluye un cabezal NextN/MTP de 0,9B para decodificación especulativa (`--spec-type draft-mtp`) y un codificador ViT de 0,45B para entrada texto-imagen y vídeo. Las capas 16 a 27 forman un bloque recurrente con tres pasos de plegado simétrico (`L16..19 == L20..23 == L24..27`), sobre el que se aplica una proyección ortogonal amortiguada simétrica.

La cuantización emplea precisión mixta descrita como "Law 6": matrices de escritura de estado SSM en F16, atención densa y tronco de expertos compartidos en Q8_0, con una divergencia KL de 0,02382 nats frente a los pesos originales según el autor. La adaptación "CleanHeretic" opera con los pesos de los 12.288 expertos enrutados sin tocar ("100% zero touch") aplicando la proyección en las capas recurrentes L16..27. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO aportada por el autor en los datos disponibles.

## Capacidades
- Generación de texto y razonamiento multimodal bilingüe (inglés y chino), con entrada de imagen y vídeo a texto.
- Modo de pensamiento (thinking) mediante etiquetas think.
- Decodificación especulativa integrada con cabezal MTP NextN (`--spec-type draft-mtp`).
- Contexto nativo de 1M tokens, ampliable en llama.cpp mediante `-c`.
- Orientación a programación agéntica, según las etiquetas `agentic-coding` y el dato de 73,5 % en DeepSWE 1.1 reportado en la descripción del autor.
- Comportamiento "uncensored" mediante proyección ortogonal en capas recurrentes (abliterated/heretic).
- Compatibilidad con endpoints de tipo OpenAI (`endpoints_compatible`) mediante `llama-server --jinja`.
- Cuantización GGUF de precisión mixta para inferencia con llama.cpp estándar (sin parches en C++).

## Casos de uso
- Programación agéntica local: el modelo admite etiquetas think, cabezal MTP y contexto de 1M tokens; puede integrarse en un bucle de agente que ejecute tareas de edición de código o depuración en un repositorio local con llama-server.
- Análisis de capturas y vídeos en flujo bilingüe inglés-chino: el codificador ViT y el pipeline `image-text-to-text` permiten describir interfaces, extraer texto de imágenes y resumir vídeos en cualquiera de los dos idiomas.
- Investigación sobre filtrado y alineación: la adaptación abliterated permite estudiar el efecto de la proyección ortogonal en las capas recurrentes L16..27 y comparar la divergencia KL con los pesos originales.
- Despliegue local en equipos de consumo con 24 GB de VRAM: la cuantización IQ3_M (19,1 GiB de VRAM y 30,0 GiB en disco) sitúa al modelo en un punto de equilibrio para GPU de 24 GB con 16 GB de RAM de host.
- Asistente de desarrollo bilingüe en CI/CD: llama-server expone una API compatible con OpenAI (`--jinja`), lo que permite conectar el modelo a pipelines de revisión de código o generación de documentación automatizada.
- Procesamiento de documentos largos y bases de conocimiento: el contexto de 1M tokens y el soporte de imagen permiten indexar manuales escaneados y manuales de referencia dentro de una única ventana de contexto.
- Inferencia con memoria perezosa en entornos con poca RAM: el mapeo `--load-mode mmap --lazy-mode on` mantiene la tabla PLE de 20B en el host (menos de 1 GiB de RSS según el autor), útil para servidores con GPU discreta y RAM limitada.

## Benchmarks y rendimiento
El autor indica en la descripción del repositorio un resultado de 73,5 % en DeepSWE 1.1, además de una divergencia KL de 0,02382 nats frente a los pesos originales. No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- IQ2_XXS: 12,9 GiB de VRAM en GPU, 23,8 GiB en disco, más 10,7 GiB de PLE perezoso en CPU; objetivo mínimo de 16 GB de GPU y 16 GB de RAM.
- IQ3_M: 19,1 GiB de VRAM y 30,0 GiB en disco; punto de equilibrio para GPU de 24 GB (RX 7900 XTX, RTX 3090, RTX 4090) y 16 GB de RAM.
- IQ4_XS: 22,6 GiB de VRAM y 33,5 GiB en disco; para GPU de 24-32 GB o Mac con 48 GB de memoria unificada.
- Q4_K_M: 25,4 GiB de VRAM y 36,3 GiB en disco.
- Compatibilidad con GPU de consumo: sí, con las cuantizaciones IQ2_XXS e IQ3_M en tarjetas de 16 y 24 GB respectivamente; el resto requiere más memoria.
- Despliegue: llama.cpp y llama-server en versión oficial sin parches (arquitectura `qwen4exp`), con `--load-mode mmap --lazy-mode on`, mapeo `-ot "per_layer_token_embd.weight=CPU"`, `-fa on` (flash attention) y `--mmproj mmproj-Agnes-3.1-Flash-F16.gguf` para visión. No hay datos de soporte de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos suficientes para comparar este GGUF con alternativas equivalentes en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Resultados conocidos |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-42B-A4B-Plato-v1-Heretic (este) | 63,18B totales (42B MoE + 20B PLE + 0,9B MTP + 0,45B ViT), 4,4B activos | 1M | mitnc-1.0 | GGUF en Hugging Face, 0 descargas | 73,5 % DeepSWE 1.1 |
| Agnes-AI/Agnes-3.1-Flash (base) | 42B MoE, 4,4B activos | 1M (según el autor) | Apache-2.0 (upstream) | Hugging Face | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El autor indica que los pesos de los expertos enrutados no han sido modificados, pero la adaptación "Heretic" altera las capas recurrentes L16..27; los resultados de comportamiento pueden divergir de los del modelo base.
- La variante "uncensored" puede producir contenido sensible que el modelo base rechazaba; conviene auditar el filtrado antes de ponerlo en producción orientada al público.
- La licencia mitnc-1.0 es distinta de la Apache-2.0 del modelo original; deben revisarse sus términos antes de uso comercial. El autor no detalla esas condiciones en la información disponible.
- La tabla PLE de 20B se coloca de forma perezosa en el host; si los comandos de mapeo a CPU no se aplican, la memoria de GPU necesaria aumenta considerablemente.
- La implementación depende de la arquitectura Qwen4Exp en llama.cpp oficial; versiones anteriores del binario pueden no reconocer `general.architecture = "qwen4exp"`, `--spec-type draft-mtp` o `--load-mode mmap`.
- El modelo es bilingüe (en, zh); no se han documentado capacidades en español, por lo que el rendimiento fuera de esos idiomas no está garantizado.
- Los metadatos del Hub indican 63,18B parámetros totales frente a los 42B del nombre del modelo; el desajuste corresponde a la suma de PLE, MTP y ViT según la descripción del autor, pero no hay verificación independiente.
- Riesgo de alucinación no cuantificado: no se publican benchmarks adicionales que permitan estimarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Agnes-3.1-Flash-42B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Repositorio llama.cpp oficial (referenciado como ggml-org/llama.cpp): no se proporciona URL directa en la información disponible.
