# Xylolabs/gemma-4-E4B-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-E4B-Mobilint-ARIES` es un paquete cuantizado en formato `.mxqpack` del modelo base `google/gemma-4-E4B`, compilado especificamente para la NPU Mobilint ARIES (MLA100). Lo publica Xylolabs Inc. (empaquetado por Jiyong Youn, usuario `hletrd`) como proyecto comunitario independiente, sin afiliacion con Mobilint. Incluye unicamente el decodificador de texto del modelo base preentrenado, sin cabezal multimodal ni fine-tuning adicional.

El paquete resuelve un problema de despliegue muy concreto: llevar un modelo Gemma 4 de la familia E4B a hardware NPU dedicado (MLA100 via PCIe 4.0 x8) con un binario listo para ejecutar mediante `mblt-open-runtime` y `aries-open-driver`, evitando al usuario tener que compilar el grafo. La cuantizacion es W8A16 con agrupacion Global8, ocupa 8,28 GB en disco y requiere 4,39 GiB de DRAM en la NPU.

Es relevante porque demuestra el flujo completo de compilacion propietaria (`mblt-open-compiler` v0.1.1) para NPUs no convencionales, con datos de paridad frente a FP32 y un subconjunto de MMLU medido en la propia tarjeta (66,5% frente al 66,6% en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto del modelo base google/gemma-4-E4B), compilado para NPU Mobilint ARIES (MLA100) |
| Parametros totales | No disponible (el repo pesa 8,3 GB; el autor no declara el recuento de parametros del modelo base) |
| Parametros activos | No aplica / no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card) |
| Tipos de cuantizacion | W8A16 con agrupacion Global8 (`.mxqpack`) |
| Idiomas soportados | Ingles (en), coreano (ko) y multilingue |
| Licencia | Xylolabs Proprietary License 1.0 para los ficheros compilados; el modelo original google/gemma-4-E4B permanece bajo Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle binario para `mblt-open-runtime`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: empaqueta el decodificador de texto de `google/gemma-4-E4B` (revision `11b8250ef5`) y lo compila con `mblt-open-compiler` (fuente del 19 de diciembre de 2026, publicado en v0.1.1) para ejecutarse sobre `mblt-open-runtime` v0.1.5 o superior y `aries-open-driver` v0.1.0 (fuente del 15 de diciembre de 2026). La cuantizacion es W8A16 con agrupacion Global8, pensada para el bloque de 8 nucleos de la MLA100 con prefill por lotes (`M=64`) y decodificacion greedy.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base: la model card no los incluye. La unica informacion de calidad es empirica y comparativa frente a FP32 sobre 256 tokens de WikiText-2 y prompts en ingles y coreano, mas un subconjunto fijado de 1.000 preguntas zero-shot de MMLU ejecutado en la propia tarjeta. Tampoco se documenta ninguna innovacion tecnica de atencion o decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en modo decodificacion greedy, con prefill por lotes `M=64`.
- Solo decodificador de texto: no se incluye vision, audio ni cabezal multimodal del modelo base.
- Soporte multilingue segun etiquetas: ingles, coreano y categoria multilingual generica.
- No se documenta soporte de tool calling, function calling ni agentes en la model card.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Ejecucion exclusivamente sobre NPU Mobilint ARIES (MLA100); no hay ruta documentada en GPU ni CPU.
- El flujo de uso se realiza con el comando `aries-rt pack-llm` sobre el fichero `.mxqpack`.

## Casos de uso

