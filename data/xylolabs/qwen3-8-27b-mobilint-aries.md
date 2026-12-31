# Xylolabs/Qwen3.8-27B-Mobilint-ARIES

## Resumen

Qwen3.8-27B-Mobilint-ARIES es una compilación cuantizada en formato `.mxqpack` del modelo base Qwen/Qwen3.8-27B, empaquetada por Xylolabs para ejecutarse en el acelerador NPU Mobilint ARIES (MLA100). El artefacto contiene únicamente la parte textual del modelo: no procesa imágenes ni entradas multimodales. Emplea pesos de 4 y 6 bits con activaciones de 16 bits y ocupa 18,61 GB en disco, con un consumo de DRAM en NPU de 14,81 GiB.

La relevancia de esta ficha radica en que demuestra la viabilidad de desplegar un modelo de 27.000 millones de parámetros sobre una NPU de bajo consumo (24,8 W en fase de decodificación) manteniendo una fidelidad razonable respecto al original en FP32: KL de 0,0209 en WikiText-2 y 0,0385 en datos de chat, con un Top-1 del 93,0 % y 91,0 % respectivamente. El rendimiento es modesto en términos absolutos (3,60 tokens/s de decodificación y 3.120 ms hasta el primer token), lo que lo sitúa en escenarios de inferencia por lotes o en el borde, no en servicios interactivos de alta concurrencia.

