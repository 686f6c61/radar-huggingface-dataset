# Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es una cuantizacion empaquetada del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, publicada por Xylolabs, pensada para ejecutarse en aceleradores Tenstorrent Wormhole y Blackhole (NPUs con arquitectura Tensix) mediante las pilas tt-metal, ttnn y tt-forge. El modelo resuelve el problema de desplegar un LLM de 14 B de parametros en hardware no-GPU de Tenstorrent con pesos en formato block-floating-point (bfloat4_b para el MLP y bfloat8_b para la atencion en la variante BFP4, o bfloat8_b en atencion y MLP en la variante BFP8).

La relevancia de esta publicacion radica en que ofrece pesos preempaquetados y trazados para tensix-runner (v0.4.0 o posterior), con cifras de rendimiento medidas en TT-QuietBox 2 (Blackhole p300c) y una perdida de fidelidad cuantificada (KL medio de 0,01849 para BFP4 y 0,00046 para BFP8 sobre 12.104 posiciones de texto en ingles y coreano). El modelo cubre la tarea de generacion de texto en 11 idiomas y mantiene la licencia Apache 2.0 del modelo base.

Al ser una cuantizacion dirigida a un backend especifico (Tensix/ttnn), no es un checkpoint generico de PyTorch para GPU: su uso en transformers, vLLM o llama.cpp no esta soportado por el autor y requiere el flujo tensix-runner o el desempaquetado a BF16 mediante tensix-bfp-gptq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral-3-14B-Instruct-2512; decoder de texto), con pesos en block-floating-point Tensix |
| Parametros totales | 14 B (segun el nombre del modelo base; recuento no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block-floating-point: bfloat4_b (MLP) + bfloat8_b (atencion) en la carpeta text-bfp4-packed; bfloat8_b (atencion y MLP) en text-bfp8-packed; resto de tensores en BF16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 (con la clausula adicional del modelo base sobre no infringir derechos de terceros) |
| Formato de pesos | safetensors empaquetados para Tensix (carpetas text-bfp4-packed y text-bfp8-packed); desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (post-training quantization) del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, un transformer decoder de 14 B de parametros. No se ha reentrenado: la model card no describe datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO para esta version, ya que esos detalles pertenecen al modelo base. La innovacion tecnica de esta publicacion es el esquema de cuantizacion en block-floating-point orientado a los bloques Tensix: los tensores del MLP se almacenan como bfloat4_b y los de atencion como bfloat8_b (o ambos como bfloat8_b en la variante BFP8), lo que reduce el tamano empaquetado a 10,593 GB (BFP4) y 15,627 GB (BFP8).

El proceso de cuantizacion se realiza con la herramienta tensix-bfp-gptq del propio autor, que tambien permite desempaquetar los pesos a BF16. La fidelidad de la cuantizacion se mide con divergencia KL frente a la referencia en FP32 sobre 12.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat): 0,01849 para BFP4 y 0,00046 para BFP8. Ademas, las pruebas de generacion con decodificacion greedy en Blackhole p300c coinciden con la referencia FP32 en 32 de 32 pasos.

## Capacidades

- Generacion de texto autoregresiva en modo decoder, con soporte de plantilla de chat heredada del modelo Instruct del que deriva.
- Razonamiento y generacion de codigo: capacidades propias del modelo base Ministral-3-14B-Instruct-2512, no reentrenadas en esta version.
- Soporte multilingue en 11 idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.
- Ejecucion en aceleradores Tenstorrent Wormhole y Blackhole mediante tensix-runner (trazado, decodificacion con batch 1 y opcionalmente tensor parallelism segun numero de chips).
- Compatibilidad con oTensix bajo el nombre ministral3:14b.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, vision, audio ni modo de razonamiento explicito (etiquetas think) para esta cuantizacion.

## Casos de uso

- Despliegue en aceleradores Tenstorrent en lugar de GPU: el modelo permite servir un LLM de 14 B en TT-QuietBox 2 con hasta 4 chips Blackhole, obteniendo 28,86 tok/s en decodificacion con BFP4 y 4 chips, con un consumo sostenido de 200,6 W (6,997 J/token).
- Servicios de generacion de texto en produccion con requisitos de eficiencia energetica: la variante BFP4 reduce el consumo a 3,222 J/token en un solo chip Blackhole (74,8 W), adecuada para entornos con restricciones de potencia.
- Evaluacion comparativa de hardware NPU frente a GPU: util como banco de pruebas reproducible (pp512 y tg128 a distintas profundidades de contexto d=0 y d=4096) para medir el rendimiento de tt-metal/ttnn.
- Aplicaciones multilingues en europa y Asia: cubre 11 idiomas, incluidos espanol, frances, aleman, arabe, chino, japones y coreano, lo que permite usarlo en traduccion, resumen y atencion al cliente multilingue.
- Investigacion en cuantizacion block-floating-point: el checkpoint ofrece metricas de KL y comparativas BFP4 frente a BFP8, util para estudiar el compromiso entre precision y tamano en formatos bfloat4_b/bfloat8_b.
- Prototipado mediante oTensix o tensix-runner con integracion en pipelines de agentes de programacion: la model card incluye un prompt de arranque rapido para agentes que ejecutan el modelo directamente sobre el hardware.
- Generacion de codigo asistida en entornos de desarrollo sobre NPU: se puede integrar el modelo base Instruct a traves de tensix-runner como backend local para autocompletado y asistencia de codigo, siempre que se valide la calidad frente a la referencia BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). La model card incluye unicamente metricas de fidelidad de cuantizacion y de rendimiento de inferencia:

