# SergiioB/Qwen4-35B-A3B-KroQ-2.50bpw

## Resumen

Qwen4-35B-A3B-KroQ-2.50bpw es una version cuantizada a 2,50 bits por peso (bpw) del modelo multimodal Qwen4-35B-A3B de Qwen, realizada por el usuario SergiioB mediante la tecnica KroQ (Kronecker-Fisher Quantization). El checkpoint original es un transformer de mezcla de expertos (MoE) con vision integrada, tarea image-text-to-text, y este derivado lo comprime hasta un tamaño de 12,23 GB (con embeddings BF16 sin perdidas) para que quepa en una unica GPU de 16 GB.

La relevancia practica reside en el metodo de cuantizacion: KroQ combina asignacion MCKP por experto en las capas MoE enrutadas, cuantizacion Zipf del `lm_head` (KRZ1) y atencion en INT8 con grupo 128, manteniendo embeddings, encoder de vision, routers y pesos de hiperconexion en BF16 sin perdidas. Segun las mediciones del autor, el modelo obtiene un empate estadistico frente a la alternativa EXL3-KFC-v2 en el mismo regimen de 2,50 bpw (KL directa de 105,01 frente a 100,09 mnat, p = 0,258), aunque con deriva de EOS por encima del umbral de 0,15.

El modelo esta orientado a despliegue local en hardware Intel Arc (B580 de 16 GB o Arc Pro B70 de 32 GB) mediante el runtime propio `xe-serve` y el cuantizador `kroq`, ambos publicados en GitHub bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con encoder de vision e hiperconexiones (HC) |
| Parametros totales | 7.588.246.736 segun metadatos del Hub; el nombre del modelo indica 35B-A3B |
| Parametros activos | Temporalmente 3B segun la denominacion A3B (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KroQ 2,50 bpw: KRQ1 en el MoE enrutado, KRZ1 Zipf 5,0 bpw en `lm_head`, INT8-g128 en atencion; embeddings, vision, routers y HC en BF16 sin perdidas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato KroQ / KRQ1 + KRZ1) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con torre de vision para entrada image-text-to-text. La cuantizacion KroQ aplica asignacion MCKP por experto en las capas MoE enrutadas con calibracion sobre 64K tokens en 6 dominios, sin solapamiento de 8-gramas con el conjunto de evaluacion, y un `lm_head` cuantizado con Zipf 5,0 bpw mediante LDLQ por bloques de 256. La atencion se cuantiza a INT8 con grupo 128. Los tensores passthrough (embeddings BF16 de 1,017 GB, normas, routers, encoder de vision y HC) son identicos byte a byte al original BF16, verificado por SHA-256.

El refinado final emplea un pulido forward-KL en el espacio nulo de EOS sin modificar normas ni routers. El autor reporta exactitud 0-ULP en la deserializacion de KRQ1 en las 40 capas y de KRZ1. No se detalla en la informacion disponible el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto en modo multimodal image-text-to-text (el pipeline declarado es image-text-to-text).
- Razonamiento y codigo: la evaluacion del autor cubre dominios de `code`, `math` y `json`.
- Capacidades multilingues: la evaluacion incluye un dominio `es` (castellano), si bien la lista oficial de idiomas no esta disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Despliegue local en GPU de 16 GB clase Intel Arc B580 o Arc Pro B70 de 32 GB con runtime `xe-serve`.

## Casos de uso

- Asistente multimodal local en Arc B580: el checkpoint de 12,23 GB (11,39 GiB) cabe en una GPU de 16 GB, permitiendo ejecutar generacion texto-imagen en estaciones de trabajo sin GPU Nvidia.
- Prototipado de agentes codigo en portatiles con Arc integrada: los dominios `code` y `json` se evaluan en la ficha, aunque con KL mas alta que en tiers superiores (144,71 y 72,65 mnat respectivamente).
- Analisis de documentos con imagenes en entornos air-gapped: la torre de vision en BF16 sin perdidas conserva la fidelidad del modelo base para OCR y descripcion de capturas.
- Evaluacion de cuantizacion como linea base: util para investigadores que comparan KroQ con EXL3-KFC-v2 u otras tecnicas a 2,50 bpw mediante las metricas KL y EOS publicadas.
- Servicio local HTTP de baja huella: `xe-serve --model ./Qwen4-35B-A3B-KroQ-2.50bpw --port 8080` expone un endpoint en una maquina de 16 GB.
- Razonamiento matematico y tareas de bajo coste: el dominio `math` es el de menor KL del checkpoint (34,05 mnat), lo que lo hace preferible a otros dominios si se busca un compromiso.

