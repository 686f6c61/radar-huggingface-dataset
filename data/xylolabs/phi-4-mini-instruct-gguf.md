# Xylolabs/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es el repositorio de cuantizaciones GGUF del modelo microsoft/Phi-4-mini-instruct, publicado por Xylolabs. Se trata de una familia de ficheros cuantizados calibrados con imatrix y pensados para su uso con llama.cpp, con niveles que van desde Q2_K hasta Q8_0, además de variantes IQ propias del autor (IQ1_S a IQ4_NL) orientadas a entornos con memoria muy limitada.

El modelo base es un transformer denso de aproximadamente 3.836 millones de parámetros (3,84 B) desarrollado por Microsoft, con licencia MIT y una ventana de contexto de 32.000 tokens según la tabla de hardware del propio repositorio. El repositorio no es un modelo nuevo: es una redistribución cuantizada que permite ejecutar Phi-4-mini en GPU de consumo y equipos con poca VRAM sin salir del ecosistema llama.cpp.

Su relevancia práctica radica en la combinación de tamaño reducido, licencia permisiva y un abanico amplio de cuantizaciones con métricas de fidelidad publicadas (divergencia KL y acuerdo top-1 frente a la referencia BF16), lo que facilita elegir el compromiso entre tamaño en disco, memoria y calidad para despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-mini-instruct; detalles finos no disponibles en el repositorio) |
| Parametros totales | 3.836.021.856 (~3,84 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (según tabla de hardware del repositorio) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; variantes Xylolabs: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_NL |
| Idiomas soportados | No disponible en el repositorio |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio contiene únicamente los pesos cuantizados en formato GGUF del modelo microsoft/Phi-4-mini-instruct, identificado en la model card con el commit `cfbefacb`. La cuantización se ha realizado con calibración imatrix y se ha evaluado frente a una referencia BF16 en GGUF midiendo divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada (held-out). No se documentan en este repositorio los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF o DPO), por lo que esos datos deben consultarse en la model card de Microsoft.

Las cuantizaciones propias de Xylolabs incluyen niveles por debajo de 4,5 bits por peso (marcados como "pending" en la tabla de ficheros) destinados a uso con memoria limitada. Para IQ3_M, IQ3_XXS e IQ2_M se indica que los tipos de tensor se han ajustado al tamaño de una cuantización pública equivalente. No se mencionan innovaciones técnicas adicionales en el repositorio más allá de la calibración imatrix y la evaluación KL/top-1.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base Phi-4-mini-instruct (no detalladas en este repositorio).
- Ejecución local con llama.cpp mediante `llama-cli`, con ficheros desde 1,16 GB (IQ1_S) hasta 4,08 GB (Q8_0).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingües: no disponibles en la información del repositorio.
- Tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponibles en la información del repositorio (dependen del modelo base).

## Casos de uso

