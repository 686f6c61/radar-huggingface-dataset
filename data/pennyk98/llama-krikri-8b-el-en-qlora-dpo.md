# PennyK98/llama-krikri-8b-el-en-qlora-dpo

## Resumen

`PennyK98/llama-krikri-8b-el-en-qlora-dpo` es un adaptador PEFT (QLoRA de 4 bits) para traduccion automatica de griego (`el`) a ingles (`en`), desarrollado por el usuario PennyK98 sobre el modelo base `ilsp/Llama-Krikri-8B-Instruct`. El adaptador parte de un checkpoint SFT previo (`PennyK98/llama-krikri-8b-el-en-qlora`) y se alinea posteriormente mediante Direct Preference Optimization (DPO) con regularizacion SFT/RPO.

El modelo resuelve un caso de uso muy concreto: traduccion de frases y documentos del griego al ingles con un transformer causal de 8B de parametros cargado en cuantizacion 4-bit NF4. Su relevancia radica en que documenta de forma transparente el efecto de DPO sobre un modelo de traduccion, incluyendo una ablacion de hiperparametros y metricas BLEU/chrF tanto en dominio como fuera de dominio (FLORES-200).

El repositorio ocupa 0,5 GB y contiene unicamente los pesos del adaptador (`adapter_model.safetensors`, ~161 MB), no el modelo completo. Fue creado el 21 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama) con adaptador PEFT/LoRA sobre modelo base en 4-bit NF4 |
| Parametros totales | 8B en el modelo base (Llama-Krikri-8B-Instruct); tamano exacto del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_seq_length de entrenamiento: 384 tokens) |
| Tipos de cuantizacion | 4-bit NormalFloat (`nf4`) con doble cuantizacion (`bnb_4bit_use_double_quant=True`, `compute_dtype=float16`) |
| Idiomas soportados | Griego (`el`) y ingles (`en`) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `ilsp/Llama-Krikri-8B-Instruct`, un transformer causal tipo Llama de 8B de parametros cargado en cuantizacion 4-bit NF4 con doble cuantizacion. El entrenamiento parte del adaptador SFT `PennyK98/llama-krikri-8b-el-en-qlora` y aplica DPO con `trl.DPOTrainer`, usando una copia "ref" congelada del adaptador SFT como modelo de referencia (evitando cargar un segundo modelo de 8B en VRAM). La funcion de perdida combina sigmoide DPO y SFT NLL sobre la respuesta elegida (`loss_type=["sigmoid", "sft"]`, `loss_weights=[1.0, 1.0]`), con beta (penalizacion KL) de 0.3.

El dataset de preferencias es off-policy: 1.000 pares de frases muestreados aleatoriamente (`seed = 42`) del split de entrenamiento en dominio (`train_llm.parquet`), donde `chosen` es la referencia humana en ingles y `rejected` es la traduccion zero-shot generada por el modelo base sin ajustar en 4-bit (`do_sample=False`). Se filtraron los pares con `chosen == rejected` o generaciones vacias. Hiperparametros: AdamW con `lr = 1e-5`, scheduler coseno, `warmup_steps = 6`, 1 epoca, batch efectivo 16 (`per_device_train_batch_size = 2`, `gradient_accumulation_steps = 8`), `max_seq_length = 384`. Entrenado en una NVIDIA L4 (24 GB) con gradient checkpointing: 10,39 minutos, pico de 18,02 GB de VRAM y exactitud de recompensa final del 89–92%.

## Capacidades

- Traduccion automatica directa de griego a ingles (`el` → `en`) mediante prompt de chat con plantilla de instrucciones.
- Generacion de texto y seguimiento de instrucciones heredados del modelo base instruct.
- Inferencia en cuantizacion 4-bit NF4 con adaptador PEFT.
- Evaluacion con metricas BLEU y chrF mediante `sacrebleu`.
- Decodificacion greedy o por muestreo (la evaluacion publicada usa greedy, `max_new_tokens=256`).
- No se documenta soporte de tool calling, agentes, vision, audio ni razonamiento multi-paso especifico.

## Casos de uso

- Traduccion de documentos administrativos o juridicos griegos al ingles: el adaptador se aplica sobre el modelo base en 4-bit y produce la traduccion a partir de un prompt estandarizado; es adecuado para corpus en dominio similares al dataset de entrenamiento.
- Localizacion de contenido web o editorial: traduccion frase a frase con BLEU en dominio de 52,17 y chrF de 70,89, suficiente para borradores que luego revisa un traductor humano.
- Procesamiento de corpus de investigacion en griego: conversion masiva de textos academicos o historicos al ingles para analisis posterior, ejecutable en una unica GPU de 24 GB.
- Integracion en pipelines de datos multilingues: el adaptador se carga con `peft` y `transformers` en un script de Python, encajando en etapas ETL de normalizacion de texto griego.
- Prototipado de sistemas de traduccion con presupuesto de VRAM limitado: al ser un adaptador de ~161 MB sobre base 4-bit, permite iterar sobre el modelo sin almacenar un checkpoint completo de 8B.
- Evaluacion comparativa de tecnicas de alineacion (SFT frente a DPO): el repositorio incluye una ablacion reproducible con dos configuraciones de DPO, util como referencia metodologica en experimentos de preference optimization.

