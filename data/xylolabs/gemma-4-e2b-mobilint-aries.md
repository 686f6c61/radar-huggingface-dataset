# Xylolabs/gemma-4-E2B-Mobilint-ARIES

## Resumen

Xylolabs/gemma-4-E2B-Mobilint-ARIES es un bundle cuantizado en formato `.mxqpack` del modelo google/gemma-4-E2B (revisión `433813a669`), preparado por Xylolabs Inc. para ejecutarse en la NPU Mobilint ARIES (MLA100). Se trata del decodificador de texto del modelo base preentrenado, no de una versión afinada para instrucciones, empaquetado con el compilador `mblt-open-compiler` (v0.1.1) para el runtime `mblt-open-runtime` (v0.1.5 o superior) y el driver `aries-open-driver` (v0.1.0).

Su relevancia radica en que permite desplegar un modelo Gemma de la familia E2B sobre hardware NPU específico, con cuantización W8A16 en esquema Global8 y un consumo de DRAM de NPU de 2,17 GiB. Según las mediciones publicadas por el autor en una MLA100 (PCIe 4.0 x8), el modelo alcanza 21,19 tok/s con un TTFT de 862 ms a 512 tokens de prefilling, y obtiene un 54,9 % en un subconjunto de 1.000 preguntas de MMLU zero-shot, frente al 54,4 % del modelo en BF16 ejecutado en la tarjeta.

El proyecto es una iniciativa comunitaria independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc., cuyos nombres y marcas se mencionan únicamente como referencia del hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: google/gemma-4-E2B, text decoder only) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (esquema Global8) en formato `.mxqpack` |
| Idiomas soportados | Ingles, coreano y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES / MLA100) |

## Arquitectura y entrenamiento

El bundle deriva del modelo google/gemma-4-E2B en su revisión `433813a669`, del que se incluye únicamente el decodificador de texto. La información disponible no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, dimensiones, datos de entrenamiento ni si hubo fases de RLHF o DPO), por lo que estos datos quedan como no disponibles en esta ficha.

El proceso de empaquetado lo realiza Xylolabs con `mblt-open-compiler` (fuente del 19 de diciembre de 2026, publicada en v0.1.1) y se ejecuta con `mblt-open-runtime` (v0.1.5 o posterior) y `aries-open-driver` (fuente del 15 de diciembre de 2026, publicada en v0.1.0). La cuantización aplicada es W8A16 con agrupación Global8 sobre un cómputo de 8 núcleos con prefill por lotes de M=64 en decodificación greedy. El fichero `gemma4_e2b_w8a16o16_global8.mxqpack` ocupa 5,15 GB en disco y requiere 2,17 GiB de DRAM en la NPU.

## Capacidades

- Generación de texto autoregresiva en modo decodificación greedy, con prefill por lotes de M=64.
- Soporte multilingüe según la model card, con inglés, coreano y etiqueta multilingüe.
- Evaluado en tareas de comprensión tipo MMLU zero-shot (subconjunto de 1.000 preguntas).
- Ejecución en hardware NPU Mobilint ARIES (MLA100) mediante el runtime `aries-rt`.
- Al ser el decodificador de texto de un modelo base preentrenado, no se documentan capacidades de tool calling, agentes, visión ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Inferencia de texto en NPU dedicada: el bundle permite ejecutar Gemma-4-E2B sobre una MLA100 con 2,17 GiB de DRAM de NPU, útil en entornos donde se quiere descargar la inferencia de la CPU o la GPU principal.
- Prototipado con `aries-rt`: el comando `aries-rt pack-llm ... --prompt ... --max-tokens 32` permite validar el pipeline completo (driver, runtime, bundle) en minutos tras descargar el repositorio con `hf download`.
- Evaluación de precisión cuantizada frente a BF16: el autor publica paridad en WikiText-2 (KL 0,0033, 97,3 % top-1) y en prompts EN+KO (KL 0,0033, 96,9 % top-1), lo que permite usar el bundle como referencia en estudios de cuantización W8A16 frente a W8A16.
- Benchmarking de hardware NPU: los resultados de 21,19 tok/s y TTFT de 862 ms a 512 tokens sirven para comparar la MLA100 con GPU consumer en cargas de decodificación greedy.
- Integración en pipelines de agentes de código: la model card propone un prompt para que un agente de programación ejecute el modelo en `aries-rt`, lo que facilita automatizar la instalación y la prueba de humo.
- Despliegue en estaciones locales con Ryzen y Ubuntu: la configuración de referencia (Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, PCIe 4.0 x8) sirve como guía para montar una estación de inferencia sobre NPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MMLU zero-shot (1.000 preguntas, en tarjeta) | 54,9 % (BF16: 54,4 %) |
| Paridad WikiText-2 (256 tokens) | KL 0,0033, 97,3 % top-1 |
| Paridad prompts EN+KO | KL 0,0033, 96,9 % top-1 |
| Throughput en MLA100 (greedy) | 21,19 tok/s |
| TTFT a 512 tokens de prefill | 862 ms |

