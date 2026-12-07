# peasantsmith/Qwen4-35B-A3B-exl3-4.0bpw

## Resumen

Qwen4-35B-A3B-exl3-4.0bpw es una cuantizacion EXL3 de 4.0 bits por peso del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen. La publica el usuario peasantsmith (cuantizacion atribuida a needmorevram) para su uso con la libreria exllamav3 (version 1.7.0 o superior, la primera con soporte para Qwen4). El modelo base es un Mixture of Experts (MoE) multimodal de tipo image-text-to-text, con un tamano nominal de 35B parametros y aproximadamente 3B activos por token, disenado para conversacion, razonamiento, codigo y tareas agenticas.

La relevancia de esta ficha concreta es practica: reduce un checkpoint BF16 a 30,95 GB en disco (de los cuales 10,56 GB son una tabla de embeddings n-gram que nunca reside en VRAM), lo que permite ejecutar un MoE de 35B con contexto de 128K en una unica GPU de 24 GB como la RTX 3090, usando cache KV de 8 bits. El autor documenta una evaluacion de fidelidad frente a BF16 con top-1 del 95,64% y un incremento de perplejidad del 2,66%, ademas de soporte de decodificacion especulativa mediante una cabeza MTP (multi-token prediction) cuantizada a 4 bpw.

