# sazxt/qwen35_2b_base_dclm_cpt_lora_v1

## Resumen

`sazxt/qwen35_2b_base_dclm_cpt_lora_v1` es un ajuste fino del modelo base Qwen/Qwen3.5-2B-Base, publicado por el usuario sazxt bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de aproximadamente 2.000 millones de parametros, derivado de la familia Qwen3.5 de Alibaba, y entrenado mediante tecnicas de ajuste supervisado con la libreria Unsloth, que el autor declara como 2x mas rapida que el entrenamiento convencional.

El nombre del repositorio sugiere un proceso de preentrenamiento continuado (CPT, continued pre-training) sobre el corpus DCLM, combinado con un ajuste LoRA (low-rank adaptation), aunque la model card no documenta detalles del dataset, la configuracion de entrenamiento ni los hiperparametros utilizados. El resultado es un checkpoint en formato safetensors compatible con transformers y text-generation-inference.

Su relevancia es limitada pero practica: ofrece un modelo pequeno (2B), con licencia permisiva y pesos abiertos, adecuado para experimentacion, despliegue en hardware de consumo y como punto de partida para ajustes posteriores. No obstante, la ausencia de benchmarks, de documentacion del entrenamiento y de datos de rendimiento obliga a tratarlo como un artefacto experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (familia Qwen3.5; detalles no disponibles) |
| Parametros totales | aproximadamente 2.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (formato safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base, un transformer decoder-only de la familia Qwen3.5. La model card no especifica la arquitectura interna del modelo base (atencion, normalizacion, activaciones ni estrategia de posicion), por lo que esos detalles deben consultarse en la documentacion oficial de Qwen. El checkpoint publicado es un ajuste fino con LoRA sobre dicho base, entrenado con Unsloth y la libreria TRL.

El nombre del repositorio apunta a un preentrenamiento continuado sobre DCLM (DataComp-LM) seguido de un ajuste LoRA, pero la model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la mezcla de idiomas ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). Toda esta informacion figura como no disponible.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3.5-2B-Base.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 2B parametros.
- Generacion de codigo y matematicas basicas, sin datos especificos de rendimiento publicados.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card declara unicamente ingles (en).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de aplicaciones de generacion de texto: el modelo cabe en una GPU de consumo y permite iterar sobre prompts y flujos conversacionales sin coste de API, gracias a sus pesos abiertos y licencia Apache 2.0.
- Ajuste fino adicional (fine-tuning) como base: al ser un checkpoint LoRA sobre Qwen3.5-2B-Base, sirve como punto de partida para experimentos de CPT o SFT en dominios concretos con recursos limitados.
- Generacion de texto en ingles para tareas auxiliares: resumenes, reescritura y clasificacion simple en pipelines internos donde el coste por token importa.
- Educacion e investigacion: estudio de los efectos del preentrenamiento continuado sobre DCLM y del ajuste LoRA en modelos pequenos, comparando con el base original.
- Despliegue en entornos con restricciones de hardware: su tamano de 2B permite ejecucion en GPU consumer (por ejemplo, RTX 3060/4060) con cuantizacion, aunque esta no se distribuye oficialmente.
- Evaluacion comparativa de tecnicas de entrenamiento: al estar entrenado con Unsloth, puede usarse para reproducir y medir el impacto de dicha libreria frente a entrenamiento convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4-5 GB para los pesos (2B parametros) mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,5-3 GB; en 4 bits: aproximadamente 1,5-2 GB (estimaciones teoricas, no verificadas con este checkpoint).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en servidor; RTX 4090, 4080, 3090 o 3060 de 12 GB para uso local en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp y Ollama requeririan conversion previa a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sazxt/qwen35_2b_base_dclm_cpt_lora_v1 | ~2B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B-Base (modelo base) | ~2B | no disponible | Apache 2.0 (segun el autor) | Hugging Face |
| Gemma 2 2B | ~2,6B | 8K | Gemma License | Hugging Face |
| Llama 3.2 1B | ~1,2B | 128K | Llama 3.2 Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste mejore al modelo base en ninguna tarea.
- Documentacion incompleta: se desconoce el dataset de CPT, el numero de tokens, la configuracion LoRA y los hiperparametros, lo que impide reproducir el entrenamiento.
- Riesgo de olvido catastrofico: el preentrenamiento continuado sobre DCLM puede degradar capacidades del base si no se aplico una mezcla de datos adecuada; no hay datos que lo confirmen o descarten.
- Sesgos: no documentados por el autor; al derivar de Qwen3.5 y entrenarse sobre DCLM, puede heredar sesgos de ambos corpus.
- Alucinacion: esperable en un modelo de 2B sin evaluacion publicada; no recomendado para tareas de alta precision sin verificacion.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no detalla obligaciones adicionales ni la procedencia exacta de los datos de entrenamiento.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad; tratar como artefacto experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sazxt/qwen35_2b_base_dclm_cpt_lora_v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
- TRL (libreria de ajuste): https://github.com/huggingface/trl
