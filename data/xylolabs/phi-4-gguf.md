# Xylolabs/phi-4-GGUF

## Resumen

phi-4-GGUF es la versión cuantizada en formato GGUF del modelo microsoft/phi-4, publicada por Xylolabs. Se trata de una conversión y cuantización de los pesos originales de Microsoft Phi-4, un transformer denso de aproximadamente 14.660 millones de parámetros, pensado para ejecutarse con llama.cpp en CPU, CUDA o Metal. El repositorio ofrece cuatro niveles de cuantización (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS con imatrix) junto con la matriz de importancia empleada en la calibración.

El interés de esta ficha reside en que permite desplegar un modelo de razonamiento y generación de texto de tamaño medio en hardware de consumo, con ficheros que van de 8,19 GB a 10,5 GB. La model card documenta métricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out), lo que facilita elegir el nivel de cuantización según el compromiso tamaño-precisión.

La licencia declarada es MIT y los idiomas listados son inglés y coreano, aunque el modelo base Phi-4 de Microsoft está orientado principalmente al inglés. El repositorio acumula unas 4.199 descargas y no registra likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/phi-4), pesos convertidos a GGUF |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | la model card documenta ejecución con 16K de contexto; el contexto máximo del modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | Q5_K_M (10,500 GB), Q4_K_M (9,059 GB), IQ4_XS (8,253 GB), IQ4_XS-imat (8,187 GB); se incluye el fichero phi-4.imatrix (10,70 MB) |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base original está en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/phi-4, un transformer denso de unos 14.660 millones de parámetros. Esta publicación no entrena ni ajusta el modelo: se limita a convertir los pesos originales a GGUF y a cuantizarlos. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni las fases de alineación (RLHF/DPO) del modelo base; esa información corresponde a la ficha de Microsoft Phi-4.

La innovación técnica de esta publicación está en el proceso de cuantización: se emplea una matriz de importancia (phi-4.imatrix) para calibrar los niveles IQ4_XS y Q4_K_M, y la actualización del 7 de diciembre de 2026 menciona mejoras en la calibración y en las proyecciones para mantener una monotonicidad estricta entre tamaño y precisión. La model card ofrece métricas de fidelidad frente a BF16, con divergencia KL y acuerdo top-1 tanto en WikiText-2 como en un conjunto held-out.

## Capacidades

- Generación de texto conversacional y de un solo turno, heredada del modelo base Phi-4.
- Razonamiento y resolución de problemas matemáticos y lógicos propios de Phi-4.
- Generación de código y tareas de programación, según las capacidades del modelo base.
- Ejecución local con llama.cpp en CPU, CUDA y Metal.
- Compatibilidad con llama-server para exponer una API compatible con endpoints.
- Soporte de plantillas de chat mediante el flag --jinja de llama.cpp.
- Idiomas declarados: inglés y coreano.
- No se documentan en esta publicación capacidades de visión, audio, tool calling ni modo thinking; deben consultarse en la ficha de microsoft/phi-4.

## Casos de uso

