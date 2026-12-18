# Shiftedx/NemoChonk-Nano-95B-A7B-Preview-GGUF-IQ3-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF-IQ3-MTP es una cuantización GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Shiftedx. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de 95.192.439.439 parámetros totales con aproximadamente 7B activos por token (según la nomenclatura A7B del nombre), orientado a generación de texto y conversación, con soporte nativo de decodificación especulativa mediante una cabeza MTP (Multi-Token Prediction) exportada como draft.

La relevancia principal de esta publicación es de ingeniería: empaqueta el modelo en un GGUF de 44,83 GB con mezcla de cuantizaciones (expertos en MXFP4, IQ3_XXS e IQ2_XS; tronco en Q8_0) calibrada con una imatrix de 842 KB, más un draft MTP de 3,53 GB. El objetivo declarado es caber en un Mac de 64 GB con dos slots de 128K de contexto, y el autor reporta que la decodificación especulativa con MTP a 2 tokens mejora el throughput medio de 51,3 a 62,1 tok/s en un M4 Max con salida byte a byte idéntica (lossless).

No es un modelo original ni una ficha de entrenamiento: es una cuantización. La licencia heredada es la Mistral 5 Ecosystem Open-Weight License y el modelo es solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con attention, DeltaProduct, shared experts, router, indexer y cabeza MTP; arquitectura `nemochonk` en llama.cpp |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (denominación A7B) |
| Longitud de contexto | 131.072 tokens (dos slots de 128K en 64 GB según el autor) |
| Tipos de cuantizacion | GGUF: expertos up en MXFP4, expertos down en IQ3_XXS e IQ2_XS, token_embd en Q6_K, tronco en Q8_0, MTP head en Q8_0 |
| Idiomas soportados | no disponible (solo texto; calibración multilingüe en la imatrix) |
| Licencia | mistral-5-ecosystem-open-weight (other) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 48,9 GB |
| Ficheros | Main 44,83 GB; MTP head 3,53 GB; imatrix 0,57 GB; SHA256SUMS |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview @ 9cd610c |
| Libreria | gguf / llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE con componentes específicos: atención, un módulo denominado DeltaProduct, expertos compartidos, router, indexer y una cabeza MTP. La cuantización no modifica el entrenamiento del modelo base; los datos de entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada.

El trabajo técnico de esta publicación se centra en la cuantización: los expertos de proyección up (`ffn_up_exps`) se mantienen en MXFP4, el formato nativo de Mistral, sin cambios; los expertos down se reparten entre IQ3_XXS (capas 3–5, 7–10, 12–15, 17–20 y 22–23, elegidas por energía de entrada de la imatrix) e IQ2_XS en el resto. El tronco (atención, DeltaProduct, expertos compartidos, router y `output`) se cuantiza a Q8_0. El autor documenta dos hallazgos empíricos: que `ffn_up_exps` es aproximadamente el doble de sensible que `ffn_down_exps` y que bajar el tronco de Q8_0 multiplica por 3–4 la KL; además, IQ2_S en esos tensores de expertos está roto en llama.cpp actual (peor que IQ2_XS) y se evitó. La imatrix se construyó con 842 KB de texto de calibración de código, prosa, agéntico y multilingüe, disjunto del conjunto de evaluación.

La cabeza MTP se exporta por separado en Q8_0 (con sus expertos en MXFP4) y se usa como draft para decodificación especulativa (`--spec-type draft-mtp`), con aceptación reportada de 0,48–0,83 a 2 tokens y salida byte a byte idéntica.

## Capacidades

- Generación de texto y conversación en modo base (text-only).
- Razonamiento y generación de código (evaluado por el autor en dominios de código, prosa, agéntico y multilingüe).
- Soporte de tool calling: el autor reporta 6/6 en su suite de herramientas.
- Comportamiento agéntico multi-paso: 2/2 en la suite agéntica del autor.
- Contexto largo: 15/15 casos a 131K en la suite del autor.
- Multilingüe: la imatrix incluye texto multilingüe, pero no se listan idiomas soportados.
- Decodificación especulativa con cabeza MTP (draft integrado opcional).
- No dispone de visión ni audio (modelo solo texto).

## Casos de uso

- Asistente de código en local: el modelo puede generar parches y explicaciones en un Mac de 64 GB con cuantización IQ3 y contexto de 128K por slot, sin depender de API externa.
- Agentes con tool calling: el modelo reporta 6/6 en herramientas y 2/2 en tareas agénticas, por lo que es adecuado para pipelines con llamadas a funciones y transcripciones de tool-call en contexto largo.
- Procesamiento de documentos largos: con 131K de contexto y dos slots, permite resumir o consultar repositorios, contratos o logs extensos en una sola pasada.
- Servidor de inferencia multiusuario en Apple Silicon: con `-np 2` y draft MTP, el autor reporta 62,1 tok/s medios y 577 tok/s de prefill en frío en M4 Max, adecuado para uso personal o de equipo pequeño.
- Evaluación de cuantizaciones: la publicación incluye métricas de fidelidad (KL por dominio) que sirven de referencia para comparar otras mezclas GGUF del mismo modelo base.
- Prototipado de decodificación especulativa: el draft MTP permite medir aceptación y throughput en entornos llama.cpp antes de desplegar en producción.
- Generación de JSON estructurado: el autor reporta 73,6 tok/s en JSON con MTP a 2 tokens, útil para extracción de datos y APIs.

## Benchmarks y rendimiento

