# netizen4-bit/Chat-bit-1.7B-Quant

## Resumen

Chat-bit-1.7B-Quant es una version cuantizada en formato GGUF del modelo Qwen/Qwen2.5-1.5B-Instruct, publicada por el usuario netizen4-bit. Se trata de un modelo conversacional de 1,54 mil millones de parametros orientado a inferencia local en CPU, con una huella en disco que va de 0,92 GB (cuantizacion Q4_K_M) a 1,53 GB (Q8_0). La conversion y el empaquetado se han realizado con Unsloth, y el repositorio incluye un Modelfile listo para Ollama.

El modelo resuelve el problema de desplegar un asistente conversacional en equipos sin GPU dedicada o con recursos muy limitados: portatiles antiguos, maquinas virtuales, entornos WSL y despliegues edge. Su relevancia actual radica en que permite arranques en frio casi instantaneos y un consumo de RAM de entre 2 y 3 GB, lo que lo hace adecuado como preset por defecto en herramientas de terminal agenticas como ALP Terminal.

La arquitectura subyacente es Qwen2 (transformer decoder-only) heredada del modelo base de Qwen, con soporte para generacion de texto, conversacion multi-turno y llamadas a herramientas simples. No se dispone de datos publicados sobre la longitud de contexto efectiva en esta cuantizacion concreta ni sobre el proceso de entrenamiento especifico del modelo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), heredada de Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (0,92 GB) y Q8_0 (1,53 GB) |
| Idiomas soportados | Ingles (en) y turco (tr), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo es una conversion a GGUF del checkpoint Qwen/Qwen2.5-1.5B-Instruct, que emplea una arquitectura transformer decoder-only de la familia Qwen2. La cuantizacion y exportacion se realizaron con Unsloth. El repositorio incluye dos variantes de cuantizacion: Q4_K_M, con un tamano de 0,92 GB y un requisito minimo aproximado de 2 GB de RAM/VRAM, y Q8_0, con 1,53 GB y unos 3 GB de requisito minimo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO especificas en esta version cuantizada. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion y el empaquetado para llama.cpp y Ollama.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y turco.
- Respuestas rapidas de preguntas y respuestas (Q&A) de baja latencia.
- Redaccion y borradores de texto breve.
- Traduccion y resumen rapido de textos cortos.
- Llamadas a herramientas simples (single-tool calls) con fiabilidad limitada.
- Ejecucion local en CPU sin GPU dedicada.
- Integracion con Ollama mediante Modelfile incluido y con llama.cpp mediante el flag `--jinja`.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en esta version.

## Casos de uso

- Asistente conversacional en portatiles antiguos: el modelo cabe en 2 GB de RAM con Q4_K_M y permite mantener conversaciones multi-turno sin GPU, ideal para equipos con 4-8 GB de memoria.
- Preguntas y respuestas locales con baja latencia: al ser un modelo de 1,5B con cuantizacion agresiva, el tiempo de primera token es muy bajo, adecuado para consultas rapidas en entornos de escritorio.
- Borradores y resumenes en entornos WSL o VM: el tamano de descarga inferior a 1,6 GB y el arranque rapido lo hacen util en contenedores y maquinas virtuales con recursos restringidos.
- Traduccion y reescritura de textos cortos en ingles y turco: el modelo soporta ambos idiomas segun la model card, lo que permite usarlo como utilidad de traduccion offline.
- Preset de arranque en frio en ALP Terminal: el modelo esta pensado como opcion por defecto para probar conexiones locales con Ollama o tuneles GPU de Google Colab dentro de ALP Terminal.
- Llamadas a herramientas simples en flujos automatizados: puede invocar una unica herramienta en tareas acotadas como consultas a APIs o ejecucion de comandos basicos, aunque el autor recomienda modelos mayores para cadenas multi-paso.
- Despliegue edge en dispositivos con poca memoria: con Q4_K_M (0,92 GB) puede ejecutarse en dispositivos edge o entornos embebidos donde el tamano de descarga y el consumo de RAM son criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~2 GB con Q4_K_M y ~3 GB con Q8_0, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona Google Colab T4 como entorno recomendado para Q8_0.
- Cabe en GPU consumer: si, en tarjetas con al menos 3 GB de VRAM para Q8_0; en CPU funciona sin GPU dedicada.
- Opciones de despliegue: Ollama (via `ollama run hf.co/netizen4-bit/Chat-bit-1.7B-Quant:Q8_0` o `:Q4_K_M`), llama.cpp (`llama-cli -hf ... --jinja`), y ALP Terminal como cliente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chat-bit-1.7B-Quant | 1,54B | No disponible | Q4_K_M, Q8_0 (GGUF) | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | No disponible | Multiples (safetensors, GGUF) | Apache 2.0 | Hugging Face |
| netizen4-bit/ChatBit-7B-Quant | ~7B | No disponible | GGUF | No disponible | Hugging Face |

El modelo base Qwen2.5-1.5B-Instruct ofrece el mismo numero de parametros y licencia, pero esta orientado a pesos en safetensors y a un uso mas general; Chat-bit-1.7B-Quant aporta cuantizaciones GGUF optimizadas para CPU y un Modelfile para Ollama. El modelo companion ChatBit-7B-Quant esta orientado a razonamiento y tool calling multi-paso, con un tamano notablemente mayor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base.
- Riesgo de alucinacion: elevado en un modelo de 1,5B, especialmente en tareas de razonamiento complejo o generacion de hechos verificables.
- Limitaciones de contexto o idioma: solo se declaran ingles y turco; el rendimiento en castellano no esta garantizado. La longitud de contexto efectiva en esta cuantizacion no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen2.5-1.5B-Instruct.
- Fiabilidad de tool calling: el autor advierte explicitamente que el modelo es adecuado para llamadas simples a una herramienta, pero no para cadenas multi-paso autonomos; para ello recomienda ChatBit-7B-Quant o modelos mayores.
- Caveat de produccion: al ser una cuantizacion Q4_K_M o Q8_0, puede haber degradacion de calidad respecto al modelo base en tareas sensibles; no se han publicado evaluaciones comparativas.

## Enlaces

- Hugging Face: https://huggingface.co/netizen4-bit/Chat-bit-1.7B-Quant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Companion 7B: https://huggingface.co/netizen4-bit/ChatBit-7B-Quant
- Repositorio ALP Terminal: https://github.com/netizen4-bit2/alpai
- Web de ALP Terminal: https://netizen4-bit2.github.io/alpai/
- Unsloth: https://github.com/unslothai/unsloth
