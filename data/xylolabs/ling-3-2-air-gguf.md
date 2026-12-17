# Xylolabs/Ling-3.2-air-GGUF

## Resumen

Ling-3.2-air GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal inclusionAI/Ling-3.2-air, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de tipo Mixture of Experts (MoE) con arquitectura image-text-to-text, orientado a tareas conversacionales y de comprension de imagen y texto en ingles y chino.

El paquete incluye pesos cuantizados en rangos que van de Q2_K (45,87 GB) a Q8_0 (135,63 GB), junto con un proyector multimodal `mmproj-Ling-3.2-air-F16.gguf` (874,64 MB) y un fichero de calibracion `Ling-3.2-air-2m.imatrix` (975,29 MB). La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo o en GPU de gama profesional mediante cuantizacion de 2 a 8 bits, con datos de degradacion medidos frente a los pesos originales en BF16.

La licencia declarada es MIT, heredada del modelo base, lo que facilita su uso comercial. El repositorio tiene 11.331 descargas y 678,2 GB de tamano total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 127.486.405.600 (~127,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun la tabla de hardware (32K en configuracion con offload a CPU) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (dividido en 1 a 4 partes segun cuantizacion), proyector multimodal mmproj F16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con capacidad multimodal de entrada (image-text-to-text). Los metadatos del Hub indican 127.486.405.600 parametros totales en los pesos completos. No se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos, la composicion del dataset de entrenamiento, el volumen de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el propio proceso de cuantizacion: Xylolabs proporciona metricas de divergencia KL y acuerdo top-1 frente a los pesos originales en BF16 sobre tres conjuntos (WikiText-2, Chat y Held-out), lo que permite evaluar la degradacion de cada nivel de cuantizacion. La cuantizacion Q8_0 mantiene un KL de 0,013439 en WikiText-2 con un 95,93% de acuerdo top-1, mientras que Q2_K sube a 0,257141 de KL y baja al 81,54% de acuerdo top-1. El modelo requiere llama.cpp b11156 o superior y soporta offload de expertos MoE a CPU mediante el parametro `--n-cpu-moe`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagen combinada con texto (pipeline image-text-to-text) mediante el proyector multimodal mmproj.
- Razonamiento y respuesta multi-turno con contexto de hasta 256K tokens en configuraciones de GPU con memoria suficiente.
- Ejecucion en llama.cpp con backend CUDA, Metal o CPU.
- Soporte de plantillas de chat mediante `--jinja`.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas usando llama-server con el proyector mmproj, adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Analisis de documentos con imagenes en chino e ingles: extraccion de informacion de capturas, formularios o graficos combinando el contexto de 256K tokens con la entrada visual.
- Despliegue en estacion de trabajo con GPU profesional: con una RTX PRO 6000 Blackwell de 96 GB se puede ejecutar Q4_K_M (77,6 GB) con contexto de 256K, lo que permite procesar libros o expedientes completos en una sola pasada.
- Servicio de inferencia en DGX Spark o Apple M5 Max con memoria unificada de 128 GB: ejecucion de Q5_K_M (97,6 GB) con contexto de 256K para aplicaciones de analisis multimodal de alta calidad.
- Entornos de memoria limitada con offload a CPU: en GPU de 24-48 GB se puede ejecutar Q2_K con `--n-cpu-moe 43` y contexto de 32K, util para prototipado y pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 permiten elegir el nivel de cuantizacion segun el compromiso entre calidad y memoria disponible en produccion.
- Procesamiento batch en servidores B200/B300: con Q8_0 (135,6 GB) y contexto de 256K se maximiza la fidelidad respecto al modelo original para tareas de evaluacion o generacion de datos sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas de fidelidad de cuantizacion frente a los pesos BF16 originales:

| Cuantizacion | Partes | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4 | 135,63 GB | 0,013439 | 95,93% | 0,019299 | 95,65% | 0,012510 | 94,92% |
| Q6_K | 3 | 111,43 GB | 0,016179 | 95,49% | 0,020734 | 95,33% | 0,014010 | 94,78% |
| Q5_K_M | 3 | 97,59 GB | 0,020138 | 94,85% | 0,025993 | 95,02% | 0,014973 | 94,45% |
| Q4_K_M | 3 | 77,56 GB | 0,039148 | 92,78% | 0,029733 | 94,29% | 0,023111 | 93,28% |
| Q4_K_S | 2 | 75,67 GB | 0,049425 | 91,79% | 0,040147 | 93,10% | 0,031694 | 91,94% |
| IQ4_XS | 2 | 71,07 GB | 0,057970 | 91,07% | 0,045265 | 92,37% | 0,036878 | 91,00% |
| Q3_K_M | 2 | 61,50 GB | 0,127627 | 87,21% | 0,085816 | 89,53% | 0,075933 | 87,98% |
| Q2_K | 1 | 45,87 GB | 0,257141 | 81,54% | 0,134314 | 86,28% | 0,135815 | 83,80% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 45,87 GB (Q2_K) hasta 135,63 GB (Q8_0) solo para pesos, mas el proyector multimodal (874,64 MB) y la cache KV.
- GPU recomendadas segun la model card:
  - Una H100 de 80 GB: Q3_K_M (61,5 GB) con contexto de 256K.
  - RTX PRO 6000 Blackwell de 96 GB: Q4_K_M (77,6 GB) con contexto de 256K.
  - GPU de 141 GB: Q6_K (111,4 GB) con contexto de 256K.
  - B200, B300 o M5 Ultra de 192-512 GB: Q8_0 (135,6 GB) con contexto de 256K.
  - DGX Spark o M5 Max con 128 GB de memoria unificada: Q5_K_M (97,6 GB) con contexto de 256K.
- GPU de consumo: en 24-48 GB se puede ejecutar Q2_K con offload de expertos a CPU (`--n-cpu-moe 43`) y contexto de 32K.
- Opciones de despliegue: llama.cpp (llama-server) b11156 o superior, con backends CUDA, Metal y CPU. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin cuantizar inclusionAI/Ling-3.2-air, del que esta publicacion es una version cuantizada.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs/Ling-3.2-air-GGUF | ~127,5 B totales (MoE) | hasta 256K | MIT | GGUF cuantizado |
| inclusionAI/Ling-3.2-air | ~127,5 B totales (MoE) | no disponible | MIT | pesos originales (BF16) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declaran soporte para ingles y chino; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion Q2_K degrada notablemente la calidad (81,54% de acuerdo top-1 en WikiText-2 frente al 95,93% de Q8_0), por lo que no es adecuada para tareas que requieran alta fidelidad.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El contexto maximo de 256K depende de la memoria disponible; en configuraciones con offload a CPU se reduce a 32K.
- Requiere llama.cpp b11156 o superior; versiones anteriores pueden no cargar correctamente los ficheros divididos o el proyector multimodal.
- El repositorio ocupa 678,2 GB, lo que implica un coste de almacenamiento considerable si se descargan todas las cuantizaciones.
- La licencia MIT se hereda de la model card original; conviene verificar el fichero NOTICE del repositorio para confirmar las atribuciones del modelo fuente antes de un despliegue comercial.
- No se dispone de informacion sobre parametros activos, por lo que no se puede estimar con precision el coste computacional por token en inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Fichero de benchmarks: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/blob/main/BENCHMARKS.md
- Grafico de KL medio: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/resolve/main/accuracy-top1-dark.png
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