- Despliegue local en portátil o estación de trabajo sin GPU dedicada: usar Q4_K_M (2,67 GB) o IQ4_XS (2,22 GB) con llama.cpp para asistentes de texto y chat en CPU, manteniendo un acuerdo top-1 superior al 84 % frente a BF16.
- Prototipado rápido de aplicaciones conversacionales: cargar Q8_0 (4,08 GB) en una RTX 4090 o 3090 con contexto de 32K para obtener la máxima fidelidad del repositorio (96,18 % top-1 en WikiText-2) durante el desarrollo.
- Evaluación de compromiso calidad/memoria en pipelines de CI: el repositorio publica métricas KL y top-1 por cuantización, lo que permite fijar un umbral de calidad (por ejemplo, top-1 ≥ 85 %) y seleccionar automáticamente la cuantización más pequeña que lo cumpla.
- Servidores de inferencia con múltiples instancias: en una H100 de 80 GB o RTX PRO 6000 de 96 GB se pueden cargar varias copias de Q8_0 con 32K de contexto, aprovechando el tamaño reducido del modelo para servir peticiones concurrentes.
- Entornos con restricciones extremas de memoria: las variantes IQ1_S (1,16 GB) e IQ2_XXS (1,30 GB) permiten ejecutar el modelo en dispositivos con menos de 2 GB disponibles, a costa de una fidelidad mucho menor (Q2_K ya baja al 62,98 % top-1).
- Integración en herramientas de escritorio o plugins basados en llama.cpp: al ser GGUF y licencia MIT, el modelo puede empaquetarse dentro de aplicaciones de terceros sin restricciones de redistribución.
- Fine-tuning ligero o destilación sobre salidas del modelo: usar la referencia Q8_0 como generador de datos sintéticos local con coste cero de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí publica métricas de fidelidad de la cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,73 GB | 0,569702 | 62,98 % | 0,597137 | 63,81 % |
| Q3_K_M | 2,12 GB | 0,113649 | 82,03 % | 0,114701 | 82,20 % |
| IQ4_XS | 2,22 GB | 0,069340 | 85,73 % | 0,061631 | 86,32 % |
| Q4_K_S | 2,35 GB | 0,059689 | 86,34 % | 0,048213 | 87,89 % |
| Q4_K_M | 2,67 GB | 0,063527 | 84,31 % | 0,037154 | 89,72 % |
| Q5_K_M | 2,81 GB | 0,050209 | 86,20 % | 0,025609 | 91,22 % |
| Q6_K | 3,16 GB | 0,045848 | 86,25 % | 0,020520 | 92,51 % |
| Q8_0 | 4,08 GB | 0,003487 | 96,18 % | 0,002397 | 97,36 % |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,2 GB (IQ1_S) hasta ~4,1 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la caché KV para el contexto elegido (hasta 32K tokens).
- GPU recomendadas según el repositorio: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí; con Q4_K_M (2,67 GB) o Q8_0 (4,08 GB) más caché KV entra en GPUs de 8-12 GB para contextos moderados, y en GPUs de 24 GB con contexto completo de 32K.
- Apple Silicon: el repositorio cita Mac Studio M5 Max (128 GB) con Q8_0 y 32K de contexto.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Phi-4-mini-instruct-GGUF:Q4_K_M`), y por compatibilidad GGUF, servidores basados en llama.cpp (llama-server, Ollama, LM Studio, etc.); el repositorio solo documenta llama.cpp explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-GGUF | ~3,84 B | 32K | MIT | GGUF | Cuantizaciones Q2_K–Q8_0 e IQ1_S–IQ4_NL con métricas KL/top-1 |
| microsoft/Phi-4-mini-instruct | ~3,84 B | 32K (según repositorio) | MIT | safetensors | Modelo base original en BF16 |
| Otras cuantizaciones GGUF de Phi-4-mini | ~3,84 B | 32K | MIT | GGUF | No disponibles en la información proporcionada |

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos de tamaño comparable (por ejemplo, familias de 3-4 B de otros autores), por lo que la comparación cuantitativa de benchmarks queda como no disponible.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M) están marcadas como "pending" y destinadas a entornos con memoria limitada; la degradación es notable (Q2_K cae al 62,98 % de acuerdo top-1 en WikiText-2).
- Varias cuantizaciones IQ de Xylolabs (IQ3_M, IQ3_XXS, IQ2_M) tienen los tipos de tensor ajustados al tamaño de una cuantización pública equivalente, no necesariamente calibrados de forma independiente.
- La evaluación de fidelidad se limita a divergencia KL y top-1 sobre WikiText-2 y prosa reservada; no hay benchmarks de tareas (razonamiento, código, matemáticas) en el repositorio.
- No se documentan sesgos conocidos, riesgos de alucinación ni idiomas soportados en este repositorio; deben consultarse en la model card de microsoft/Phi-4-mini-instruct.
- Licencia MIT: permite uso comercial y redistribución, pero conviene verificar las condiciones del modelo base de Microsoft.
- El contexto máximo de 32K citado en la tabla de hardware puede requerir memoria adicional significativa para la caché KV en GPUs pequeñas.
- El repositorio ocupa 37,1 GB porque incluye todas las cuantizaciones; descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio del autor citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
