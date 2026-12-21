# Xylolabs/LFM2.5-1.2B-Thinking-DX-M1

## Resumen

LFM2.5-1.2B-Thinking-DX-M1 es un empaquetado cuantizado en INT8 del modelo LiquidAI/LFM2.5-1.2B-Thinking, preparado por Xylolabs para su ejecución en el acelerador NPU DEEPX DX-M1 mediante el formato DXNN v9 y el runtime dx-open-runtime. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del modelo base de LiquidAI (1.2B parámetros, orientado a razonamiento con etiquetas think) a un formato específico de hardware edge.

El paquete está pensado para despliegues en dispositivos con NPU DEEPX DX-M1 (formato M.2), donde el modelo ocupa aproximadamente 1,10 GiB en decodificación y 2,06 GiB con prefill de secuencia S=16. La relevancia de esta ficha radica en que documenta una alternativa de inferencia local en hardware edge especializado, con métricas publicadas de TTFT (451,7 ms) y velocidad de decodificación (26,18 tok/s) sobre DX-M1.

La licencia del modelo base es lfm1.0 (etiquetada como "other" en Hugging Face), por lo que las restricciones de uso comercial heredan las condiciones del proyecto LiquidAI. El repositorio tiene un tamaño de 3,0 GB y fue publicado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-1.2B-Thinking; empaquetado DXNN v9 para NPU DEEPX DX-M1) |
| Parametros totales | 1.2B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea --ctx 512) |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiqueta "other" en Hugging Face) |
| Formato de pesos | DXNN v9 (pack + graphs + prefill_s16), librería dxrt |
| Modelo base | LiquidAI/LFM2.5-1.2B-Thinking (commit fa4681e33c27) |
| Hardware objetivo | DEEPX DX-M1 (M.2) |
| Runtime | dx-open-runtime (dx_open_llm) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. El nombre indica que pertenece a la familia LFM2.5 de LiquidAI, con 1.2B parámetros y modo "Thinking" (razonamiento con etiquetas think), pero no se detallan capas, tipo de atención ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible.

El proceso de este repositorio concreto es una cuantización a INT8 y empaquetado en formato DXNN v9 para el NPU DEEPX DX-M1, con artefactos separados para decodificación (pack/graphs) y prefill (prefill_s16). El runtime dx-open-runtime (escrito en Rust, binario dx_open_llm) ejecuta la inferencia sobre el NPU. No se documentan innovaciones técnicas adicionales más allá del propio empaquetado y las métricas de fidelidad frente al modelo base (WikiText-2 KL 0,02003 y Chat KL 0,02484).

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (etiquetas think heredadas del modelo base).
- Inferencia local en NPU edge DEEPX DX-M1 mediante dx_open_runtime.
- Ejecución con prefill optimizado (S=16) y decodificación greedy.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente (el modo thinking sugiere razonamiento interno, pero no se detalla).
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistentes locales en dispositivos edge con NPU DEEPX DX-M1: el paquete INT8 (1,10 GiB en decodificación) permite ejecutar un modelo de 1.2B en hardware de bajo consumo, adecuado para asistentes embebidos con presupuesto de memoria reducido.
- Razonamiento en tiempo casi real en kioscos o terminales industriales: con TTFT de 451,7 ms y 26,18 tok/s en DX-M1, es viable para interacciones conversacionales breves (hasta 128 tokens nuevos en el ejemplo de uso) en entornos con conectividad limitada.
- Procesamiento de prompts cortos en dispositivos de borde: el ejemplo usa --ctx 512, por lo que encaja en tareas de clasificación, resumen o respuesta a preguntas con contexto acotado.
- Prototipado de pipelines de razonamiento (etiquetas think) en hardware especializado: útil para validar flujos de razonamiento antes de escalar a modelos mayores.
- Evaluación de cuantización INT8 en NPU: las métricas de fidelidad (WikiText-2 KL 0,02003, Chat KL 0,02484, answer check 22/33) permiten comparar la degradación frente al modelo base en tareas de lenguaje y chat.
- Integración en sistemas embebidos con requisitos de privacidad: al ejecutarse localmente sobre DX-M1, los datos no salen del dispositivo, útil en escenarios con datos sensibles.
- Benchmarking de runtime dx-open-runtime: el repositorio incluye MANIFEST.json y BENCHMARKS.md para reproducir mediciones de TTFT, throughput y fidelidad.

## Benchmarks y rendimiento

DEEPX DX-M1 M.2 (`dx_open_llm`, `dxm1-open 3.2.2`, 128-in / 128-out greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Huella de memoria | 1,10 GiB decodificación / 2,06 GiB con prefill S=16 |
| TTFT / Decodificación | 451,7 ms / 26,18 tok/s (38,20 ms/tok) |
| WikiText-2 KL | 0,02003 (92,7 %) |
| Chat KL | 0,02484 (96,4 %) |
| Answer check | 22/33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,10 GiB en decodificación y 2,06 GiB con prefill S=16 sobre NPU DEEPX DX-M1 (no es VRAM de GPU, sino memoria del acelerador).
- GPU recomendadas: no aplica; el paquete DXNN v9 está orientado exclusivamente a NPU DEEPX DX-M1 (M.2).
- Compatibilidad con GPU de consumo: no disponible (el formato DXNN no es compatible con CUDA/ROCm).
- Opciones de despliegue: dx-open-runtime (binario dx_open_llm, compilado con cargo/Rust); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT 451,7 ms y 26,18 tok/s en DX-M1 con 128-in/128-out greedy.
- Repositorio: 3,0 GB en Hugging Face (pack, graphs y prefill_s16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-DX-M1 (este) | 1.2B | no disponible | NPU DEEPX DX-M1 | lfm1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM2.5-1.2B-Thinking | 1.2B | no disponible | GPU/CPU (formato original) | lfm1.0 | Hugging Face (LiquidAI) |
| Alternativas edge INT8 de ~1.2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el modelo base LiquidAI/LFM2.5-1.2B-Thinking: este repositorio es una versión cuantizada INT8 y empaquetada para DX-M1, con métricas de fidelidad publicadas frente al original. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el paquete DXNN v9 solo se ejecuta en NPU DEEPX DX-M1 con dx-open-runtime; no es portable a GPU ni CPU sin reconversión.
- Licencia lfm1.0: es necesario revisar las condiciones del proyecto LiquidAI para uso comercial; el repositorio indica que los pesos permanecen bajo la licencia upstream y que los cambios de empaquetado se documentan en NOTICE.
- Fidelidad limitada: el answer check es 22/33 y las KL de WikiText-2 y Chat indican una degradación medible frente al modelo base; conviene validar en la tarea concreta.
- Contexto acotado en el ejemplo de uso (--ctx 512): no se documenta la longitud máxima real del modelo base.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Sin datos de sesgos, alucinación ni seguridad publicados en la información disponible.
- Proyecto comunitario: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy reciente y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking/tree/fa4681e33c27d2861d1eacc9d29ccb68840344a0
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-thinking-deepx/
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Suite dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y MANIFEST.json: referenciados en el repositorio de Hugging Face (no se proporciona URL directa).
