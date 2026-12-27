# Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed

## Resumen

Qwen3.8-27B-MTPLX-Optimized-Speed es un empaquetado cuantizado en formato MLX del modelo Qwen/Qwen3.8-27B, preparado por el autor Youssofal para su ejecución local en Macs con Apple Silicon mediante el runtime MTPLX. El modelo base es un transformer denso de 27.000 millones de parámetros con ventana de contexto de 262.144 tokens, orientado a programación, razonamiento y comprensión de imágenes (pipeline image-text-to-text), con soporte de tool calling y agentes.

La particularidad de este pack es la cuantización mixta: la mayor parte de los pesos está en 4 bits en grupos de 32, pero las partes más sensibles (tabla de vocabulario, capa de salida, 48 matrices de salida de la atención lineal, últimos 8 bloques feed-forward y la cabeza de borrador) se mantienen en 8 bits, mientras que convoluciones, normalizaciones y el tower de visión permanecen en 16 bits. El resultado ocupa 20,70 GB descargados y está pensado para equipos con 48 GB de memoria unificada o más, con encaje ajustado en 32 y 36 GB.

Es relevante ahora porque combina tres piezas: cuantización agresiva con pérdida mínima (divergencia KL media de 0,012 en textos mixtos frente al BF16 original), decodificación especulativa nativa mediante la cabeza de borrador del propio modelo (hasta 3 tokens por adelantado, verificados con la regla exacta de rechazo) y despliegue en Apple Silicon con APIs compatibles con OpenAI y Anthropic.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención lineal y cabeza de borrador (draft head) para decodificación especulativa |
| Parámetros totales | 27.000 millones (según la model card; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | No aplica (modelo denso, todos los parámetros operan en cada token) |
| Longitud de contexto | 262.144 tokens en el modelo base; planificada por MTPLX según memoria: 8.192 (32 GB), 57.344 (36 GB), 204.800 (48 GB), 262.144 (64 GB o más) |
| Tipos de cuantización | Mixta: 4 bits en grupos de 32 (mayoría), 8 bits en partes sensibles, 16 bits en convoluciones, normalizaciones y tower de visión; cabeza de borrador en 4 bits en grupos de 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería mtplx) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parámetros que, a diferencia de un modelo MoE del mismo tamaño, activa todos sus parámetros en cada token, lo que penaliza la velocidad frente a arquitecturas dispersas. Incluye atención lineal y una cabeza de borrador propia que permite decodificación especulativa: MTPLX genera hasta tres tokens candidatos y el modelo completo los verifica con regla exacta de rechazo, de modo que las probabilidades del resultado final no se alteran. El modelo también incorpora un tower de visión (333 tensores en este pack) que lo capacita para image-text-to-text.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicó RLHF o DPO. La cuantización del pack fue realizada por Youssofal con una estrategia de sensibilidad: los pesos que más degradan la calidad al redondearse quedan en 8 o 16 bits, y la calidad del pack se midió contra el BF16 original mediante divergencia KL media: 0,0220 en textos de código, 0,012 en textos mixtos (2.389 muestras de código, prosa, JSON y otros lenguajes) y 96,0 % de coincidencia en el primer token predicho sobre textos mixtos. Para comparación, el pack Bare Speed (4 bits uniforme, 16,31 GB) obtiene una KL de 0,0376 en código.

## Capacidades