## Benchmarks y rendimiento

Evaluacion con `sacrebleu` (BLEU y chrF), decodificacion greedy (`do_sample=False`, `max_new_tokens=256`):

| Sistema | In-domain BLEU | In-domain chrF | FLORES-200 BLEU | FLORES-200 chrF |
|---|---:|---:|---:|---:|
| Krikri-8B QLoRA (SFT) | 52,47 | 71,03 | 33,45 | 61,77 |
| Krikri-8B QLoRA + DPO v1 (`lr=5e-5, beta=0.1`) | 49,51 | 70,30 | 27,55 | 58,40 |
| Krikri-8B QLoRA + DPO v2 (`lr=1e-5, beta=0.3`) (subido) | 52,17 | 70,89 | 27,14 | 58,19 |

Hallazgos del autor: bajar el learning rate de `5e-5` a `1e-5` y subir beta de 0,1 a 0,3 recupera +2,66 BLEU en dominio frente a la version v1, casi igualando la linea base SFT con una exactitud de recompensa de preferencia de ~90%. Sin embargo, la caida en FLORES-200 (de 33,45 a 27,14 BLEU) se atribuye a que los `rejected` se generaron off-policy con el modelo base de dominio general, penalizando la fluidez fuera de dominio.

## Requisitos de hardware

- VRAM estimada: el pico observado durante el entrenamiento fue de 18,02 GB (NVIDIA L4, 24 GB) con gradient checkpointing y batch efectivo 16. Para inferencia en 4-bit con el modelo base 8B y el adaptador, se espera un rango tipico de 6–10 GB, aunque la cifra exacta de inferencia no esta publicada en la informacion disponible.
- GPU recomendadas: NVIDIA L4 (24 GB) validada en entrenamiento; A100, H100 o RTX 4090 como alternativas capaces de alojar el modelo en 4-bit.
- GPU de consumo: cabe en GPUs consumer con al menos 12–16 GB de VRAM siempre que soporten `bitsandbytes` CUDA; el autor advierte que se requiere una GPU CUDA compatible con `bitsandbytes` para inferencia 4-bit.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (flujo documentado en la model card). No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|
| PennyK98/llama-krikri-8b-el-en-qlora-dpo (este modelo) | 8B base + adaptador | No disponible (entreno a 384 tokens) | llama3.1 | BLEU 52,17 en dominio / 27,14 FLORES-200 | HF, 0 descargas |
| PennyK98/llama-krikri-8b-el-en-qlora (SFT) | 8B base + adaptador | No disponible | llama3.1 | BLEU 52,47 en dominio / 33,45 FLORES-200 | HF |
| ilsp/Llama-Krikri-8B-Instruct (base) | 8B | No disponible | llama3.1 | Sin metricas de traduccion publicadas en esta ficha | HF |

## Limitaciones y advertencias

- La alineacion DPO off-policy contra rechazos generados por el modelo base degrada la generalizacion fuera de dominio: FLORES-200 cae de 33,45 a 27,14 BLEU respecto al SFT, pese a mantener metricas en dominio y exactitud de recompensa altas.
- Riesgo de alucinacion y de omisiones en frases largas: la evaluacion se limita a `max_new_tokens=256` y `max_seq_length=384` en entrenamiento.
- Cobertura limitada a griego e ingles; no se documenta comportamiento en otros idiomas.
- Requiere GPU CUDA con soporte de `bitsandbytes` para la inferencia 4-bit; no se documenta inferencia en CPU.
- Licencia `llama3.1`: impone las restricciones de uso de la Llama 3.1 Community License, incluida la aceptacion de terminos y politicas de uso aceptable; verificar antes de uso comercial.
- Dataset DPO muy pequeno (1.000 pares tras filtrado), lo que limita la generalidad de la alineacion.
- El repositorio contiene solo el adaptador; es obligatorio descargar el modelo base `ilsp/Llama-Krikri-8B-Instruct` y el adaptador SFT no se incluye en este repo.
- Sin descargas ni likes registrados; no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PennyK98/llama-krikri-8b-el-en-qlora-dpo
- Adaptador SFT previo: https://huggingface.co/PennyK98/llama-krikri-8b-el-en-qlora
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct
