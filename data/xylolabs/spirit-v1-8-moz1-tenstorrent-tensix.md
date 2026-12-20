# Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix

## Resumen

Spirit-v1.8-Moz1-Tenstorrent-Tensix es una exportación cuantizada en formato tile-packed para aceleradores Tenstorrent Tensix del modelo base Spirit-v1.8-Moz1, un modelo Vision-Language-Action (VLA) orientado a manipulación robótica. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y deriva del checkpoint de Spirit-AI-robotics (revisión `791c0bd621ce`). El pipeline declarado es `robotics` y la librería es `transformers`.

El modelo base combina un backbone visión-lenguaje Qwen3-VL-4B-Instruct con un experto de acción de 18 capas basado en Mixture-of-Transformers (MoT) entrenado mediante flow matching. Esta exportación empaqueta 482 matrices lineales en formatos `bfloat8_b` (`bfp8-packed/`, 6,47 GB) y `bfloat4_b` (`bfp4-packed/`, 4,24 GB); embeddings, LM head, proyecciones AdaRMSNorm, proyecciones de acción/estado, normas y sesgos permanecen en BF16.

Su relevancia radica en que permite ejecutar un VLA de robótica en hardware Tensix con pérdidas de precisión medidas y cuantificadas (PCC mínimo de 0,999955 en bfp8 y 0,990220 en bfp4 sobre pesos), algo poco habitual en el ecosistema de modelos robóticos, donde la mayoría de checkpoints se distribuyen en BF16 o FP16 para GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone VLM Qwen3-VL-4B-Instruct + experto de acción MoT de 18 capas con flow matching |
| Parametros totales | no disponible (backbone de 4B declarado; total exacto no indicado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed) tile-packed para Tensix; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados por tiles (carpetas `bfp8-packed/` y `bfp4-packed/`); repo de 10,7 GB |
| Pipeline | robotics |
| Modelo base | Spirit-AI-robotics/Spirit-v1.8-Moz1 (revision 791c0bd621ce) |
| Libreria | transformers |

## Arquitectura y entrenamiento

Spirit v1.8 es un modelo Vision-Language-Action para manipulación robótica. Su arquitectura se compone de un backbone VLM (`Qwen/Qwen3-VL-4B-Instruct`) que procesa observaciones visuales e instrucciones en lenguaje natural, y un experto de acción de 18 capas implementado como Mixture-of-Transformers (MoT) y entrenado con flow matching para generar trayectorias de acción continuas. La inferencia se expone mediante una API de política en PyTorch denominada `SpiritExecutor`.

El checkpoint base está entrenado con datos de Moz1. Esta exportación de Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento con empaquetado por tiles para el formato nativo de Tenstorrent Tensix. En `bfp8-packed/` se usa el redondeo exacto `bfloat8_b` de TT-NN; en `bfp4-packed/` se aplica una búsqueda de exponente compartido por bloque con `EXP_OFFSETS=(0, -1)`. Las 482 matrices lineales empaquetadas cubren el backbone y el experto de acción; el resto de parámetros se mantiene en BF16 para preservar la precisión de las proyecciones críticas.

## Capacidades

- Percepción visual y comprensión de instrucciones en lenguaje natural mediante el backbone Qwen3-VL-4B-Instruct.
- Generación de acciones robóticas continuas para manipulación mediante el experto de acción con flow matching.
- Ejecución de políticas de robótica a través de la API `SpiritExecutor` del repositorio oficial.
- Integración con entornos de simulación y robots reales (el repositorio menciona integración con Franka).
- Ajuste fino (fine-tuning) soportado por el repositorio de código del modelo base.
- Ejecución en hardware Tenstorrent Tensix mediante pesos tile-packed en `bfloat8_b` y `bfloat4_b`.
- Verificación y desempaquetado a BF16 con la herramienta `tensix-bfp-gptq`.
- No se declara soporte de tool calling, agentes multi-paso ni capacidades multilingües en la información disponible.

## Casos de uso

