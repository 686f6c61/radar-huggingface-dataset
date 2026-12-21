# Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix

## Resumen

Granite 3.0 8B Base para Tenstorrent Tensix es una conversión cuantizada del modelo base `ibm-granite/granite-3.0-8b-base` de IBM, publicada por Xylolabs con el objetivo de ejecutarlo sobre aceleradores Tenstorrent (Wormhole y Blackhole) mediante el stack `tt-metal` y `ttnn`. No es un modelo nuevo: los pesos originales en BF16 se han recuantizado a formatos de bloque de coma flotante (block-floating-point) propios del hardware Tensix, concreta­mente `bfloat4_b` y `bfloat8_b` para las capas de atención y MLP, y se han empaquetado como teselas Tensix.

La relevancia de esta ficha radica en que permite desplegar un transformer de 8.000 millones de parámetros en hardware no-GPU con un consumo medido de 67-71 W y un throughput de generación de ~28-29 tok/s en una sola placa Blackhole `p300c`. El repositorio ocupa 14,2 GB e incluye dos variantes empaquetadas: BFP4 (5,694 GB) y BFP8 (9,679 GB), con divergencias de calidad medidas frente al modelo BF16 original (KL medio de 0,05162 y 0,00090 respectivamente sobre 8.184 posiciones).

