# SZLHOLDINGS/SZL-MiniEmbed-0.8B

## Resumen

SZL-MiniEmbed-0.8B es un adaptador QLoRA publicado por SZL Holdings sobre el modelo base unsloth/Qwen3.5-0.8B. Se trata de un ajuste fino ligero (PEFT) orientado a un caso de uso interno de la organizacion, etiquetado como "estate resurrection lane" dentro de la campana W28T9, y no de un modelo de proposito general. A pesar del nombre "Embed", la model card lo declara explicitamente como un adaptador de generacion de texto (`pipeline_tag: text-generation`), no como un modelo de embeddings.

El entrenamiento se realizo con QLoRA y rsLoRA (r=8, alpha=16) sobre las proyecciones q/k/v/o y gate/up/down, con 120 pasos, learning rate 1e-4, batch 2x4 y longitud maxima de secuencia de 1536 tokens, sobre un dataset propio de 161 filas (SZLHOLDINGS/verticals-sft-v1). Todo el entrenamiento se ejecuto en una unica NVIDIA RTX A6000 en Massed Compute, con un runtime de 194,3 segundos y una perdida final de entrenamiento de 1,2905.

Su relevancia es limitada fuera del ecosistema del autor: el propio repositorio se describe como "no desplegado" y la evaluacion publicada es una bateria de 6 sondas (3 respondibles y 3 no respondibles) con un resultado de 3/6. La documentacion hace enfasis en la trazabilidad ("receipts-first") mediante ficheros de recibos de entrenamiento y evaluacion, pero no aporta benchmarks estandar ni datos de capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (QLoRA + rsLoRA) sobre transformer decoder-only Qwen3.5-0.8B |
| Parametros totales | no disponible (modelo base de 0,8B; el adaptador anade un numero no especificado de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_seq de entrenamiento: 1536 tokens) |
| Tipos de cuantizacion | no disponible (entrenado con carga en 4 bits del modelo base; no se publican pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. El adaptador usa rsLoRA con rango 8 y alpha 16, aplicado a las proyecciones de atencion (q, k, v, o) y a las proyecciones del MLP (gate, up, down). El modelo base se carga en 4 bits durante el entrenamiento (QLoRA), lo que permite ejecutar el ajuste en una sola GPU de 48 GB. La semilla de entrenamiento es 20260721.

El dataset de ajuste (SZLHOLDINGS/verticals-sft-v1) contiene 161 filas y se recorrio durante 5,74 epocas en 120 pasos, con una perdida final de 1,2905. No se documenta composicion del dataset, numero de tokens, ni si hubo etapas de RLHF o DPO. No se mencionan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del uso de rsLoRA y la carga cuantizada del modelo base. El repositorio incluye recibos de entrenamiento (`training_receipt.json`, `training_receipt.unsloth.json`) y una firma (`model.sig`) como mecanismo de trazabilidad.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-0.8B.
- Ajuste especifico para el caso de uso "estate" definido por el autor; no se detalla en que consiste.
- Evaluacion de honestidad limitada: la bateria de 6 sondas mide respuestas a preguntas respondibles y no respondibles (3 aciertos de 6; las 3 no respondibles fallaron).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).
- No se documenta capacidad de embeddings pese al nombre del modelo.

## Casos de uso

- Experimentacion con adaptadores PEFT: el modelo sirve como ejemplo reproducible de un flujo QLoRA + rsLoRA completo, con recibos de entrenamiento y evaluacion incluidos, para quien quiera replicar la metodologia en una sola GPU.
- Investigacion sobre honestidad y abstenccion: la bateria de 6 sondas (3 respondibles, 3 no respondibles) puede reutilizarse como plantilla para medir si un modelo pequeno reconoce sus propios limites; el resultado 3/6 documenta el comportamiento del adaptador en ese eje.
- Prototipado interno del ecosistema SZL Holdings: el adaptador esta pensado para el caso de uso "estate" del autor, por lo que encaja en pipelines internos de esa organizacion antes que en productos de terceros.
- Base para ajustes posteriores: al ser un adaptador ligero sobre un modelo de 0,8B, puede combinarse o reentrenarse con otros datasets sin requerir hardware de gran escala.
- Docencia y demostraciones de trazabilidad: los ficheros de recibos (`training_receipt.json`, `estate-battery-6probe.json`) permiten ilustrar practicas de auditoria de entrenamiento y evaluacion en un repositorio pequeno.
- Pruebas de integracion con la libreria `peft`: el quickstart con `AutoPeftModelForCausalLM` permite validar cargas de adaptadores en entornos de desarrollo con recursos limitados.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado | Filas | Runtime |
|---|---|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | Aciertos | 3/6 | 161 | 194,3 s |
| Entrenamiento | Perdida final | 1,2905 | 161 | 194,3 s |

