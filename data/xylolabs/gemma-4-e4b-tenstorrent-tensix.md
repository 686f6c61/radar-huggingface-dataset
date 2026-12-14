# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix

## Resumen

Gemma-4-E4B-Tenstorrent-Tensix es una cuantizacion del modelo google/gemma-4-E4B realizada por Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una distribucion de pesos optimizada para hardware de inferencia no-GPU, empaquetada en el formato de tiles nativo de TT-NN y cuantizada con block floating point (BFP4 y BFP8). El modelo base es un modelo multimodal any-to-any de Google con 4B de parametros efectivos, aunque en esta distribucion solo se ejecuta la parte de texto en el dispositivo.

La relevancia de esta ficha radica en que demuestra una via alternativa de despliegue para modelos abiertos: inferencia sobre aceleradores Tensix con un coste energetico muy bajo (en torno a 55 W en decodificacion segun el autor) y un rendimiento de 26 tok/s en decodificacion en un solo chip Blackhole. El repositorio incluye dos variantes cuantizadas (BFP4 y BFP8) con metricas de divergencia KL frente a BF16, lo que permite evaluar el compromiso entre tamano y fidelidad.

La cuantizacion se apoya en la herramienta tensix-bfp-gptq, que aplica GPTQ con block floating point, y los pesos se cargan mediante el runner tensix-runner. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) del modelo base Gemma 4; pesos empaquetados como tiles Tensix |
| Parametros totales | no disponible (modelo base E4B, 4B efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponibles (evaluacion KL sobre texto en ingles y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | tiles Tensix empaquetados (tensix_pack.json, quant4.json); convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-E4B, un modelo multimodal any-to-any de la familia Gemma 4 de Google, descrito en el informe tecnico arXiv:2607.02770. La model card de esta distribucion no detalla la arquitectura interna del modelo base (tipo de atencion, composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF o DPO); esa informacion debe consultarse en la ficha del modelo original.

La aportacion tecnica de Xylolabs es el proceso de cuantizacion y empaquetado: se aplica GPTQ con block floating point sobre las capas de atencion y MLP, dejando el resto en bf16, y los pesos resultantes se almacenan como bytes de tiles TT-NN. Se ofrecen dos niveles: BFP4 con un KL medio de 0,05101 frente a BF16 y un tamano empaquetado de 11,775 GB, y BFP8 con un KL medio de 0,00186 y 13,720 GB. La metrica KL se calcula sobre 8.176 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Gemma 4.
- Capacidades multimodales any-to-any declaradas en el pipeline del modelo base; en esta distribucion la torre de vision no se ejecuta en el dispositivo (solo se soportan prompts de texto en Tensix).
- Carga y ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Desempaquetado a bf16 para su uso con Transformers y el ecosistema estandar.
- Soporte de decodificacion trazada (traced decode) en el runner.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, thinking mode ni audio para esta distribucion concreta.

## Casos de uso

- Inferencia de bajo consumo energetico en el borde: el modelo corre en un chip Blackhole con un consumo de decodificacion de aproximadamente 55 W, lo que lo hace adecuado para despliegues donde la eficiencia energetica es prioritaria frente al throughput maximo.
- Servicio de generacion de texto en infraestructura Tenstorrent: con 26 tok/s de decodificacion y 4.776 tok/s de prefill en pp512, es viable para asistentes conversacionales de baja concurrencia sobre TT-QuietBox 2.
- Evaluacion de cuantizacion BFP: las dos variantes con KL medido permiten a investigadores comparar el impacto de BFP4 frente a BFP8 en tareas de texto antes de comprometerse con un despliegue.
- Prototipado en hardware no-GPU: util para equipos que quieren validar flujos de inferencia en NPU Tensix sin depender de GPUs NVIDIA.
- Investigacion en eficiencia de modelos: la combinacion de GPTQ con block floating point y tiles Tensix sirve como caso de estudio de tecnicas de compresion orientadas a aceleradores especificos.
- Desempaquetado a bf16 para pipelines de Transformers: cuando se necesita el checkpoint en formato estandar, la herramienta tensix_bfp.packed permite recuperar un modelo bf16 para experimentacion en GPU.
- Benchmarking de latencia de primer token: con 107 ms para un prompt de 512 tokens, encaja en escenarios interactivos donde la latencia inicial es tolerable pero se busca bajo consumo.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de una placa p300c, batch 1, decodificacion simple sin MTP, relojes de fabrica, media de 3 ejecuciones:

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 4.776 | 4.865 |
| Primer token, prompt de 512 tokens (ms) | 107,2 | 105,2 |
| Decodificacion tg128 (tok/s) | 26,8 | 26,0 |
| Decodificacion a profundidad 4096 (tok/s) | 26,4 | 25,4 |
| Potencia en decodificacion (W) | 55,4 | 54,5 |
| Tamano empaquetado (GB) | 11,775 | 13,720 |
| KL medio frente a BF16 | 0,05101 | 0,00186 |

El autor indica que 32 tokens greedy en dispositivo coinciden con transformers sobre los mismos pesos, y que las capas 0, 21 y 41 coinciden con PCC de al menos 0,99994. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (probado en un chip Blackhole de una placa p300c / TT-QuietBox 2).
- No esta pensado para GPU convencional en su formato empaquetado; para GPU hay que desempaquetar a bf16 con tensix_bfp.packed.
- Espacio en disco: 11,775 GB (BFP4) o 13,720 GB (BFP8) para las carpetas empaquetadas; el repositorio completo ocupa 16,0 GB.
- Software: tensix-runner en version e4361257 o posterior, sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0).
- No cabe en GPU de consumo en formato nativo; el checkpoint bf16 desempaquetado requeriria hardware con memoria suficiente para un modelo de 4B en bf16 (no cuantificado en la informacion disponible).
- Opciones de despliegue: tensix-runner para NPU; Transformers tras desempaquetar a bf16.
- Latencia y throughput: ver tabla de benchmarks (26 tok/s de decodificacion, 107 ms de primer token).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (cuantizaciones para NPU Tensix) ni de resultados de benchmarks que permitan una comparacion rigurosa con alternativas. La model card menciona una referencia Q4_K_M como limite de KL, pero no ofrece sus cifras de rendimiento ni de tamano.

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| gemma-4-E4B-Tenstorrent-Tensix (BFP4/BFP8) | 4B efectivos (base) | no disponible | apache-2.0 | NPU Tenstorrent Wormhole/Blackhole |
| google/gemma-4-E4B (base) | 4B efectivos | no disponible | apache-2.0 | GPU/CPU |
| Alternativas para Tensix | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La torre de vision no se ejecuta en el dispositivo: solo se admiten prompts de texto en Tensix, pese a que el pipeline del modelo base es any-to-any.
- La cuantizacion introduce divergencia frente a BF16; el KL medio es 0,05101 en BFP4 y 0,00186 en BFP8, medido solo sobre texto en ingles y coreano.
- No se documentan sesgos conocidos ni tasas de alucinacion para esta distribucion; deben evaluarse sobre el modelo base.
- El soporte de idiomas no esta declarado en la ficha; la evaluacion KL cubre unicamente ingles y coreano.
- Dependencia de un runner y version de firmware concretos (tensix-runner e4361257 o posterior, TT-NN 0.83.0), lo que limita la portabilidad.
- Los pesos empaquetados no son directamente utilizables en GPUs; requieren desempaquetado previo a bf16.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar el NOTICE y la ficha de google/gemma-4-E4B para condiciones adicionales de uso comercial.
- No hay datos publicados de benchmarks estandar de calidad (MMLU, HumanEval, GSM8K) para esta distribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