Condiciones de medida: MLA100 con PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, configuración de 8 núcleos Global8 con prefill por lotes M=64 y decodificación greedy. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100), con firmware 1.2.8 y conexión PCIe 4.0 x8.
- Memoria en NPU: 2,17 GiB de DRAM según la model card.
- Tamaño en disco del bundle: 5,15 GB para `gemma4_e2b_w8a16o16_global8.mxqpack`.
- Host de referencia: Ryzen 5 9600X con 64 GB DDR5 y Ubuntu 26.04.1 LTS.
- Software: `mblt-open-runtime` v0.1.5 o superior, `aries-open-driver` v0.1.0 o superior y `mblt-open-compiler` v0.1.1 para reconstruir el bundle.
- No se documenta soporte para GPU consumer, CUDA, vLLM, llama.cpp, Ollama ni TGI; el único runtime descrito es `aries-rt`.
- Rendimiento documentado: 21,19 tok/s y TTFT de 862 ms a 512 tokens en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Mobilint-ARIES | no disponible | no disponible | MMLU 54,9 %; 21,19 tok/s en MLA100 | Apache 2.0 | Hugging Face (0 descargas en el momento de la ficha) |
| google/gemma-4-E2B (BF16) | no disponible | no disponible | MMLU 54,4 % en MLA100 | no disponible en la informacion proporcionada | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa con modelos terceros de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- Es el decodificador de texto de un modelo base preentrenado: no está afinado para seguir instrucciones ni para conversación, por lo que puede requerir prompts de completado y ajuste posterior.
- La cuantización W8A16 Global8 introduce una degradación medible (97,3 % top-1 en WikiText-2 y 96,9 % en prompts EN+KO), aunque el impacto en MMLU es favorable en las mediciones publicadas.
- Dependencia estricta de software propietario o específico del fabricante: `aries-rt`, `mblt-open-runtime`, `aries-open-driver` y hardware MLA100. No es portable a GPU estándar tal como se distribuye.
- El repositorio registra 0 descargas y 0 likes en el momento de redactar la ficha, con una reconstrucción del paquete el 28 de diciembre de 2026: conviene validar la integridad con los checksums del fichero MANIFEST incluido.
- La licencia del modelo base google/gemma-4-E2B no se detalla en la información disponible; el bundle se publica bajo Apache 2.0 con un fichero NOTICE, por lo que conviene verificar la compatibilidad de licencias antes de un uso comercial.
- Riesgo de alucinación y sesgos propios del modelo base: no se documentan análisis de sesgo en la información disponible.
- Proyecto comunitario independiente, no respaldado por Mobilint, Inc.: no existe garantía de soporte oficial del fabricante para este bundle.
- El soporte de idiomas fuera de inglés y coreano se etiqueta de forma genérica como multilingüe, sin evaluación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mobilint-aries/
- Repositorio del suite abierto: https://github.com/XylolabsInc/mblt-open-suite
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia de cuantización (imágenes y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