- Generación de texto, razonamiento y programación, con niveles de esfuerzo de razonamiento configurables (low, medium, xhigh).
- Comprensión de imágenes: el pipeline declarado es image-text-to-text y el tower de visión completo está incluido en el pack; la model card menciona lectura de capturas de pantalla y diagramas.
- Soporte de tool calling y function calling, con edición de archivos mediante llamadas a herramientas.
- Orientado a agentes de código: la model card detalla integración directa con Claude Code, Codex, opencode, pi y hermes.
- Decodificación especulativa con la cabeza de borrador del modelo, con verificación exacta de los borradores.
- Servidor compatible con las APIs de OpenAI y Anthropic en 127.0.0.1:8000 (`mtplx serve`).
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- **Asistente de código local con Claude Code o Codex:** el pack se lanza con `mtplx start claude-code --model Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed` y expone el modelo como backend para los agentes CLI que el desarrollador ya use. La ventana de 262.144 tokens en equipos de 64 GB permite que el agente mantenga el código del repositorio en contexto.
- **Edición de archivos por tool call:** la model card mide 114 tokens por segundo en una edición pasada como llamada a herramienta y 122 tokens por segundo en reescribir un archivo de 300 líneas con cinco cambios (M5 Max, 128 GB, MTPLX 3.2.0). Es el caso de uso donde la combinación de tool calling y decodificación especulativa rinde más, porque los tramos copiados se aceptan casi enteros.
- **Generación de código nuevo en local:** 41 tokens por segundo en generación de código nuevo sobre M5 Max; sirve para completar funciones, tests y boilerplate sin enviar el código a servicios en la nube.
- **Análisis de capturas y diagramas:** al mantener el tower de visión completo en 16 bits, el modelo puede describir capturas de pantalla y diagramas dentro de la misma conversación de código, por ejemplo para convertir una maqueta o un diagrama de arquitectura en código o documentación.
- **Chat interactivo de propósito general:** una respuesta de chat rinde 23 tokens por segundo en la medición más reciente; con muestreo recomendado por Qwen (temperatura 1.0, top-p 0.95, top-k 20) se usa como asistente de desarrollo diario.
- **Procesamiento de documentos y JSON estructurado:** la evaluación de calidad se hizo precisamente sobre textos mixtos que incluyen JSON, prosa, código y otros lenguajes, con un 96 % de coincidencia en el primer token; es adecuado para tareas de extracción y transformación de datos estructurados offline.
- **Uso como backend OpenAI o Anthropic:** cualquier programa que hable el protocolo de OpenAI o de Anthropic puede conectarse a `mtplx serve` en localhost, lo que permite integrar el modelo en pipelines existentes sin adaptar el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de rendimiento que proporciona el autor son de velocidad y fidelidad de cuantización, no de precisión en tareas:

| Métrica | Valor |
|---|---|
| Divergencia KL media frente a BF16, textos de código | 0,0220 |
| Divergencia KL media frente a BF16, textos mixtos | 0,012 |
| Coincidencia de primer token (top-1), textos mixtos | 96,0 % |
| Velocidad: reescribir archivo de 300 líneas con 5 cambios | 122 tokens/s |
| Velocidad: edición como tool call | 114 tokens/s |
| Velocidad: código nuevo | 41 tokens/s |
| Velocidad: respuesta de chat | 23 tokens/s |

Mediciones sobre MacBook Pro M5 Max, 128 GB, MTPLX 3.2.0, 26 de diciembre de 2026, con el equipo ya caliente y una sola respuesta por prueba. En mediciones previas sobre M5 Max en frío: 58,7 tokens/s en tarea de código (versión 2.7.0) y 64,3 tokens/s en una respuesta de chat de 3.000 tokens y 87,6 tokens/s sobre un archivo recién escrito (versión 2.10.0).

## Requisitos de hardware

- **Memoria unificada:** el pack ocupa 20,70 GB descargados. La model card lo recomienda para Macs M3, M4 y M5 con 48 GB o más; en 32 y 36 GB funciona como encaje ajustado.
- **Encaje según memoria (según el autor):** 64 GB o más, holgado; 48 GB, uso principal; 32 o 36 GB, la alternativa recomendada es el pack Bare Speed (16,31 GB).
- **Contexto máximo planificado por MTPLX según memoria:** 8.192 tokens (32 GB), 57.344 (36 GB), 204.800 (48 GB), 262.144 (64 GB o más).
- **GPUs:** el pack está diseñado exclusivamente para Apple Silicon (M3, M4 y M5; la model card menciona explícitamente M5 Max y M5 Ultra y MacBook Pro y Mac Studio). No está destinado a GPUs NVIDIA o AMD; para esos entornos habría que recurrir al modelo base Qwen/Qwen3.8-27B.
- **Macs M1 o M2:** requieren los packs FP16 del mismo autor (Optimized Speed FP16 u Optimized Quality FP16); este pack no está indicado para ellas.
- **Despliegue:** MTPLX (`brew install youssofal/mtplx/mtplx` o `pip install mtplx`), con `mtplx serve` para exponer APIs OpenAI y Anthropic; requiere MTPLX actual y macOS 14 o superior. El modelo usa la librería `mtplx`, no llama.cpp, Ollama ni vLLM.
- **Latencia y throughput:** según la tabla de velocidad anterior (122, 114, 41 y 23 tokens/s en las cuatro pruebas del M5 Max).