El paquete se distribuye bajo la licencia propietaria Xylolabs Proprietary License 1.0, mientras que el modelo original permanece bajo Apache 2.0. Se trata de un proyecto comunitario independiente, sin afiliación con Mobilint, Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención lineal GDN (según etiqueta `gdn` de la model card); arquitectura exacta del modelo base no detallada en la información disponible |
| Parametros totales | 27 B (según la denominación del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4/W6 con activaciones A16 (w4w6a16o16); empaquetado en `.mxqpack` con escala global de 8 bits (`global8`) |
| Idiomas soportados | No disponible |
| Licencia | Xylolabs Proprietary License 1.0 (artefacto compilado); Apache 2.0 (modelo base) |
| Formato de pesos | `.mxqpack` (formato propietario para NPU Mobilint ARIES/MLA100) |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento del modelo Qwen/Qwen3.8-27B (commit `37561816e66b5b9153b1b64c10968c18c1e6f4a0`), orientada a la NPU Mobilint ARIES (MLA100). La model card etiqueta el modelo con `gdn`, lo que apunta a un mecanismo de atención lineal de tipo Gated Delta Network, aunque no se documenta en detalle la arquitectura del modelo base. Los pesos se almacenan en 4 y 6 bits y las activaciones en 16 bits, con una escala global de 8 bits para todo el modelo. El fichero principal, `qwen38_27b_w4w6a16o16_global8.mxqpack`, suma 18,61 GB en disco y requiere 14,81 GiB de DRAM en la NPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre técnicas de decodificación especulativa o atención dispersa. La cuantización emplea una metodología de GPTQ sobre bloque de precisión mixta (la referencia en el repositorio del autor apunta a `tensix-bfp-gptq`), pero el detalle del procedimiento no está en la información disponible. La fidelidad del resultado cuantizado se mide con KL frente al original FP32 en 256 tokens, con valores de 0,0209 (WikiText-2) y 0,0385 (chat).

## Capacidades

- Generación de texto en formato de chat con etiquetas personalizadas (`im_start`/`im_end`).
- Modo de razonamiento con etiquetas think, tal y como muestra el prompt de ejemplo de la model card.
- Inferencia sobre NPU Mobilint ARIES (MLA100) mediante el runtime `aries-rt` de `mblt-open-runtime` (v0.4.1 o superior).
- Empaquetado offline con `aries-rt pack-llm`, con límite de tokens configurable (`--max-tokens`, 512 en el ejemplo).
- No incluye capacidades de visión, audio ni procesamiento de imágenes: la model card indica explícitamente que solo contiene la parte textual.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.
- No se documenta cobertura multilingüe en la información disponible.

## Casos de uso

- Inferencia de borde con presupuesto energético reducido: con 24,8 W en decodificación y 3,60 tokens/s, el modelo es adecuado para entornos donde la energía es el recurso limitante (kioscos, equipos industriales, dispositivos autónomos) y no se requiere latencia interactiva.
- Procesamiento por lotes en dispositivos con NPU: la combinación de 14,81 GiB de DRAM y 18,61 GB de disco permite desplegar el modelo en hardware con memoria moderada, generando respuestas largas de forma asíncrona.
- Razonamiento asistido con modo think: el formato de chat del modelo incluye etiquetas think, útil para tareas que requieren cadenas de razonamiento internas antes de la respuesta final.
- Sustitución in situ de modelos en FP32: el KL de 0,0209 en WikiText-2 y el 93,0 % de Top-1 permiten migrar cargas de inferencia textual desde el modelo original a la NPU manteniendo una fidelidad alta respecto al original en FP32.
- Generación de texto en entornos aislados o air-gapped: el empaquetado `.mxqpack` y el runtime `aries-rt` permiten descargar el artefacto y ejecutarlo offline con el driver abierto `aries-open-driver`.
- Evaluación y desarrollo de pipelines sobre NPU: la model card ofrece un quickstart para agentes de código y comandos reproducibles, lo que facilita la integración en pruebas de CI que validen el comportamiento del runtime `mblt-open-runtime`.
- Investigación en cuantización: el par (modelo base, artefacto cuantizado) con métricas KL y Top-1 publicadas sirve como referencia para comparar estrategias de cuantización W4/W6 sobre NPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fichero | `qwen38_27b_w4w6a16o16_global8.mxqpack` |
| Tamano en disco | 18,61 GB |
| DRAM en NPU | 14,81 GiB |
| KL en WikiText-2 (vs. FP32, 256 tokens) | 0,0209 (menor es mejor) |
| KL en chat (vs. FP32, 256 tokens) | 0,0385 (menor es mejor) |
| Top-1 en WikiText-2 | 93,0 % |
| Top-1 en chat | 91,0 % |
| Velocidad de decodificacion | 3,60 tok/s (128 tokens generados tras prompt de 128 tokens) |
| Latencia hasta el primer token | 3.120 ms |
| Consumo en decodificacion | 24,8 W |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. Las métricas anteriores son las únicas publicadas en la model card.

## Requisitos de hardware

- Acelerador: NPU Mobilint ARIES (MLA100), con DRAM de 14,81 GiB dedicada al modelo según la model card.
- VRAM/DRAM: 14,81 GiB en NPU; el fichero en disco ocupa 18,61 GB.
- GPU compatibles: no aplica; el formato `.mxqpack` está dirigido a la NPU ARIES. No se documenta ejecución en GPU (A100, H100, RTX 4090, etc.).
- Consumo: 24,8 W en fase de decodificacion, según la model card.
- Latencia y throughput: 3,60 tok/s de decodificacion y 3.120 ms de tiempo hasta el primer token, medidos con 128 tokens de prompt y 128 tokens generados.
- Software: `aries-open-driver` (repositorio del autor) y `aries-rt` de `mblt-open-runtime` v0.4.1 o posterior. Los pesos se empaquetan con `aries-rt pack-llm` antes de la inferencia.
- Opciones de despliegue: el procedimiento documentado es la descarga con `hf download` y la ejecución con `aries-rt pack-llm`. No consta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Mobilint-ARIES (este artefacto) | 27 B | No disponible | Kl 0,0209 WikiText-2 / 0,0385 chat; Top-1 93,0 % / 91,0 %; 3,60 tok/s | Xylolabs Proprietary 1.0 (artefacto); Apache 2.0 (base) | Hugging Face, runtime `mblt-open-runtime` |
| Qwen/Qwen3.8-27B (modelo base) | 27 B | No disponible | K.I. 0 (referencia FP32) | Apache 2.0 | Hugging Face |
| Otros modelos cuantizados de 27 B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada. La única comparación directa disponible es con el modelo base en FP32, que se usa como referencia para la métrica KL.

## Limitaciones y advertencias

- La licencia del artefacto es propietaria (Xylolabs Proprietary License 1.0): el uso comercial o la redistribución pueden estar restringidos por los términos del fichero `LICENSE`, distinto del Apache 2.0 del modelo base.
- El artefacto está atado a la NPU Mobilint ARIES (MLA100) y al runtime `aries-rt` v0.4.1 o superior; no es portable a GPU ni a otros formatos sin reconversión.
- No procesa imágenes ni entradas multimodales: solo contiene la parte textual del modelo base.
- No se documentan idiomas soportados ni longitud de contexto en la información disponible; ambos son parámetros críticos para planificar aplicaciones.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- La cuantización introduce una desviación medible respecto al original FP32 (KL de 0,0209 en WikiText-2 y 0,0385 en chat), lo que puede degradar tareas sensibles a la precisión.
- La velocidad de decodificacion (3,60 tok/s) es baja para aplicaciones interactivas; la model card está orientada a usos por lotes o de borde.
- Riesgo de alucinación propio de los modelos generativos: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint, Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-mobilint-aries/
- Repositorio `mblt-open-suite`: https://github.com/XylolabsInc/mblt-open-suite
- Repositorio `mblt-open-runtime`: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del autor: BENCHMARKS.md, accuracy-by-size.csv y MANIFEST (en el repositorio de Hugging Face)
- Licencia del artefacto: LICENSE (en el repositorio de Hugging Face)
- Licencia del modelo base: LICENSE-ORIGINAL (en el repositorio de Hugging Face)
- NOTICE: NOTICE (en el repositorio de Hugging Face)