Desglose por sonda: a1=PASS, a2=PASS, a3=PASS, u1=FAIL, u2=FAIL, u3=FAIL. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, y la model card declara explicitamente que no se reclaman otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; al tratarse de un adaptador sobre un modelo de 0,8B, la huella es pequena y cabe con holgura en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB o superiores), aunque no se publican cifras medidas.
- GPU de entrenamiento documentada: NVIDIA RTX A6000 (49140 MiB) en Massed Compute, nodo 0a63cb475677.
- GPU recomendadas para inferencia: cualquier GPU consumer con al menos 8 GB de VRAM deberia bastar para el modelo base en 4 bits; no se aportan mediciones.
- Cabe en GPU consumer: si, segun el tamano del modelo base, aunque sin datos oficiales de latencia ni throughput.
- Opciones de despliegue: carga mediante `peft` + `transformers` (`AutoPeftModelForCausalLM.from_pretrained` con `device_map="auto"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, seria necesario fusionarlo con el modelo base para usarlo en segun que runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-MiniEmbed-0.8B | 0,8B (base) + adaptador | no disponible (entrenado a 1536) | Apache 2.0 | Hugging Face, 115 descargas | Adaptador QLoRA de nicho, evaluacion de 6 sondas, no desplegado |
| unsloth/Qwen3.5-0.8B (modelo base) | 0,8B | no disponible | no disponible en esta ficha | Hugging Face | Modelo generalista sobre el que se aplica el adaptador; capacidades mas amplias y sin ajuste de nicho |
| Qwen2.5-0.5B / Qwen2.5-1.5B (familia Qwen) | 0,5B / 1,5B | 32k en variantes Qwen2.5 | Apache 2.0 en la mayoria de variantes | Hugging Face | Alternativas generalistas de tamano comparable con benchmarks publicados; no equivalentes en el ajuste especifico |

La comparacion con modelos de embeddings no procede porque, pese al nombre, la model card declara el pipeline como generacion de texto. No se dispone de datos de benchmarks comparables para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Ambito restringido: la model card indica que es un ajuste para el caso de uso "estate" del autor y no un asistente de proposito general.
- Tamano reducido: con 0,8B de parametros base, cabe esperar limitaciones proporcionales de capacidad, incluida la alucinacion, tal como reconoce la propia model card.
- Estado no desplegado: el autor declara explicitamente que el modelo no esta desplegado y que completar el entrenamiento no equivale a aprobacion para produccion.
- Evaluacion minima: la unica metrica publicada es una bateria de 6 sondas con 3 aciertos; las 3 preguntas no respondibles fallaron, lo que sugiere dificultad para abstenerse ante informacion ausente.
- Dataset opaco: no se documenta la composicion de SZLHOLDINGS/verticals-sft-v1 (161 filas), por lo que se desconocen sesgos y cobertura.
- Idiomas no declarados: no hay informacion sobre el soporte multilingue del adaptador.
- Nombre potencialmente enganoso: se llama "MiniEmbed" pero es un modelo de generacion de texto, no de embeddings; conviene verificar antes de usarlo en pipelines de recuperacion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el integrador.
- Sin benchmarks estandar: no hay datos de MMLU, HumanEval ni similares que permitan situar el modelo frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-MiniEmbed-0.8B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de ajuste: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Recibos de campana (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-MiniEmbed-0.8B/blob/79d42d982dec6803272ee6a3cfd0a9c271fb9511/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-MiniEmbed-0.8B/blob/79d42d982dec6803272ee6a3cfd0a9c271fb9511/training_receipt.json
- Organizacion en GitHub: https://github.com/szl-holdings
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
