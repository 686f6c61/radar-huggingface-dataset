# Xylolabs/Llama-3.2-3B-GGUF

## Resumen

Llama-3.2-3B-GGUF es un conjunto de cuantizaciones en formato GGUF, calibradas con imatrix, del modelo base `meta-llama/Llama-3.2-3B` de Meta, publicadas por Xylolabs. Su proposito es ofrecer versiones comprimidas del modelo original listas para ejecutarse en `llama.cpp` y ecosistemas compatibles, cubriendo un rango amplio de compromiso entre tamano en disco y fidelidad numerica: desde `IQ1_S` (0,87 GB) hasta `Q8_0` (3,42 GB).

El modelo subyacente tiene 3.212.749.888 parametros (aproximadamente 3,2 mil millones) y esta orientado a generacion de texto. La contribucion de Xylolabs no es un modelo nuevo, sino un reempaquetado cuantizado con calibracion imatrix y con metricas de divergencia KL y acuerdo top-1 publicadas frente a la referencia BF16, lo que permite elegir la cuantizacion adecuada segun presupuesto de memoria y tolerancia a la perdida de precision.

Es relevante ahora porque permite desplegar un modelo de 3,2 B en hardware modesto (GPUs de 6 GB o superiores y Macs con Apple Silicon) manteniendo hasta 32K tokens de contexto con `Q8_0`, y porque expone una tabla de calidad medida cuantizacion por cuantizacion, algo que la mayoria de repos GGUF no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: meta-llama/Llama-3.2-3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | hasta 32K tokens segun la model card (usando Q8_0) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se proporcionan detalles de arquitectura ni del proceso de entrenamiento en la informacion disponible. Se trata de una conversion a GGUF y posterior cuantizacion del modelo `meta-llama/Llama-3.2-3B` (revision `13afe512`), con calibracion mediante imatrix para reducir la degradacion en cuantizaciones de baja precision. Los pesos se obtuvieron convirtiendo el modelo original; el repositorio incluye `NOTICE` con la atribucion correspondiente y `LICENSE.txt` con la licencia de Llama 3.2.

La innovacion tecnica destacable de este repositorio es la publicacion de metricas de fidelidad por cuantizacion: divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa retenida (held-out). Esto permite cuantificar la perdida real de cada nivel, por ejemplo `Q4_K_M` (2,02 GB) alcanza 0,024528 de KL y 92,65% de acuerdo top-1 en WikiText-2, mientras que `IQ1_S` (0,87 GB) cae a 2,741080 de KL y 31,03% de acuerdo top-1.

## Capacidades

- Generacion de texto autoregresiva en el mismo esquema que el modelo base Llama 3.2 3B.
- Ejecucion en `llama.cpp` mediante el formato GGUF, incluido el uso directo con `llama-cli -hf Xylolabs/Llama-3.2-3B-GGUF:Q4_K_M`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Etiquetas think: la model card disponible no las menciona; la capacidad de razonamiento no se detalla en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling y agentes: no se documentan capacidades especificas en la model card de esta cuantizacion; dependerian del modelo base.

## Casos de uso