- Asistente conversacional local: desplegar phi-4-Q4_K_M.gguf con llama-server en una estación de trabajo con GPU de 24 GB para atender consultas multi-turno sin depender de la nube, aprovechando el contexto de 16K documentado.
- Prototipado en portátil con GPU de consumo: usar IQ4_XS (8,19 GB) en equipos con 12-16 GB de VRAM, aceptando una pérdida de fidelidad moderada (KL de 0,0179 en WikiText-2) a cambio de menor huella de memoria.
- Razonamiento matemático y resolución de problemas: emplear Q5_K_M, el nivel de mayor fidelidad (top-1 del 96,27 % en WikiText-2), en tareas donde la precisión del razonamiento importa más que el throughput.
- Generación y revisión de código en pipelines internos: integrar llama-server como servicio HTTP local para autocompletado o revisión de parches, con la ventaja de que los datos no salen de la infraestructura propia.
- Despliegue en hardware Apple Silicon: ejecutar Q5_K_M en Mac Studio con memoria unificada (128 GB o más) usando Metal, tal como indica la tabla de hardware de la model card.
- Evaluación comparativa de cuantizaciones: usar los ficheros junto con phi-4.imatrix y las métricas KL/top-1 publicadas para medir el impacto de cada nivel en una tarea concreta antes de fijar el nivel de producción.
- Servicio de bajo coste en CPU: desplegar IQ4_XS-imat en servidores sin GPU para cargas de baja concurrencia donde la latencia no sea crítica.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q5_K_M | 10,500 GB | 0,005030 | 96,270 % | 0,003265 | 97,118 % |
| Q4_K_M | 9,059 GB | 0,015454 | 94,230 % | 0,010314 | 95,324 % |
| IQ4_XS | 8,253 GB | 0,017707 | 93,613 % | 0,012055 | 94,549 % |
| IQ4_XS-imat | 8,187 GB | 0,017889 | 93,598 % | 0,012414 | 94,471 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card menciona que el 4 de diciembre de 2026 se añadieron resultados de velocidad medidos, pero sus valores no aparecen en el extracto disponible.

## Requisitos de hardware

- VRAM estimada: entre 8,2 GB (IQ4_XS-imat) y 10,5 GB (Q5_K_M) solo para los pesos; hay que sumar la memoria del contexto KV, que crece con la ventana usada.
- GPU recomendadas según la model card: RTX 4090 y RTX 3090 (24 GB) con Q5_K_M y contexto de 16K; RTX 5090 (32 GB); RTX 6000 Ada o dos GPU de 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: sí, con Q4_K_M o IQ4_XS en tarjetas de 12-16 GB; con Q5_K_M se recomienda 24 GB para mantener 16K de contexto.
- Memoria unificada: Mac Studio M5 Max y M5 Ultra (128-512 GB) y DGX Spark (128 GB) aparecen listados con Q5_K_M y 16K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) con la revisión cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior; se compila con -DGGML_CUDA=ON para NVIDIA. No se documentan en esta publicación otros motores como vLLM, TGI u Ollama.
- Latencia y throughput: la model card indica que se añadieron resultados de velocidad medidos, pero no se incluyen cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/phi-4-GGUF | 14,66 B | 16K documentado en la model card | GGUF (4 niveles) | MIT | Métricas KL/top-1 frente a BF16 publicadas |
| microsoft/phi-4 | 14,66 B | no detallado en esta informacion | safetensors | MIT | Modelo base original; referencia BF16 |
| Otras cuantizaciones GGUF de phi-4 | 14,66 B | depende del conversor | GGUF | MIT | La model card menciona comparación con "rivals" en BENCHMARKS.md, sin cifras en el extracto |

No se dispone en la informacion proporcionada de datos de benchmarks de capacidad que permitan comparar rendimiento con modelos de la misma categoría; la comparación disponible se limita al formato, tamaño y licencia.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad respecto a BF16; incluso Q5_K_M presenta una KL de 0,005030 en WikiText-2 y un top-1 del 96,270 %, no una coincidencia total.
- IQ4_XS-imat es ligeramente menos preciso que IQ4_XS pese a ser más pequeño (KL 0,017889 frente a 0,017707 en WikiText-2); la elección debe basarse en las métricas, no solo en el tamaño.
- Los idiomas declarados son inglés y coreano; el rendimiento en castellano no está documentado y no debería asumirse.
- No se documentan en esta publicación capacidades de tool calling, agentes o modo thinking; conviene verificar la ficha de microsoft/phi-4 antes de diseñar flujos que dependan de ellas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de seguridad o sesgo específicas para esta conversión.
- La licencia MIT se aplica a esta conversión; deben respetarse además los términos del modelo base de Microsoft.
- Requiere llama.cpp en la revisión indicada o posterior; versiones anteriores pueden no cargar correctamente los ficheros.
- El contexto documentado en la model card es de 16K en ejecución; no se especifica el máximo teórico del modelo base en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia en el repositorio: https://huggingface.co/Xylolabs/phi-4-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/phi-4-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
