# Xylolabs/kanana-2-1.3b-instruct-Mobilint-ARIES

## Resumen

kanana-2-1.3b-instruct-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo kakaocorp/kanana-2-1.3b-instruct, preparado por Xylolabs Inc. para ejecutarse en la NPU Mobilint ARIES (MLA100). El modelo base es un SLM (Small Language Model) de 1.300 millones de parámetros desarrollado por Kakao Corp., derivado de Kanana-2-3B mediante un pipeline de poda en cascada y destilación (3B → 2B → 1.3B → 0.9B), con entrenamiento posterior de tipo supervisado y por refuerzo.

El paquete se distribuye como un bundle listo para desplegar en hardware NPU, con cuantización W8A16 (Global8) y un tamaño de 1,66 GB, lo que permite la inferencia en dispositivos de borde o de bajo consumo. Su relevancia radica en que combina un modelo compacto con atención por ventana deslizante (SWA) para contexto largo (hasta 32K tokens) y una licencia abierta con restricciones específicas para uso comercial embebido en dispositivos de terceros.

Idiomas soportados: coreano e inglés. Licencia: Kanana Open License Agreement (licencia "other", no estándar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Sliding Window Attention (SWA) híbrida 3:1 (ventana deslizante de 1024) y YaRN en capas de atención completa |
| Parametros totales | 1.3B |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K tokens |
| Tipos de cuantizacion | W8A16 (Global8), formato .mxqpack para NPU Mobilint ARIES (MLA100) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Kanana Open License Agreement (other) — desarrollo y servicios propios; distribución comercial embebida en dispositivos de terceros requiere licencia separada de Kakao Corp. |
| Formato de pesos | .mxqpack (bundle para aries-open-runtime); repo de 1,7 GB |

## Arquitectura y entrenamiento

Kanana-2-1.3B deriva de Kanana-2-3B-Base, entrenado desde cero en clusters de TPU y refinado con supervised fine-tuning y reinforcement learning. La versión 1.3B se obtiene mediante un pipeline de poda en cascada y destilación progresiva (3B → 2B → 1.3B → 0.9B), que reduce el tamaño manteniendo las capacidades del modelo mayor.

La innovación técnica principal es el uso de Sliding Window Attention (SWA) con un layout híbrido 3:1 de capas de ventana deslizante y capas de atención completa. Con una ventana de 1024 tokens, se reduce la lectura de KV-cache por token, lo que disminuye el uso de memoria KV-cache hasta un ~72,7% a 32K de contexto frente a un modelo de atención completa. Se aplica YaRN a las capas de atención completa para extender el contexto. La cuantización W8A16 (Global8) del paquete ARIES preserva la calidad con una KL de WikiText-2 de 0,0055 (96,09% top-1) y una KL de chat de 0,0047 (97,66% top-1) frente a FP32.

## Capacidades

- Generación de texto en coreano e inglés con foco en instrucciones y razonamiento.
- Following de instrucciones y razonamiento (instruction-following), mejorado mediante SFT y RL.
- Capacidad multilingüe limitada a coreano e inglés.
- Contexto largo de hasta 32K tokens con bajo consumo de KV-cache gracias a SWA.
- Ejecución optimizada en NPU Mobilint ARIES (MLA100) mediante aries-open-runtime.
- No se han documentado capacidades de tool calling, agentes, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Asistentes en dispositivos de borde: el modelo cabe en 1,66 GB y se ejecuta en NPU MLA100, lo que permite asistencia conversacional local en hardware de bajo consumo sin depender de la nube.
- Atención al cliente en coreano e inglés: gestiona conversaciones multi-turno con contexto de hasta 32K tokens, adecuado para diálogos largos con historial extenso.
- Aplicaciones embebidas en dispositivos de terceros (con licencia comercial de Kakao): resúmenes, respuestas y generación de texto en productos que integran la NPU ARIES.
- Procesamiento de documentos largos: la ventana de 32K y el bajo uso de KV-cache permiten resumir o responder preguntas sobre textos extensos en local.
- Prototipado de pipelines de IA en NPU: el bundle `.mxqpack` con aries-rt facilita pruebas de inferencia (35,80 tok/s en tg128, TTFT@13 de 67,9 ms) para validar despliegues antes de producción.
- Investigación en cuantización y compresión: el paquete sirve como referencia para evaluar la pérdida de calidad W8A16 frente a FP32 en un SLM de 1.3B.

## Benchmarks y rendimiento

Datos disponibles del bundle ARIES (evaluados frente a Hugging Face FP32, greedy decode, Global8 M=64, 256 tokens de WikiText-2 y prompts de chat EN+KO):

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del bundle | 1,66 GB |
| DRAM de NPU | 1,23 GiB |
| Calidad WikiText-2 | KL 0,0055 (96,09% top-1) |
| Calidad chat EN+KO | KL 0,0047 (97,66% top-1) |
| Throughput | 35,80 tok/s (tg128) |
| TTFT@13 | 67,9 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El hardware de medición fue Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS).

## Requisitos de hardware

- VRAM/DRAM estimada: ~1,23 GiB de DRAM de NPU para el bundle W8A16; el repo ocupa 1,7 GB.
- GPU/NPU recomendadas: NPU Mobilint ARIES (MLA100) con firmware 1.2.8 o compatible.
- Cabe en consumer GPU: no disponible (el paquete está compilado para NPU con formato `.mxqpack`, no para GPU estándar).
- Opciones de despliegue: aries-open-runtime (`aries-rt` v0.1.5 o posterior) con `aries-open-driver` (13c3856+) sobre `/dev/aries0`; pipeline `hf download` + `aries-rt pack-llm`.
- Latencia y throughput estimados: 35,80 tok/s en tg128 y TTFT@13 de 67,9 ms en MLA100 (greedy decode, Global8 M=64).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kanana-2-1.3b-instruct (base FP32) | 1.3B | 32K | Kanana Open License | Hugging Face (kakaocorp) | Referencia FP32 original; sin cuantizar |
| kanana-2-3b-instruct | 3B | 32K | Kanana Open License | Hugging Face (kakaocorp) | Modelo mayor del que deriva el 1.3B por poda/destilación |
| kanana-2-1.3b-instruct-Mobilint-ARIES (este) | 1.3B | 32K | Kanana Open License | Hugging Face (Xylolabs) | Paquete W8A16 para NPU MLA100; 1,66 GB, 35,80 tok/s |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Kanana Open License permite desarrollo y servicios propios, pero la distribución comercial embebida en dispositivos de terceros exige una licencia separada de Kakao Corp.
- Uso sujeto a las Guidelines for Responsible AI de Kakao, aplicables también a terceros que reciban los archivos.
- Idiomas limitados a coreano e inglés; no se documenta soporte para castellano ni otras lenguas.
- Riesgo de alucinación inherente a un SLM de 1.3B; no se han publicado evaluaciones de fiabilidad factual.
- El bundle está compilado específicamente para la NPU Mobilint ARIES (MLA100) con aries-open-runtime v0.1.5+; no es portable a GPU convencional sin reconversión.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.
- Sesgos conocidos: no disponibles en la información proporcionada.
- No se documentan capacidades de tool calling, agentes ni visión, lo que limita su uso en flujos agénticos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-1.3b-instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Repositorio de Xylolabs (compilador): https://github.com/XylolabsInc/aries-open-compiler
- Runtime de Xylolabs: https://github.com/XylolabsInc/aries-open-runtime
- Driver de Xylolabs: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Guidelines de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Colección Kanana-2 SLM en Hugging Face: https://huggingface.co/collections/kakaocorp/kanana-2-slm
