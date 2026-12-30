# Xylolabs/Qwen3.5-0.8B-Mobilint-ARIES

## Resumen
Qwen3.5-0.8B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo base Qwen/Qwen3.5-0.8B, compilado específicamente para acelerar la inferencia en la NPU Mobilint ARIES (MLA100). Lo publica Xylolabs bajo su licencia propietaria (`xylolabs-proprietary-1.0`), mientras que el modelo original de Qwen queda bajo Apache 2.0. El bundle se construye con `mblt-open-compiler` y se ejecuta con `mblt-open-runtime` / `aries-rt` sobre el dispositivo `/dev/aries0`.

El modelo resuelve un problema muy concreto: ejecutar un LLM de 0,8B parámetros en hardware NPU dedicado con un peso empaquetado de 1,30 GB y 735 MiB de DRAM en la NPU, manteniendo una fidelidad alta respecto al FP32 de referencia (KL de 0,0017 en WikiText-2 y 0,0024 en chat EN+KO, con 96,88 % de top-1 en ambos casos). En la MLA100 alcanza 52,31 tok/s con un TTFT de 275 ms a 128 tokens en decodificación greedy.

Es relevante ahora porque demuestra una vía práctica de despliegue en NPUs de bajo consumo para modelos compactos con arquitectura híbrida (Gated Delta Networks), y porque el modelo base Qwen3.5 introduce cobertura multilingüe amplia (201 idiomas y dialectos) y una base unificada de visión-lenguaje. La ficha se centra en el bundle para MLA100, pero conviene tener presente que el modelo original no está diseñado para producción a gran escala: según Qwen, sus usos previstos son prototipado, fine-tuning específico e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-0.8B: modelo causal de lenguaje con encoder de visión; arquitectura híbrida con Gated Delta Networks (GDN) y Mixture-of-Experts disperso |
| Parametros totales | 0,8B (modelo base) |
| Parametros activos | No disponible para este tamaño; la variante 0,8B no detalla parámetros activos MoE |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) con agrupación Global8; empaquetado en `.mxqpack` |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko) y multilingüe; el modelo base Qwen3.5 declara cobertura de 201 idiomas y dialectos |
| Licencia | `xylolabs-proprietary-1.0` para el bundle y textos asociados; Apache 2.0 para el modelo original Qwen/Qwen3.5-0.8B |
| Formato de pesos | `.mxqpack` (bundle propietario para NPU MLA100); el modelo base original en safetensors para Transformers |
| Dimension oculta | 1024 (modelo base) |
| Tamaño del bundle | 1,30 GB en disco; 735 MiB en DRAM de la NPU |
| Biblioteca de inferencia | `mobilint` (`aries-rt` v0.1.5 o superior) |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-0.8B es un modelo causal de lenguaje con encoder de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). Qwen describe la arquitectura como híbrida, combinando Gated Delta Networks con Mixture-of-Experts disperso para conseguir alto rendimiento con baja latencia y coste. En la ficha del bundle también aparece la etiqueta `gdn`, que confirma que la capa diferencial encadenada forma parte de la arquitectura efectiva del modelo base.

Qwen señala además una base unificada de visión-lenguaje con entrenamiento de fusión temprana sobre tokens multimodales, generalización de RL a entornos multiagente a escala de millones de agentes e infraestructura de entrenamiento multimodal con cerca del 100 % de eficiencia respecto a entrenamiento solo-texto. No se detalla en la información proporcionada el número exacto de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO concretos.

El bundle de Xylolabs no entrena: cuantiza y compila los pesos originales para la NPU MLA100. El proceso aplica cuantización estática de pesos a 8 bits (W8A16) con agrupación Global8, de forma que la pérdida de calidad medida es muy baja: KL de 0,0017 en WikiText-2 (256 tokens) y 0,0024 en prompts de chat en inglés y coreano, con 96,88 % de top-1 en ambos casos frente a la referencia en FP32.

