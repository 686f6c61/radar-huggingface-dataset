# Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) afinado para instrucciones y con una ventana de contexto extendida de hasta 1 millon de tokens, orientado a tareas conversacionales de contexto largo.

La relevancia de esta publicacion radica en que ofrece un rango amplio de niveles de cuantizacion, desde IQ1_S (1,90 GB) hasta Q8_0 (8,10 GB), con metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y prosa reservada. Esto permite desplegar el modelo en hardware muy modesto (incluso GPUs de 12 GB o Apple Silicon) manteniendo degradaciones medibles y controladas, algo critico cuando se trabaja con contextos de hasta 32K tokens en equipos de consumo.

El repositorio ocupa 68,7 GB en total y acumula 19.734 descargas. La licencia Apache 2.0 del modelo base se mantiene en las cuantizaciones, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens en el modelo base; la model card indica uso practico hasta 32K en GPUs de 12 GB+ |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer denso de la familia Qwen2.5, afinado para instrucciones y extendido a una ventana de contexto de hasta 1 millon de tokens mediante tecnicas de extension de contexto propias de Qwen. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: las variantes GGUF han sido calibradas con imatrix (importance matrix) para minimizar la perdida de calidad en pesos relevantes. La model card reporta metricas objetivas de fidelidad frente a la referencia BF16, con divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada. Por ejemplo, Q4_K_M (4,68 GB) alcanza un KL de 0,020642 y un top-1 del 93,17% en WikiText-2, mientras que Q8_0 (8,10 GB) baja a KL 0,001121 y top-1 98,21%. Las cuantizaciones de 1 y 2 bits muestran degradaciones notables (IQ1_S: KL 1,485093, top-1 48,67%).

## Capacidades

