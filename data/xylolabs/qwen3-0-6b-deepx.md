# Xylolabs/Qwen3-0.6B-DEEPX

## Resumen

Qwen3-0.6B-DEEPX es una compilación del modelo Qwen3-0.6B de Qwen en formato DXNN (grafos nativos) y cuantización INT8 para la NPU de borde DEEPX DX-M1. El proyecto lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd. El repositorio contiene, además de los grafos de inferencia (`graphs/`), un paquete de tokens y metadatos (`pack/`) consumido por el runtime `dxrt` y la CLI `dx_open_llm`.

El objetivo es desplegar un modelo de lenguaje de 0,6 mil millones de parámetros en hardware de borde con aceleración NPU, con un consumo de memoria NPU reportado de 0,57 GiB y una latencia de decodificación de aproximadamente 24 ms por token. Es relevante para desarrolladores que trabajan en inferencia local de bajo consumo: combina el modelo base Qwen3-0.6B, licenciado Apache 2.0, con grafos especializados para prompt de 16 y 128 filas, pensados para mejorar el prefill frente a la generación token a token.

El modelo base Qwen3-0.6B emplea arquitectura transformer densa con soporte de etiquetas think para razonamiento. Esta versión no añade entrenamiento nuevo, sino conversión y cuantización INT8, por lo que la calidad depende del proceso de cuantización y de la fidelidad de los grafos DXNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-0.6B), compilado a grafos DXNN |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base Qwen3-0.6B tiene ~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo usa `--ctx 512` |
| Tipos de cuantizacion | INT8 (tag `int8`) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`graphs/`) y paquete `pack/` con `tokenizer.json`; libreria `dxrt` |

## Arquitectura y entrenamiento

No hay información sobre entrenamiento específico en la ficha: se trata de una cuantización del modelo base Qwen/Qwen3-0.6B (relación `quantized`), no de un modelo entrenado desde cero. El modelo base es un transformer denso de Qwen3, con capacidad de razonamiento mediante etiquetas think en el prompt de plantilla (el ejemplo de la ficha muestra el bloque `im_start`/`im_end` con etiquetas think vacías).

La contribución técnica de Qwen3-0.6B-DEEPX es el empaquetado y compilación para la NPU DX-M1: el conjunto principal incluye grafos de prompt de 128 filas junto a los grafos de decodificación en `graphs/`. La decodificación se realiza con `dx_open_llm` usando `--prefill`, `--fast`, `--fast-math` y un número de hilos configurable; la cuantización INT8 busca reducir el uso de memoria NPU a 0,57 GiB.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy en los benchmarks publicados.
- Razonamiento: la plantilla de chat del modelo base incluye etiquetas think, lo que permite modo de razonamiento explícito.
- Conversación multi-turno mediante la plantilla ChatML (`im_start`/`im_end`) mostrada en el ejemplo de la ficha.
- Prefill acelerado con grafos de prompt de 16 y 128 filas.
- Inferencia en NPU de borde DEEPX DX-M1 con memoria NPU de 0,57 GiB.
- Tokenización y decodificación mediante `tokenizers` (paquete `pack/tokenizer.json`).
- Tool calling, agentes, visión y audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo puede ejecutarse en una NPU DX-M1 con 0,57 GiB de memoria, lo que permite integrar un asistente conversacional en equipos con restricciones térmicas y de consumo.
- Clasificación y resumen de texto en el dispositivo: con decodificación a ~24 ms/token y prompt de contexto corto (`--ctx 512` en el ejemplo), es adecuado para tareas de resumen breve y etiquetado sin salir del equipo.
- Procesamiento de formularios o correos en kioscos y equipos industriales: la inferencia local evita enviar datos sensibles a la nube.
- Prototipado de pipelines de chat con plantilla ChatML: el paquete incluye el tokenizador y el ejemplo de prompt, lo que facilita validar respuestas antes de integrar el modelo en una aplicación.
- Evaluación comparativa de cuantización INT8 frente a BF16: la propia ficha reporta KL de WikiText-2 y tasa de acierto en chat, útil para medir la pérdida de calidad antes de desplegar en producción.
- Investigación en cuantización y compilación NPU: los grafos DXNN y el changelog de prompt graphs de 128 filas sirven para estudiar el impacto del prefill por bloques en la precisión (KL 0,0145 y 92,94% top-1 con grafos de prompt frente a 0,015 y 93,32% token a token en WikiText-2).
- Automatización de agentes locales en Linux x86-64 con AVX2/FMA: la ficha proporciona un quickstart reproducible con `dx-open-runtime` v0.7.2, útil para entornos de laboratorio y CI.

