# Xylolabs/omnivla-edge-Tensix-FP32-Components

## Resumen

OmniVLA-Edge for Tenstorrent Tensix es un paquete de componentes de pesos derivado de OmniVLA-Edge (NHirose/omnivla-edge), un modelo de vision-lenguaje-accion (VLA) orientado a navegacion robotica. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc., y reempaqueta la politica del modelo original en formato FP32 con los pesos preparados para NPUs Tensix (Wormhole y Blackhole).

El repositorio no contiene el modelo completo, sino componentes seleccionados de la politica: tres ramas EfficientNet con BatchNorm plegada, proyecciones FiLM, el decodificador y las cabezas. El paquete ocupa 0,36 GB en `components-fp32/` y el repositorio completo 0,4 GB. La comparacion numerica frente a la referencia FP32 original en CPU indica una fidelidad practicamente exacta: RMSE normalizado maximo de 2,51e-06 en la CNN, 6,32e-07 en FiLM y 0 en el decodificador, con PCC minimo superior a 0,999999999996.

Resulta relevante para desarrolladores de robotica que quieran ejecutar el modelo base en hardware Tenstorrent sin depender de conversion manual de pesos, y para equipos que necesiten validar numericamente una reimplementacion FG32 antes de desplegarla en silicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo VLA: tres ramas EfficientNet con BatchNorm plegada, proyecciones FiLM, decodificador y cabezas (componentes de OmniVLA-Edge) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; esta release entrega FP32 sin cuantizar |
| Idiomas soportados | en |
| Licencia | MIT (pesos y codigo de modelo); codigo generico de carga de Xylolabs en Apache 2.0 (`CODE_LICENSE`) |
| Formato de pesos | safetensors (float32), mas `component.json` con esquemas matematicos y fronteras de entrada |

## Arquitectura y entrenamiento

El modelo base OmniVLA-Edge es una politica de navegacion que combina percepcion visual y linguistica para producir acciones. Segun la documentation de esta release, los componentes incluidos son tres ramas EfficientNet (con BatchNorm integrada en los pesos convolucionales), proyecciones FiLM para condicionamiento de caracteristicas, un decodificador y las cabezas de salida. El fichero `cnn-weights.safetensors` contiene 492 tensores. No se detallan en la informacion disponible el esquema completo de capas, el numero de tokens de entrenamiento ni si se aplico RLHF, DPO u otra fase de alineamiento.

La fidelidad numerica y Planteamiento: el repo afirma una comparacion contra la referencia FP32 original en CPU con PCC minimo superior a 0,999999999996 y el decodificador sin perdida (RMSE 0), lo que indica que esta release no es una cuantizacion agresiva sino una reempaquetación fiel orientada a ejecucion en NPU. El documento `NOTICE` describe los cambios y las fronteras entre componentes.

## Capacidades

- Navegacion robotica basada en vision y lenguaje a partir de los componentes de la politica OmniVLA-Edge.
- Procesamiento visual mediante tres ramas EfficientNet independientes.
- Condicionamiento de caracteristicas con proyecciones FiLM (integracion de senal de lenguaje y contexto).
- Decodificacion de acciones y salidas por cabezas de politica.
- Ejecucion en Tenstorrent Tensix NPU (Wormhole y Blackhole).
- Extraccion e inspeccion de componentes individuales con `safetensors.torch.load_file`.
- Idiomas: ingles principalmente; no se documenta soporte multilingue.
- Tool calling, agentes y razonamiento multimodal: no disponible en la informacion.

## Casos de uso