## Comparativa con modelos similares

| Pack | Tamaño descargado | Cuantización | KL media en código | KL media en textos mixtos | Coincidencia top-1 | Memoria recomendada |
|---|---|---|---|---|---|---|
| Bare Speed | 16,31 GB | 4 bits uniforme | 0,0376 | No medido | No medido | 32 y 36 GB |
| Optimized Speed (este) | 20,70 GB | 4 bits, partes sensibles en 8 bits | 0,0220 | 0,012 | 96,0 % | 48 GB o más |
| Optimized Quality | 29,97 GB | 8 bits | 0,00105 | 0,0005 | 99,3 % | 64 GB o más |
| Qwen/Qwen3.8-27B | No disponible | BF16 (original) | Referencia | Referencia | Referencia | No disponible |

Los tres packs comparten modelo base y licencia Apache 2.0; la diferencia está en el equilibrio entre memoria, fidelidad y velocidad. Optimized Speed reduce a la mitad el tamaño de Optimized Quality con una pérdida de calidad medida todavía pequeña. En comparación con arquitecturas MoE locales (el autor menciona Qwen 4 35B-A3B como sugerencia a partir de 36 GB), el modelo denso es más lento porque activa todos los parámetros en cada token. No hay datos de benchmarks frente a modelos de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- **Calidad degradada respecto al BF16:** la coincidencia de primer token es del 96,0 % en textos mixtos; hay un 4 % de casos en que la predicción más probable difiere de la del modelo original. Optimized Quality reduce esa cifra al 0,7 % a cambio de 29,97 GB.
- **Restricción de plataforma:** diseñado para Apple Silicon con MTPLX y macOS 14 o superior; no hay ruta de ejecución indicada para Linux o GPUs NVIDIA en este pack.
- **Memoria:** en Macs de 32 y 36 GB el contexto efectivo queda drásticamente recortado (8.192 y 57.344 tokens frente a los 262.144 del modelo base), por lo que la ventana completa solo está disponible con 64 GB o más.
- **Modo S-Mode:** el modo que prioriza velocidad sobre exactitud está desactivado por defecto y solo se activa con `--s-mode`; si se usa, la verificación exacta de borradores deja de aplicarse.
- **Alucinaciones:** no hay datos en la model card sobre tasas de alucinación del modelo base ni del pack; se aplican las caveats habituales de un LLM de 27.000 millones de parámetros.
- **Idiomas:** la lista de idiomas soportados no está disponible; no se puede asumir cobertura multilingüe sin verificación.
- **Licencia:** Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del runtime MTPLX y de las herramientas CLI (Claude Code, Codex) que se conecten al modelo.
- **Recuento de parámetros no verificado:** el tamaño de 27.000 millones proviene de la model card; el recuento del repositorio no está verificado, así que no deben inferirse consumos de memoria a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime MTPLX: https://mtplx.com
- Comparativa de MTPLX: https://mtplx.com/compare/
- Pack Bare Speed: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed
- Pack Optimized Quality: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality
- Pack Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16
- Pack Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16
- Pack Bare Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16
- Bonsai 2 27B (versión ternaria): https://huggingface.co/Youssofal/Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed
- Qwen 3.5 9B FP16: https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16
- Qwen 4 35B-A3B: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
