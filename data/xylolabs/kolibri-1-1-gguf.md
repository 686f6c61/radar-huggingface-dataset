# Xylolabs/Kolibri-1.1-GGUF

## Resumen

Kolibri-1.1-GGUF es la versión cuantizada en formato GGUF del modelo Kolibri-1.1 de Aleph-Alpha, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 75.112.665.344 parámetros totales y licencia Apache 2.0, orientado a generación de texto conversacional en alemán e inglés. La relevancia de esta publicación radica en que ofrece una batería de cuantizaciones optimizadas con importance matrix (imatrix) que reducen el tamaño de los ficheros respecto a los cuantizados originales del autor, manteniendo matrices no-expertas en Q8_0 para preservar calidad.

El paquete incluye ocho cuantizaciones que van desde Q8_0 (79,95 GB) hasta Q2_K (27,54 GB), además de un fichero imatrix de 839,47 MB calibrado sobre 1,49 millones de tokens de texto alemán e inglés más 0,46 millones de tokens de chat y refuerzo en alemán. Esta gradación permite desplegar el modelo desde una única GPU H100 de 80 GB hasta configuraciones con offload parcial de expertos a RAM del sistema en GPUs de consumo como la RTX 4090 o la RTX 5090.

Una advertencia técnica importante: estos ficheros requieren una compilación de llama.cpp a partir del PR #32891, ya que la rama master solo carga Kolibri-1 y no Kolibri-1.1. El modelo está pensado para conversación multi-turno con soporte de plantilla Jinja y una ventana de contexto que, según la tabla de hardware del autor, alcanza los 256K tokens en configuraciones con suficiente memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer con expertos enrutados y expertos compartidos |
| Parametros totales | 75.112.665.344 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K tokens (segun tabla de hardware del autor); 32K en configuraciones con offload |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero imatrix aparte |

## Arquitectura y entrenamiento

