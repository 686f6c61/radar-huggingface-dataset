# Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix

## Resumen

Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix es una exportación cuantizada del checkpoint de robótica `tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin`, publicada por Xylolabs con pesos empaquetados en formato de tiles para aceleradores Tenstorrent Tensix. El modelo original es el núcleo PerAction de Hy-Embodied-Apexio-1.0, un sistema de visión-lenguaje-acción (VLA) desarrollado por Tencent Robotics X, Futian Laboratory y Tencent Hy Team, ajustado sobre RoboTwin 2.0 (50 tareas con el robot bimanual aloha-agilex) en espacio articular bimanual.

La arquitectura combina un Mixture-of-Transformers PerAction de 3,26B de parámetros (ancho 1664, profundidad 28, 26 cabezas, con expertos de percepción, acción y predicción) con Cognition-Sys1, un VLM MoT HY-Embodied-0.5 de 4B totales y 2,2B activos. Esta versión de Xylolabs no altera el modelo, sino que reempaqueta 845 matrices lineales en `bfloat8_b` (`bfp8-packed/`, 7,90 GB) y `bfloat4_b` (`bfp4-packed/`, 4,88 GB), manteniendo en BF16 embeddings, MLPs de AdaLN/tiempo, MLPs de visión de ancho 4304, proyecciones de E/S de acción, normas y estadísticas de normalización.

