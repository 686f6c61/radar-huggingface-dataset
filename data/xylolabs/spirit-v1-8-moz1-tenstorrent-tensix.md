# Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix

## Resumen

Spirit-v1.8-Moz1-Tenstorrent-Tensix es un export cuantizado en formato tile-packed de Tenstorrent Tensix (`bfloat8_b` y `bfloat4_b`) del modelo Spirit-v1.8-Moz1, un modelo Vision-Language-Action (VLA) para manipulacion robotica desarrollado por Spirit AI. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc. El paquete contiene 482 matrices lineales empaquetadas en tiles, cubriendo el backbone vision-lenguaje Qwen3-VL-4B y un experto de accion de 18 capas con flow matching; embeddings, LM head, proyecciones AdaRMSNorm, proyecciones de accion/estado, normas y sesgos permanecen en BF16.

La relevancia de esta ficha radica en que ofrece pesos ya adaptados a las unidades Tensix de Tenstorrent (Blackhole y Wormhole) con dos niveles de precision: `bfp8-packed/` (6,47 GB, PCC medio de pesos 0,999971 frente al checkpoint BF16) y `bfp4-packed/` (4,24 GB, PCC medio 0,993733). El repo completo ocupa 10,7 GB e incluye la herramienta `tensix-bfp-gptq` para verificar y desempaquetar a BF16.

El modelo resuelve el despliegue de politicas VLA en hardware de inferencia de bajo consumo de Tenstorrent, permitiendo reducir el peso de los pesos lineales con perdida de precision minima en el caso de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM backbone Qwen3-VL-4B-Instruct + Mixture-of-Transformers (MoT) action expert de 18 capas entrenado con flow matching; export tile-packed Tenstorrent Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed); 482 matrices lineales empaquetadas, resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tile-packed para Tensix; desempaquetable a BF16 con `tensix_bfp.packed`) |

## Arquitectura y entrenamiento

Spirit v1.8 es un modelo VLA para manipulacion robotica. Su backbone es Qwen3-VL-4B-Instruct, un modelo vision-lenguaje de 4.000 millones de parametros, combinado con un experto de accion Mixture-of-Transformers de 18 capas entrenado con flow matching y una API de inferencia de politicas en PyTorch llamada `SpiritExecutor`.

El checkpoint base `Spirit-v1.8-Moz1` (revision `791c0bd621ce`) se ha exportado a un formato de pesos tile-packed compatible con Tensix: 482 matrices lineales se almacenan en bloques con exponente compartido. La exportacion `bfp8-packed` aplica el redondeo exacto de TT-NN `bfloat8_b`, mientras que `bfp4-packed` emplea una busqueda de exponente compartido por bloque con `EXP_OFFSETS=(0, -1)`. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El modelo se evalua como politica de manipulacion; no se publican detalles de entrenamiento adicionales.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales e instrucciones en lenguaje natural (pipeline `robotics`, tarea VLA).
- Comprension visual mediante el backbone Qwen3-VL-4B-Instruct.
- Seguimiento de instrucciones en un contexto multimodal cabeza-a-manos para politicas de control.
- Inferencia de politicas de flujo (flow matching) con un experto de accion dedicado de 18 capas.
- Ejecucion en hardware Tenstorrent mediante pesos tile-packed Tensix.
- Verificacion y desempaquetado a BF16 mediante la libreria `tensix-bfp-gptq`.
- No se documentan capacidades de tool calling, agentes, thinking mode, audio u otras modalidades especificas.

## Casos de uso

- Despliegue de politicas de manipulacion en hardware Tenstorrent (Blackhole/Wormhole): el paquete `bfp8-packed` reduce los pesos lineales a 6,47 GB manteniendo un PCC medio de 0,999971 frente al BF16, permitiendo ejecutar la politica en dispositivos Tensix con degradacion minima.
- Robots manipuladores de bajo consumo: con `bfp4-packed` el tamaño baja a 4,24 GB (PCC medio 0,993733), adecuado para entornos con memoria limitada donde se acepta una perdida mayor de precision.
- Evaluacion de investigacion en VLA: el desempaquetado a BF16 gracias a `tensix_bfp.packed` facilita integrar el modelo en pipelines PyTorch/CUDA existentes con `SpiritExecutor`.
- Reentrenamiento o fine-tuning experimental: al ser Apache-2.0 y estar construido sobre Qwen3-VL-4B-Instruct, permite adaptar la politica a tareas especificas desde el codigo de `spirit-v1.8`.
- Integracion robotica tipo Franka: el repositorio base incluye soporte para integracion con Franka, de modo que el modelo puede usarse como politica de control en manipuladores reales.
- Validacion de fidelidad de cuantizacion: los informes `BENCHMARKS.md` y `quant_report.json` permiten comparar la precision por subsistema frente a BF16 y RTN antes de decidir el nivel de cuantizacion en produccion.
- Prototipado rapido en CPU: la comprobacion de paridad de pesos se ha medido en CPU con PyTorch 2.15.0, lo que permite validar la integridad de los pesos sin GPU Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible sobre tareas roboticas (exito de manipulacion, etc.). La unica tabla disponible es de paridad de pesos frente al checkpoint BF16:

