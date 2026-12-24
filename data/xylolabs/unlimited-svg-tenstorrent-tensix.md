# Xylolabs/Unlimited-SVG-Tenstorrent-Tensix

## Resumen

Unlimited-SVG-Tenstorrent-Tensix es una version cuantizada del modelo baidu/Unlimited-SVG, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent con arquitectura Tensix. El paquete redistribuye los pesos lineales del decodificador en formato block-floating-point (`bfloat8_b`), de modo que las matrices cuantizadas caen de forma bit-exacta sobre la rejilla numerica que consumen las unidades tensoriales de Tenstorrent mediante `ttnn`. El modelo base, Unlimited-SVG, se etiqueta en el repositorio con la etiqueta de pipeline `text-generation`.

El interes de esta publicacion es de infraestructura mas que de modelado: permite cargar el modelo con `transformers` en un formato empaquetado de 4,232 GB (frente a los 6,7 GB del repositorio completo), con una perdida media de 0,033672 de divergencia KL respecto a los pesos BF16 originales y un 88,99 % de coincidencia top-1. Es una cuantizacion orientada a hardware abierto y alternativo (Tenstorrent Wormhole/Blackhole), no a NVIDIA ni a GPUs de consumo convencionales.

La ficha se elabora a partir de la informacion publicada en el repositorio; los datos de arquitectura, contexto o entrenamiento del modelo base no constan en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: baidu/Unlimited-SVG, revision `b6398465`); pesos lineales del decodificador cuantizados en block-floating-point sobre Tensix |
| Parametros totales | No disponible |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` (block-floating-point, rejilla `ttnn.bfloat8_b`); normas y embeddings en `bf16`; el empaquetado soporta tambien `ttnn.bfloat4_b` en otras variantes del pipeline |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `safetensors` (BF16 con matrices cuantizadas bit-exactas sobre la rejilla `ttnn.bfloat8_b`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base baidu/Unlimited-SVG (tipo de bloque, numero de capas, dimensiones, mecanismo de atencion) ni sobre su entrenamiento, composicion del dataset, numero de tokens o si hubo fases de RLHF/DPO. La unica etiqueta de pipeline publicada es `text-generation`.

La innovacion tecnica de esta publicacion es la cuantizacion *post-training* orientada al formato numerico nativo de Tenstorrent: mediante el proyecto `tensix-bfp-gptq`, las matrices lineales del decodificador se empaquetan en teselas `ttnn.bfloat8_b` (y `ttnn.bfloat4_b` en el flujo general), mientras normas y embeddings permanecen en `bf16`. El resultado son safetensors que `transformers` puede cargar y cuyas matrices cuantizadas quedan exactamente alineadas con la rejilla que espera el backend de `ttnn`. La evaluacion publicada reporta, para la carpeta `bfp8/`, una divergencia KL media de 0,033672 frente a BF16 y un 88,99 % de top-1.

## Capacidades

- Generacion de texto: el repositorio se declara con `pipeline_tag: text-generation`.
- Razonamiento y codigo: no disponibles en la informacion proporcionada.
- Vision, audio o multimodalidad: no disponibles.
- Tool calling / function calling: no disponible.
- Uso en agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Capacidad especifica de esta publicacion: inferencia compatible con el stack `ttnn` de Tenstorrent mediante pesos pre-cuantizados en block-floating-point, con perdida cuantificada frente a BF16 (KL 0,033672, top-1 88,99 %).

## Casos de uso

- Despliegue experimental en aceleradores Tenstorrent: cargar el modelo en entornos con Wormhole o Blackhole usando `transformers` y el empaquetado de `tensix-bfp-gptq`, para evaluar el rendimiento del stack `ttnn` sin partir de los pesos BF16 completos.
- Evaluacion comparativa de cuantizacion: usar las metricas publicadas (KL 0,033672 y top-1 88,99 % frente a BF16) como referencia en estudios de impacto de `bfloat8_b` sobre la calidad del modelo base.
- Investigacion en formatos block-floating-point: el formato `bfloat8_b` con granularidad de bloque permite analizar el compromiso entre tamano empaquetado (4,232 GB) y fidelidad numerica en matrices densas.
- Reproducibilidad de inferencia: dado que las matrices cuantizadas caen de forma bit-exacta sobre la rejilla `ttnn.bfloat8_b`, el paquete sirve para validar pipelines de inferencia deterministas en hardware Tensix.
- Integracion en pipelines de evaluacion automatizada: el formato `safetensors` cargable con `transformers` permite conectarlo a arneses de evaluacion de terceros sin conversion adicional.
- Prototipado de cuantizacion para modelos de generacion de SVG: el modelo base pertenece a la familia Unlimited-SVG de Baidu; este paquete sirve como punto de partida para experimentar con cuantizacion sobre esa tarea, siempre que el caso de uso encaje con `text-generation`.
- Nota: el runner `tensix-runner` no soporta todavia este modelo, por lo que el despliegue productivo en produccion queda condicionado a la carga con `transformers` y a la disponibilidad de soporte en futuras versiones.

## Benchmarks y rendimiento

Metadatos de fidelidad de la cuantizacion publicados por el autor (carpeta `bfp8/`):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 | Top-1 |
|---|---|---:|---:|---:|
| Xylolabs BFP8 `bfp8/` | Decoder linear layers `bfloat8_b`, norms/embeddings `bf16` | 4,232 | 0,033672 | 88,99 % |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 6,7 GB y la carpeta `bfp8/` empaquetada 4,232 GB; no se publican cifras de memoria de ejecucion en `ttnn`.
- GPU recomendadas: no aplica en sentido estricto; el destino son aceleradores Tenstorrent Tensix (Wormhole, Blackhole) con el stack `tt-metal`/`ttnn`.
- Compatibilidad con GPU de consumo: no disponible. No se documenta ejecucion en NVIDIA, AMD ni Apple Silicon en la informacion proporcionada.
- Opciones de despliegue: carga mediante `transformers`; empaquetado con `tensix-bfp-gptq`; el runner `tensix-runner` no soporta todavia este modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Formato/cuantizacion | Tamano empaquetado | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| baidu/Unlimited-SVG | Modelo base | BF16 / safetensors | No disponible | No disponible en la informacion | Hugging Face |
| Unlimited-SVG-Tenstorrent-Tensix (`bfp8/`) | Cuantizacion para Tensix | `bfloat8_b` (+ `bf16` en normas/embeddings) | 4,232 GB | MIT | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (mismo tamano o misma tarea): no disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida numerica: 0,033672 de KL media frente a BF16 y un 88,99 % de coincidencia top-1 implican que, aproximadamente uno de cada nueve tokens puede diferir del modelo en BF16.
- El runner `tensix-runner` no soporta todavia este modelo, por lo que no es un paquete listo para produccion en ese stack.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto efectiva del modelo base.
- La etiqueta de pipeline es `text-generation`, pero la familia del modelo base (Unlimited-SVG) sugiere una tarea de generacion de SVG; no se documenta en la informacion disponible si esta cuantizacion preserva tareas de generacion visual/vectorial.
- Licencia MIT declarada en el repositorio; no consta si el modelo base baidu/Unlimited-SVG impone condiciones adicionales que afecten al uso comercial del derivado.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner (tensix-runner): https://github.com/XylolabsInc/tensix-runner
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-svg-tenstorrent-tensix/