La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es image-text-to-text, por lo que conserva la torre de vision (cuantizada a 6 bpw). No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks estandar en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con cabeza MTP para decodificacion especulativa y tabla de embeddings n-gram |
| Parametros totales | 35B nominales (10.146.930.304 parametros reales en safetensors del repo cuantizado) |
| Parametros activos | ~3B por token (segun el sufijo A3B del nombre) |
| Longitud de contexto | 128K (verificado en RTX 3090 con `-cs 131072`) |
| Tipos de cuantizacion | EXL3: capas del decoder a 4.0 bpw (codebook `mul1`), cabeza de salida a 8 bpw, torre de vision a 6 bpw, cabeza MTP draft a 4 bpw, tabla n-gram a 4 bpw EXL3 trellis, embeddings de tokens en BF16 (sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (requiere exllamav3 >= 1.7.0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con aproximadamente 35B parametros totales y unos 3B activos por token, con capacidad multimodal (procesa imagen y texto). Incorpora una cabeza MTP (multi-token prediction) que actua como draft head para decodificacion especulativa, y una tabla de embeddings n-gram que se mantiene en RAM del sistema o se lee de disco, nunca en VRAM. Esta cuantizacion EXL3 emplea un codebook `mul1` para las capas del decoder a 4.0 bpw.

El proceso de calibracion uso 801 filas de 2.048 tokens (1,29M tokens) en el formato de chat de Qwen4: prompts de datasets publicos respondidos por el propio modelo BF16 original (675K tokens de sus propias respuestas), cubriendo chat, codigo, tool calls, tareas agenticas, razonamiento, multilingue, salida estructurada y contexto largo, con el modo thinking activado y desactivado. Los pesos de origen son el checkpoint BF16 original. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 128K tokens).
- Razonamiento con modo thinking (activado y desactivado), segun la composicion del dataset de calibracion.
- Generacion de codigo y soporte de tool calling / function calling.
- Tareas agenticas y razonamiento multi-paso.
- Capacidades multilingues (mencionadas en el dataset de calibracion, sin listado de idiomas).
- Salida estructurada (structured output).
- Vision: pipeline image-text-to-text con torre de vision cuantizada a 6 bpw.
- Decodificacion especulativa mediante cabeza MTP (draft mode `mtp` en tabbyAPI).
- Uso de tabla de embeddings n-gram en RAM (`-ngr` / `ngram_ram`) para evitar lecturas de disco en cada forward pass.

## Casos de uso

- Asistente conversacional de contexto largo: con 128K tokens de ventana puede mantener historiales extensos de conversacion o procesar documentos completos sin truncar, algo viable en una sola RTX 3090 con cache KV de 8 bits.
- Generacion de codigo en produccion: el soporte de tool calling y salida estructurada permite integrarlo en pipelines que invocan funciones externas, validan JSON y ejecutan pasos de CI/CD.
- Agentes multi-paso: la combinacion de razonamiento, tool calling y cabeza MTP para decodificacion especulativa lo hace adecuado para bucles de agente donde la latencia importa.
- Procesamiento de documentos con imagen: al conservar la torre de vision, puede extraer y razonar sobre capturas, formularios o diagramas combinados con texto largo.
- Despliegue en hardware de consumo: al ocupar unos 21 GB de VRAM en una RTX 3090 con 128K de contexto, sirve para prototipado y demos locales de un MoE de 35B sin infraestructura de datacenter.
- Backend de chat en tabbyAPI: configurando `ngram_ram: true` y `draft_mode: mtp` se obtiene un endpoint compatible con clientes OpenAI para aplicaciones internas.
- Analisis de codigo y refactorizacion asistida: el modelo base esta entrenado en codigo y la cuantizacion preserva el 95,64% de coincidencia top-1 con BF16, suficiente para tareas de sugerencia y revision.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad de la cuantizacion frente a BF16, no benchmarks de capacidad estandar (MMLU, HumanEval, GSM8K). El conjunto de test es un held-out de chat de 164 filas de 4.096 tokens (135.985 posiciones), construido igual que la calibracion pero con prompts distintos.

| Metrica | EXL3 4.0 bpw | BF16 batch 2 (ruido de medida) |
|---|---|---|
| Mismo token top-1 que BF16 | 95,64% | 98,19% |
| KLD media | 0,0343 | 0,0071 |
| KLD mediana | 0,00012 | 0,00002 |
| KLD percentil 99 | 0,552 | 0,119 |
| Perplejidad (BF16: 1,3158) | 1,3508 (+2,66%) | 1,3162 (+0,03%) |

La KLD se calcula como KL(BF16 || EXL3) sobre los 64 tokens mas probables de BF16 mas un bucket para el resto del vocabulario (el top 64 concentra el 99,87% de la probabilidad media de BF16). La perplejidad es baja porque los tokens evaluados son respuestas escritas por el propio modelo original. No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 21 GB en una RTX 3090 con contexto de 128K y cache KV de 8 bits (`-cs 131072 -cq 8`), segun el autor.
- Tamano en disco: 30,95 GB totales, de los cuales 10,56 GB son la tabla n-gram (en RAM o disco, nunca en VRAM).
- GPU recomendadas: RTX 3090 (24 GB) verificada por el autor; cualquier GPU con al menos 24 GB de VRAM deberia ser suficiente con cache KV de 8 bits. Para contexto menor o cache de mas bits se requiere mas VRAM.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con la configuracion indicada.
- Opciones de despliegue: exllamav3 >= 1.7.0 (ejemplo `examples/chat.py` con `-mode qwen4 -ngr -mtp`) y tabbyAPI con `ngram_ram: true` y `draft_mode: mtp`. No es compatible con llama.cpp, Ollama, vLLM ni TGI, al ser un formato EXL3.
- Latencia y throughput: no disponible (no se publican cifras de tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-exl3-4.0bpw (esta ficha) | 35B totales, ~3B activos | 128K | EXL3 / Apache 2.0 | Hugging Face, requiere exllamav3 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | 128K (no confirmado) | safetensors BF16 / Apache 2.0 | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | 35B totales, ~3B activos | 128K | EXL3 / Apache 2.0 | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Requiere exllamav3 1.7.0 o superior; no funciona con llama.cpp, Ollama, vLLM ni TGI.
- Sin `-ngr` / `ngram_ram`, la tabla n-gram de 10,56 GB se lee de disco en cada forward pass, con impacto severo en latencia.
- La cuantizacion introduce degradacion medible: 95,64% de top-1 frente a BF16, KLD media de 0,0343 y perplejidad +2,66%; el percentil 99 de KLD (0,552) indica colas de error en algunos tokens.
- La evaluacion de fidelidad se hizo sobre respuestas del propio modelo, lo que puede infraestimar el error en dominios fuera de la distribucion de calibracion.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- No se dispone de informacion sobre sesgos conocidos ni sobre el listado concreto de idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los terminos del checkpoint original Qwen4-35B-A3B.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (7 de diciembre de 2026) sin validacion comunitaria.
- El autor del modelo base no es el autor de esta cuantizacion; los resultados de fidelidad son del cuantizador, no del equipo Qwen.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/peasantsmith/Qwen4-35B-A3B-exl3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Perfil del cuantizador: https://huggingface.co/needmorevramog
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
