# Xylolabs/LFM2.5-2.6B-DX-M1

## Resumen

LFM2.5-2.6B-DX-M1 es un empaquetado cuantizado a int8 del modelo base LiquidAI/LFM2.5-2.6B, publicado por Xylolabs y orientado específicamente a la NPU DEEPX DX-M1. No es un modelo entrenado desde cero por Xylolabs: se trata de un port de pesos en formato DXNN v9 (8 bits) para ejecutarse con el runtime abierto dx-open-runtime en hardware de borde.

El modelo resuelve el problema de desplegar un LLM de 2.6B parámetros en una NPU de bajo consumo (DX-M1) con latencias de decodificación de 13,23 tok/s y un primer token de 584,7 ms en contexto 512, según los benchmarks del autor. El pack ocupa 5,8 GB en el repositorio de Hugging Face y requiere 2,77 GiB de memoria NPU en ejecución.

Es relevante ahora porque muestra el camino de portar modelos razonadores modernos (con etiquetas think) a aceleradores de borde, permitiendo inferencia local sin GPU de escritorio. La información sobre el modelo base (arquitectura exacta, entrenamiento) no está incluida en la model card, por lo que se indica como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base LFM2.5 (arquitectura concreta no disponible); empaquetado DXNN v9 para NPU |
| Parámetros totales | 2,6B (según nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | 512 tokens verificados en benchmark; máximo real no disponible |
| Tipos de cuantización | int8 (8 bits) |
| Idiomas soportados | no disponibles |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | pack DXNN v9 + grafos (formato propietario DX-M1); no safetensors/GGUF |

## Arquitectura y entrenamiento

El empaquetado emplea la librería dxrt y produce un pack DXNN v9 con grafos de inferencia para la NPU DEEPX DX-M1, ejecutado mediante dx-open-runtime v0.7.4. La cuantización es int8 y el pack verifica fidelidad frente al modelo base reportando KL de 0,00902 sobre WikiText-2 y 0,00677 sobre datos de chat.

No hay detalles en la información disponible sobre la arquitectura del modelo base (tipo de atención, si es transformer, SSM o híbrido), el número de tokens de entrenamiento, la composición del dataset ni la existencia de etapas de RLHF/DPO. Tampoco se documenta ningún método de decodificación especulativa o atención lineal. La innovación técnica atribuible a esta publicación es el propio empaque para NPU de borde, con arquitectura int8 y runtime abierto.

## Capacidades

- Generación de texto con modo razonamiento: la card muestra un ejemplo que emite razonamiento (etiquetas think) antes de la respuesta.
- Aplicación de chat template del modelo base antes de codificar el prompt.
- Ejecución de inferencia en NPU de borde con prefills e inferencia en streaming de tokens.
- Capacidades multilingües: no disponibles (idiomas no documentados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del modo de razonamiento mencionado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistentes de chat locales en dispositivos con NPU: el pack permite servir un LLM de 2.6B con Windows/Ubuntu y NPU DX-M1 usando 2,77 GiB de memoria, adecuado para asistentes embebidos con contexto de 512 tokens.
- Razonamiento corto offline: el modo think del ejemplo permite responder preguntas de conocimiento general (22/33 correctas en el benchmark del autor) en dispositivos sin GPU.
- Educación y demos de IA en borde: el script rápido (dx_open_llm) y el pack reproducible permiten mostrar inferencia LLM en NPU en un plazo de minutos.
- Procesado de prompts cortos con baja latencia de primer token: 584,7 ms en contexto 512 es adecuado para aplicaciones interactivas de pocas palabras.
- Evaluación de cuantización int8 frente a float: las métricas KL (0,00902 / 0,00677) permiten validar el impacto de la cuantización en un pipeline de QA.
- Integración en agentes de desarrollo: el prompt "Quickstart with agents" y el repositorio dx-open-suite facilitan desplegar el modelo mediante un agente de código.

## Benchmarks y rendimiento

Resultados publicados por el autor (DX-M1, contexto 512, 128 tokens de prompt y 128 tokens de salida greedy, dx-open-runtime v0.7.4, 28 de diciembre de 2026):

| Métrica | Valor |
|---|---|
| Primer token | 584,7 ms |
| Decodificación | 13,23 tok/s (75,57 ms/token) |
| Memoria NPU | 2,77 GiB |
| WikiText-2 KL / top-1 | 0,00902 / 95,69% |
| Chat KL / top-1 | 0,00677 / 96,10% |
| Respuestas correctas | 22/33 |

Nota: DEEPX v0.4.3 alpha reporta 380 ms al primer token en su propio PC. No hay resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos de terceros en la información proporcionada.

## Requisitos de hardware

- Memoria NPU estimada: 2,77 GiB (según benchmark del autor).
- Hardware objetivo: NPU DEEPX DX-M1. No se documenta compatibilidad con GPU NVIDIA, AMD ni consumer GPU.
- Cabe en consumer GPU: no disponible (no es objetivo del pack).
- Entorno recomendado: Ubuntu 26.04 x86-64 con dxm1-open, AVX2/FMA y curl; el pack también se describe para ejecuciones en PC con NPU DX-M1.
- Opciones de despliegue: dx-open-runtime v0.7.4 mediante dx_open_llm; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI (el formato DXNN no es compatible con esos runners).
- Latencia y throughput estimados: primer token 584,7 ms (380 ms reportados por DEEPX en su PC) y 13,23 tok/s de decodificación con 6 hilos y --fast.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible. El único punto de referencia es el modelo base LiquidAI/LFM2.5-2.6B (float, sin empaquetar a NPU), del cual este pack difiere por formato (DXNN int8 vs pesos originales), contexto verificado (512 tokens), licencia lfm1.0 y hardware objetivo (DX-M1). Para alternativas cuantizadas a int8 de modelos de ~2-3B en formatos GGUF/AWQ, no se dispone de datos comparativos en la búsqueda.

## Limitaciones y advertencias

- Formato propietario DXNN v9: solo funciona con dx-open-runtime sobre NPU DEEPX DX-M1; no es portable a GPUs ni a runtimes estándar.
- Cuantización int8: aunque la fidelidad medida es alta (KL 0,00902), existe degradación respecto al modelo float original.
- Contexto limitado: los benchmarks se validan en 512 tokens; con prompts más largos la memoria y la latencia escalan en NPU y no están documentadas.
- Solo se probó un benchmark de 33 preguntas (22/33 correctas); la puntuación no equivale a MMLU ni a evaluación general.
- Licencia lfm1.0/other: restricciones comerciales no indicadas explícitamente; es necesario revisar LICENSE. Cambios de empaquetado documentados en NOTICE.
- Idiomas soportados no declarados; no se garantiza calidad multilingüe más allá de lo que el modelo base LFM2.5 soporte.
- Proyecto comunitario independiente: no afiliado ni respaldado por DEEPX Co., Ltd. (marca DX-M1).
- Riesgo de alucinación no cuantificado en esta card; la evaluación de respuestas es limitada y debe validarse en el dominio de uso.
- Empaquetado en evolución: el changelog indica cambios recurrentes (2026-12-27, 2026-12-28) que pueden requerir redescargar el pack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm2.5-2.6b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación del pack: BENCHMARKS.md y MANIFEST.json referenciados en la model card
