# Xylolabs/Maxwell-V1-Flash-GGUF

## Resumen

Maxwell-V1-Flash-GGUF es la versión cuantizada en formato GGUF de Maxwell-V1-Flash, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Maxwell (maxwell-model) y convertido a GGUF por Xylolabs para su uso con llama.cpp. El modelo base cuenta con 36.810.559.422 parámetros totales (aproximadamente 36,8 mil millones) y está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que la cuantización GGUF es el vehículo habitual para desplegar modelos grandes en hardware de consumo o en entornos sin infraestructura de datacenter. Xylolabs publica cinco niveles de cuantización (Q8_0, Q6_K, Q4_K_M, IQ4_XS y Q3_K_M) con métricas de fidelidad respecto a BF16 (divergencia KL y acuerdo top-1), lo que permite elegir el compromiso entre tamaño y calidad de forma informada.

La arquitectura MoE requiere una compilación específica de llama.cpp (PR #32643) que añade soporte para la arquitectura Maxwell; sin ese parche, el modelo no carga. El contexto documentado en la tabla de hardware es de 32K tokens. No se dispone de información sobre los idiomas soportados ni sobre benchmarks de capacidad del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; soporte añadido en llama.cpp vía PR #32643 |
| Parametros totales | 36.810.559.422 (36,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (con imatrix); se omiten Q5_K_M, Q4_K_S y Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Maxwell-V1-Flash es un transformer con arquitectura Mixture of Experts, según indican las etiquetas del repositorio (`moe`). La cuantización GGUF ha sido generada por Xylolabs, que incluye un fichero `.imatrix` (409,70 MB) para la cuantización con importance matrix, técnica que mejora la fidelidad de los niveles bajos (IQ4_XS, Q3_K_M) respecto a la cuantización sin matriz de importancia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones arquitectónicas específicas más allá de la naturaleza MoE. La model card del repositorio GGUF se limita a documentar el proceso de conversión, los niveles de cuantización, las métricas de fidelidad y las instrucciones de despliegue.

## Capacidades

- Generación de texto conversacional: el repositorio incluye la etiqueta `conversational` y la model card referencia el uso con `--jinja`, lo que indica soporte de plantillas de chat.
- Razonamiento y generación de texto general: pipeline declarado `text-generation`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio está vacío.
- Modo thinking, visión o audio: no disponible en la información proporcionada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con infraestructura de serving compatible con llama.cpp.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 24 GB: usando `Q4_K_M` (22,35 GB) con `--n-cpu-moe 40` para mantener los pesos de expertos en RAM del sistema, el modelo cabe en una RTX 4090 o RTX 3090 con contexto de 32K. Adecuado para prototipado y desarrollo sin depender de APIs externas.
- Servicio de inferencia en GPU de 32 GB: con una RTX 5090 y el fichero `Q4_K_M`, se puede servir el modelo completo en VRAM con contexto de 32K, útil para entornos de un solo usuario o equipos pequeños.
- Despliegue en datacenter con H100 o H200: el fichero `Q8_0` (39,26 GB) cabe en 80 GB (H100) o 141 GB (H200), con contexto de 32K y fidelidad top-1 del 91,14% en WikiText-2 respecto a BF16. Apropiado para cargas de producción que priorizan calidad sobre coste de memoria.
- Aplicaciones conversacionales multi-turno: la etiqueta `conversational` y el soporte de plantillas Jinja permiten integrar el modelo en chatbots con historial de conversación, aunque la ventana de 32K limita la longitud del historial acumulado.
- Evaluación e investigación de modelos MoE: el repositorio incluye métricas detalladas de divergencia KL y acuerdo top-1 por nivel de cuantización, lo que facilita estudios sobre el impacto de la cuantización en modelos MoE.
- Inferencia en hardware Apple Silicon: con Mac Studio M5 Max (128 GB unificados) o M5 Ultra (256/512 GB), el fichero `Q8_0` se ejecuta íntegramente en memoria unificada con contexto de 32K, útil para equipos de desarrollo sin GPU dedicada.
- Despliegue en DGX Spark (128 GB): el `Q8_0` cabe en memoria, permitiendo servir el modelo en un dispositivo compacto de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente proporciona métricas de fidelidad de cuantización respecto a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 39,26 GB | 0,063726 | 91,14% | 0,028775 | 94,28% | 0,055147 | 89,94% |
| Q6_K | 30,37 GB | 0,109851 | 88,08% | 0,053008 | 91,80% | 0,093705 | 86,72% |
| Q4_K_M | 22,35 GB | 0,419570 | 77,00% | 0,229617 | 83,10% | 0,400551 | 74,33% |
| IQ4_XS | 19,88 GB | 0,518119 | 74,70% | 0,268583 | 81,61% | 0,464970 | 71,35% |
| Q3_K_M | 17,80 GB | 0,770046 | 70,12% | 0,465470 | 77,63% | 0,815610 | 64,75% |

La model card también incluye comparaciones con cuantizaciones alternativas etiquetadas como `bloomer010` para los mismos niveles, con diferencias marginales en KL y top-1.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere 39,26 GB; Q6_K 30,37 GB; Q4_K_M 22,35 GB; IQ4_XS 19,88 GB; Q3_K_M 17,80 GB. A ello hay que sumar la caché KV en f16 para el contexto configurado.
- GPU recomendadas según la model card: RTX 5090 (32 GB) para Q4_K_M; RTX 6000 Ada o 2 x 24 GB para Q6_K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) o B300 (288 GB) para Q8_0.
- GPU de consumo: una RTX 4090 o RTX 3090 (24 GB) puede ejecutar Q4_K_M con `--n-cpu-moe 40`, manteniendo los pesos de expertos en RAM del sistema. Una RTX 5090 (32 GB) ejecuta Q4_K_M íntegramente en VRAM.
- Apple Silicon: Mac Studio M5 Max (128 GB unificados), M5 Ultra (256/512 GB) y DGX Spark (128 GB) pueden ejecutar Q8_0 en memoria unificada.
- Opciones de despliegue: llama.cpp (compilación específica del PR #32643, build 12603, commit `d890413af`), con `llama-server` y flag `--jinja`. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card solo compara las cuantizaciones propias con las etiquetadas como `bloomer010`, que parecen ser cuantizaciones alternativas del mismo modelo base, no modelos distintos. Por tanto, la comparativa con alternativas de la misma categoría se indica como no disponible.

## Limitaciones y advertencias

- Requiere una compilación específica de llama.cpp (PR #32643, build 12603); las versiones estándar de llama.cpp, Ollama u otras herramientas no cargarán el modelo sin ese parche.
- La cuantización introduce degradación medible: Q4_K_M baja el acuerdo top-1 a 77,00% en WikiText-2 y 83,10% en Chat respecto a BF16; Q3_K_M cae a 70,12% y 77,63% respectivamente, lo que puede afectar a tareas sensibles a la fidelidad.
- El contexto documentado es de 32K tokens; no se especifica si el modelo base soporta ventanas mayores.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento en idiomas distintos del inglés (el campo de idiomas está vacío).
- No se documentan capacidades de tool calling, agentes o modos especiales (thinking, visión, audio), por lo que no deben asumirse en producción.
- La licencia Apache 2.0 del modelo base se mantiene en la conversión GGUF, pero Xylolabs actúa solo como conversor; cualquier garantía o soporte depende del autor original.
- El tamaño del repositorio (130,1 GB) implica una descarga considerable si se quieren todos los niveles de cuantización.
- No se han publicado benchmarks de capacidad, por lo que la idoneidad para tareas concretas debe validarse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Maxwell-V1-Flash-GGUF
- Modelo base: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
- Pull request de llama.cpp con soporte Maxwell: https://github.com/ggml-org/llama.cpp/pull/32643
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página oficial de Maxwell: https://maxwell-llm.ai/
- Playground de Maxwell: https://maxwell-llm.ai/playground
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/Maxwell-V1-Flash-GGUF/blob/main/LICENSE