- Inferencia local en portatil con GPU de 6 GB: usar `Q4_K_M` (2,02 GB) o `Q5_K_M` (2,32 GB) con `llama.cpp` para generar texto en local sin conexion, manteniendo un acuerdo top-1 superior al 91% frente al modelo en BF16.
- Despliegue en Macs con Apple Silicon: con `Q8_0` (3,42 GB) se puede trabajar con hasta 32K tokens de contexto aprovechando la memoria unificada y los kernels Metal de `llama.cpp`.
- Prototipado rapido de aplicaciones de generacion de texto: la variante `Q4_K_M` ofrece un buen equilibrio tamano/calidad y arranca en segundos con `llama-cli`, ideal para validar prompts e interfaces antes de pasar a produccion.
- Entornos con restricciones severas de memoria (contenedores, edge, Raspberry Pi con RAM suficiente): las variantes `IQ1_S` a `IQ2_M` (0,87-1,23 GB) permiten ejecutar el modelo aunque con una perdida notable de fidelidad (acuerdo top-1 del 31-73% en WikiText-2), aceptable solo en tareas poco sensibles a la precision.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como banco de pruebas para medir el impacto de cada nivel de cuantizacion (KL y top-1) en un modelo de 3,2 B antes de fijar una politica de cuantizacion para otros modelos.
- Fine-tuning ligero o destilacion con memoria limitada: usar `Q6_K` (2,64 GB) o `Q8_0` como referencia cercana al original (96,89% y 98,68% de acuerdo top-1 en WikiText-2) cuando no haya VRAM para el modelo en BF16.
- Servicio de generacion de texto en CPU: `llama.cpp` permite servir las variantes `Q4_K_M` o `Q5_K_M` en servidores sin GPU usando `llama-server`, con una huella de memoria de 2-3 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 0,87 GB | 2,741080 | 31,03% | 3,173909 | 20,81% |
| IQ1_M | 0,92 GB | 1,887716 | 44,17% | 2,159744 | 34,23% |
| IQ2_XXS | 1,02 GB | 0,967640 | 58,03% | 1,316207 | 46,84% |
| IQ2_XS | 1,10 GB | 0,652527 | 64,78% | 0,878781 | 56,47% |
| IQ2_S | 1,15 GB | 0,478012 | 69,15% | 0,611258 | 62,79% |
| IQ2_M | 1,23 GB | 0,335126 | 73,38% | 0,419703 | 68,27% |
| IQ3_XXS | 1,35 GB | 0,203356 | 79,40% | 0,249075 | 75,44% |
| Q2_K | 1,36 GB | 0,345659 | 73,42% | 0,450136 | 67,64% |
| IQ3_S | 1,54 GB | 0,108809 | 84,49% | 0,131720 | 81,35% |
| IQ3_M | 1,60 GB | 0,083515 | 86,53% | 0,093896 | 83,92% |
| Q3_K_M | 1,69 GB | 0,070606 | 87,19% | 0,077884 | 85,46% |
| IQ4_XS | 1,83 GB | 0,031852 | 91,07% | 0,035228 | 90,12% |
| IQ4_NL | 1,92 GB | 0,031040 | 91,25% | 0,034146 | 90,51% |
| Q4_K_S | 1,93 GB | 0,027127 | 92,01% | 0,030037 | 90,61% |
| Q4_K_M | 2,02 GB | 0,024528 | 92,65% | 0,025705 | 91,30% |
| Q5_K_M | 2,32 GB | 0,009271 | 95,47% | 0,009340 | 94,67% |
| Q6_K | 2,64 GB | 0,004323 | 96,89% | 0,004459 | 96,25% |
| Q8_0 | 3,42 GB | 0,000677 | 98,68% | 0,000849 | 98,21% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde menos de 1 GB adicional sobre la RAM del sistema con `IQ1_S` (0,87 GB de pesos) hasta unos 3,5 GB con `Q8_0` (3,42 GB), mas el overhead de la cache KV para el contexto elegido.
- La model card afirma que cabe en GPUs de 6 GB o superiores y en Macs con Apple Silicon, con hasta 32K de contexto usando `Llama-3.2-3B-Q8_0.gguf` (3,4 GB).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano, cualquier GPU con al menos 6 GB de VRAM (por ejemplo, gamas consumer de 6-8 GB) puede ejecutar las variantes `Q4_K_M` a `Q8_0` con contexto moderado.
- Cabe en GPU consumer: si, segun la model card, en GPUs de 6 GB o superiores; las cuantizaciones de 1,0-1,7 GB (`IQ2_*`, `IQ3_*`) son adecuadas para GPUs de 4 GB (no confirmado en la ficha).
- Opciones de despliegue: `llama.cpp` (CLI, servidor y bindings), Ollama u otros frontales que consuman GGUF (no mencionados explicitamente en la model card), y el Model Zoo de Xylolabs (`modelzoo.xylolabs.com/m/llama-3.2-3b-gguf/`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-GGUF | 3.212.749.888 | hasta 32K | GGUF (18 cuantizaciones) | Llama 3.2 Community License | Hugging Face, 23.640 descargas |
| meta-llama/Llama-3.2-3B | 3.212.749.888 | hasta 128K segun la documentacion publica del modelo base (no confirmado en esta ficha) | pesos originales (safetensors) | Llama 3.2 Community License | Hugging Face (modelo base de este repo) |
| Otras cuantizaciones GGUF de Llama-3.2-3B | 3.212.749.888 | dependiente del repo | GGUF | Llama 3.2 Community License | no disponible (no se encontraron datos en la informacion) |

No se dispone de datos de rendimiento de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de muy baja precision (`IQ1_S`, `IQ1_M`, `IQ2_*`) degradan notablemente la salida: `IQ1_S` solo alcanza un 31,03% de acuerdo top-1 en WikiText-2 y un 20,81% en prosa retenida, lo que las hace inadecuadas para tareas que requieran coherencia o precision.
- Riesgo de alucinacion: inherente al modelo base; el proceso de cuantizacion puede exacerbarlo en niveles bajos de precision.
- Idioma: no se especifica la lista de idiomas soportados en la model card; la cobertura linguistica dependera del modelo base Llama 3.2.
- Contexto: la cifra de 32K mencionada en la model card esta asociada al uso de `Q8_0`; no se confirma el comportamiento en cuantizaciones de menor precision ni el contexto maximo real en todas las configuraciones.
- Licencia: Llama 3.2 Community License, no es una licencia open source permisiva al uso sin condiciones; incluye Acceptable Use Policy y requisitos de atribucion ("Built with Llama"). Es necesario revisar `LICENSE.txt` y `USE_POLICY.md` antes de un uso comercial.
- Repositorio sin likes y con fecha de creacion reciente (2026-12-03) y actualizacion 2026-12-25: conviene verificar la integridad de los archivos y la revision del modelo base (`13afe512`) antes de desplegar en produccion.
- Tamano del repositorio: 29,9 GB, correspondiente a la suma de las 18 cuantizaciones; descargar solo el archivo necesario.
- No se documentan capacidades de tool calling, agentes ni vision en la model card de esta cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/llama-3.2-3b-gguf/
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs con activos y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
