# nexiloopofficial/nexi-8-GGUF

## Resumen

NEXI-8 es un empaquetado en formato GGUF del modelo Qwen3.5-9B (licencia Apache-2.0), publicado por el usuario nexiloopofficial. No se trata de un fine-tune propio, sino de una distribucion curada del modelo base con cuantizacion Q4_K_M y un modelo draft de 0,8B (Qwen3.5-0.8B) para decodificacion especulativa. El objetivo declarado es ofrecer un modelo de chat de clase 9B con rendimiento medido en CPU y una ruta rapida de inferencia mediante speculative decoding.

El modelo cuenta con 8.953.803.264 parametros totales (segun safetensors del repo original) y se distribuye en un archivo GGUF de 5,7 GB. El repo incluye tambien el draft model de 0,5 GB. La model card incluye mediciones reales sobre 8 vCPU Intel Xeon en modo CPU-only con llama.cpp: prefill de 68,1 tok/s y decode baseline de 7,25 tok/s, sin ganancia con speculative decoding en ese hardware concreto.

Es relevante ahora porque documenta de forma honesta las limitaciones de la decodificacion especulativa en CPU y porque ofrece una alternativa practica para desplegar un modelo de clase 9B en maquinas sin GPU. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B; detalles no disponibles) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens en el ejemplo de uso; maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, un transformer denso de clase 9B. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo base Qwen3.5-9B y no se reproducen en esta ficha. NEXI-8 no aplica fine-tune: el autor indica explicitamente que es un empaquetado curado del base, sin datos de entrenamiento propios que mejorasen la calidad de chat.

La innovacion tecnica destacable es la inclusion de un modelo draft de 0,8B (Qwen3.5-0.8B) para decodificacion especulativa sin perdida. El autor reporta que en hardware de alta memoria de banda (Ryzen consumer, Apple Silicon) se observan ganancias de decode de 1,8x a 2,4x segun mediciones independientes, mientras que en el Xeon de 8 nucleos probado la ganancia es nula (7,25 vs 7,5 tok/s) porque el decode ya esta saturado por ancho de banda de memoria. El modelo base Qwen3.5 puede producir salida en modo razonamiento por defecto; la model card recomienda desactivar thinking en el chat template para conversacion casual.

## Capacidades

- Generacion de texto conversacional e instruct (chat tier).
- Razonamiento estilo thinking (etiquetas think) segun el modelo base Qwen3.5; desactivable via chat template.
- Decodificacion especulativa sin perdida mediante draft model de 0,8B.
- Inferencia en CPU con llama.cpp, llama-server y LM Studio.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Chat en maquinas sin GPU: el modelo corre en ~8,6 GB de RAM con contexto 4096 en un Xeon de 8 nucleos, lo que permite desplegar un asistente conversacional en servidores cloud de bajo coste o portatiles sin acelerador.
- Procesamiento de prompts largos en CPU: con prefill de ~68 tok/s, tareas de resumen o extraccion sobre documentos de varios miles de tokens son viables sin GPU.
- Prototipado y evaluacion local: al ser GGUF con licencia Apache-2.0, se puede integrar en LM Studio o llama.cpp para pruebas de concepto rapidas antes de migrar a un despliegue mayor.
- Despliegue en edge o entornos aislados: el archivo de 5,7 GB y la carga en segundos facilitan su uso en equipos con recursos limitados y sin conectividad.
- Aceleracion en hardware de alta memoria de banda: en Ryzen consumer o Apple Silicon, el draft model permite 1,8-2,4x de decode, adecuado para asistentes interactivos en estaciones de trabajo.
- Base para experimentacion con decodificacion especulativa: el repo incluye ambos archivos (modelo y draft), lo que permite medir la ganancia real en el hardware objetivo antes de comprometerse con un despliegue.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en 8 vCPU Intel Xeon, CPU-only, llama.cpp, diciembre 2026:

| Test | Valor |
|---|---|
| Tamano de archivo | 5,7 GB |
| RAM pico (ctx 4096) | 8,6 GB medidos |
| Prefill (pp512) | 68,1 tok/s |
| Decode baseline | 7,25 tok/s |
| Decode + draft 0,8B especulativo | 7,5 tok/s (sin ganancia en 8 nucleos) |
| Tiempo de carga | segundos |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: ~8,6 GB de RAM pico con contexto 4096 en cuantizacion Q4_K_M; comodo con 10+ GB.
- GPU recomendadas: no especificadas; el autor indica que en cualquier GPU el modelo es drasticamente mas rapido que en CPU.
- Consumer GPU: cabe en GPUs con 8 GB o mas de VRAM en Q4_K_M (estimacion por tamano de archivo); no confirmado por el autor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio con speculative decoding activado.
- Latencia y throughput: 7,25 tok/s decode en Xeon de 8 nucleos; 1,8-2,4x en Ryzen consumer o Apple Silicon segun mediciones independientes citadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NEXI-8 (GGUF) | 8,95B | 8192 (ejemplo) | Apache-2.0 | GGUF | Empaquetado de Qwen3.5-9B con draft model |
| Qwen3.5-9B | 9B (clase) | no disponible | Apache-2.0 | safetensors | Modelo base original |
| Qwen3.5-0.8B | 0,8B (clase) | no disponible | Apache-2.0 | safetensors | Draft model incluido |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un fine-tune: hereda sesgos y limitaciones del modelo base Qwen3.5-9B, no documentados en esta ficha.
- Riesgo de alucinacion propio de modelos de 9B; no se han publicado evaluaciones especificas.
- Idiomas soportados no documentados; el rendimiento multilingue depende del base y no esta verificado.
- Decodificacion especulativa sin ganancia en CPUs de 8 nucleos: el autor lo reconoce y recomienda medir en el hardware objetivo.
- El modo thinking puede activarse por defecto en Qwen3.5; es necesario desactivarlo en el chat template para chat casual.
- Contexto maximo nativo no documentado; el ejemplo de uso emplea 8192 tokens.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Repo con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-8-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen (referencia generica en la model card)
- llama.cpp: no enlazado en la model card
- LM Studio: no enlazado en la model card