Es relevante ahora porque permite desplegar un VLA entrenado para manipulación robótica bimanual sobre hardware Tenstorrent con formatos numéricos nativos de bloques (BFP8/BFP4), reduciendo el peso del repo a 12,8 GB y ofreciendo un camino de verificación y desempaquetado a BF16 reproducible con la herramienta `tensix-bfp-gptq`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (VLA); PerAction con expertos de percepcion/accion/prediccion + Cognition-Sys1 (VLM MoT HY-Embodied-0.5) |
| Parametros totales | No disponible de forma agregada; PerAction: 3,26B; Cognition-Sys1: 4B totales (2,2B activos) |
| Parametros activos | 2,2B en Cognition-Sys1 (componente MoT); PerAction no es MoE convencional, dispone de expertos por tarea |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` empaquetado en tiles) y BFP4 (`bfloat4_b`, ~4,5 bits, con busqueda de exponente compartido por bloque, `EXP_OFFSETS=(0, -1)`); matrices auxiliares en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Packed Tenstorrent Tensix (`bfp8-packed/`, `bfp4-packed/`) con utilidades de desempaquetado a BF16; repo basado en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo es un VLA de dos componentes. El núcleo PerAction es un Mixture-of-Transformers de ancho 1664 y profundidad 28 con 26 cabezas de atención, organizado en expertos de percepción, acción y predicción, con 3,26B de parámetros y una latencia de acción declarada de 28,1 ms para el tier `m`. Cognition-Sys1 es el VLM HY-Embodied-0.5 de arquitectura MoT (4B totales, 2,2B activos), con 32 tokens de registro, y los tokens de objetivo se cachean por subobjetivo.

El checkpoint original está post-entrenado sobre RoboTwin 2.0 con el robot aloha-agilex y 50 tareas, en espacio articular bimanual, y se distribuye listo para servir. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; el artículo asociado es arXiv:2612.13810.

La contribución específica de esta versión de Xylolabs es la cuantización compatible con Tensix: 845 matrices lineales empaquetadas en `bfloat8_b` (redondeo exacto de TT-NN) o `bfloat4_b` (búsqueda de exponente compartido por bloque), mientras el resto de tensores permanece en BF16. La paridad de pesos medida en CPU frente al checkpoint BF16 es mínima: PCC medio de 0,999972 para BFP8 (rel-L2 medio 0,00754) y PCC medio de 0,993867 para BFP4 (rel-L2 medio 0,11055).

## Capacidades

- Generación de acciones robóticas bimanuales en espacio articular para tareas de manipulación del benchmark RoboTwin 2.0 (aloha-agilex, 50 tareas).
- Percepción visual y comprensión de objetivos en lenguaje mediante el VLM Cognition-Sys1, con tokens de objetivo cacheados por subobjetivo.
- Planificación guiada por subobjetivos con expertos diferenciados de percepción, acción y predicción en el núcleo PerAction.
- Ejecución de políticas VLA listas para servir (pipeline `robotics`).
- Inferencia cuantizada en hardware Tenstorrent mediante formatos nativos BFP8 y BFP4 empaquetados en tiles.
- Verificación y desempaquetado reproducible a BF16 con `tensix-bfp-gptq`.
- No se documentan capacidades de tool calling, agentes multi-paso conversacionales, matemáticas ni multilingüismo en la información disponible.

## Casos de uso

- Manipulación bimanual en simulación RoboTwin 2.0: el modelo está ajustado específicamente para las 50 tareas de aloha-agilex, por lo que puede evaluarse directamente frente a las métricas oficiales del benchmark sin reentrenamiento.
- Investigación en políticas VLA sobre aceleradores Tenstorrent: los formatos BFP8/BFP4 empaquetados permiten medir comportamiento real de inferencia en Tensix frente a BF16 con las métricas de paridad publicadas.
- Prototipado de robots bimanuales de laboratorio: el checkpoint se declara listo para servir en espacio articular bimanual, lo que simplifica la integración con controladores de bajo nivel.
- Estudio de cuantización en modelos robóticos: la exportación compara BFP8 y BFP4 con PCC por subsistema, útil para analizar sensibilidad de cada bloque (visión, acción, predicción) a la reducción de precisión.
- Despliegue en placas Tenstorrent Blackhole/Wormhole: el empaquetado en tiles con `bfloat8_b`/`bfloat4_b` reduce el peso de 7,90 GB (BFP8) o 4,88 GB (BFP4) frente al BF16 original, facilitando encajar el modelo en memoria de dispositivo.
- Reproducción de pipelines de cuantización: el flujo `verify` + `unpack` de `tensix-bfp-gptq` permite auditar la fidelidad del export antes de usarlo en producción o en publicaciones.
- Generación de acciones guiadas por subobjetivos en tareas de ensamblaje: el cacheo de tokens de objetivo por subobjetivo reduce cómputo del VLM durante la ejecución de políticas largas.

## Benchmarks y rendimiento

Paridad de pesos en espacio de pesos (CPU, PyTorch 2.15.0) frente al checkpoint BF16, sobre las 845 matrices lineales empaquetadas:

| Carpeta | Tamano | Matrices empaquetadas | Min weight PCC | Mean weight PCC | Mean rel-L2 |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 (`bfp8-packed/`) | 7,90 GB | 845 | 0,999959 | 0,999972 | 0,00754 |
| Xylolabs BFP4 (`bfp4-packed/`) | 4,88 GB | 845 | 0,991116 | 0,993867 | 0,11055 |

No se han publicado resultados de benchmarks de tarea (éxito en RoboTwin, MMLU, HumanEval, GSM8K u otros) en la información disponible; el desglose por subsistema y las comparativas con RTN están referenciados en `BENCHMARKS.md` y `quant_report.json` del repo.

## Requisitos de hardware

- VRAM/memoria: el export BFP8 ocupa 7,90 GB y el BFP4 4,88 GB; el repo completo son 12,8 GB. El tamaño del modelo desempaquetado a BF16 no se indica explícitamente, pero el componente PerAction (3,26B) más Cognition-Sys1 (4B totales/2,2B activos) implica un peso BF16 del orden de decenas de GB; no disponible como cifra oficial.
- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole, Wormhole, según las marcas mencionadas en el aviso legal); no se listan GPUs NVIDIA/AMD soportadas para los formatos empaquetados.
- GPU de consumo: no disponible; el formato empaquetado está pensado para Tensix, no para GPUs estándar. Tras desempaquetar a BF16 podría ejecutarse con `transformers` en GPUs de gran memoria, pero no se han publicado requisitos concretos.
- Opciones de despliegue: inferencia nativa en Tenstorrent con los pesos empaquetados; verificación y desempaquetado a BF16 con `tensix-bfp-gptq`; carga en `transformers` (library_name declarado) tras desempaquetar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 28,1 ms de latencia de acción para el tier `m` del modelo original (PerAction); no se publica latencia medida en Tensix ni throughput.

## Comparativa con modelos similares

| Modelo | Tier / PerAction | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano / 0,47B (7,8 ms) | no disponible | Apache-2.0 | HF (Tencent) |
| Hy-Embodied-Apexio-1.0-s-hy05 | s / 1,46B (17,5 ms) | no disponible | Apache-2.0 | HF (Tencent) |
| Hy-Embodied-Apexio-1.0-m-hy05 | m / 3,26B (28,1 ms) | no disponible | Apache-2.0 | HF (Tencent) |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s / 1,46B (17,5 ms) | no disponible | no disponible | HF (Tencent) |
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | no disponible | no disponible | HF (Tencent) |
| Este export (Tensix BFP8/BFP4) | variante cuantizada del tier m | no disponible | Apache-2.0 | HF (Xylolabs) |

La comparativa se limita a la propia familia Hy-Embodied-Apexio-1.0, ya que en la información proporcionada no se listan modelos comparables de otros desarrolladores; no disponible para alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo está especializado en un conjunto cerrado de 50 tareas RoboTwin sobre aloha-agilex, por lo que su desempeño fuera de ese dominio no está garantizado.
- Riesgo de alucinación y errores de política: el VLM Cognition-Sys1 puede generar tokens de objetivo incorrectos; el único dato de fidelidad publicado es la paridad de pesos, no la tasa de éxito de tareas.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; no asumir capacidades multilingües.
- Licencia: Apache-2.0 permite uso comercial, pero se debe conservar también el aviso `LICENSE_Tencent_HY` y revisar `NOTICE` con la revisión del modelo base y las modificaciones.
- Los formatos BFP8/BFP4 están empaquetados para Tensix y no son directamente cargables con `transformers` sin desempaquetar a BF16.
- La cuantización BFP4 tiene un rel-L2 medio de 0,11055 y PCC mínimo de 0,991116, lo que puede degradar la política en tareas sensibles; BFP8 apenas introduce pérdida (rel-L2 0,00754).
- El proyecto de Xylolabs es independiente y no está afiliado, avalado ni patrocinado por Tenstorrent Inc.; las marcas mencionadas pertenecen a su titular.

## Enlaces

- Hugging Face (este export): https://huggingface.co/Xylolabs/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
- Repositorio de herramienta `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía del Model Zoo (Xylolabs): https://modelzoo.xylolabs.com/m/hy-embodied-apexio-1.0-m-hy05-robotwin-tenstorrent-tensix/
- Paper: https://arxiv.org/abs/2612.13810
- Código Tencent: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Colección de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
