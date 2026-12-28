# Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix

## Resumen

Spirit-v1.8-Moz1-Tenstorrent-Tensix es una exportación cuantizada del modelo robótico Spirit v1.8 Moz1 de Spirit AI, preparada por Xylolabs para aceleradores Tenstorrent Tensix. El modelo original es un Vision-Language-Action (VLA) que combina un backbone vision-lenguaje Qwen3-VL-4B-Instruct con un expert en acciones de 18 capas entrenado mediante flow matching y arquitectura Mixture-of-Transformers (MoT).

La versión publicada por Xylolabs no entrena el modelo, sino que empaqueta en tiles 482 matrices lineales en formatos `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed), dejando embeddings, LM head, proyecciones AdaRMSNorm, proyecciones de acción y estado, normalizaciones y sesgos en BF16. Esta conversión facilita el despliegue del modelo en hardware Blackhole y Wormhole de Tenstorrent, un nicho relevante para quienes buscan ejecutar políticas VLA fuera de GPUs CUDA convencionales.

El repositorio ocupa 10,7 GB, se distribuye bajo licencia Apache-2.0 y mantiene trazabilidad con la revisión `791c0bd621ce` del modelo base. No se han publicado datos de idiomas, benchmarks funcionales de tarea ni requisitos de hardware en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con backbone Qwen3-VL-4B-Instruct y expert en acciones MoT de 18 capas con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`, `bfp8-packed/`) y BFP4 (`bfloat4_b`, `bfp4-packed/`), con 4,5 bits por tile-packed export |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tenstorrent Tensix; exportables a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

Spirit v1.8 está construido sobre dos componentes principales. Por un lado, un backbone vision-lenguaje Qwen3-VL-4B-Instruct que procesa observaciones visuales e instrucciones en lenguaje natural. Por otro, un expert en acciones de 18 capas con arquitectura Mixture-of-Transformers (MoT) entrenado mediante flow matching, que genera las trayectorias de acción para manipulación robótica. La inferencia se expone mediante la API PyTorch `SpiritExecutor`.

La versión de Xylolabs no añade entrenamiento ni fine-tuning: es una cuantización y empaquetado en tiles de 482 matrices lineales del checkpoint base, tomado de la revisión `791c0bd621ce` de `Spirit-AI-robotics/Spirit-v1.8-Moz1`. El formato BFP8 aplica redondeo `bfloat8_b` exacto de TT-NN, mientras que el formato BFP4 utiliza búsqueda de exponente compartido por bloque con `EXP_OFFSETS=(0, -1)`. El resto de tensores permanece en BF16. La model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales e instrucciones de lenguaje natural, típico de un modelo VLA.
- Procesamiento visual y comprensión de lenguaje heredados del backbone Qwen3-VL-4B-Instruct.
- Control de políticas mediante la API `SpiritExecutor` en PyTorch.
- Integración con robots Franka, según las dependencias y guía del repositorio de Spirit v1.8.
- Despliegue en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) con pesos empaquetados en BFP8 o BFP4.
- Verificación y desempaquetado offline de pesos a BF16 con la herramienta `tensix-bfp-gptq`.
- Soporte de tool calling, agentes, modo thinking, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de políticas VLA en hardware Tenstorrent: cargar `bfp8-packed/` en placas Blackhole o Wormhole para medir latencia de inferencia del expert de acciones sin depender de GPUs CUDA.
- Investigación en cuantización robótica: comparar la paridad en peso de BFP8 (PCC mínimo 0,999955) y BFP4 (PCC mínimo 0,990220) frente al checkpoint BF16 en experimentos de manipulación.
- Prototipado de manipulación con Franka: usar los pesos desempaquetados a BF16 y la API `SpiritExecutor` para integrar el modelo en un banco de pruebas con las dependencias fijadas del repositorio (`transformers==4.57.1`, `diffusers==0.35.2`).
- Despliegue edge con menor huella: elegir `bfp4-packed/` (4,24 GB) cuando la memoria del acelerador sea limitada y la pérdida de 0,11175 de rel-L2 medio sea aceptable para la tarea.
- Validación y auditoría de artefactos: ejecutar `python -m tensix_bfp.packed verify` sobre los pesos empaquetados antes de introducirlos en un pipeline de despliegue.
- Reproducibilidad de investigación: partir de la revisión fijada `791c0bd621ce` del modelo base y el `NOTICE` con los cambios declarados para replicar experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí ofrece métricas de paridad de pesos frente al checkpoint BF16 en CPU (PyTorch 2.15.0) sobre las 482 matrices lineales empaquetadas:

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de peso | PCC medio de peso | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 (`bfp8-packed/`) | 6,47 GB | 482 | 0,999955 | 0,999971 | 0,00763 |
| Xylolabs BFP4 (`bfp4-packed/`) | 4,24 GB | 482 | 0,990220 | 0,993733 | 0,11175 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 10,7 GB y las carpetas empaquetadas pesan 6,47 GB (BFP8) y 4,24 GB (BFP4). El expert en acciones y el backbone Qwen3-VL-4B se mantienen parcialmente en BF16.
- GPU recomendadas: no disponible. El destino principal son aceleradores Tenstorrent Tensix (Blackhole, Wormhole); el modelo base se infiere con PyTorch CUDA.
- Cabe en GPU de consumo: no disponible; no se especifica el requisito de memoria para el checkpoint BF16 desempaquetado.
- Opciones de despliegue: Tenstorrent TT-NN con pesos tile-packed; PyTorch con `SpiritExecutor` para el modelo base; verificación y desempaquetado con `tensix-bfp-gptq`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos VLA en la información disponible. Como referencia interna del propio repositorio se comparan las dos cuantizaciones exportadas:

| Modelo | Formato | Tamano | PCC medio de peso | rel-L2 medio | Licencia |
|---|---|---:|---:|---:|---|
| Spirit-v1.8-Moz1-Tenstorrent-Tensix (BFP8) | bfp8-packed | 6,47 GB | 0,999971 | 0,00763 | Apache-2.0 |
| Spirit-v1.8-Moz1-Tenstorrent-Tensix (BFP4) | bfp4-packed | 4,24 GB | 0,993733 | 0,11175 | Apache-2.0 |

## Limitaciones y advertencias

- El proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La cuantización BFP4 introduce una pérdida media de rel-L2 de 0,11175 y un PCC mínimo de 0,990220, lo que puede degradar el rendimiento de la política en tareas de precisión; conviene validarla frente a BFP8 o BF16.
- Los pesos solo se han verificado en paridad de espacio de pesos en CPU; no se publican métricas de éxito en tareas robóticas reales.
- El formato tile-packed requiere herramientas específicas (`tensix-bfp-gptq`) para verificación o desempaquetado; no es directamente cargable por transformers sin conversión.
- No se especifican idiomas soportados ni longitud de contexto, por lo que no se puede garantizar el comportamiento multilingüe ni ventanas largas.
- El modelo base está entrenado sobre datos Moz1; el dominio de generalización a otros robots, entornos o tareas no está documentado.
- Existe riesgo de alucinación heredado del backbone Qwen3-VL-4B-Instruct en la interpretación de instrucciones y observaciones visuales.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las obligaciones de atribución y el `NOTICE` del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Moz1
- Revisión del modelo base: https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Moz1/tree/791c0bd621ce37769d1f4bf67e4966edc7e80019
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/spirit-v1.8-moz1-tenstorrent-tensix/
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio Spirit v1.8: https://github.com/Spirit-AI-Tech/spirit-v1.8
