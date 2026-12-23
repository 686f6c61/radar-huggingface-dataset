# Xylolabs/gemma-4-31B-Tensix-BFP8

## Resumen

Xylolabs/gemma-4-31B-Tensix-BFP8 es una cuantizacion en formato block floating point (BFP) de google/gemma-4-31B, empaquetada en tiles nativos de Tensix para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y esta pensado para ejecutarse con su runtime tensix-runner.

La relevancia de esta ficha radica en que no es un checkpoint generico de transformers, sino un artefacto de despliegue especifico de hardware: los pesos estan reorganizados en tiles Tensix y cuantizados con bfloat8_b (y bfloat4_b en la variante BFP4), de modo que la inferencia se realiza en NPU en lugar de GPU. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal, aunque las mediciones publicadas se refieren a la ruta de texto.

El repositorio ocupa 58,7 GB e incluye dos carpetas: bfp8-packed (37,941 GB empaquetados, KL medio de 0,00154 frente a BF16) y bfp4-packed (27,537 GB, KL medio de 0,02813). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-31B; pesos empaquetados en tiles Tensix) |
| Parametros totales | no disponible (el nombre indica 31B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas de rendimiento usan max_seq=4224) |
| Tipos de cuantizacion | block floating point: bfloat8_b (atencion y MLP en BFP8), bfloat4_b (MLP en BFP4), resto en bf16 |
| Idiomas soportados | no disponible (el calculo de KL cubre posiciones en ingles y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas bfp8-packed y bfp4-packed) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base google/gemma-4-31B en la informacion proporcionada: no se detalla si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo etapas de RLHF o DPO. Tampoco se documenta el metodo de cuantizacion mas alla de la referencia a block floating point y a las etiquetas bfloat8_b y bfloat4_b.

Lo que si se documenta es el proceso de cuantizacion y empaquetado: los pesos de atencion y MLP se convierten a bfloat8_b (o bfloat4_b para el MLP en la variante BFP4), el resto permanece en bf16 y todo se reorganiza en tiles Tensix. La fidelidad de la cuantizacion se mide con divergencia KL frente al modelo en BF16 sobre 8.184 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,00154 para BFP8 y 0,02813 para BFP4. Existe una utilidad de desempaquetado a BF16 mediante `python -m tensix_bfp.packed unpack`.

## Capacidades

- Generacion de texto en la ruta de texto, con paridad greedy de 32/32 frente a la referencia en la mayoria de configuraciones medidas.
- Pipeline declarado image-text-to-text, lo que implica soporte multimodal de imagen y texto en el modelo base; no se detallan las capacidades de vision en la informacion disponible.
- Razonamiento y generacion autoregresiva estandar; el modelo base se distribuye sin plantilla de chat ("Pretrained model without a chat template").
- Soporte multilingue no documentado; las evaluaciones de cuantizacion incluyen ingles y coreano.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner, con soporte de paralelismo de tensor (TP2, TP4).

## Casos de uso

- Inferencia de texto en NPU Tenstorrent: el caso principal del artefacto es ejecutar gemma-4-31B en Wormhole o Blackhole con tensix-runner, aprovechando el empaquetado en tiles para evitar conversion en tiempo de ejecucion.
- Despliegue en entornos con restricciones de potencia: las mediciones en Blackhole p300c a 180 W TDP muestran 4,585 J/tok en BFP4 con un chip, lo que resulta adecuado para instalaciones con presupuesto energetico limitado.
- Servicio de generacion con paralelismo de tensor: con TP4 en BFP4 se alcanzan 44,55 tok/s sostenidos en tg512, util para servir un modelo de 31B en un nodo TT-QuietBox 2.
- Evaluacion de cuantizacion block floating point: la carpeta BFP8, con KL de 0,00154, sirve como referencia para estudiar el impacto de BFP4 frente a BFP8 en tareas de texto.
- Investigacion en aceleradores alternativos: el modelo permite comparar throughput y eficiencia energetica de NPU Tenstorrent frente a GPU en un modelo multimodal de 31B.
- Prototipado multimodal en hardware Tenstorrent: al declararse pipeline image-text-to-text, puede emplearse para experimentar con entrada de imagen y texto, aunque no se documentan metricas de la ruta de vision.
- Uso como base para ajuste posterior: al estar bajo Apache 2.0 y ofrecer utilidad de desempaquetado a BF16, los pesos pueden recuperarse en precision completa para fine-tuning fuera de la NPU.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole p300c a 180 W TDP, decodificacion trazada con `--kernels`, batch 1, decodificacion simple, max_seq=4224, ruta de texto:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| bfp4-packed | 1 | 696,48 | 17,27 | 16,22 | 18,23 | 83,6 | 4,585 | 32/32 greedy (0,999993) |
| bfp4-packed | 2 (TP2) | 1.321,09 | 30,07 | 28,04 | 31,08 | 157,1 | 5,055 | 31+1/32 greedy (0,999991) |
| bfp8-packed | 2 (TP2) | 679,21 | 22,39 | 21,36 | 23,27 | 152,6 | 6,559 | 32/32 greedy (0,999992) |
| bfp4-packed | 4 (TP4) | 1.444,11 | 40,57 | 38,88 | 44,55 | 277,1 | 6,221 | 31+1/32 greedy (0,999991) |
| bfp8-packed | 4 (TP4) | 741,92 | 30,13 | 28,30 | 34,78 | 278,9 | 8,019 | 31+1/32 greedy (0,999992) |

