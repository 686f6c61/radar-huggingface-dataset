# Xylolabs/Llama-3.2-3B-GGUF

## Resumen

Llama-3.2-3B-GGUF es un repositorio de cuantizaciones GGUF del modelo meta-llama/Llama-3.2-3B, publicado por Xylolabs y optimizado para su uso con llama.cpp. El modelo base es un transformer decoder-only de 3.212.749.888 parametros desarrollado por Meta dentro de la familia Llama 3.2, orientado a generacion de texto y casos de uso ligeros en dispositivos con recursos limitados.

La aportacion principal de este repositorio no es un modelo nuevo, sino un conjunto de cuantizaciones calibradas con imatrix que cubren desde IQ1_S (0,87 GB) hasta Q8_0 (3,42 GB), con metricas de divergencia KL y coincidencia top-1 frente a la referencia BF16. Esto permite elegir el compromiso entre tamano y fidelidad numerica segun el hardware disponible, incluyendo GPUs consumer de 6 GB o Macs con Apple Silicon.

Su relevancia actual radica en que facilita el despliegue local de un modelo de 3B con contexto de hasta 32K en equipos modestos, manteniendo la licencia Llama 3.2 Community License del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Llama 3.2 3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K segun la model card |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base meta-llama/Llama-3.2-3B es un transformer decoder-only denso de aproximadamente 3,2 mil millones de parametros. Este repositorio no entrena el modelo desde cero: convierte los pesos originales (revision `13afe512`) a formato GGUF y aplica cuantizacion con calibracion imatrix, una tecnica que estima la importancia de cada tensor para minimizar la perdida de calidad en precisiones muy bajas.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este repositorio es precisamente el conjunto de cuantizaciones calibradas, con metricas publicadas de divergencia KL y coincidencia top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite seleccionar la cuantizacion adecuada con criterio cuantitativo.

## Capacidades

- Generacion de texto en ingles y otros idiomas del modelo base (los idiomas concretos no estan listados en la informacion disponible).
- Razonamiento y respuesta a instrucciones conversacionales, heredados del modelo base Llama 3.2 3B.
- Generacion de codigo y tareas basicas de matematicas, segun las capacidades del modelo base.
- Compatible con el ecosistema llama.cpp, incluyendo ejecucion via `llama-cli` y servidores compatibles con la API de OpenAI (el repositorio incluye el tag `endpoints_compatible`).
- Soporte de contexto largo de hasta 32K tokens segun la model card.
- No se documentan en la informacion proporcionada capacidades de vision, audio, tool calling ni modo thinking.

## Casos de uso

- Despliegue local en portatiles y equipos de sobremesa: con la cuantizacion Q4_K_M (2,02 GB) el modelo cabe en GPUs de 6 GB o en Macs con Apple Silicon, permitiendo generar texto sin conexion y sin coste de API.
- Prototipado rapido de aplicaciones de chat: usar Q8_0 (3,42 GB) para maxima fidelidad numerica (98,68% de coincidencia top-1 en WikiText-2) durante el desarrollo, y cambiar a Q4_K_M en produccion para reducir huella de memoria.
- Asistentes embebidos en dispositivos edge: las cuantizaciones IQ2_M (1,23 GB) o IQ3_M (1,60 GB) permiten ejecutar el modelo en hardware con poca RAM manteniendo una coincidencia top-1 del 68-84%, adecuado para tareas de clasificacion o resumen simple.
- Procesamiento de documentos largos: el contexto de hasta 32K tokens permite resumir articulos, contratos o informes extensos en una sola pasada con la cuantizacion Q8_0 en GPUs de 6 GB o superiores.
- Generacion de texto en pipelines de CI/CD o scripts: la integracion con llama.cpp y la compatibilidad con endpoints estilo OpenAI facilitan invocar el modelo desde herramientas de linea de comandos o servicios internos.
- Educacion e investigacion: el conjunto de 18 cuantizaciones con metricas KL publicadas sirve para estudiar el impacto de la cuantizacion en la calidad del modelo y para experimentar con tecnicas de compresion en entornos academicos.
- Servidores de inferencia ligeros: mediante llama.cpp server o wrappers compatibles con la API de OpenAI, se puede exponer el modelo como servicio interno para equipos pequenos con baja concurrencia.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente a la referencia BF16 (divergencia KL media y coincidencia top-1 en WikiText-2 y en prosa reservada). No se publican benchmarks de tareas como MMLU, HumanEval o GSM8K.

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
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

- VRAM estimada: desde menos de 1 GB para IQ1_S hasta unos 3,4 GB para Q8_0, mas el overhead de contexto KV (crece con la longitud de contexto, hasta 32K).
- La model card indica que el modelo cabe en GPUs de 6 GB o superiores y en Macs con Apple Silicon usando Q8_0 (3,4 GB) con contexto de hasta 32K.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano, aunque pueden usarse.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6 GB o mas, y en cuantizaciones bajas (IQ2, IQ3) en equipos con 2-4 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Llama-3.2-3B-GGUF:Q4_K_M`), llama.cpp server con API compatible OpenAI, y cualquier runtime que consuma GGUF (por ejemplo, Ollama o LM Studio, aunque no se mencionan explicitamente en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-GGUF | 3,21B | Hasta 32K | GGUF (18 cuantizaciones) | Llama 3.2 Community License | Cuantizaciones calibradas con imatrix y metricas KL publicadas |
| meta-llama/Llama-3.2-3B | 3,21B | Hasta 128K segun la documentacion de Meta (no verificable en esta ficha) | Safetensors (BF16) | Llama 3.2 Community License | Modelo original en precision completa; requiere mas VRAM |
| Otras cuantizaciones GGUF de Llama-3.2-3B (por ejemplo, de terceros) | 3,21B | Depende de la configuracion | GGUF | Llama 3.2 Community License | No disponibles en la informacion proporcionada; sin metricas comparables verificadas |

No se dispone en la informacion proporcionada de datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) para comparar el rendimiento del modelo base frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones muy bajas (IQ1_S, IQ1_M) presentan una degradacion severa: coincidencia top-1 del 31% y 44% respectivamente en WikiText-2, por lo que no son adecuadas para tareas que requieran fidelidad.
- El modelo base Llama 3.2 3B tiene un conocimiento limitado y una mayor tendencia a alucinar en comparacion con modelos de mayor tamano; conviene validar las salidas en produccion.
- No se detallan en la informacion disponible los sesgos conocidos del modelo base ni los idiomas soportados oficialmente; se recomienda consultar la model card de meta-llama/Llama-3.2-3B.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y una politica de uso aceptable (Acceptable Use Policy); es obligatorio revisar `LICENSE.txt` y `USE_POLICY.md` antes de desplegar en produccion.
- El contexto de hasta 32K depende de la configuracion de llama.cpp y del consumo de memoria KV; en GPUs de 6 GB con cuantizaciones grandes puede ser necesario reducir la longitud de contexto.
- El repositorio ocupa 29,9 GB en total por incluir las 18 cuantizaciones; hay que descargar solo el archivo de la cuantizacion deseada.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no asumir su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