Kolibri-1.1 es un modelo de mezcla de expertos (MoE) según la etiqueta `moe` de la model card. La estructura de cuantización revela detalles de su arquitectura interna: el proceso mantiene en Q8_0 todas las matrices no-expertas (atención, expertos compartidos, las FFN densas de las capas 0 y 1 y el embedding) y degrada un tipo únicamente los tensores de expertos enrutados de las capas intermedias. Esto confirma que el modelo combina capas densas iniciales con capas MoE posteriores y emplea expertos compartidos además de expertos enrutados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo base es Aleph-Alpha/Kolibri-1.1, y esta publicación es una conversión a GGUF con cuantización asistida por importance matrix. La imatrix cubre 1,49 millones de tokens de texto alemán e inglés más 0,46 millones de tokens de chat y refuerzo en alemán, lo que orienta la calibración hacia el uso conversacional bilingüe.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`) para el formateo de mensajes.
- Procesamiento bilingüe alemán e inglés.
- Razonamiento y generación de texto general (pipeline `text-generation`).
- Capacidad de ejecución en llama.cpp con offload de expertos a CPU (`--n-cpu-moe`), lo que permite servir el modelo con memoria mixta GPU+RAM.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en alemán para atención al cliente: el modelo puede gestionar diálogos multi-turno con contexto largo (hasta 256K tokens en configuraciones con memoria suficiente), lo que permite mantener historiales extensos de conversación y documentación de referencia en la misma ventana.
- Generación de contenido editorial bilingüe alemán-inglés: adecuado para redacción y traducción asistida entre ambos idiomas, dado que son los dos idiomas declarados y sobre los que se calibró la imatrix.
- Despliegue en estación de trabajo con GPU de consumo: con la cuantización Q4_K_M (45,48 GB) y offload de expertos a RAM (`--n-cpu-moe 50`), el modelo puede ejecutarse en una RTX 4090 o RTX 5090 de 24-32 GB, lo que facilita prototipado local sin infraestructura de centro de datos.
- Servicio de inferencia en una única GPU H100: con Q6_K (61,72 GB) cabe en 80 GB y permite servir con 256K de contexto, adecuado para backends de chat con sesiones largas.
- Procesamiento de documentos largos en alemán: la ventana de 256K tokens permite resumir o extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Investigación sobre cuantización MoE: el paquete incluye métricas de divergencia KL y acuerdo top-1 por cuantización, lo que lo convierte en un caso de estudio útil para evaluar el impacto de la cuantización en modelos de mezcla de expertos.
- Evaluación comparativa de calidad por tamaño: los ficheros Q8_0 a Q2_K permiten a un equipo medir el compromiso entre tamaño en disco, velocidad y fidelidad respecto a los pesos BF16 originales.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cada cuantización frente a los pesos originales en BF16 (divergencia KL y acuerdo top-1 en WikiText-2, chat, conjunto reservado y alemán):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Aleman KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 79,95 GB | 0,033185 | 93,09% | 0,027771 | 93,78% | 0,033388 | 92,47% | 0,022904 | 93,71% |
| Q6_K | 61,72 GB | 0,037349 | 92,38% | 0,029260 | 93,84% | 0,033871 | 92,59% | 0,023578 | 92,86% |
| Q5_K_M | 53,36 GB | 0,038642 | 92,38% | 0,035284 | 93,35% | 0,036133 | 92,55% | 0,024266 | 93,12% |
| Q4_K_M | 45,48 GB | 0,042334 | 91,57% | 0,039790 | 92,90% | 0,042232 | 91,39% | 0,029751 | 92,49% |
| Q4_K_S | 42,75 GB | 0,043994 | 91,62% | 0,039677 | 92,53% | 0,042005 | 91,45% | 0,033432 | 92,02% |
| IQ4_XS | 40,14 GB | 0,050141 | 90,99% | 0,039278 | 92,88% | 0,045060 | 91,08% | 0,037808 | 91,72% |
| Q3_K_M | 35,96 GB | 0,060112 | 89,98% | 0,047926 | 91,47% | 0,055180 | 89,82% | 0,046146 | 90,92% |
| Q2_K | 27,54 GB | 0,109661 | 85,93% | 0,082128 | 87,53% | 0,100483 | 86,69% | 0,089554 | 85,96% |

Nota del autor: los pesos BF16 originales aciertan 6 de 7 preguntas en su conjunto de prueba (fallan en una pregunta sobre "Sally", respondiendo que tiene 2 hermanas).

Velocidad medida en un MacBook Pro de 14 pulgadas con M5 Max de 128 GB, con llama-bench (master 6aee50801 con PR #32891 aplicado) sobre Metal y el fichero Q4_K_M:

| Hardware | Fichero | Prompt processing | Generacion | Contexto |
|---|---|---:|---:|---:|
| MacBook Pro 14" M5 Max, 128 GB | Q4_K_M | pp512: 2689,38 tok/s | tg128: 91,93 tok/s | profundidad 0 |
| MacBook Pro 14" M5 Max, 128 GB | Q4_K_M | pp512: 1527,91 tok/s | tg128: 88,70 tok/s | profundidad 4096 |

No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según la tabla del autor, con KV en f16):
  - 24 GB (RTX 4090 / RTX 3090): offload de expertos a RAM, contexto 32K.
  - 32 GB (RTX 5090): offload, contexto 32K.
  - 48 GB (RTX 6000 Ada o 2 x 24 GB): Q3_K_M (36,0 GB), contexto 256K.
  - 80 GB (una H100): Q6_K (61,7 GB), contexto 256K.
  - 96 GB (RTX PRO 6000 Blackwell GDDR7): Q8_0 (80,0 GB), contexto 256K.
  - 128 GB unificada (DGX Spark, Mac Studio M5 Max): Q8_0, contexto 256K.
  - 141 GB (H200 HBM3e), 192 GB (B200), 256 GB unificada (Mac Studio M5 Ultra), 288 GB (B300 HBM3e): Q8_0, contexto 256K.
- GPU recomendadas: H100, H200, B200, B300 para despliegue completo sin offload; RTX 4090, RTX 3090, RTX 5090 y RTX 6000 Ada con offload o cuantizaciones bajas.
- Cabe en GPU de consumo: sí, con Q4_K_M (45,48 GB) o inferiores y offload de expertos a RAM del sistema mediante `--n-cpu-moe`; en RTX 4090/5090 se recomienda `-ngl 99 --n-cpu-moe 50 -c 32768`.
- Opciones de despliegue: llama.cpp (llama-server, llama-bench) compilado desde el PR #32891; soporta CUDA, Metal y CPU. No se documenta soporte en vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: en M5 Max con Q4_K_M, 2689,38 tok/s de prompt processing a profundidad 0 (1527,91 tok/s a profundidad 4096) y 91,93 tok/s de generación (88,70 tok/s a profundidad 4096). No hay datos de velocidad para GPUs dedicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolibri-1.1-GGUF (Xylolabs) | 75,1 B (MoE) | hasta 256K | Q8_0 a Q2_K, imatrix | Apache 2.0 | Hugging Face, llama.cpp (PR #32891) |
| Aleph-Alpha/Kolibri-1.1 (original) | 75,1 B (MoE) | no disponible | BF16 y Q8_0 propios | Apache 2.0 | Hugging Face |
| Aleph-Alpha/Bienenelfe-1.1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base en los tags) |

La comparación con modelos de otras familias no está disponible en la información proporcionada. Respecto al original de Aleph-Alpha, la versión de Xylolabs ofrece cuantizaciones más pequeñas para cada nivel (Q6_K, Q5_K_M, Q4_K_M, IQ4_XS y Q3_K_M son menores que los ficheros homónimos del autor) manteniendo las matrices no-expertas en Q8_0.

## Limitaciones y advertencias

- Requiere llama.cpp compilado desde el PR #32891; la rama master solo carga Kolibri-1, por lo que los ficheros no funcionan con versiones estándar recientes.
- Solo se declaran alemán e inglés como idiomas soportados; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- La cuantización introduce degradación medible: Q2_K baja al 85,93% de acuerdo top-1 en WikiText-2 y Q3_K_M al 89,98%, frente al 93,09% de Q8_0. Para producción sensible a calidad se recomienda Q5_K_M o superior.
- Los pesos BF16 originales ya fallan en al menos una pregunta de razonamiento simple del conjunto de prueba del autor, lo que sugiere riesgo de errores en razonamiento elemental.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de factualidad en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se aplican también los términos de la model card original de Aleph-Alpha/Kolibri-1.1, que conviene revisar.
- El tamaño del repositorio (387,7 GB) y de los ficheros individuales (hasta 79,95 GB en dos partes) exige planificación de almacenamiento y descarga.
- El offload de expertos a RAM reduce la VRAM necesaria pero incrementa la latencia y depende del ancho de banda de la memoria del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Modelo referenciado en los tags: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/32891
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Kolibri-1.1-GGUF/blob/main/BENCHMARKS.md