| Metrica | BFP4 (1 chip) | BFP4 (4 chips) | BFP8 (1 chip) | BFP8 (4 chips) |
|---|---:|---:|---:|---:|
| Tamano empaquetado (GB) | 10,593 | 10,593 | 15,627 | 15,627 |
| KL medio | 0,01849 | 0,01849 | 0,00046 | 0,00046 |
| pp512 (tok/s) | 3.179,01 | 4.238,19 | 3.173,27 | 4.211,81 |
| tg128 d=0 (tok/s) | 23,32 | 28,86 | 20,77 | 28,72 |
| tg128 d=4096 (tok/s) | 22,07 | 27,01 | 19,78 | 26,89 |
| Sostenido (tok/s) | 23,23 | 28,67 | 20,66 | 28,55 |
| Potencia (W) | 74,8 | 200,6 | 70,6 | 203,3 |
| Energia (J/token) | 3,222 | 6,997 | 3,420 | 7,123 |

Mediciones en Blackhole p300c (180 W TDP), batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0 y tensix-runner de 2026-12-19; con 4 chips se usa TP4 con FABRIC_1D_RING. Todas las filas coinciden con la referencia FP32 en 32 de 32 pasos greedy. No se proporcionan resultados de benchmark de calidad (MMLU, GSM8K, HumanEval) ni comparativas de rendimiento con otros backends.

## Requisitos de hardware

- Aceleradores objetivo: NPUs Tenstorrent Wormhole y Blackhole (por ejemplo, TT-QuietBox 2 con chips p300c de 180 W TDP). No esta disenado para GPU NVIDIA/AMD en su formato empaquetado.
- Memoria: los pesos empaquetados ocupan 10,593 GB (BFP4) o 15,627 GB (BFP8); el tamano total del repositorio es de 23,5 GB, lo que incluye ambas variantes. La VRAM o memoria HBM necesaria en GPU no es aplicable a este formato.
- Escalado: funcionan 1, 2 o 4 chips Blackhole; el autor usa tensor parallelism TP4 con FABRIC_1D_RING para 4 chips.
- Opciones de despliegue: tensix-runner v0.4.0 o superior, oTensix (nombre ministral3:14b) y el flujo de desempaquetado a BF16 mediante tensix-bfp-gptq (`python -m tensix_bfp.packed unpack`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este checkpoint.
- Latencia y throughput: en Blackhole p300c se han medido 3.173-4.238 tok/s en prefill pp512 y 19,78-28,86 tok/s en decodificacion segun variante, chips y profundidad de contexto; la primera ejecucion compila los kernels y es mas lenta.
- Consumo: 70,6-203,3 W segun chips y variante, con un coste energetico de 3,222-7,123 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---:|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP (BFP4) | 14 B | no disponible | bfloat4_b (MLP) + bfloat8_b (atencion) | Apache 2.0 | Tenstorrent Tensix (Wormhole/Blackhole) |
| Xylolabs text-BFP8 (misma familia) | 14 B | no disponible | bfloat8_b (atencion y MLP) | Apache 2.0 | Tenstorrent Tensix; KL 0,00046 frente a 0,01849, pero 15,627 GB vs 10,593 GB |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 (base) | 14 B | no disponible | BF16 | Apache 2.0 | GPU / NPU segun backend del modelo base |

No se dispone en la informacion proporcionada de resultados de benchmarks de calidad ni de comparativas frente a otros modelos de 14 B, por lo que no es posible contrastar el rendimiento mas alla de las metricas de cuantizacion y de inferencia del propio autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; el modelo hereda los sesgos del modelo base Ministral-3-14B-Instruct-2512-BF16, pero no se detallan.
- Riesgo de alucinacion: no se cuantifica en la model card; la cuantizacion introduce una divergencia adicional medida en KL (0,01849 en BFP4 y 0,00046 en BFP8) y las pruebas de fidelidad solo cubren 32 pasos greedy, por lo que no se garantiza equivalencia con BF16 en generaciones largas.
- Limitacion de hardware: solo funciona en NPUs Tenstorrent Wormhole y Blackhole con tensix-runner; no es portable a GPU ni a backends estandar sin desempaquetar a BF16 con tensix-bfp-gptq.
- Restriccion de licencia: Apache 2.0 con la clausula anadida del modelo base de no usar el modelo de forma que infrinja, se apropie indebidamente o vulnere derechos de terceros, incluidos derechos de propiedad intelectual.
- Contexto e idiomas: la longitud de contexto no esta indicada en la model card; el soporte de 11 idiomas se hereda del modelo base, pero no se aportan pruebas de calidad por idioma.
- Advertencia de produccion: la primera ejecucion compila kernels y es mas lenta; ademas, el modelo es un proyecto comunitario independiente no afiliado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- Calidad del modelo base: al ser una cuantizacion post-entrenamiento, cualquier limitacion del modelo base (razonamiento, codigo, seguridad) se mantiene.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