- Inferencia local sobre NPU dedicada: ejecutar el modelo en una tarjeta MLA100 dentro de un servidor con Ryzen 5 9600X, 64 GB DDR5 y Ubuntu 26.04.1 LTS, aprovechando el driver `aries-open-driver` para descargar la CPU de la generacion.
- Evaluacion de hardware NPU para desarrolladores: validar de forma rapida el rendimiento real de una MLA100 con un modelo conocido mediante el comando `aries-rt pack-llm` y los prompts de prueba incluidos.
- Prototipos de generacion de texto en ingles y coreano en entornos con restricciones de GPU: el modelo cubre ambos idiomas con un solo bundle de 8,28 GB y 4,39 GiB de DRAM en la NPU.
- Integracion en pipelines internos de Xylolabs: usar `mblt-open-suite` y el Model Zoo como base para generar otros bundles `.mxqpack` a partir de modelos Gemma con el mismo compilador.
- Reproduccion de benchmarks: comparar el output del bundle W8A16 con la referencia FP32 y BF16 usando el subconjunto de 1.000 preguntas de MMLU y los ficheros BENCHMARKS.md y MANIFEST incluidos.
- Despliegue controlado en entornos con requisitos de trazabilidad de licencia: al separar la licencia propietaria de los ficheros compilados de la licencia Apache 2.0 del modelo base, encaja en escenarios donde se necesita auditar el origen de los pesos.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| WikiText-2, 256 tokens, KL frente a FP32 | 0,0103 | 95,3% top-1 |
| Prompt de chat EN+KO, KL frente a FP32 | 0,0200 | 96,1% top-1 |
| MMLU (1.000 preguntas zero-shot, en la tarjeta) | 66,5% | 66,6% en BF16 |
| Throughput en MLA100 (decodificacion greedy) | 11,37 tok/s | - |
| TTFT a 512 tokens | 2.080 ms | - |

No se han publicado resultados de benchmarks adicionales (MMLU completo, HumanEval, GSM8K ni otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: 4,39 GiB de DRAM en la NPU MLA100; el fichero `.mxqpack` ocupa 8,28 GB en disco y el repo completo 8,3 GB.
- GPU/NPU: disenado exclusivamente para Mobilint ARIES MLA100 (PCIe 4.0 x8, firmware `1.2.8`); no se documenta soporte para A100, H100, RTX 4090 ni otras GPU.
- Consumer GPU: no disponible; no hay ruta de despliegue documentada en GPU de consumo.
- Software: `mblt-open-runtime` v0.1.5 o superior, `aries-open-driver` v0.1.0 y `mblt-open-compiler` v0.1.1 (solo necesario para recompilar).
- Entorno probado: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, 8 nucleos Global8 con prefill `M=64`.
- Latencia y throughput: 11,37 tok/s en decodificacion greedy y 2.080 ms de TTFT para 512 tokens sobre MLA100.
- Opciones de despliegue: `aries-rt pack-llm`; no aplica vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Mobilint-ARIES | `.mxqpack` (NPU MLA100) | W8A16 Global8 | No disponible | MMLU 66,5%; 11,37 tok/s en MLA100 | Xylolabs Propietaria 1.0 (compilados) / Apache 2.0 (base) | Hugging Face, 0 descargas |
| google/gemma-4-E4B | No disponible en la informacion | No disponible | No disponible | MMLU 66,6% en BF16 segun la model card | Apache 2.0 | Hugging Face |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos solidos es frente al propio modelo base: la perdida de calidad del bundle W8A16 es de 0,1 puntos en MMLU (66,5% frente a 66,6% en BF16) y la similitud de distribucion frente a FP32 es del 95,3% de top-1 en WikiText-2. No se han encontrado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un paquete propietario: los ficheros compilados y los textos estan bajo Xylolabs Proprietary License 1.0, no bajo Apache 2.0; cualquier uso comercial debe revisar esa licencia antes de desplegar.
- Solo funciona en NPU Mobilint ARIES MLA100 con firmware `1.2.8` y las versiones exactas de runtime y driver indicadas; no hay portabilidad a GPU.
- Es solo el decodificador de texto: no incluye vision, audio ni otras capacidades del modelo base.
- Sesgos del modelo base desconocidos en esta ficha: no se documentan analyses de sesgos para google/gemma-4-E4B en la informacion disponible.
- Riesgo de alucinacion no cuantificado; el autor solo publica KL y top-1 frente a FP32, no evaluaciones de factualidad.
- Idiomas documentados limitados a ingles y coreano; el tag `multilingual` no concreta que otros idiomas estan soportados.
- La longitud de contexto no se especifica, por lo que no se puede garantizar un uso fiable en conversaciones largas.
- El fichero se reconstruyo el 28 de diciembre de 2026; el autor indica que pesos, tamano y resultados no cambian y que las descargas anteriores siguen funcionando.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- El rendimiento de 11,37 tok/s y 2.080 ms de TTFT corresponde a un hardware concreto y decodificacion greedy; no hay datos para otros entornos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E4B/tree/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mobilint-aries/
- Repositorio `mblt-open-suite`: https://github.com/XylolabsInc/mblt-open-suite
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Ficheros locales del repo: BENCHMARKS.md, MANIFEST, LICENSE, LICENSE-ORIGINAL, NOTICE
