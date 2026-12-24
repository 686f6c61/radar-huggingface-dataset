# Xylolabs/omnivla-edge-Tensix-FP32-Components

## Resumen

OmniVLA-Edge for Tenstorrent Tensix es un paquete de componentes de politica del modelo de navegacion robotica NHirose/omnivla-edge, adaptado por Xylolabs para su ejecucion en NPUs Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo de lenguaje generativo, sino un conjunto de pesos seleccionados (ramas EfficientNet con BatchNorm plegada, proyecciones FiLM, decodificador y cabezas de salida) en FP32 que reproducen numericamente la referencia original en CPU.

El paquete ocupa 0,36 GB en el directorio `components-fp32/` y se distribuye en formato safetensors float32, con un cargador de PyTorch incluido. Su relevancia radica en que permite desplegar la politica de navegacion de OmniVLA-Edge en hardware de inferencia de bajo consumo y sin GPU, lo que facilita la integracion en robots moviles con restricciones termicas y de energia.

Al tratarse de una adaptacion de componentes (no del checkpoint completo), el modelo no realiza generacion de texto ni razonamiento simbolico: produce las salidas de politica necesarias para la navegacion visual-lenguaje-accion (VLA) a partir de las entradas definidas en `component.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Componentes de politica VLA: tres ramas EfficientNet con BatchNorm plegada, proyecciones FiLM, decodificador y cabezas (modelo base: NHirose/omnivla-edge) |
| Parametros totales | no disponible (repo de 0,4 GB en FP32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de robotica, no de texto) |
| Tipos de cuantizacion | FP32 (float32) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El paquete contiene componentes de una politica VLA orientada a navegacion robotica. Concretamente, el directorio `components-fp32/` incluye tres ramas EfficientNet con las capas de BatchNorm plegadas en las convoluciones, proyecciones FiLM (Feature-wise Linear Modulation) para condicionamiento, un decodificador y las cabezas de salida. El archivo `component.json` documenta los layouts matematicos y los limites de entrada de cada componente.

No se dispone de informacion sobre el entrenamiento del modelo base NHirose/omnivla-edge en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO). La validacion numerica reportada por el autor frente a la referencia FP32 en CPU es: RMSE normalizado maximo de 2,5115232e-06 para la CNN, 6,31850881e-07 para FiLM y 0 para el decodificador, con PCC minimo superior a 0,999999999996. La adaptacion esta preparada para NPUs Tensix (Wormhole, Blackhole) mediante el stack `tenstorrent/tt-metal`.

## Capacidades

- Inferencia de componentes de politica VLA para navegacion robotica (vision-lenguaje-accion).
- Extraccion de caracteristicas visuales mediante tres ramas EfficientNet.
- Condicionamiento de caracteristicas mediante proyecciones FiLM.
- Decodificacion de salidas de politica a traves del decodificador y las cabezas incluidas.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole) con precision FP32.
- Carga e inspeccion individual de componentes en CPU con PyTorch y safetensors.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Navegacion autonoma en robots moviles: el paquete proporciona las ramas visuales y el decodificador de politica necesarios para convertir observaciones de camara en acciones de navegacion, ejecutandose en NPUs Tensix de bajo consumo.
- Despliegue en hardware Tenstorrent: integracion en Wormhole o Blackhole mediante `tt-metal` para evitar dependencia de GPU en el robot.
- Validacion de fidelidad numerica: comparacion de las salidas del paquete FP32 con la referencia original en CPU (RMSE y PCC reportados) antes de pasar a produccion.
- Investigacion en VLA: uso de los componentes como base para experimentos de navegacion visual-lenguaje-accion sin necesidad de cargar el checkpoint completo.
- Prototipado en CPU: carga selectiva de componentes con `safetensors.torch.load_file` para inspeccionar pesos y layouts definidos en `component.json`.
- Sistemas embebidos con restricciones termicas: al ocupar 0,36 GB en FP32 y ejecutarse en NPU, es adecuado para plataformas donde una GPU no es viable.
- Integracion en pipelines de robotica con `tt-metal`: despliegue de la politica dentro del flujo de control del robot usando la guia del Model Zoo de Xylolabs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la comparacion numerica frente a la referencia FP32 en CPU:

| Componente | RMSE normalizado maximo | PCC minimo |
|---|---|---|
| CNN (EfficientNet) | 2,5115232e-06 | > 0,999999999996 |
| FiLM | 6,31850881e-07 | > 0,999999999996 |
| Decodificador | 0 | > 0,999999999996 |

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete pesa 0,36 GB en FP32 y puede cargarse en CPU o en NPU Tensix.
- GPU recomendadas: no aplica; el destino son NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Cabe en consumer GPU: si, por tamano (0,36 GB), aunque el objetivo declarado es la NPU.
- Opciones de despliegue: `tenstorrent/tt-metal`, cargador PyTorch incluido (`load_components.py`), safetensors en CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-edge-Tensix-FP32-Components | Componentes de politica VLA en FP32 | 0,36 GB | no disponible | MIT | Hugging Face |
| NHirose/omnivla-edge | Modelo base de politica VLA | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de navegacion VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico ni soporta tool calling.
- Solo incluye componentes seleccionados de la politica, no el checkpoint completo; requiere el flujo de carga documentado en `component.json` y `load_components.py`.
- Solo idioma ingles (`en`) en los metadatos.
- Licencia MIT para los pesos; el codigo generico del cargador de Xylolabs usa Apache 2.0 (`CODE_LICENSE`), con avisos en `LICENSE` y `NOTICE`.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tensix, Wormhole y Blackhole son marcas de Tenstorrent.
- No se han publicado datos de entrenamiento ni benchmarks de rendimiento en la informacion disponible.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de LLM, pero no hay informacion sobre sesgos del modelo base de navegacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-edge-Tensix-FP32-Components
- Modelo base: https://huggingface.co/NHirose/omnivla-edge
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/omnivla-edge-tenstorrent-tensix/
- tenstorrent/tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Codigo fuente OmniVLA: https://github.com/NHirose/OmniVLA/tree/5182600cb4a9ee07684e17cdd2a6cbafc56b8a68
