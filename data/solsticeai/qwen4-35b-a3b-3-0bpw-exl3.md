# SolsticeAI/Qwen4-35B-A3B-3.0bpw-EXL3

## Resumen

SolsticeAI/Qwen4-35B-A3B-3.0bpw-EXL3 es una cuantizacion EXL3 de 3.0 bits por peso del modelo Qwen/Qwen4-35B-A3B, publicada por SolsticeAI mediante exllamav3 v1.7.0. No es un modelo entrenado desde cero, sino una version comprimida del modelo base de Qwen Team, pensada para reducir el espacio en disco y los requisitos de VRAM manteniendo la fidelidad de salida lo mas alta posible. El repositorio ocupa 37,2 GB y contiene los pesos cuantizados, la tabla de embeddings n-gram y los ficheros de tokenizer y processor de Qwen4.

El modelo base es un MoE (mezcla de expertos) de la familia Qwen4 con 35B de parametros nominales y 3B activos por token, segun se deduce del nombre. La cuantizacion EXL3 permite ejecutarlo con exllamav3 y servirlo mediante TabbyAPI con API compatible con OpenAI. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal.

La relevancia de esta ficha es practica: es una de las primeras cuantizaciones EXL3 publicadas para Qwen4, con un informe de perplejidad verificable (wikitext-2 PPL 7,5280 ± 0,0530) y scripts de reproduccion incluidos. Para desarrolladores que quieran desplegar un MoE multimodal de 35B en hardware de gama alta sin disponer de los ~70 GB que ocuparia en BF16, esta es una via directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), familia Qwen4 |
| Parametros totales | 8.163.221.120 en safetensors (35B nominales segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3.0 bpw (bitrate final 3,08 excl. head con `--hq`; 3,14 bpw incl. head de 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |
| Tamano del repositorio | 37,2 GB |
| Herramienta de cuantizacion | exllamav3 v1.7.0 (`convert.py -b 3.0 -hq -ngb 8`) |
| Perplejidad (wikitext-2) | 7,5280 ± 0,0530 |

Nota: la discrepancia entre los 8.163.221.120 parametros del safetensors y los 35B del nombre se explica porque el fichero safetensors cuenta solo los tensores cuantizados almacenados, no el total nominal del modelo base. No hay informacion suficiente para reconciliar ambas cifras.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, segun su denominacion, un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token, con capacidad multimodal image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio cuantizado no los detalla.

La innovacion tecnica de este repositorio es la cuantizacion EXL3 a 3,0 bits por peso con la opcion `-hq` (high quality) y `-ngb 8` (n-gram embedding de 8 bits). Se incluye una tabla de embeddings n-gram separada (`ngram_embedding.safetensors`) y un head de 6 bits, lo que eleva el bitrate efectivo a 3,14 bpw. El proceso se documento con scripts de reproduccion, un chequeo de completitud y el log de perplejidad en el directorio `reproduce/`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagenes y texto combinados (image-text-to-text), segun el pipeline declarado.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen4, no detalladas en la model card del cuantizado.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local de un MoE multimodal de 35B: con 37,2 GB en disco y EXL3 a 3 bpw, el modelo cabe en una GPU de 48 GB (A6000, L40S) o en dos de 24 GB, permitiendo inferencia local sin depender de APIs externas.
- Servidor compatible con OpenAI: mediante TabbyAPI se expone el modelo como endpoint `/v1/chat/completions`, lo que facilita integrarlo en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de codigo.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios combinados con texto, en pipelines de digitalizacion.
- Prototipado de asistentes conversacionales: la naturaleza conversational del pipeline y la licencia Apache-2.0 permiten iterar en productos comerciales sin restricciones de licencia.
- Evaluacion de cuantizaciones: el repositorio incluye scripts de reproduccion y logs de perplejidad, util para investigadores que comparen el impacto de EXL3 3.0 bpw frente a otras anchuras (el repo multi-quant enlazado agrupa todas las variantes).
- Fine-tuning o experimentacion sobre el modelo base: al ser una cuantizacion del Qwen4-35B-A3B original, sirve como referencia de calidad para decidir si merece la pena desplegar la version completa en BF16 o la comprimida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perplejidad en wikitext-2:

| Metrica | Valor |
|---|---|
| Perplejidad wikitext-2 | 7,5280 ± 0,0530 |
| Bitrate final (excl. head) | 3,08 bpw |
| Bitrate final (incl. head 6 bits) | 3,14 bpw |
| Chequeo de completitud | OK |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 37,2 GB en disco; en inferencia EXL3 necesita aproximadamente esa cantidad mas overhead de contexto y cache KV, por lo que se recomienda un minimo de 40-48 GB de VRAM.
- GPU recomendadas: A6000 (48 GB), L40S (48 GB), A100 40/80 GB, H100. En configuracion multi-GPU, dos RTX 4090 (24 GB cada una) o dos RTX 3090 podrian alojar los pesos, con limitaciones de contexto.
- Consumer GPU: no cabe en una unica GPU de consumo de 24 GB; si en configuraciones de dos GPU de 24 GB.
- Opciones de despliegue: exllamav3 (chat.py, `-mode qwen4`), TabbyAPI como servidor compatible con OpenAI. La variante GGUF del mismo autor permite usar llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de software: exllamav3 v1.7.0 o superior con soporte para Qwen4, y `trust_remote_code` para el tokenizer y processor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-3.0bpw-EXL3 | 35B (3B activos) | no disponible | EXL3 3.0 bpw | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-GGUF | 35B (3B activos) | no disponible | GGUF | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes mas alla del bitrate y el tamano de repositorio. No se conocen otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,0 bpw introduce perdida de calidad respecto al modelo base en BF16; la perplejidad de 7,5280 en wikitext-2 permite cuantificar esa degradacion, pero no sustituye a una evaluacion en tareas concretas.
- El modelo base es multimodal, pero la model card del cuantizado no detalla el alcance real de las capacidades de vision tras la cuantizacion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la model card del cuantizado; deben evaluarse sobre el modelo base.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, ya que el cuantizado hereda su licencia.
- Requiere exllamav3 v1.7.0 o superior y `trust_remote_code`; no funciona con llama.cpp ni Ollama en este formato (para ello existe la variante GGUF).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta build concreta.
- La discrepancia entre parametros del safetensors (8,16B) y el nombre del modelo (35B) debe tenerse en cuenta al planificar hardware: guiarse por el tamano real del repositorio (37,2 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-3.0bpw-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant EXL3: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- Variante GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- exllamav3 (GitHub): https://github.com/turboderp-org/exllamav3
- X del autor: https://x.com/TheSolsticeAI
- Discord del autor: https://discord.gg/rhE9zdKyE4
- GitHub del autor: https://github.com/Solstice-Labs
- Sitio web del autor: https://solsticeai.ml
