# Xylolabs/Muse-Glimmer-1.5-30B-Mobilint-ARIES

## Resumen

Muse-Glimmer-1.5-30B-Mobilint-ARIES es la build cuantizada en formato `.mxqpack` del modelo de texto meta-models/Muse-Glimmer-1.5-30B, empaquetada por Xylolabs Inc. (Jiyong Youn) para la NPU Mobilint ARIES (MLA100). El artefacto contiene pesos de 4 y 6 bits con activaciones de 16 bits y está publicado con identificador de formato propietario orientado a la librería `mobilint`.

Se trata de un proyecto comunitario independiente, no afiliado ni patrocinado por Mobilint, Inc. El objetivo es ejecutar un modelo de 30.000 millones de parámetros sobre la NPU ARIES con un consumo de 25 W y un requisito de DRAM de 14,64 GiB en el dispositivo, con un fichero de 18,46 GB. El modelo base está licenciado bajo Apache 2.0, mientras que los ficheros compilados y los textos del empaquetado quedan bajo la Xylolabs Proprietary License 1.0.

La relevancia actual reside en la reducción del coste energético y del requisito de memoria en aceleradores dedicados: la model card reporta una divergencia KL de 0,0309 sobre WikiText-2 y 0,0183 en modo chat frente al original en FP32, con una precisión Top-1 del 96,1 % en WikiText-2 y del 93,8 % en chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de texto; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 30B nominales (segun denominacion del modelo base; no disponible el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos de 4 y 6 bits, activaciones de 16 bits (esquema w4w6a16o16, grupo global8) |
| Idiomas soportados | no disponibles |
| Licencia | Xylolabs Proprietary License 1.0 (ficheros compilados); modelo original bajo Apache 2.0 con politica de uso adicional |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint/ARIES; fichero `muse_glimmer15_30b_w4w6a16o16_global8.mxqpack`) |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible los detalles de arquitectura del modelo base (tipo de transformer, atencion, normalizacion, etc.), ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). La informacion disponible confirma que se trata de un modelo de texto (`pipeline_tag: text-generation`) y que el artefacto es una cuantizacion del modelo base `meta-models/Muse-Glimmer-1.5-30B` en la revision `4bc2b4050e`.

La innovacion destacable del artefacto es el empaquetado en `.mxqpack` para la NPU Mobilint ARIES (MLA100), con cuantizacion mixta w4w6a16o16 (4 y 6 bits en pesos, 16 bits en activaciones, y 16 bits en la salida) y una granularidad de grupo global de 8. Los ficheros compilados han sido generados con la suite de herramientas `mblt-open-runtime` y el driver `aries-open-driver`. La model card indica que el modelo razona antes de responder, sin especificar el mecanismo interno.

## Capacidades

- Generacion de texto autoregresiva en modo chat, con historial conversacional gestionado por `aries-rt pack-llm --chat`.
- Razonamiento previo a la respuesta: la model card indica que el modelo piensa antes de contestar. No se documenta el formato interno ni las etiquetas think empleadas.
- Soporte de inferencia en hardware NPU dedicado (Mobilint ARIES / MLA100) con 25 W de consumo en fase de decodificacion.
- Codificacion con agentes: la model card proporciona un prompt que un agente de codigo puede usar para ejecutar el modelo mediante `mblt-open-runtime`.
- Capacidad multilingue: no disponible (no se listan idiomas en la informacion proporcionada).
- Vision, audio, tool calling y uso de agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo se ejecuta con `aries-rt pack-llm --chat` sobre la NPU ARIES, consumiendo 25 W en decodificacion y manteniendo el contexto conversacional gestionado por el runtime. Adecuado para entornos con restricciones de consumo y memoria (14,64 GiB de DRAM en la NPU).
- Generacion de texto en perimetro industrial: con 25 W de consumo y un requisito de memoria contenido, la inferencia puede embeberse en equipos de borde sin refrigeracion activa pesada, con una latencia de primer token de 2941 ms y 3,72 tok/s de decodificacion.
- Automatizacion de respuestas con un modelo de 30B cuantizado: util cuando se necesita la calidad de un modelo grande pero el presupuesto energetico o de DRAM del dispositivo no permite FP16, aceptando la perdida cuantificada (KL de 0,0309 en WikiText-2).
- Evaluacion de cuantizaciones en investigacion: el fichero de metricas (`BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`) permite comparar la degradacion introducida por el esquema w4w6a16 frente al FP32 original, util en estudios de precision versus coste.
- Integracion en flujos con agentes de codigo: el prompt de arranque rapido de la model card permite que un agente de desarrollo ejecute y valide el modelo con `hf download` y `aries-rt` en una sola instruccion.
- Prototipado de pipelines de texto en plataformas NPU: el runtime `mblt-open-runtime` (v0.4.1 o superior) y el driver `aries-open-driver` permiten validar el modelo antes de llevarlo a produccion, aunque sin datos de throughput mas alla de los 3,72 tok/s publicados.