El modelo está orientado a generación de texto en inglés, con licencia Apache 2.0 heredada del modelo base, y no incluye cabecera de chat ni ajuste por instrucciones: es un modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura del modelo base Granite 3.0 8B) |
| Parametros totales | ~8.000 millones (heredados del modelo base; no se detalla recuento exacto en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` y `bfloat8_b` en atención y MLP; resto en bf16/float32; empaquetado en teselas Tensix |
| Idiomas soportados | Inglés (etiqueta `en`); la evaluación KL incluye posiciones en inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como teselas Tensix (`bfp4-packed/`, `bfp8-packed/`); unpack a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `ibm-granite/granite-3.0-8b-base` de IBM, un transformer decoder-only de aproximadamente 8.000 millones de parámetros. Xylolabs no ha entrenado el modelo desde cero ni ha realizado ajuste fino: la contribución es exclusivamente de cuantización y empaquetado para el formato nativo de Tensix.

El proceso de cuantización aplica block-floating-point con formatos `bfloat4_b` y `bfloat8_b` a las capas de atención y MLP, manteniendo el resto de parámetros en bf16 o float32. Los pesos resultantes se almacenan como teselas Tensix, un formato específico del acelerador que requiere herramientas de unpack para volver a BF16. La model card reporta la divergencia respecto al modelo BF16 original en términos de KL medio sobre 8.184 posiciones en inglés y coreano: 0,05162 para BFP4 y 0,00090 para BFP8. No se detallan datos de entrenamiento, composición del dataset ni si el modelo base incorporó RLHF o DPO en su construcción.

## Capacidades

- Generación de texto autoregresiva en inglés, en modo base (sin plantilla de chat ni ajuste por instrucciones).
- Razonamiento y conocimiento general heredados del modelo base Granite 3.0 8B.
- Generación de código y matemáticas en la medida en que el modelo base las soporte (no se documentan capacidades específicas en la model card).
- Ejecución en hardware Tenstorrent Wormhole y Blackhole mediante `tt-metal` y `ttnn`.
- Inferencia con decodificación greedy verificada: la model card indica coincidencia 32/32 con Transformers en modo greedy-32.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en placas Tenstorrent: el modelo se ejecuta en una sola Blackhole `p300c` con 67,3 W (BFP4) o 71,4 W (BFP8) y ~28-29 tok/s sostenidos, adecuado para entornos donde el consumo energético es un criterio prioritario.
- Servicio de generación de texto en inglés en edge o centros de datos con aceleradores Tensix: la variante BFP8 ofrece una divergencia KL de 0,00090 frente a BF16, lo que la hace apta para tareas de generación donde la fidelidad al modelo original es crítica.
- Prototipado y evaluación de modelos base en hardware no-GPU: útil para investigadores que quieran medir el impacto de la cuantización block-floating-point en tareas downstream antes de comprometerse con un despliegue.
- Generación de texto por lotes en modo batch 1: los datos de throughput reportados (pp512 ~4.160 tok/s, tg128 ~27-29 tok/s) permiten planificar cargas de trabajo de una sola petición secuencial.
- Extracción de características o scoring de texto en inglés: al ser un modelo base sin ajuste, puede usarse para completar prefijos y evaluar probabilidades de secuencias.
- Integración en pipelines de CI/CD para validación de cuantizaciones: la coincidencia 32/32 en greedy con Transformers permite usar el modelo como referencia de regresión al actualizar versiones de `tt-metal` o `ttnn`.
- Investigación en formatos de cuantización BFP: las dos variantes (BFP4 y BFP8) con KL medido facilitan estudios comparativos de precisión frente a tamaño.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí reporta métricas de divergencia y rendimiento de inferencia en hardware Tenstorrent:

| Metrica | BFP4 (`bfp4-packed/`) | BFP8 (`bfp8-packed/`) |
|---|---|---|
| Tamano empaquetado (GB) | 5,694 | 9,679 |
| KL medio a BF16 (8.184 posiciones EN+KO) | 0,05162 | 0,00090 |
| pp512 (tok/s, 1 chip) | 4.158 | 4.163 |
| tg128 d0 (tok/s, 1 chip) | 29,2 | 28,4 |
| tg128 d4096 (tok/s, 1 chip) | 27,2 | 26,9 |
| tg sostenido (tok/s) | 28,98 | 28,28 |
| Potencia (W) | 67,3 | 71,4 |
| Energia (J/tok) | 2,32 | 2,52 |

Mediciones realizadas en Blackhole `p300c` (125 W TDP, batch 1, TT-NN 0.83.0 trazado, `tensix-runner` `580d273`/`f46e7e1`). Greedy-32 coincide con Transformers (32/32).

## Requisitos de hardware

- VRAM: no aplica en el sentido convencional; el modelo se ejecuta en aceleradores Tenstorrent Tensix (Wormhole y Blackhole), no en GPU.
- Tamaño en disco: 5,694 GB para BFP4 y 9,679 GB para BFP8 (repositorio total de 14,2 GB con ambas variantes).
- GPU recomendadas: no aplica; el formato empaquetado en teselas Tensix no es directamente ejecutable en GPU. Para GPU sería necesario usar el modelo base `ibm-granite/granite-3.0-8b-base` en BF16 o cuantizaciones GGUF/AWQ.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole; las mediciones se hicieron en una Blackhole `p300c` de 125 W TDP.
- Opciones de despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`, commit `e4361257` o posterior) y unpack a BF16 mediante `python -m tensix_bfp.packed unpack` del repositorio `XylolabsInc/tensix-bfp-gptq`.
- Latencia y throughput: pp512 ~4.160 tok/s, tg128 ~27-29 tok/s, sostenido ~28-29 tok/s en una sola placa Blackhole; consumo de 67-71 W y 2,32-2,52 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Granite 3.0 8B Base Tenstorrent Tensix (este) | ~8B | No disponible | BFP4/BFP8 empaquetado Tensix; Wormhole y Blackhole | Apache 2.0 | Hugging Face (47 descargas) |
| ibm-granite/granite-3.0-8b-base | ~8B | No disponible en la informacion proporcionada | BF16 safetensors; GPU/CPU | Apache 2.0 | Hugging Face |
| Granite 3.0 8B en GGUF (cuantizaciones comunitarias) | ~8B | No disponible | GGUF Q4/Q8; llama.cpp, Ollama | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones estándar del mismo, ya que la model card no menciona alternativas comparables en hardware Tensix. El diferencial de esta versión es el formato nativo Tensix y la ejecución en Wormhole/Blackhole; frente al modelo base en BF16, la variante BFP8 mantiene una KL de 0,00090 con un tamaño de 9,679 GB.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde de forma fiable a prompts conversacionales ni sigue instrucciones complejas; requiere fine-tuning o plantillas específicas para uso en chat.
- Idioma: etiqueta oficial `en`; aunque la evaluación KL incluye coreano, no se garantiza calidad multilingüe.
- Contexto: la longitud de contexto no está documentada en la model card; no debe asumirse un valor concreto sin consultar la ficha del modelo base.
- Riesgo de alucinación: inherente a un modelo base de 8B; no se han publicado evaluaciones de factualidad.
- Divergencia de cuantización: BFP4 introduce una KL media de 0,05162 frente a BF16, considerablemente mayor que BFP8 (0,00090); para tareas sensibles a la precisión se recomienda BFP8.
- Restricción de hardware: los pesos están empaquetados como teselas Tensix y no son directamente cargables en Transformers, vLLM, llama.cpp ni Ollama sin unpack previo a BF16.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Métricas de rendimiento limitadas a batch 1 y a una configuración concreta (Blackhole `p300c`, TT-NN 0.83.0); no se reportan resultados en Wormhole ni con batch mayor.
- Repositorio con muy baja adopción (47 descargas, 0 likes); no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