- Despliegue de navegacion robotica en NPUs Tenstorrent: los pesos FP32 en `components-fp32/` se cargan en Wormhole o Blackhole siguiendo la guia del Model Zoo, evitando la conversion manual de pesos desde el checkpoint original.
- Validacion numerica de reimplementaciones propias: comparando la salida de tus kernels o grafos con estas referencias FP32 y usando los umbrales documentados (RMSE maximo 2,51e-06 en CNN, PCC > 0,999999999996) como criterio de aceptacion.
- Desarrollo de pipelines de percepcion robotica con vision condicionada por FiLM: las tres ramas EfficientNet con BatchNorm plegada permiten integrar procesamiento visual en un grafo de ejecucion sin capas BatchNorm separadas.
- Inspeccion y depuracion de componentes: cargando `cnn-weights.safetensors` y recorriendo `component.json` para revisar layouts, dimensiones y fronteras de entrada antes de montar el grafo completo.
- Generacion de referencia en CPU para tests de regresion: al mantener el stack original en FP32, puede usarse como oraculo de referencia en CI para comparar salidas de versiones cuantizadas o de kernels optimizados.
- Agentes de codigo que automatizan la descarga y carga: la model card incluye un prompt listo para agentes que descarga `components-fp32/*` y ejecuta `load_components.py`, util para onboarding en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La unica comparacion numérica publicada es la fidelidad de los componentes FP32 frente a la referencia FP32 original en CPU:

| Componente | RMSE normalizado maximo | PCC minimo |
|---|---|---|
| CNN | 2,5115232e-06 | > 0,999999999996 |
| FiLM | 6,31850881e-07 | > 0,999999999996 |
| Decodificador | 0 | > 0,999999999996 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma completa, ya que el repositorio solo incluye componentes de la politica (0,36 GB en FP32); el grafo completo podria requerir mas memoria.
- GPU/NPU recomendadas: Tenstorrent Wormhole y Blackhole (objetivo principal de esta release). Para ejecucion CPU o GPU, los componentes FP32 se cargan con PyTorch y safetensors.
- Consumer GPU: los 0,36 GB de componentes en FP32 caben holgadamente en cualquier GPU consumer actual (8 GB o mas); el requisito real depende del grafo completo del modelo base, no disponible.
- Opciones de despliegue: `tt-metal` (tenstorrent/tt-metal), Model Zoo de Xylolabs (`modelzoo.xylolabs.com/m/omnivla-edge-tenstorrent-tensix/`), PyTorch con safetensors y el script incluido `components-fp32/load_components.py`. vLLM, llama.cpp, Ollama y TGI no se mencionan para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVLA-Edge for Tenstorrent Tensix (esta release) | Componentes FP32 de VLA para NPU Tensix | 0,36 GB (componentes) | no disponible | MIT (pesos), Apache 2.0 (loader) | Hugging Face, Model Zoo Xylolabs |
| NHirose/omnivla-edge | VLA de navegacion | no disponible | no disponible | MIT | Hugging Face |
| Otros modelos VLA de robotica (por ejemplo, RT-1, RT-2, Octo) | VLA | no disponible en esta busqueda | no disponible | mixtas | no disponible |

No se dispone en la informacion de benchmarks comparativos entre esta release y alternativas equivalentes; la comparacion principal es frente al checkpoint original OmniVLA-Edge, del que esta release es una derivacion cuantizada/reempaquetada para hardware Tenstorrent.

## Limitaciones y advertencias

- No es un modelo autonomo completo: faltan componentes del grafo original, por lo que no sirve como sustituto directo del checkpoint NHirose/omnivla-edge.
- Solo se documenta ingles como idioma soportado; no hay informacion sobre multilingue.
- No hay datos sobre sesgos, alucinacion o comportamiento fuera de dominio; el ámbito es estrictamente navegacion robotica.
- Licencia MIT en los pesos, con aviso de copyright y permiso upstream incluido en `LICENSE`; el codigo generico de carga de Xylolabs es Apache 2.0. No se documentan restricciones comerciales adicionales, pero hay que respetar ambos notices.
- Proyecto comunitario independiente: no esta afiliado, avalado ni patrocinado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La release incluye pesos FP32, no cuantizados; si se necesita despliegue en silicio con menor huella de memoria, habra que aplicar conversion adicional (no incluida aqui).
- El repo tiene pocas descargas (50) y ningun "like" en el momento de la consulta; conviene validar el loader y los layouts antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/omnivla-edge-Tensix-FP32-Components
- Modelo base: https://huggingface.co/NHirose/omnivla-edge
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/omnivla-edge-tenstorrent-tensix/
- tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Codigo fuente de OmniVLA: https://github.com/NHirose/OmniVLA/tree/5182600cb4a9ee07684e17cdd2a6cbafc56b8a68
