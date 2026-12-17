# Xylolabs/Mistral-7B-v0.3-GGUF

## Resumen

Xylolabs/Mistral-7B-v0.3-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo base Mistral-7B-v0.3 de Mistral AI, publicada por Xylolabs. El modelo original es un transformer decoder-only denso de 7.248 millones de parametros, orientado a generacion de texto y pensado como base (no instruct) para tareas de continuacion y fine-tuning. Esta version GGUF esta disenada para ejecutarse con llama.cpp en hardware consumer, incluyendo GPUs de 24 GB o superiores y Macs con Apple Silicon.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada con metricas de fidelidad publicadas frente al modelo en BF16 (divergencia KL y top-1 en WikiText-2 y en un conjunto held-out), lo que permite evaluar el coste de la cuantizacion antes de desplegar. El repositorio incluye multiples archivos de cuantizacion (63,3 GB en total) generados con imatrix, y el archivo Q4_K_M ocupa 4,373 GB y permite contextos de hasta 32K tokens en 24 GB de VRAM o Apple Silicon.

Al tratarse de un modelo base sin ajuste instructivo, su uso principal es la continuacion de texto, el fine-tuning posterior y la integracion como componente en pipelines propios, no el dialogo directo sin adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral 7B v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 32K tokens segun la model card (en Q4_K_M) |
| Tipos de cuantizacion | GGUF con imatrix; incluye Q4_K_M (4,373 GB) y otros archivos en el repo |
| Idiomas soportados | en, ko (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors en mistralai/Mistral-7B-v0.3 |

## Arquitectura y entrenamiento

El modelo subyacente, Mistral-7B-v0.3, es un transformer decoder-only denso con 7.248 millones de parametros, sucesor de Mistral-7B-v0.2, con vocabulario ampliado y soporte de contexto extendido. Xylolabs no ha reentrenado el modelo: ha convertido los pesos originales a GGUF y los ha cuantizado aplicando tecnicas de cuantizacion con matriz de importancia (imatrix), que ponderan la cuantizacion segun la importancia de cada peso para reducir la perdida de calidad.

La model card reporta metricas de fidelidad frente a BF16 para el archivo Q4_K_M: divergencia KL de 0,008046 y top-1 del 95,789 % en WikiText-2, y divergencia KL de 0,008078 y top-1 del 95,265 % en un conjunto held-out. No se proporcionan datos sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO, ya que esta ficha describe una cuantizacion y no un entrenamiento nuevo.

## Capacidades

- Generacion de texto y continuacion de prompts (modelo base, sin formato instructivo).
- Razonamiento y matematicas basicas derivadas del modelo original Mistral-7B-v0.3.
- Generacion de codigo como capacidad emergente del modelo base.
- Soporte multilingue limitado a los idiomas declarados (en, ko); el modelo original esta principalmente orientado a ingles.
- Ejecucion local via llama.cpp con `llama-completion` y soporte de contexto largo (hasta 32K en Q4_K_M).
- Compatible con endpoints de inferencia (tag `endpoints_compatible` en el Hub).
- No incluye modo thinking, vision, audio ni tool calling nativo (al ser modelo base).

## Casos de uso

- Continuacion de texto y generacion de documentos: usar `llama-completion -m Mistral-7B-v0.3-Q4_K_M.gguf -f prompt.txt -no-cnv` para completar prefijos largos en local, aprovechando el contexto de hasta 32K tokens.
- Fine-tuning posterior en dominio: partir de los pesos GGUF o del modelo base en safetensors para adaptar el modelo a tareas especificas (clasificacion, extraccion, resumen) con LoRA o QLoRA.
- Prototipado en estaciones de trabajo sin GPU dedicada: ejecutar en Macs con Apple Silicon o GPUs de 24 GB para experimentar con prompts y evaluar calidad antes de invertir en infraestructura.
- Generacion de codigo asistida en entornos aislados: integrar el modelo en editores o scripts locales para autocompletado, sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: usar las metricas KL y top-1 publicadas para decidir que archivo GGUF desplegar segun el equilibrio calidad/tamano en produccion.
- Base para pipelines de generacion en lote: procesar grandes volumenes de texto (etiquetado, aumentacion de datos, generacion de variantes) en servidores con llama.cpp y cuantizacion Q4_K_M para reducir huella de memoria.
- Investigacion en eficiencia de inferencia: emplear el repositorio como referencia para estudiar el impacto de imatrix y distintas cuantizaciones en la fidelidad del modelo.

## Benchmarks y rendimiento

| Metrica | Q4_K_M (4,373 GB) | Referencia BF16 |
|---|---|---|
| WikiText-2 KL | 0,008046 | 0 (referencia) |
| WikiText-2 top-1 | 95,789 % | 100 % (referencia) |
| Held-out KL | 0,008078 | 0 (referencia) |
| Held-out top-1 | 95,265 % | 100 % (referencia) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio remite a BENCHMARKS.md para comparativas con otras cuantizaciones, pero esos datos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,4 GB para Q4_K_M; el resto de archivos del repo (63,3 GB en total) cubren cuantizaciones de mayor y menor tamano.
- GPU recomendadas: GPUs con 24 GB o mas (RTX 3090, RTX 4090, A5000, A6000, A100, H100) segun la model card; tambien Macs con Apple Silicon.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) y en Apple Silicon con memoria unificada suficiente para 32K de contexto.
- Opciones de despliegue: llama.cpp (build enlazado en la model card), `llama-completion`; compatible con endpoints de inferencia del Hub. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-GGUF | 7,248 M | hasta 32K (Q4_K_M) | Apache 2.0 | GGUF | Cuantizacion con imatrix y metricas KL publicadas |
| mistralai/Mistral-7B-v0.3 | 7,248 M | contexto extendido (v0.3) | Apache 2.0 | safetensors | Modelo base original en BF16 |
| Mistral-7B-Instruct-v0.3 | 7,248 M | contexto extendido | Apache 2.0 | safetensors / GGUF | Version instructiva con chat template y tool calling |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato de chat sin fine-tuning o plantilla adicional.
- Riesgo de alucinacion inherente a modelos de 7B; no se han publicado evaluaciones de factualidad.
- Idiomas declarados limitados a en y ko; el rendimiento en castellano no esta garantizado ni medido.
- La cuantizacion Q4_K_M introduce una perdida medible (top-1 del 95,265 % en held-out), aceptable para la mayoria de usos pero no despreciable en tareas sensibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- El repositorio ocupa 63,3 GB; descargar solo el archivo de cuantizacion necesario.
- No hay soporte nativo de tool calling, vision ni modo thinking en esta variante.
- Las metricas KL y top-1 se miden frente a BF16 en dos conjuntos; no sustituyen una evaluacion en la tarea final.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- llama.cpp (build referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repo: ./BENCHMARKS.md (referenciado en la model card)
