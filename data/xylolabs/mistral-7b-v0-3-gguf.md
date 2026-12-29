# Xylolabs/Mistral-7B-v0.3-GGUF

## Resumen

Mistral-7B-v0.3-GGUF es una conversion al formato GGUF y cuantizacion del modelo base Mistral 7B v0.3 de Mistral AI, publicada por Xylolabs en Hugging Face. El modelo original es un transformer decoder-only de 7.248 millones de parametros (7,24B) con una ventana de contexto de 32K tokens, disenado para generacion de texto en ingles, con soporte adicional declarado de coreano en esta ficha. No es un modelo de chat ni una variante instruct: se trata del checkpoint base, por lo que no incluye plantilla de chat ni alineacion por RLHF en su version original.

La aportacion de Xylolabs no es arquitectonica, sino de empaquetado y cuantizacion: ofrece la familia completa de cuantizaciones GGUF (desde Q8_0 hasta IQ1_S) compatibles con llama.cpp, con tablas de degradacion de calidad frente a BF16 medidas con KL divergence sobre WikiText-2 y un conjunto held-out. Es relevante ahora porque permite ejecutar un modelo de 7B con contexto de 32K en hardware de consumo, con variedad de tamanos que van desde 1,65 GB hasta 7,7 GB, y con metricas objetivas de perdida de precision por cuantizacion que facilitan la eleccion del binario.