| Carpeta | Tamano | Matrices empaquetadas | Min weight PCC | Mean weight PCC | Mean rel-L2 |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 6,47 GB | 482 | 0,999955 | 0,999971 | 0,00763 |
| `bfp4-packed/` | 4,24 GB | 482 | 0,990220 | 0,993733 | 0,11175 |

## Requisitos de hardware

- Hardware objetivo: unidades Tenstorrent Tensix (Blackhole y Wormhole), segun la model card.
- Tamaño de pesos: 6,47 GB en `bfp8-packed` y 4,24 GB en `bfp4-packed`; repo completo de 10,7 GB.
- El modelo base se infiere con PyTorch CUDA-enabled (`torch>=2.8,<2.9`, `transformers==4.57.1`, `diffusers==0.35.2`).
- No se especifican GPU recomendadas ni VRAM estimada para NVIDIA; no cabe confirmar compatibilidad con GPU consumer a partir de la informacion disponible.
- Opciones de despliegue: export Tensix via `tensix-bfp-gptq`; inferencia CUDA via la API `SpiritExecutor` del repositorio `spirit-v1.8`; ver estado del comando `python -m tensix_bfp.packed verify/unpack`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix | no disponible | no disponible | bfp8/bfp4 tile-packed (482 matrices); resto BF16 | Apache-2.0 | Hugging Face, 0 descargas |
| Spirit-AI-robotics/Spirit-v1.8-Moz1 (base) | no disponible (backbone Qwen3-VL-4B) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Otros VLA de manipulacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un export especifico de Tenstorrent Tensix: para usar en TensorRT, vLLM o GPU NVIDIA convencionales hay que desempaquetar a BF16 (lo que ocupa mas espacio) o adaptar los pesos.
- El `bfp4-packed` pierde precision respecto a BF16 (Mean rel-L2 0,11175 y PCC minimo 0,990220), lo que puede afectar al control fino; no hay benchmarks de tarea que cuantifiquen ese impacto.
- No se documenta el comportamiento de la politica en tareas fuera del conjunto de entrenamiento Moz1; el riesgo de generalizacion es desconocido.
- El modelo puede heredar el comportamiento y los sesgos del backbone Qwen3-VL-4B-Instruct; no se detallan analisis de sesgo.
- No se informa sobre idiomas soportados ni sobre sensibilidad al idioma de las instrucciones.
- Proyecto comunitario independiente: no afiliado, patrocinado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el `NOTICE` del paquete por modificaciones y la revision fuente del modelo base.
- No hay adopcion todavia en Hugging Face (0 descargas, 0 likes), por lo que el soporte comunitario y la validacion externa son limitados.
- Requiere Python 3.10+ y un stack concreto de dependencias; incompatibilidades de version pueden afectar la carga de pesos.

## Enlaces

- [Hugging Face: Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix)
- [Modelo base: Spirit-AI-robotics/Spirit-v1.8-Moz1](https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Moz1/tree/791c0bd621ce37769d1f4bf67e4966edc7e80019)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Repositorio Spirit v1.8](https://github.com/Spirit-AI-Tech/spirit-v1.8)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix/blob/main/BENCHMARKS.md)
- [quant_report.json](https://huggingface.co/Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix/blob/main/quant_report.json)
- [MANIFEST](https://huggingface.co/Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix/blob/main/MANIFEST)
- [LICENSE](https://huggingface.co/Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/Xylolabs/Spirit-v1.8-Moz1-Tenstorrent-Tensix/blob/main/NOTICE)
