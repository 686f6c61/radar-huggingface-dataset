# Xylolabs/LFM2.5-1.2B-Thinking-Mobilint-ARIES

## Resumen

LFM2.5-1.2B-Thinking-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo LiquidAI/LFM2.5-1.2B-Thinking, preparado por Xylolabs para ejecutarse en la NPU Mobilint ARIES (MLA100). El modelo original es un transformer híbrido de 1,17B parámetros desarrollado por Liquid AI, diseñado para despliegue en dispositivo (on-device) con razonamiento en modo "thinking". La versión publicada aquí cuantiza los pesos a W8A16/O16 y los empaqueta para el runtime propietario de ARIES.

La relevancia de esta ficha radica en que muestra una ruta de despliegue en NPU dedicada con métricas medidas en hardware real: 45,34 tok/s en decodificación, TTFT de 98,5 ms a 128 tokens y 23,99 W activos en la MLA100. Frente a la inferencia en CPU o GPU, este empaquetado permite ejecutar un modelo de razonamiento de 1,2B con calidad casi idéntica al checkpoint FP32 (KL 0,0073 en WikiText-2) en un acelerador de bajo consumo.

El modelo base emplea una arquitectura híbrida con bloques de convolución doblemente compuerta y bloques de atención GQA, entrenado con 28T tokens y refinado mediante RL multietapa. La versión ARIES conserva el pipeline de generación de texto y el soporte multilingüe en ocho idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 16 capas (10 bloques de convolución doblemente compuerta + 6 bloques GQA) |
| Parametros totales | 1,17B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16/O16 (Global8, 8 núcleos, prefill por lotes M=64) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (uso comercial por encima de 10M USD de ingresos anuales requiere licencia aparte de Liquid AI) |
| Formato de pesos | `.mxqpack` (paquete propietario para NPU Mobilint ARIES); checkpoint base en BF16 |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Thinking es un transformer híbrido de 16 capas que combina 10 bloques de convolución doblemente compuerta (shortconv) con 6 bloques de atención con GQA. Esta mezcla busca reducir el coste computacional en inferencia secuencial frente a un transformer puramente atencional, manteniendo capacidad de modelado de contexto. El entrenamiento se realizó con un presupuesto de 28T tokens (ampliado desde los 10T de la generación anterior) y un pipeline de RL multietapa orientado a razonamiento.

La variante ARIES no modifica la arquitectura: parte del checkpoint BF16 de LiquidAI (`fa4681e33c`), lo cuantiza a W8A16/O16 y lo empaqueta con el compilador `aries-open-compiler` para el runtime `aries-open-runtime` y el driver `aries-open-driver` sobre `/dev/aries0`. La cuantización Global8 agrupa pesos en 8 núcleos para el prefill por lotes (M=64), lo que permite mantener una fidelidad alta respecto al modelo original: KL de 0,0073 (96,48% top-1) en WikiText-2 de 256 tokens y KL de 0,0026 (97,27% top-1) en prompts de chat EN+KO.

## Capacidades

- Generación de texto con modo de razonamiento (thinking): el modelo produce cadenas de razonamiento antes de la respuesta final, usando etiquetas think.
- Razonamiento matemático y resolución de problemas paso a paso (el ejemplo de uso del autor es `Compute 37 * 24 + 19 step by step`).
- Generación de código y tareas de instrucción general.
- Soporte multilingüe en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Inferencia en NPU Mobilint ARIES mediante el runtime `aries-rt` con subcomando `pack-llm` y modo `--chat`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información proporcionada.

## Casos de uso