## Benchmarks y rendimiento

Inferencia con 128 tokens de prompt y 128 tokens de salida greedies:

| Filas de prompt | Primer token (ms) | Decodificacion (ms/token) | Memoria NPU |
| ---: | ---: | ---: | ---: |
| 16 | 303,98 | 23,99 | 0,57 GiB |
| 128 | 175,67 | 24,03 | 0,57 GiB |

Referencia externa: DEEPX v0.4.3 alpha reporta 260 ms hasta el primer token en un PC Intel Core Ultra 7 265K.

Precisión reportada en la ficha (series anteriores):

| Ruta de precisión | WikiText-2 KL / top-1 | Chat KL / top-1 |
| --- | ---: | ---: |
| Token a token | 0,015 / 93,32% | 0,036 / 92,95% |
| Grafos de prompt (continuación) | 0,0145 / 92,94% | 0,0173 / 96,33% |

Comprobación greedy de respuestas: 22/33 frente a 21/33 en BF16.

## Requisitos de hardware

- NPU DEEPX DX-M1; memoria NPU estimada de 0,57 GiB para el modelo cuantizado INT8.
- CPU host: Ubuntu 26.04 x86-64 con soporte AVX2/FMA; el ejemplo fija `--threads 6`.
- GPU: no disponible; el despliegue está orientado a la NPU DX-M1, no a GPU.
- Inferencia en GPU de consumo: no disponible en la información proporcionada.
- Software de despliegue: `dx-open-runtime` v0.7.2 (instalación con `--prebuilt`), CLI `dx_open_llm`, librería `dxrt`, `uv`/`uvx` para descargar de Hugging Face y tokenizar.
- Latencia medida: primer token entre 175,67 ms (prompt de 128 filas) y 303,98 ms (16 filas); decodificación ~24 ms/token.
- Tamaño del repositorio: 1,4 GB.
- vLLM, llama.cpp, Ollama o TGI: no disponibles; los grafos DXNN requieren el runtime `dxrt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-0.6B-DEEPX | ~0,6B (base) | No disponible | INT8, grafos DXNN | Apache 2.0 | Hugging Face, runtime `dxrt` |
| Qwen/Qwen3-0.6B | ~0,6B | No disponible | Pesos originales (safetensors) | Apache 2.0 | Hugging Face, transformers |
| Alternativas de 0,5-0,6B en formato GGUF | ~0,5-0,6B | No disponible | GGUF (Q4, Q8, etc.) | Variable | llama.cpp, Ollama |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- La ficha no documenta sesgos conocidos, garantías de alucinación ni idiomas soportados para este paquete concreto; deben verificarse antes de producción.
- Requiere el runtime propietario `dxrt` y la NPU DEEPX DX-M1; no es ejecutable con transformers, vLLM o llama.cpp.
- La cuantización INT8 implica pérdida de precisión: la ficha reporta KL de 0,015-0,036 y top-1 del 92,94-96,33% en sus pruebas, sin garantía para dominios fuera de WikiText-2 y chat.
- El ejemplo limita el contexto a `--ctx 512`; la longitud de contexto máxima del paquete no está documentada.
- Muy baja adopción: 0 descargas y 0 likes en el momento de la ficha; lanzamiento reciente (creado el 2026-12-14) y revisión del 2026-12-27 que recomienda volver a descargar los grafos de 128 filas.
- Proyecto comunitario independiente: no está afiliado a DEEPX Co., Ltd., cuyos nombres y marcas aparecen únicamente como referencia.
- Confirmar el cumplimiento de Apache 2.0 en el fichero NOTICE, notablemente en cuanto a distribución de los grafos compilados.
- El benchmark de precisión corresponde a "earlier card accuracy" (series anteriores); la ficha no publica una evaluación de precisión del paquete actual de 128 filas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime v0.7.2 (script de instalación): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Proyecto tensix-bfp-gptq (referencia en la ficha): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark de DEEPX: https://community.deepx.ai/t/88
- Fichero BENCHMARKS.md del repositorio: no disponible como URL directa en la información proporcionada