Fidelidad frente a la referencia (expertos MXFP4 + tronco BF16), `llama-perplexity --kl-divergence`, 8 × 1024 tokens por dominio:

| Dominio | KL medio | KL p99 | Mismo top-1 |
|---|---:|---:|---:|
| Código | 0,025 | 0,23 | 95,0% |
| Prosa | 0,032 | 0,27 | 92,4% |
| Agéntico (tool-call) | 0,164 | 4,04 | 92,1% |
| Multilingüe | 0,095 | 0,71 | 85,6% |

Suelo agéntico sin cuantización (redondeo GPU vs CPU) ≈ 0,03.

Shiftedx Bench 0.5.1 (M4 Max 64 GB, fork de llama.cpp con NemoChonk):

| | Esta cuantización | danil-van Compact | danil-van Light |
|---|---:|---:|---:|
| Tamaño | 44,9 GB | 48,8 GB | 42,9 GB |
| Contexto (131K, 15 casos) | 15/15 | 10/15 | 11/15 |
| Calidad | 8/10 | 8/10 | 9/10 |
| Tools | 6/6 | 6/6 | 6/6 |
| Agéntico | 2/2 | 1/2 | 1/2 |
| Decode tok/s | 46 | 32 | 33 |
| Prefill en frío tok/s | 577 | 135 | 129 |

Velocidad con MTP (M4 Max, 1 petición, temp 0, 600 tokens):

| Configuración | Código | Prosa | Agente | JSON | Media |
|---|---:|---:|---:|---:|---:|
| Sin draft | 51,0 | 51,7 | 51,5 | 50,8 | 51,3 |
| MTP, 1 token | 59,1 | 56,7 | 58,2 | 65,2 | 59,8 |
| MTP, 2 tokens | 59,3 | 54,4 | 60,9 | 73,6 | 62,1 |
| MTP, 3 tokens | 56,8 | 49,5 | 59,4 | 74,7 | 60,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~44,9 GB para el modelo principal; ~48 GB residentes con el draft MTP. El autor indica que cabe en un Mac de 64 GB con dos slots de 128K de contexto.
- GPU recomendadas: Apple Silicon con 64 GB unificados (M4 Max probado). No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no hay datos; por tamaño (44,9 GB) no cabe en RTX 4090 de 24 GB.
- Despliegue: llama.cpp master (arquitectura `nemochonk` fusionada en el PR #35028). El draft MTP requiere el PR #35025 (recurrent-state replay para `draft-mtp`, abierto a fecha 2026-12-18, probado en `c6d7b7c`). Los forks con arquitectura `mistral5` no pueden cargarlo.
- Latencia y throughput: 62,1 tok/s medios con MTP a 2 tokens y 577 tok/s de prefill en frío en M4 Max; 51,3 tok/s sin draft.
- Comando de referencia: `llama-server -m NemoChonk-Nano-95B-A7B-Preview-IQ3-45GB.gguf -md NemoChonk-Nano-95B-A7B-Preview-MTP-Q8_0.gguf --spec-type draft-mtp --spec-draft-n-max 2 --spec-draft-p-min 0.0 -c 131072 -np 2 -ngl 999 --jinja`. Con más de 1 slot es obligatorio `--spec-draft-p-min 0.0`.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Calidad (bench autor) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Esta cuantización (IQ3 + MTP) | 44,9 GB | 131K, 15/15 | 8/10 | Mistral 5 Ecosystem Open-Weight | GGUF en HF |
| danil-van Compact | 48,8 GB | 131K, 10/15 | 8/10 | Mistral 5 Ecosystem Open-Weight | GGUF en HF |
| danil-van Light | 42,9 GB | 131K, 11/15 | 9/10 | Mistral 5 Ecosystem Open-Weight | GGUF en HF |
| Modelo base MXFP4 + BF16 | 58 GB | no disponible | referencia | Mistral 5 Ecosystem Open-Weight | HF |

Las tres cuantizaciones comparadas derivan del mismo modelo base; las diferencias de contexto y agéntico se atribuyen en parte al motor (ds4 deja las tool calls sin parsear y su tokenizador parte dígitos).

## Limitaciones y advertencias

- Es una cuantización de 3 bits en expertos down: la fidelidad cae más en agéntico (KL medio 0,164, p99 4,04) y multilingüe (85,6% de mismo top-1) que en código y prosa.
- El draft MTP depende de un PR abierto en llama.cpp (#35025); sin él solo funciona el modelo principal.
- Requiere llama.cpp master con la arquitectura `nemochonk`; forks antiguos con arquitectura `mistral5` no cargan el GGUF.
- Licencia Mistral 5 Ecosystem Open-Weight: hay que revisar `LICENSE.md` para uso comercial y restricciones de redistribución.
- Modelo solo texto: sin visión ni audio.
- Idiomas soportados no disponibles; el rendimiento multilingüe es el dominio con peor fidelidad tras cuantizar.
- Riesgo de alucinación no cuantificado en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- El autor advierte que IQ2_S en los tensores de expertos está roto en llama.cpp actual y que bajar el tronco de Q8_0 degrada 3–4× la KL.

## Enlaces

- Repositorio HF: https://huggingface.co/Shiftedx/NemoChonk-Nano-95B-A7B-Preview-GGUF-IQ3-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR llama.cpp #35028 (arquitectura nemochonk): https://github.com/ggml-org/llama.cpp/pull/35028
- PR llama.cpp #35025 (draft-mtp): https://github.com/ggml-org/llama.cpp/pull/35025
- Licencia: LICENSE.md en el repositorio HF