Fidelidad de cuantizacion (KL medio frente a BF16 sobre 8.184 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| bfp4-packed | 27,537 | 0,02813 |
| bfp8-packed | 37,941 | 0,00154 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (chips Blackhole p300c en las mediciones). No es un checkpoint para GPU convencional sin desempaquetado previo a BF16.
- Tamano empaquetado: 37,941 GB para BFP8 y 27,537 GB para BFP4; el repositorio completo ocupa 58,7 GB.
- Configuraciones medidas: 1, 2 (TP2) y 4 (TP4) chips Blackhole; la variante BFP4 con un solo chip es la unica configuracion de un chip documentada.
- VRAM en GPU: no disponible. La informacion no proporciona estimaciones de memoria para GPU; el artefacto esta empaquetado para Tensix.
- Despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner) y la guia del Model Zoo de Xylolabs. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: segun la tabla de benchmarks; en TP4 BFP4 se alcanzan 1.444,11 tok/s en pp512 y 44,55 tok/s en tg512 sostenido con 277,1 W.
- Eficiencia energetica: 4,585 J/tok en BFP4 con un chip; 8,019 J/tok en BFP8 con TP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-Tensix-BFP8 | no disponible (nombre: 31B) | no disponible | safetensors empaquetados en tiles Tensix, BFP8/BFP4 | apache-2.0 | Hugging Face, 37 descargas |
| google/gemma-4-31B | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Xylolabs/gemma-4-31B-Tensix-BFP4 | no disponible (nombre: 31B) | no disponible | tiles Tensix, BFP4 | apache-2.0 | misma familia de repositorio |

La comparativa con alternativas de terceros (por ejemplo, cuantizaciones GGUF o AWQ del mismo modelo base) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos estan empaquetados en tiles Tensix y requieren NPU Tenstorrent y tensix-runner; no son cargables directamente en transformers estandar pese a la etiqueta de libreria.
- Perdida de precision: BFP8 presenta un KL medio de 0,00154 y BFP4 de 0,02813 frente a BF16; la variante BFP4 es notablemente menos fiel, aunque mantiene paridad greedy de 31+1/32 en TP2 y TP4.
- Sin plantilla de chat: el modelo se distribuye como pretrained sin chat template, por lo que no esta listo para uso conversacional sin adaptacion.
- Capacidades multimodales no verificadas: el pipeline es image-text-to-text, pero los benchmarks publicados solo cubren la ruta de texto.
- Idiomas: no se declara lista de idiomas soportados; las evaluaciones de KL solo cubren ingles y coreano.
- Contexto: no se documenta la longitud de contexto maxima; las pruebas se limitan a max_seq=4224.
- Licencia: Apache 2.0 con cambios listados en NOTICE; conviene revisar el NOTICE antes de uso comercial.
- Proyecto comunitario: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Recuento de parametros sin verificar: el tamano de 31B proviene del nombre y no debe usarse para inferir requisitos de memoria.
- Adopcion muy baja: 37 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md dentro del repositorio del modelo
- Licencia: LICENSE dentro del repositorio del modelo