- Generacion de texto conversacional en formato instruct, con soporte de turnos multi-turno.
- Razonamiento de contexto largo: el modelo base admite hasta 1M tokens, lo que permite resumir, buscar y razonar sobre documentos extensos.
- Generacion de codigo y matematicas, capacidades heredadas del modelo base Qwen2.5-7B-Instruct.
- Soporte de tool calling y function calling segun las capacidades del modelo base Qwen2.5.
- Capacidades multilingues del modelo base Qwen2.5 (los idiomas concretos no se detallan en la informacion disponible).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- No se mencionan capacidades de vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a la ventana extendida del modelo base, y la variante Q4_K_M (4,68 GB) cabe en una GPU de 12 GB para despliegues economicos.
- Analisis de documentos extensos: con hasta 1M tokens de contexto en el modelo base, es adecuado para resumir contratos, informes o expedientes completos sin troceado agresivo, usando Q8_0 si se dispone de 12 GB+ de VRAM.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revision de parches o generacion de tests, desplegado con llama.cpp en servidores modestos.
- Asistentes locales en Apple Silicon: la model card indica compatibilidad con Macs de Apple Silicon hasta 32K de contexto usando Q8_0 (8,1 GB), ideal para asistentes de escritorio privados sin conexion.
- Prototipado rapido en portatiles: las variantes IQ3_S (3,50 GB) o Q3_K_M (3,81 GB) permiten ejecutar el modelo en GPUs consumer de 6-8 GB con calidad razonable (top-1 ~87-88% en WikiText-2).
- RAG sobre corpus grandes: la combinacion de contexto largo y cuantizacion ligera (Q4_K_S, 4,46 GB) facilita montar sistemas de recuperacion aumentada con ventanas amplias en hardware de gama media.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a investigadores elegir el punto de equilibrio tamano/calidad para sus experimentos.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K) del modelo base, pero si metricas de fidelidad de las cuantizaciones frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,90 GB | 1,485093 | 48,67% | 1,672595 | 44,55% |
| IQ1_M | 2,04 GB | 0,913796 | 59,44% | 1,034390 | 55,97% |
| IQ2_XXS | 2,27 GB | 0,600610 | 67,24% | 0,626256 | 65,92% |
| IQ2_XS | 2,47 GB | 0,370276 | 73,75% | 0,380735 | 73,21% |
| IQ2_S | 2,60 GB | 0,314975 | 75,84% | 0,313508 | 75,14% |
| IQ2_M | 2,78 GB | 0,244898 | 78,22% | 0,235439 | 77,95% |
| Q2_K | 3,02 GB | 0,214133 | 78,13% | 0,206146 | 79,47% |
| IQ3_XXS | 3,11 GB | 0,131693 | 83,94% | 0,124959 | 83,15% |
| IQ3_S | 3,50 GB | 0,082490 | 86,94% | 0,070356 | 87,44% |
| IQ3_M | 3,57 GB | 0,082897 | 87,03% | 0,070058 | 87,70% |
| Q3_K_M | 3,81 GB | 0,064945 | 88,12% | 0,059413 | 89,04% |
| IQ4_XS | 4,22 GB | 0,027086 | 92,13% | 0,025039 | 92,48% |
| IQ4_NL | 4,44 GB | 0,026101 | 92,28% | 0,024064 | 92,43% |
| Q4_K_S | 4,46 GB | 0,025255 | 92,59% | 0,022123 | 92,75% |
| Q4_K_M | 4,68 GB | 0,020642 | 93,17% | 0,017997 | 93,38% |
| Q5_K_M | 5,44 GB | 0,007809 | 95,55% | 0,007408 | 95,89% |
| Q6_K | 6,25 GB | 0,003250 | 96,89% | 0,003586 | 96,84% |
| Q8_0 | 8,10 GB | 0,001121 | 98,21% | 0,001272 | 98,04% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~2 GB para IQ1_S hasta ~8,1 GB para Q8_0, mas overhead de contexto KV; la model card indica que Q8_0 cabe en GPUs de 12 GB o superiores con hasta 32K de contexto.
- GPU recomendadas: la model card menciona explicitamente GPUs de 12 GB+ (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) y Apple Silicon Macs. No se mencionan A100 ni H100, aunque son compatibles por exceso de capacidad.
- Cabe en GPU consumer: si, desde GPUs de 6-8 GB con cuantizaciones IQ3/Q3 y hasta 12 GB con Q8_0 para contexto extendido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y otros frontends compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF | ~7,6B | Hasta 1M (base); 32K practico en 12 GB | GGUF | Apache 2.0 | Cuantizaciones imatrix con metricas KL publicadas |
| Qwen/Qwen2.5-7B-Instruct-1M (original) | ~7,6B | Hasta 1M | safetensors | Apache 2.0 | Modelo base en BF16; requiere ~15 GB en FP16/BF16 |
| Cuantizaciones GGUF de Qwen2.5-7B-Instruct (sin 1M) | ~7,6B | 128K tipico | GGUF | Apache 2.0 | Ventana de contexto menor; sin metricas KL publicadas en la informacion disponible |
| Otros modelos 7B con contexto largo (por ejemplo, variantes 1M de la competencia) | ~7-8B | Variable | GGUF/safetensors | Variable | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS) presentan degradaciones severas: IQ1_S solo alcanza un 48,67% de acuerdo top-1 en WikiText-2, lo que las hace inadecuadas para tareas de precision.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en contextos muy largos donde la atencion se diluye; se recomienda validar salidas en produccion.
- Aunque el modelo base soporta hasta 1M tokens, la model card advierte que el uso practico en GPUs de 12 GB se limita a 32K de contexto; superar ese umbral exige mas VRAM o tecnicas de offloading.
- Los idiomas soportados no se detallan en la informacion proporcionada; conviene verificar el comportamiento multilingue del modelo base antes de desplegarlo en escenarios no ingleses.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2.5-7B-Instruct-1M por si hubiera condiciones adicionales.
- El repositorio ocupa 68,7 GB, lo que puede ser un inconveniente para descargas en entornos con ancho de banda limitado; conviene descargar solo la cuantizacion necesaria.
- No se han publicado benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) para estas cuantizaciones; las metricas KL y top-1 miden fidelidad frente al BF16, no calidad absoluta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