## Benchmarks y rendimiento

Datos publicados en la model card para `muse_glimmer15_30b_w4w6a16o16_global8.mxqpack`:

| Metrica | Valor |
|---|---|
| Tamano del fichero | 18,46 GB |
| DRAM de la NPU | 14,64 GiB |
| KL frente a FP32 (WikiText-2) | 0,0309 |
| KL frente a FP32 (chat) | 0,0183 |
| Top-1 (WikiText-2) | 96,1 % |
| Top-1 (chat) | 93,8 % |
| Velocidad de decodificacion | 3,72 tok/s |
| Latencia de primer token | 2941 ms |
| Consumo en decodificacion | 25,0 W |

Condiciones de medida segun la model card: KL contra el original FP32 sobre 256 tokens (menor es mejor); velocidad para 128 tokens generados tras un prompt de 128 tokens; el consumo cubre solo la fase de decodificacion. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: 14,64 GiB de DRAM en la NPU ARIES (MLA100); el fichero de pesos ocupa 18,46 GB en disco.
- Hardware objetivo: NPU Mobilint ARIES (MLA100). No se documenta soporte en GPU de NVIDIA o AMD en la informacion disponible.
- GPU de consumo: no disponible; el artefacto `.mxqpack` no parece ejecutable en GPU consumer segun la informacion disponible.
- Despliegue: `aries-rt` de `mblt-open-runtime` (v0.4.1 o posterior) junto con `aries-open-driver`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput publicados: primer token en 2941 ms y 3,72 tok/s de decodificacion, con 25 W de consumo durante la decodificacion, medidos en ARIES con prompt de 128 tokens y generacion de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Hardware |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Mobilint-ARIES | 30B nominales | no disponible | 3,72 tok/s; KL 0,0309 en WikiText-2 | Xylolabs Proprietary 1.0 (compilados) | Mobilint ARIES (MLA100) |
| meta-models/Muse-Glimmer-1.5-30B (original) | 30B nominales | no disponible | Referencia FP32 | Apache 2.0 + politica de uso | GPU u otro acelerador segun el framework del autor; no disponible |
| Otras build `.mxqpack` de Xylolabs | no disponibles en la informacion proporcionada | no disponible | Comparables segun `accuracy-by-size.csv` | Xylolabs Proprietary 1.0 | Mobilint ARIES |

No hay datos disponibles en la informacion proporcionada sobre modelos comparables de otras familias y tamano equivalente ejecutables en esta NPU.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta el comportamiento del modelo base en este aspecto.
- Riesgo de alucinacion: inherente a modelos generativos de texto; la model card no aporta evaluaciones especificas. La divergencia KL respecto al FP32 (0,0309 en WikiText-2) introduce una degradacion adicional debida a la cuantizacion.
- Idiomas: no se listan idiomas soportados; no es posible garantizar cobertura multilingue.
- Contexto: no se ha publicado la longitud maxima de contexto, por lo que no se puede planificar el uso con prompts largos.
- Licencia: los ficheros compilados y los textos asociados estan bajo la Xylolabs Proprietary License 1.0; el modelo base sigue bajo Apache 2.0 con su politica de uso. Cualquier uso comercial debe revisar `LICENSE` y `USAGE_POLICY.md`; no se puede asumir que el uso comercial de los ficheros `.mxqpack` este permitido.
- Exclusividad de hardware: el formato `.mxqpack` esta dirigido a la NPU Mobilint ARIES (MLA100) y requiere el runtime `mblt-open-runtime` v0.4.1 o superior y `aries-open-driver`. No hay evidencia de portabilidad a GPU.
- Latencia y throughput modestos: 3,72 tok/s y 2941 ms de primer token limitan su uso en casos de baja latencia o alto volumen.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint, Inc.
- Fecha de publicacion muy reciente (creado el 2026-12-24, actualizado el 2026-12-30) y cero descargas y likes, lo que implica poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mobilint-aries/
- Repositorio mblt-open-suite: https://github.com/XylolabsInc/mblt-open-suite
- Repositorio aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Repositorio mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: BENCHMARKS.md (en el repositorio de Hugging Face)
- CSV de precision por tamano: accuracy-by-size.csv (en el repositorio de Hugging Face)
- Manifiesto: MANIFEST (en el repositorio de Hugging Face)
- Licencia: LICENSE; licencia del original: LICENSE-ORIGINAL; politica de uso: USAGE_POLICY.md; aviso: NOTICE (todos en el repositorio de Hugging Face)