El repositorio tiene 63,3 GB en total (todos los ficheros de cuantizacion), 7303 descargas y una licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (denso) |
| Parametros totales | 7.248.023.552 (7,24B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens en el modelo base v0.3; la model card indica que Q8_0 cabe en 16 GB con contexto de 32K |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (metodo imatrix) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral 7B v0.3, un transformer decoder-only denso de 7,24B parametros. La model card del repositorio de Xylolabs no aporta detalles adicionales sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens ni los procesos de alineacion (RLHF/DPO) del modelo original; esos datos corresponden a la documentacion oficial de Mistral AI y no se incluyen en la informacion disponible. Se sabe que es un modelo base, sin fine-tuning instructivo.

La innovacion tecnica de este repositorio reside en la cuantizacion. Los pesos se convierten a GGUF y se cuantizan con el metodo imatrix (importancia basada en matrices), con un rehacer de 2026-12-06 que reconstruyo los pesos Q4_K_M de 4,37 GB usando "block OBS/GPTQ", segun el changelog. La model card publica tablas de degradacion frente a BF16: por ejemplo, Q8_0 alcanza un KL de 0,000308 y un top-1 del 99,167% en WikiText-2, mientras que IQ1_S baja a un KL de 0,781037 y un top-1 del 62,784%, lo que permite cuantificar el coste de precision de cada cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (el repositorio usa `llama-completion` con un fichero de prefijo, no de chat).
- Es un modelo base: no dispone de modo chat, plantilla de instrucciones ni alineacion conversacional.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso estructurado mas alla de la propia continuacion de texto.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del repositorio.
- Contexto de hasta 32K tokens en el modelo base v0.3.
- Capacidades especiales: variantes de cuantizacion con imatrix que permiten reducir el peso hasta 1,615 GB (IQ1_S) manteniendo cierta fidelidad, y hasta 7,703 GB (Q8_0) para maxima fidelidad.

## Casos de uso

- Continuacion de texto y generacion de documentos largos: con 32K tokens de contexto, el modelo puede completar articulos, informes o documentacion tecnica a partir de un prefijo en `prompt.txt` usando `llama-completion -f prompt.txt -no-cnv`.
- Ejecucion local en portatil o estacion de trabajo sin GPU dedicada: las cuantizaciones de 2,5-4,3 GB (IQ2_M, Q4_K_M) caben en CPU con llama.cpp y permiten prototipado sin infraestructura cloud.
- Despliegue en GPU de consumo de 16 GB: Q8_0 (7,703 GB) cabe en 16 GB con 32K de contexto, lo que permite maxima fidelidad en una RTX 4080/4090 o similar.
- Base para fine-tuning posterior o evaluacion comparativa: al ser un checkpoint base en GGUF, puede usarse como referencia de calidad cuantizada frente a BF16 en experimentos de investigacion sobre perdida de precision.
- Generacion de datos sinteticos en ingles y coreano: el soporte declarado de ambos idiomas permite crear corpus para tareas de continuacion o dataset augmentation.
- Estudios de cuantizacion e investigacion sobre imatrix: el repositorio publica motivaciones y graficos de KL/top-1 por tamano, util para evaluar metodos de cuantizacion con pesos GGUF reales de 7B.
- Integracion en pipelines de generacion offline con llama.cpp: la compatibilidad con llama-cpp y endpoints_compatible facilita servir el modelo en entornos sin dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card del repositorio incluye solo metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,703 GB | 0,000308 | 99,167% | 0,000498 | 98,902% |
| Q6_K | 5,947 GB | 0,001425 | 98,245% | 0,002304 | 97,686% |
| Q5_K_M | 5,128 GB | 0,002671 | 97,559% | 0,003371 | 96,784% |
| Q4_K_M | 4,373 GB | 0,008046 | 95,789% | 0,008078 | 95,265% |
| Q4_K_S | 4,145 GB | 0,010122 | 94,995% | 0,012059 | 94,559% |
| IQ4_NL | 4,130 GB | 0,010584 | 95,113% | 0,013506 | 94,353% |
| IQ4_XS | 3,912 GB | 0,011005 | 94,975% | 0,013776 | 94,333% |
| Q3_K_M | 3,523 GB | 0,027457 | 91,917% | 0,036589 | 90,637% |
| IQ3_M | 3,289 GB | 0,036483 | 91,441% | 0,049925 | 89,402% |
| IQ3_S | 3,186 GB | 0,037885 | 91,211% | 0,053144 | 88,980% |
| IQ3_XXS | 2,831 GB | 0,066923 | 87,907% | 0,087644 | 85,520% |
| Q2_K | 2,723 GB | 0,109719 | 85,328% | 0,166658 | 80,882% |
| IQ2_M | 2,504 GB | 0,127952 | 83,804% | 0,162545 | 81,461% |
| IQ2_S | 2,314 GB | 0,177725 | 81,074% | 0,234873 | 77,363% |
| IQ2_XS | 2,201 GB | 0,204583 | 79,691% | 0,278603 | 75,647% |
| IQ2_XXS | 1,995 GB | 0,301545 | 75,946% | 0,397451 | 70,755% |
| IQ1_M | 1,758 GB | 0,516130 | 69,343% | 0,711325 | 60,618% |
| IQ1_S | 1,615 GB | 0,781037 | 62,784% | 0,999577 | 52,480% |

## Requisitos de hardware

- Q8_0 (7,703 GB): cabe en una GPU de 16 GB con 32K de contexto, segun la model card. Encuadra en RTX 4080/4090, A4000, L4 y superiores.
- Q6_K (5,947 GB) y Q5_K_M (5,128 GB): aptos para GPU de 8-12 GB (RTX 3070/4070, A10) con contexto moderado; en 8 GB probablemente requieren reducir contexto.
- Q4_K_M (4,373 GB): cuantizacion de referencia que cabe en GPU de 8 GB (RTX 3060/4060) y en Apple Silicon con 8-16 GB unificados.
- Cuantizaciones de 2-3 GB (IQ2_M, Q2_K, IQ3_S): aptas para CPU con 4-8 GB de RAM y para GPU de 4 GB, con la degradacion de calidad indicada en la tabla.
- Opciones de despliegue: llama.cpp (build especificado en la model card o posterior), llama-completion con fichero de prefijo y `-no-cnv`, y endpoints compatibles segun el tag `endpoints_compatible`. No se mencionan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-GGUF | 7,24B | 32K | Apache 2.0 | GGUF (18 cuantizaciones) | Hugging Face, 7303 descargas |
| mistralai/Mistral-7B-v0.3 (original) | 7,24B | 32K | Apache 2.0 | safetensors (BF16) | Hugging Face, modelo base |
| Otras cuantizaciones GGUF de Mistral 7B v0.3 | 7,24B | 32K | Apache 2.0 | GGUF | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks estandar para comparar el rendimiento entre alternativas; la comparativa se limita a parametros, contexto, licencia y formato. El modelo original y esta conversion comparten peso y arquitectura, por lo que la diferencia practica es el formato y la disponibilidad de cuantizaciones con metricas de fidelidad publicadas.

## Limitaciones y advertencias

- Es un modelo base: no esta instruido ni alineado; no responde a instrucciones en formato chat y no debe usarse directamente como asistente conversacional sin fine-tuning o prompting de continuacion.
- Riesgo de alucinacion: al ser un modelo de continuacion de 7B, puede generar contenido plausible pero incorrecto, especialmente en tareas factuales o de razonamiento largo.
- Soporte multilingue limitado: los metadatos solo declaran ingles y coreano; no hay garantia de calidad en castellano ni en otros idiomas.
- Las cuantizaciones por debajo de Q4_K_M muestran degradacion significativa segun la tabla publicada (IQ2_XXS cae al 75,9% de top-1 en WikiText-2; IQ1_S al 62,8%), lo que puede afectar a tareas sensibles a la precision.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion al modelo original de Mistral AI.
- El repositorio ocupa 63,3 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario via `-hf ...:Q4_K_M`.
- La model card especifica un build concreto de llama.cpp o posterior; versiones antiguas pueden no soportar las cuantizaciones IQ.
- No hay datos sobre sesgos del modelo en la informacion disponible.
- No se documentan restricciones de contexto adicionales aparte de los 32K tokens del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF
- Modelo base original: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-gguf/
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Build recomendado de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
