# Xylolabs/omnivla-edge-Tenstorrent-Tensix

## Resumen

OmniVLA-Edge para Tenstorrent Tensix es una redistribucion de componentes de politica del modelo NHirose/omnivla-edge, preparada por Xylolabs para su ejecucion en aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo de lenguaje generativo, sino un conjunto de pesos de un sistema de vision-lenguaje-accion (VLA) orientado a navegacion robotica, empaquetado en formato safetensors FP32 dentro de la carpeta `components-fp32/`.

El paquete incluye tres ramas EfficientNet con BatchNorm plegada, proyecciones FiLM y el decodificador junto con las cabezas de salida, sumando 0,36 GB en FP32. La numerica se ha validado contra la referencia FP32 original en CPU, con errores RMSE normalizados en el orden de 1e-6 para las ramas CNN y FiLM, 0 en el decodificador y una correlacion PCC minima superior a 0,999999999996.

Su relevancia radica en que permite desplegar la politica de navegacion de OmniVLA-Edge sobre hardware Tensix sin depender de GPU, algo relevante para robotica embebida de bajo consumo. La licencia es MIT y el modelo base solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet (tres ramas) + proyecciones FiLM + decodificador y cabezas de politica VLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (componentes en `components-fp32/`) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (checkpoint fuente); codigo generico del loader de Xylolabs bajo Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El paquete redistribuye componentes seleccionados de la politica OmniVLA-Edge: tres ramas EfficientNet con BatchNorm integrada en los pesos, proyecciones FiLM para condicionamiento de caracteristicas y el decodificador con sus cabezas de salida. El archivo `component.json` describe los layouts matematicos y las fronteras de entrada de cada componente. No se proporcionan datos sobre el numero de parametros totales, la composicion del dataset de entrenamiento, el numero de tokens o si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta redistribucion es la validacion numerica frente a la referencia FP32 en CPU: RMSE normalizado maximo de 2,5115232e-06 en las ramas CNN, 6,31850881e-07 en FiLM y 0 en el decodificador, con PCC minimo superior a 0,999999999996. El paquete incluye un loader (`load_components.py`) y un script de descarga via `hf download`. No se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Navegacion robotica basada en vision: la politica procesa observaciones visuales y produce acciones de navegacion.
- Procesamiento de caracteristicas visuales mediante tres ramas EfficientNet con BatchNorm plegada.
- Condicionamiento de caracteristicas mediante proyecciones FiLM.
- Decodificacion de acciones mediante decodificador y cabezas de salida dedicadas.
- Ejecucion en NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tt-metal`.
- Carga e inspeccion de componentes individuales con `safetensors.torch.load_file` (por ejemplo, `cnn-weights.safetensors` con 492 tensores).
- No se documentan capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso ni multilingue mas alla del ingles.

## Casos de uso

- Navegacion autonoma en robotica embebida: el paquete permite ejecutar la politica OmniVLA-Edge sobre NPU Tensix (Wormhole o Blackhole) en lugar de GPU, reduciendo el consumo energetico en plataformas moviles.
- Integracion en pipelines de robotica con `tt-metal`: los componentes en `components-fp32/` se cargan con el loader incluido y se conectan a la pila de ejecucion de Tenstorrent para control de navegacion en tiempo real.
- Validacion y auditoria de pesos: al incluir `component.json` con layouts matematicos y fronteras de entrada, el paquete sirve para verificar la equivalencia numerica frente a la referencia FP32 antes de desplegar en produccion.
- Investigacion en VLA sobre hardware alternativo: permite estudiar el comportamiento de una politica VLA de navegacion en aceleradores Tensix sin reentrenar el modelo.
- Prototipado de robots de interior: la politica de navegacion puede emplearse en plataformas con presupuesto termico y energetico reducido donde no cabe una GPU dedicada.
- Benchmarking de cuantizacion y portabilidad: los errores RMSE y PCC documentados permiten comparar futuras conversiones (por ejemplo, a formatos de menor precision) contra esta referencia FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica proporcionada es la comparacion numerica frente a la referencia FP32 en CPU:

| Componente | RMSE normalizado maximo | PCC minimo |
|---|---|---|
| Ramas CNN | 2,5115232e-06 | > 0,999999999996 |
| FiLM | 6,31850881e-07 | > 0,999999999996 |
| Decodificador | 0 | > 0,999999999996 |

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete ocupa 0,36 GB en FP32 y el repositorio completo 0,4 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tt-metal`.
- GPU consumer: no se documenta soporte; la validacion numerica se realizo en CPU con PyTorch.
- Opciones de despliegue: loader incluido (`load_components.py`) con PyTorch y safetensors; ejecucion en Tensix via `tt-metal`; guia en el Model Zoo de Xylolabs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-edge-Tenstorrent-Tensix | Componentes VLA para Tensix | no disponible | no disponible | MIT | Hugging Face (21 descargas) |
| NHirose/omnivla-edge | Politica VLA de navegacion (modelo base) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos VLA de navegacion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Solo se declara soporte para ingles.
- El paquete contiene unicamente componentes seleccionados de la politica, no el modelo completo; requiere integrarse con el resto del pipeline de OmniVLA-Edge.
- La licencia MIT proviene del checkpoint fuente; el codigo generico del loader de Xylolabs usa Apache 2.0, por lo que hay que respetar ambas noticias (`LICENSE`, `NOTICE`, `CODE_LICENSE`).
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se documentan sesgos conocidos ni tasas de alucinacion; al tratarse de una politica de navegacion, el riesgo relevante es el fallo de control en entornos no representados en el entrenamiento.
- La validacion numerica se limita a la equivalencia frente a la referencia FP32; no hay datos de rendimiento en tarea (exito de navegacion, latencia en Tensix).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/omnivla-edge-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NHirose/omnivla-edge
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/omnivla-edge-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio tensix-bfp-gptq (assets y loader): https://github.com/XylolabsInc/tensix-bfp-gptq
- Codigo fuente de OmniVLA: https://github.com/NHirose/OmniVLA/tree/5182600cb4a9ee07684e17cdd2a6cbafc56b8a68