## Capacidades
- Generación de texto en inglés, chino y coreano, con soporte multilingüe declarado en el modelo base (201 idiomas y dialectos).
- Razonamiento, respuesta a preguntas y conversación multi-turno en modo chat mediante la bandera `--chat` de `aries-rt`.
- Capacidades de codificación y agentes heredadas del pre-entrenamiento y post-entrenamiento de Qwen3.5 (la model card del base cita específicamente benchmarks de razonamiento, código, agentes y comprensión visual).
- Visión y comprensión multimodal a través del encoder de visión del modelo base; el bundle `.mxqpack` orientado a texto no detalla el soporte de entrada multimodal en la inferencia de la NPU.
- Integración con herramientas y agentes: el modelo card propone un "slowstart" que permite a agentes de código descargar el bundle y lanzarlo en `aries-rt`.
- Decodificación greedy optimizada en NPU con prefill por lotes (`M=64`, 8 núcleos) y 52,31 tok/s de rendimiento.
- Gestión de idiomas de la familia India y asiática (hindi, bengalí, vietnamita descompuesto y coreano): la versión mínima de `aries-rt` (v0.1.5) corrige un problema previo que rechazaba parte de estos textos.

## Casos de uso
- **Atención al cliente en dispositivos de bajo consumo**: el modelo puede sostener conversaciones multi-turno en inglés, chino y coreano con 52 tok/s y TTFT de 275 ms, suficiente para un asistente embebido en la NPU MLA100 sin depender de la nube.
- **Prototipado rápido de modelos de 0,8B**: util como referencia de fidelidad cuantizada (KL 0,0017–0,0024 frente a FP32) para validar pipelines de cuantización W8A16 y evaluar el efecto de agrupaciones Global8 antes de portar modelos mayores.
- **Generación de código asistida en local**: el modelo hereda capacidades de programación de Qwen3.5 y puede ejecutarse con decodificación greedy sobre `/dev/aries0` en un equipo de escritorio, útil para autocompletado y revisión de código sin GPU dedicada.
- **Traducción y generación multilingüe EN/ZH/KO**: la cobertura de tres idiomas principales más el soporte multilingüe del base permite clasificación, resumen y traducción de documentos en entornos de borde.
- **Asistentes offline en edge**: con 1,30 GB de peso y 735 MiB de DRAM en la NPU, el bundle cabe en placas industriales, cajas de borde o equipos de escritorio con la MLA100 por PCIe 4.0 x8, lo que habilita inferencia local sin conectividad.
- **Componente de cadena multiagente**: el modelo puede actuar como agente pequeño encargado de enrutado, extracción de entidades o resumen en pipelines donde un LLM mayor delega tareas de bajo coste en la NPU.
- **Evaluación de herramientas basadas en NPU**: el bundle sirve para validar la cadena `mblt-open-compiler` → `mblt-open-runtime` → `aries-open-driver` antes de invertir en hardware o en portar otros modelos.
- **Investigación sobre arquitecturas híbridas (GDN)**: el modelo permite reproducir experimentos de Arquitectura con Gated Delta Networks en una plataforma de bajo consumo, con métricas de KL y top-1 publicadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K) en la información disponible. La model card del bundle sí incluye métricas de fidelidad y rendimiento en NPU MLA100 frente a la referencia en FP32:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamaño del bundle | 1,30 GB |
| DRAM de la NPU | 735 MiB |
| Calidad WikiText-2 (KL / top-1) | 0,0017 / 96,88 % |
| Calidad chat EN+KO (KL / top-1) | 0,0024 / 96,88 % |
| Throughput en MLA100 | 52,31 tok/s |
| TTFT a 128 tokens | 275 ms |
| Entorno de medida | PCIe 4.0 x8, fw 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, prefill por lotes M=64 en 8 nucleos |

La medición se hizo sobre 256 tokens de WikiText-2 y prompts de chat en inglés y coreano.