## Benchmarks y rendimiento

| Metrica | KroQ-2.50bpw | EXL3-KFC-v2-2.50bpw | Delta |
|---|---:|---:|---:|
| Tamano NoEmb | 11,21 GB | 11,24 GB | -34,42 MB |
| KL directa vs BF16 (mnat) | 105,01 | 100,09 | +4,92 (IC 95% [-5,72, +14,64], p = 0,258) |
| KL inversa vs BF16 (mnat) | 105,06 | no disponible | no disponible |
| Macro PPL (BF16 = 3,2107) | 3,2707 | no disponible | no disponible |
| Acuerdo top-1 | 89,37% | no disponible | no disponible |
| Deriva agregada de EOS (<= 0,15) | 0,2780 (FAIL) | 0,395 (FAIL) | favorable |
| Dominios EOS aprobados | 1/6 (peor 0,958) | no disponible | no disponible |

KL directa por dominio de KroQ-2.50bpw: wiki 201,79, code 144,71, math 34,05, json 72,65, es 123,72, chat 53,13 mnat. En el tier de 6,25 bpw, KroQ lidera en wiki (19,55 frente a 23,54 mnat). El suelo de ruido BF16 medido en XPU es 9,1494 mnat entre pasadas.

## Requisitos de hardware

- VRAM estimada: 12,23 GB de pesos totales (11,21 GB sin embeddings, 10,44 GiB); con cache KV y activaciones el autor indica que cabe en 16 GB.
- GPU objetivo: Intel Arc B580 de 16 GB o Arc Pro B70 de 32 GB con cache KV amplio.
- Compatibilidad con GPU consumer Nvidia: no disponible; el runtime de inferencia es XPU de Intel.
- Despliegue: `xe-serve` v0.20.0+ sobre PyTorch XPU; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | KL directa (mnat) | Top-1 | EOS | Licencia |
|---|---:|---|---:|---:|---:|---|
| KroQ-2.50bpw (este) | 12,23 GB total | 2,50 bpw | 105,01 | 89,37% | 0,2780 (FAIL) | Apache-2.0 |
| KroQ-3.50bpw | 17,52 GB total | 3,50 bpw | 35,24 | 93,97% | 0,0773 (PASS) | Apache-2.0 |
| EXL3-KFC-v2-2.50bpw | 11,24 GB NoEmb | 2,50 bpw | 100,09 | no disponible | 0,395 (FAIL) | no disponible |

Entre los tiers de la propia familia KroQ, el salto de 2,50 a 3,50 bpw reduce la KL directa de 105,01 a 35,24 mnat y pasa los umbrales de EOS, con un coste de unos 5,3 GB adicionales. Otros modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La deriva agregada de EOS es 0,2780, por encima del umbral de 0,15, y solo 1 de 6 dominios aprueba; el autor lo marca como FAIL.
- KL directa superior a EXL3-KFC-v2 en `wiki` y en el agregado, aunque sin significacion estadistica (p = 0,258).
- El suelo de ruido de BF16 en XPU es de 9,15 mnat entre pasadas, por lo que deltas por debajo de ese valor no son interpretables.
- Los embeddings BF16 sin perdidas (1,017 GB) hacen que el archivo total sea mayor que el de EXL3-KFC-v2 en los tiers 2,50, 3,50 y 4,50 bpw, que si cuantiza embeddings.
- La evaluacion incluye el dominio `es`, pero no se declara lista oficial de idiomas.
- Requiere el runtime propietario `xe-serve` (v0.20.0+) y GPU Intel Arc; no consta soporte para otros backends.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-2.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 3.50 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-3.50bpw
- Tier 4.50 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-4.50bpw
- Tier 5.40 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-5.40bpw
- Tier 6.25 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-6.25bpw
- Tabla PLE: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Cuantizador KroQ: https://github.com/SergiioB/kroq
- Runtime de inferencia: https://github.com/SergiioB/xe-serve