- Asistente de razonamiento en dispositivo: el modelo puede ejecutar cadenas de razonamiento localmente en una NPU MLA100 con 23,99 W activos, adecuado para entornos con restricciones de consumo energético o sin conectividad a la nube.
- Automatización de cálculo y resolución de problemas matemáticos en aplicaciones de escritorio: el modo thinking permite descomponer operaciones paso a paso, con TTFT de 98,5 ms a 128 tokens, lo que da una respuesta inicial rápida en interfaces interactivas.
- Chat multilingüe en ocho idiomas: el paquete conserva el soporte de en, ar, zh, fr, de, ja, ko y es, útil para asistentes locales en mercados con varios idiomas sin depender de servicios externos.
- Evaluación y prototipado de despliegue en NPU: el paquete `.mxqpack` junto con `aries-rt` sirve para validar pipelines de inferencia en hardware ARIES antes de pasar a producción, con métricas de calidad (KL, top-1) y de rendimiento (tok/s, J/tok) ya medidas.
- Generación de texto en entornos embebidos o industriales: con 1,10 GiB de DRAM en la NPU y 1,46 GB de tamaño de archivo, encaja en dispositivos con memoria limitada donde no cabe un modelo de mayor tamaño.
- Integración en aplicaciones de escritorio con requisitos de eficiencia energética: 0,529 J/tok medidos en MLA100 permiten estimar el coste energético por respuesta en despliegues alimentados por batería o con presupuesto térmico ajustado.

## Benchmarks y rendimiento

Métricas medidas por el autor en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, Global8 con prefill por lotes M=64), evaluadas sobre WikiText-2 de 256 tokens y prompts de chat EN+KO frente a Hugging Face FP32:

| Metrica | Valor |
|---|---|
| Precisión | W8A16 (Global8) |
| Tamaño del archivo | 1,46 GB |
| DRAM en NPU | 1,10 GiB |
| Calidad WikiText-2 | KL 0,0073 (96,48% top-1) |
| Calidad chat EN+KO | KL 0,0026 (97,27% top-1) |
| Throughput decodificación (`tg128`) | 45,34 tok/s |
| TTFT a 128 tokens | 98,5 ms |
| Consumo activo | 23,99 W (media completa 19,32 W) |
| Eficiencia energética | 0,529 J/tok |

El modelo base declara 239 tok/s en decodificación sobre CPU AMD y 82 tok/s en NPU móvil, aunque no se proporcionan cifras de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM: 1,10 GiB de DRAM en la NPU MLA100 para el paquete W8A16; el archivo ocupa 1,46 GB en disco. El modelo base se ejecuta en menos de 1 GB de memoria según Liquid AI.
- GPU/NPU recomendadas: Mobilint ARIES (MLA100) es el destino del paquete `.mxqpack`. Para el modelo base, Liquid AI menciona soporte en CPU AMD, NPU móvil, llama.cpp, MLX y vLLM.
- Consumer GPU: no se documenta compatibilidad del paquete `.mxqpack` con GPU de consumo; el formato es específico de la NPU ARIES. El modelo base en BF16 podría ejecutarse en GPU de consumo, pero no hay cifras en la información disponible.
- Despliegue: `aries-rt` (runtime de Xylolabs) con `aries-open-driver` sobre `/dev/aries0`; para el modelo base, llama.cpp, MLX y vLLM.
- Latencia y throughput: 45,34 tok/s de decodificación y TTFT de 98,5 ms a 128 tokens en MLA100; 239 tok/s en CPU AMD y 82 tok/s en NPU móvil para el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-Mobilint-ARIES | 1,17B | No disponible | LFM Open License v1.0 | Paquete `.mxqpack` para NPU ARIES |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | 1,17B | No disponible | LFM Open License v1.0 | Hugging Face, BF16 |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | No disponible | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-1.2B-Base | 1,2B | No disponible | LFM Open License v1.0 | Hugging Face |

La comparativa se limita a la familia LFM2.5 porque la información proporcionada no incluye datos de modelos de otros fabricantes con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El paquete `.mxqpack` es específico de la NPU Mobilint ARIES y requiere `aries-open-driver` y `aries-rt` (>= ac6bfd3); no es portable a GPU o CPU sin reconvertir al checkpoint base.
- La licencia LFM Open License v1.0 exige una licencia separada de Liquid AI, Inc. para uso comercial por entidades con 10M USD o más de ingresos anuales.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- La cuantización W8A16 introduce una pérdida de fidelidad frente al FP32 (KL 0,0073 en WikiText-2, 96,48% top-1), aceptable pero no nula.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni límites de contexto en la información disponible.
- El modo thinking puede aumentar la longitud de las respuestas y el consumo de tokens; en despliegues con presupuesto de latencia ajustado conviene controlar `--max-tokens`.
- El soporte de tool calling, agentes y otras capacidades avanzadas no está documentado para este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks del paquete: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-1-2b-thinking-on-device-reasoning-under-1gb
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