## Requisitos de hardware
- **VRAM/DRAM**: 735 MiB de DRAM en la NPU MLA100 para el bundle cuantizado. El modelo base en FP32 requeriría aproximadamente 1,6 GB solo de pesos, sin contar activaciones ni KV cache.
- **GPU recomendadas**: la NPU Mobilint ARIES MLA100 conectada por PCIe 4.0 x8. En la información disponible no se dan referencias oficiales para GPU (A100, H100, RTX 4090), que no son el destino de este bundle.
- **Consumer GPU**: el bundle `.mxqpack` está compilado para la NPU MLA100 y no está pensado para GPUs de consumo. Para ejecutar el modelo base (Qwen3.5-0.8B en safetensors) en RTX 4090 o similar se puede usar el repositorio original, pero la cuantización W8A16 Global8 específica de este bundle es propietaria.
- **Opciones de despliegue**: `aries-rt` v0.1.5 o superior, junto con `aries-open-driver` y `mblt-open-runtime`, sobre `/dev/aries0`. El flujo de referencia es `hf download` seguido de `aries-rt pack-llm ... --chat --prompt ... --max-tokens 64`. El modelo base original es compatible con Transformers, vLLM, SGLang y KTransformers según la model card de Qwen.
- **Latencia y throughput**: 52,31 tok/s y 275 ms de TTFT a 128 tokens en MLA100 (decodificación greedy, prefill M=64).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Mobilint-ARIES (este bundle) | 0,8B totales (W8A16) | No disponible | 52,31 tok/s, TTFT 275 ms en MLA100; KL 0,0017 WikiText-2 | Propietaria Xylolabs 1.0 para el bundle; Apache 2.0 para el base | Hugging Face + NPU MLA100 |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible en la info | No disponible | Apache 2.0 | Hugging Face + vLLM/SGLang/Transformers |
| Moviles de 0,5–1B como Qwen3-0.6B, Llama-3.2-1B | 0,6–1,2B | Variable | No aplica para esta comparativa directa | Apache 2.0 / Llama 3.2 Community | Hugging Face |
| Gemma 3 1B | 1B | 32K (modelo más grande) | No aplica | Gemma Terms | Hugging Face |

La comparativa directa más relevante es frente al propio Qwen/Qwen3.5-0.8B sin cuantizar: mismo tamaño, distinta licencia (propietaria para el bundle), un público distinto (NPU MLA100 frente a GPU/CPU) y pérdida de calidad muy baja en KL. Para modelos alternativos de tamaño similar no se han recogido resultados de benchmarks en la información disponible, por lo que no se ofrecen cifras comparativas.

## Limitaciones y advertencias
- **Licencia propietaria del bundle**: los pesos `.mxqpack` y los textos asociados se publican bajo `xylolabs-proprietary-1.0`, no bajo Apache 2.0. El uso comercial del bundle debe revisarse contra los términos de esa licencia; solo el modelo base original (Qwen/Qwen3.5-0.8B) está bajo Apache 2.0.
- **Restricción de hardware**: el bundle está compilado para la NPU Mobilint ARIES (MLA100) y no funciona en GPU ni CPU convencionales. Ejecutarlo en otra plataforma requiere volver a portar desde el modelo base.
- **No afiliación**: proyecto comunitario independiente, no afiliado ni patrocinado por Mobilint, Inc. Mobilint y ARIES son marcas de Mobilint, Inc.
- **Versión mínima del runtime**: `aries-rt` < 0.1.5 rechaza parte de textos en hindi, bengalí, vietnamita descompuesto y coreano. Es imprescindible usar v0.1.5 o superior.
- **Tamaño y contexto**: el modelo base tiene 0,8B parámetros y la información no detalla la ventana de contexto. No es adecuado para tareas que requieran razonamiento de largo alcance o libros completos sin un retrieval externo.
- **Riesgo de alucinación**: no se han publicado evaluaciones de seguridad, sesgos ni tasas de alucinación en la información disponible. Como todo LLM de 0,8B, se espera un riesgo elevado en preguntas factuales abiertas, por lo que conviene validar sus salidas con herramientas externas.
- **Sesgos**: no hay información publicada sobre sesgos específicos para esta variante.
- **Idiomas**: el bundle trabaja principalmente en inglés, chino y coreano; para otros de los 201 idiomas del base la calidad puede degradarse y no se ha medido.
- **Uso en producción**: Qwen describe el modelo base como destinado a prototipado, fine-tuning específico e investigación; no está orientado a producción a gran escala sin validación ad-hoc.
- **Actualización de pesos**: el 28 de diciembre de 2026 se reconstruyó el archivo `.mxqpack`. Los pesos, tamaño y resultados no cambiaron; las descargas anteriores siguen funcionando. Conviene registrar el SHA-256 del MANIFEST para reproducibilidad.

## Enlaces
- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revisión listada del base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mobilint-aries/
- Repositorio `mblt-open-suite`: https://github.com/XylolabsInc/mblt-open-suite
- Repositorio `mblt-open-compiler`: https://github.com/XylolabsInc/mblt-open-compiler
- Repositorio `mblt-open-runtime`: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- Benchmark públicas de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización BFP/GPTQ (logos y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Archivos internos del bundle: `BENCHMARKS.md`, `MANIFEST`, `LICENSE`, `LICENSE-ORIGINAL`, `NOTICE`