- Manipulación robótica en laboratorio con Franka: el modelo recibe observaciones visuales e instrucciones y emite acciones mediante `SpiritExecutor`; la exportación bfp8 permite desplegarlo en aceleradores Tensix con pérdida de precisión mínima (PCC medio de pesos 0,999971).
- Investigación en VLA sobre hardware no-GPU: el formato tile-packed habilita experimentos con Spirit v1.8 en placas Tenstorrent Wormhole o Blackhole sin depender de CUDA.
- Evaluación de cuantización en robótica: los informes `BENCHMARKS.md` y `quant_report.json` permiten comparar bfp8 frente a bfp4 y frente a RTN en un caso real de VLA, útil para estudios de compresión de modelos.
- Fine-tuning sobre datos propios de una tarea de manipulación: el repositorio oficial documenta el flujo de ajuste fino; tras el ajuste se puede reempaquetar a Tensix con `tensix-bfp-gptq`.
- Prototipado de políticas de pick-and-place: el backbone Qwen3-VL-4B-Instruct interpreta instrucciones en lenguaje natural y el experto de acción genera trayectorias, adecuado para demostraciones de laboratorio.
- Despliegue con restricciones de memoria: la variante bfp4 (4,24 GB) reduce el espacio de pesos frente a bfp8 (6,47 GB) y BF16, útil en entornos Tensix con presupuesto de memoria limitado, asumiendo un PCC mínimo de pesos de 0,990220.
- Integración en pipelines de verificación: el comando `verify` de `tensix-bfp-gptq` permite comprobar la integridad de los pesos empaquetados antes de desplegar en producción.

## Benchmarks y rendimiento

La model card solo publica métricas de paridad en espacio de pesos (medidas en CPU con PyTorch 2.15.0 frente al checkpoint BF16, sobre las 482 matrices lineales empaquetadas):

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | L2 relativo medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 6,47 GB | 482 | 0,999955 | 0,999971 | 0,00763 |
| `bfp4-packed/` | 4,24 GB | 482 | 0,990220 | 0,993733 | 0,11175 |

No se han publicado resultados de benchmarks de tarea (éxito en manipulación, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (se mencionan Wormhole y Blackhole como marcas de Tenstorrent Inc. en los avisos de la model card).
- Tamano de pesos: 6,47 GB en `bfp8-packed/` y 4,24 GB en `bfp4-packed/`; el repositorio completo ocupa 10,7 GB.
- VRAM estimada para inferencia: no disponible (el destino es Tensix, no GPU; el backbone Qwen3-VL-4B en BF16 requeriría del orden de 8-10 GB en GPU, pero no se documenta en la información disponible).
- GPU recomendadas: no disponible; la model card indica que la inferencia en GPU del modelo base usa PyTorch con CUDA.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: `tensix-bfp-gptq` para verificar y desempaquetar a BF16; `SpiritExecutor` (PyTorch) del repositorio oficial para inferencia de política. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Dependencias del código base: Python 3.10+, `torch>=2.8,<2.9`, `torchvision>=0.23,<0.24`, `transformers==4.57.1`, `diffusers==0.35.2`, `safetensors>=0.5,<0.7`, `numpy>=1.26,<3`, `Pillow>=10`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Spirit-v1.8-Moz1-Tenstorrent-Tensix | VLA cuantizado (bfp8/bfp4) | Qwen3-VL-4B-Instruct + MoT 18 capas | no disponible (backbone 4B) | no disponible | Apache-2.0 | Hugging Face (Xylolabs) |
| Spirit-v1.8-Moz1 | VLA en BF16 | Qwen3-VL-4B-Instruct + MoT 18 capas | no disponible (backbone 4B) | no disponible | Apache-2.0 | Hugging Face (Spirit-AI-robotics) |
| Qwen3-VL-4B-Instruct | VLM (sin experto de acción) | Qwen3-VL | 4B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |

La comparativa se limita a los modelos referenciados en la información disponible; no se dispone de datos de benchmarks de tarea para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Es una exportación cuantizada: la variante bfp4 presenta un L2 relativo medio de 0,11175 y un PCC mínimo de pesos de 0,990220, por lo que puede degradar el comportamiento de la política frente a BF16; se recomienda validar en la tarea concreta antes de producción.
- Los pesos están empaquetados para Tensix; no son cargables directamente por `transformers` sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- El modelo base está entrenado con datos de Moz1; su generalización a otros robots, morfologías o dominios no está documentada.
- No se declaran idiomas soportados ni evaluación multilingüe.
- No se han publicado benchmarks de éxito en tareas de manipulación en la información disponible, solo métricas de paridad de pesos.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el fichero NOTICE con la revisión de origen y las modificaciones.
- Riesgo de alucinación y sesgos del backbone Qwen3-VL-4B-Instruct: no evaluados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Moz1
- Revisión del modelo base: https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Moz1/tree/791c0bd621ce37769d1f4bf67e4966edc7e80019
- Repositorio de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de Spirit v1.8: https://github.com/Spirit-AI-Tech/spirit-v1.8
- Backbone VLM: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
