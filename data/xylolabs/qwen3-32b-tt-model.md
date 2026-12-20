# Xylolabs/Qwen3-32B-tt-model

## Resumen

Xylolabs/Qwen3-32B-tt-model es un paquete de despliegue (bundle) para ejecutar el modelo Qwen/Qwen3-32B sobre hardware Tenstorrent Blackhole en configuracion de un solo chip. No es un modelo nuevo: es un empaquetado optimizado con cuantizacion bfp4 (bloque de punto flotante de 4 bits) que permite cargar y servir el checkpoint de 32 000 millones de parametros de Qwen3 en aceleradores Tenstorrent mediante el gestor `tt-model-manager`.

El paquete resuelve un problema muy concreto: llevar un modelo denso de 32B a una placa Blackhole (familia P150, integrable en sistemas QuietBox2) con un formato de pesos empaquetado (`bfp4-packed/`) y un launcher que precarga pesos y hace warm-up de prefill y decode antes de admitir peticiones. Por su naturaleza, esta ficha describe tanto el modelo base Qwen3-32B como las particularidades del bundle de Xylolabs.

Es relevante ahora porque el ecosistema de inferencia en silicio alternativo (Tenstorrent) esta creciendo y este tipo de bundles estandarizados via `tt-model-manager` reduce la friccion para probar modelos abiertos de gran tamano fuera de GPUs NVIDIA. La licencia es Apache-2.0 tanto para el codigo del bundle como para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-32B); bundle con cuantizacion bfp4 para Tenstorrent Blackhole |
| Parametros totales | 32 000 millones (32B, segun el modelo base Qwen3-32B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona "keep the supplied context setting" sin cifra) |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits, formato `bfp4-packed/`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | Paquete `bfp4-packed/` (formato propietario del bundle Tenstorrent); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-32B, un transformer denso de 32 000 millones de parametros desarrollado por el equipo Qwen (Alibaba). La model card de este bundle no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO: esa informacion corresponderia a la model card original de Qwen/Qwen3-32B, no incluida aqui.

La innovacion tecnica de este paquete es la cuantizacion bfp4 (block floating point de 4 bits) implementada en el repositorio `tensix-bfp-gptq`, junto con un stack de ejecucion especifico para Tenstorrent: `tensix-runner` y `tensix-kernels`, sobre TT-NN 0.83.0 y SFPI 7.96.0. El launcher (`tt-model`) carga los pesos desde el repositorio `Xylolabs/Qwen3-32B-Tenstorrent-Tensix` (carpeta `bfp4-packed/`, revision `ac2c93de02e1`) y realiza warm-up de prefill y decode antes de aceptar peticiones. No se documentan tecnicas como decodificacion especulativa ni attention lineal.

## Capacidades

- Generacion de texto en modo chat (pipeline `text-generation`), orientado a conversacion de un solo chip.
- Razonamiento y matematicas basicas: la model card incluye un ejemplo de verificacion (`tt-model check --no-tools "What is 17 * 24?"`).
- Modo sin herramientas (`--no-tools`) soportado por el CLI de verificacion; no se documenta soporte explicito de tool calling en el bundle.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de agente, vision o audio: no disponibles en la informacion proporcionada.
- Ejecucion en hardware Tenstorrent Blackhole (P150 / QuietBox2) mediante `tt-model-manager`.

## Casos de uso

- Chat de texto autoalojado en hardware Tenstorrent: desplegar un modelo de 32B en una placa Blackhole con `tt-model serve` para servir conversaciones via API local en el puerto 20000, evitando GPUs NVIDIA.
- Evaluacion de silicio alternativo: usar el bundle como referencia para medir latencia y throughput de Qwen3-32B en Blackhole frente a GPUs, con el warm-up de prefill/decode ya integrado en el launcher.
- Prototipado de asistentes internos en entornos con requisitos de soberania de hardware: al ser Apache-2.0 y ejecutarse en un chip dedicado, encaja en despliegues on-premise controlados.
- Verificacion rapida de calidad del checkpoint: el comando `tt-model check --no-tools` permite validar que el modelo responde correctamente tras la carga de pesos bfp4.
- Integracion en pipelines de `tt-model-manager`: el bundle sigue el catalogo estandar (`tt-model-catalog`, `tt-model-cache`), lo que facilita su inclusion en flujos de aprovisionamiento automatizado de modelos.
- Desarrollo de kernels y runners: al depender de `tensix-runner` y `tensix-kernels`, sirve como caso de prueba para desarrolladores que trabajan en el stack de inferencia de Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chip Tenstorrent Blackhole (familia P150, sistema QuietBox2), en configuracion de un solo chip.
- Sistema operativo: x86-64 Linux.
- Software requerido: TT-NN 0.83.0 y SFPI 7.96.0 (instalados por `install.sh`), mas `tt-model` de `tt-model-manager`.
- VRAM: no disponible; el modelo se ejecuta sobre memoria del chip Blackhole, no sobre GPU. Con cuantizacion bfp4 de 4 bits, el peso teorico de 32B ronda los 16 GB, pero la model card no confirma cifras de memoria.
- GPU recomendadas: no aplica; este bundle no esta pensado para GPUs NVIDIA/AMD.
- Despliegue: `tt-model pull Xylolabs/Qwen3-32B-tt-model --with-weights` y `tt-model serve Xylolabs/Qwen3-32B-tt-model --port 20000`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-32B-tt-model | 32B | No disponible | Tenstorrent Blackhole (P150) | Apache-2.0 | Bundle en Hugging Face |
| Qwen/Qwen3-32B (base) | 32B | No disponible en esta ficha | GPU (CUDA) | Apache-2.0 | Modelo original en Hugging Face |
| Xylolabs/Qwen3-32B-Tenstorrent-Tensix | 32B | No disponible | Tenstorrent Blackhole | Apache-2.0 | Repositorio de pesos bfp4-packed |

La comparativa se limita al propio modelo base y al repositorio de pesos del que depende el bundle, ya que no se dispone de datos de rendimiento ni de otros bundles Tenstorrent comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un bundle de despliegue, no un modelo nuevo: sus capacidades son las de Qwen3-32B, y la model card no las detalla.
- La cuantizacion bfp4 de 4 bits puede degradar la calidad respecto al checkpoint original en precision completa; no se publican evaluaciones que cuantifiquen esa perdida.
- Dependencia fuerte de hardware y software concretos: Blackhole, x86-64 Linux, TT-NN 0.83.0 y SFPI 7.96.0. No es portable a GPU sin usar el modelo base.
- La model card advierte de mantener la configuracion de contexto suministrada; no se indica cual es ni que ocurre si se modifica.
- No se documentan sesgos, riesgo de alucinacion ni idiomas soportados en esta ficha.
- Licencia Apache-2.0 permisiva para uso comercial, tanto en codigo como en pesos, segun la model card.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente o poco validado por la comunidad.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-tt-model
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio de pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Gestor tt-model-manager: https://github.com/tenstorrent/tt-model-manager
