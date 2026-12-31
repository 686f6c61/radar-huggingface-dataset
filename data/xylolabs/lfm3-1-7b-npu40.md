# Xylolabs/LFM3-1.7B-NPU40

## Resumen

LFM3-1.7B-NPU40 es un paquete de pesos cuantizados y compilados por Xylolabs Inc. a partir del decodificador de texto de LiquidAI/LFM3-1.7B (revision `f72dfe953f534820b0cbbbff63b003fd2d43ced5`), preparado para su ejecución en una tarjeta NPU PCIe mediante el compilador `xylo-npu-compiler`. El artefacto resultante emplea el formato propietario `.n40pack` con precisión W8A16 (esquema Global8) y ocupa 2,30 GB.

El modelo base, desarrollado por Liquid AI, es un modelo de texto de 1.700 millones de parámetros con arquitectura tri-híbrida (etiqueta `shortconv` en el repositorio), entrenado para agentes locales y aplicaciones especializadas, con una ventana de contexto de 256.000 tokens. La versión NPU40 mantiene las 12 lenguas declaradas del original (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita y tailandés).

Su relevancia es limitada y muy específica: no es un checkpoint usable en GPU convencional ni en llama.cpp, sino un binario empaquetado para hardware NPU concreto y con una licencia propietaria de Xylolabs. Además, la propia model card advierte de que los archivos usan un contenedor antiguo y que `npu40-rt` solo podrá cargarlos después de que se sustituyan por copias convertidas, por lo que el artefacto actual no es directamente operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-híbrida (modelo base LFM3; etiqueta `shortconv`) |
| Parametros totales | 1,7 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256.000 tokens (modelo base) |
| Tipos de cuantizacion | W8A16 con esquema Global8 (formato propio `.n40pack`) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th |
| Licencia | Xylolabs Proprietary License 1.0 (artefacto); LFM Open License v1.0 (modelo original) |
| Formato de pesos | `.n40pack` (archivo `lfm3_1p7b_w8a16o16_global8.n40pack`, 2,30 GB) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de Liquid AI emplea una arquitectura tri-híbrida, que combina mecanismos de atención con capas convolucionales cortas (etiqueta `shortconv`) para reducir el coste de la ventana de contexto larga. El paquete NPU40 no altera la arquitectura: toma el checkpoint original en BF16, lo cuantiza a W8A16/O16 con un esquema de cuantización global a 8 bits y lo empaqueta en el contenedor `.n40pack` mediante `xylo-npu-compiler`, orientado a una tarjeta NPU PCIe.

Según la model card del modelo original, LFM3-1.7B fue post-entrenado para entornos agénticos (Hermes Agent, Pi y OpenClaw) y está pensado para ajuste fino rápido en una sola GPU. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La cuantización y el empaquetado fueron realizados por Jiyong Youn (hletrd) en Xylolabs Inc.

## Capacidades

- Generación de texto en 12 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita y tailandés.
- Diseñado para cargas agénticas: la model card del modelo base indica post-entrenamiento para harnesses como Hermes Agent, Pi y OpenClaw.
- Ventana de contexto de 256.000 tokens en el modelo base, adecuada para conversaciones largas y documentos extensos.
- Capacidad de especialización mediante ajuste fino en una sola GPU (según el modelo original).
- Ejecución orientada a NPU PCIe mediante el runtime `npu40-rt` y el compilador `xylo-npu-compiler`.
- Soporte de tool calling, function calling, modo de razonamiento o visión: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de agentes locales en hardware con NPU PCIe: el paquete está compilado específicamente para tarjetas NPU mediante `xylo-npu-compiler`, de modo que permite ejecutar el decodificador de LFM3 en entornos donde no hay GPU dedicada o donde se busca descargar el trabajo de la CPU.
- Asistentes conversacionales multi-turno con contexto largo: el modelo base soporta 256.000 tokens de ventana, lo que permite mantener historiales extensos o procesar documentos completos en una sola pasada (sujeto a la validez del paquete convertido).
- Procesamiento multilingüe en 12 idiomas: útil para atención al cliente o resumen de documentos en mercados con idiomas asiáticos y europeos, aprovechando la cobertura declarada de en, ar, zh, fr, de, it, ja, ko, pt, es, vi y th.
- Prototipado de agentes especializados: el modelo base está post-entrenado para harnesses agénticos (Hermes Agent, Pi, OpenClaw), por lo que sirve como punto de partida para flujos con múltiples pasos e invocación de herramientas.
- Evaluación de rendimiento en NPU: el artefacto permite medir latencia y throughput de un decodificador de 1,7B en una NPU PCIe con cuantización W8A16, como referencia para decisiones de despliegue en borde.
- Ajuste fino posterior en un dominio concreto: según la model card original, LFM3-1.7B admite ajuste fino rápido en una sola GPU, aunque para ello habría que partir del checkpoint BF16 original y no del paquete `.n40pack`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el paquete `.n40pack`, ya que está compilado para NPU PCIe y no para GPU. La model card del modelo base indica que a 4 bits ocupa aproximadamente 1 GB de memoria.
- GPU recomendadas: no aplica; el artefacto requiere una tarjeta NPU PCIe compatible con `npu40-rt`.
- Compatibilidad con GPU de consumo: no; el formato `.n40pack` no es cargable por runtimes de GPU convencionales.
- Opciones de despliegue: `npu40-rt` (runtime de Xylolabs) tras la conversión del contenedor; no disponible para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia operativa: la model card indica que los archivos usan el layout de contenedor anterior y que `npu40-rt` solo podrá cargarlos después de que copias convertidas reemplacen a los actuales en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-NPU40 | 1,7B (base) | 256K (base) | `.n40pack` W8A16 | Xylolabs Proprietary 1.0 | Solo NPU PCIe vía `npu40-rt` |
| LiquidAI/LFM3-1.7B | 1,7B | 256K | BF16 (checkpoint original) | LFM Open License v1.0 | Hugging Face, GPU/CPU |
| Otros modelos de 1,7B de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete no es ejecutable en el estado actual: la model card advierte de que usa el layout de contenedor anterior y que `npu40-rt` solo lo cargará tras la conversión.
- Licencia restrictiva: el artefacto está bajo Xylolabs Proprietary License 1.0 y el modelo original bajo LFM Open License v1.0. El uso comercial por entidades con ingresos anuales de 10 millones de dólares o más exige una licencia separada de Liquid AI, Inc.
- Dependencia total de hardware y software propietarios: requiere una NPU PCIe concreta y el runtime `npu40-rt`; no hay soporte para ecosistemas estándar como vLLM, llama.cpp u Ollama.
- La cuantización W8A16 puede degradar la calidad respecto al checkpoint BF16 original; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de uso en producción.
- La model card del modelo base está truncada en la información disponible, por lo que pueden faltar detalles sobre entrenamiento y evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-NPU40
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola: https://console.liquid.ai/dashboard
- Referencia arXiv: arxiv:2612.00514
