# t4lus-sec/Inkling-2-Small-EXL3-2.33bpw-alltech

## Resumen

Inkling-2-Small-EXL3-2.33bpw-alltech es un repositorio de pesos cuantizados en formato EXL3 (ExLlamaV3) que contiene exclusivamente los 48 shards de expertos del modelo Inkling-2-Small, cuantizados a 2.3313 bits por peso (bpw) y con un tamano total de 159.33 GiB. Lo publica el usuario `t4lus-sec` bajo licencia `other`, y el propio autor lo marca como repositorio privado en la model card.

Se trata de un artefacto de cuantizacion parcial, no de un modelo autocontenido: los ficheros densos (24 shards), configuracion, tokenizer, chat template, MTP y vision son byte-identicos al repositorio `Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw`, y deben enlazarse simbolicamente en el mismo directorio para poder desplegar el modelo. Por tanto, el repo aporta unicamente los expertos con una cuantizacion mas agresiva (2.33 bpw frente a 2.55 bpw), orientada a reducir el espacio en disco y la VRAM necesaria en entornos de GPU en la nube o Colab.

La relevancia de este repositorio es acotada: no hay informacion sobre arquitectura, parametros, entrenamiento ni benchmarks en la model card, y el numero de descargas y likes es cero. Es un artefacto tecnico de cuantizacion para usuarios avanzados que ya dispongan del modelo base y quieran una version de menor huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la presencia de "expert shards" sugiere arquitectura MoE, no confirmada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 `mul1`, 2.3313 bpw (expertos); el resto del modelo proviene de una cuantizacion de 2.55 bpw |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (48 shards de expertos: `model-experts-00.safetensors` a `model-experts-47.safetensors`) |

Datos adicionales del repositorio: tamano total 171.9 GB, 0 descargas, 0 likes, creado el 2026-12-21 y actualizado el mismo dia. Incluye `quantization_details.json`.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Inkling-2-Small en la informacion disponible. La model card unicamente indica que el repositorio contiene 48 shards de expertos cuantizados con EXL3 en modo `mul1` a 2.3313 bpw, lo que sugiere una arquitectura de mezcla de expertos (MoE), pero no se confirma el tipo de transformer, el numero de parametros, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La unica innovacion tecnica documentada es el propio esquema de cuantizacion: EXL3 (el motor de inferencia ExLlamaV3) en formato `mul1`, que empaqueta los pesos de los expertos a una media de 2.3313 bits por peso. El repositorio separa los expertos del resto de componentes (capas densas, config, tokenizer, MTP y vision), que se toman de la cuantizacion de 2.55 bpw de `Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw`. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras tecnicas.

## Capacidades

- No hay informacion detallada de capacidades en la model card.
- La presencia de ficheros de vision y MTP (multi-token prediction) en el repositorio de referencia sugiere soporte multimodal y de prediccion multi-token, pero no se documenta su funcionamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Despliegue de bajo consumo de memoria en GPU en la nube: al reducir los expertos a 2.3313 bpw, el modelo ocupa menos VRAM que la variante de 2.55 bpw, lo que permite ejecutarlo en instancias con menos memoria (por ejemplo, GPUs de 80 GB o configuraciones multi-GPU con enlazado simbolico de los ficheros densos).
- Experimentacion en Google Colab o VMs de GPU: la model card indica explicitamente que los ficheros no-expertos deben enlazarse simbolicamente en el mismo directorio, un flujo pensado para entornos efimeros donde el espacio en disco es limitado.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion de calidad entre 2.55 bpw y 2.33 bpw sobre el mismo modelo base.
- Investigacion sobre cuantizacion extrema de MoE: el artefacto sirve como referencia para estudiar el impacto de bajar de 2.5 a 2.3 bpw en los expertos.
- Integracion en pipelines de inferencia con ExLlamaV3: al estar en formato EXL3, puede cargarse directamente en el motor ExLlamaV3 para servir el modelo con baja latencia en GPUs consumer de gama alta.
- Reproduccion de experimentos de terceros: usuarios que necesiten exactamente esta configuracion de cuantizacion para replicar resultados publicados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 171.9 GB en disco, de los cuales 159.33 GiB corresponden a los 48 shards de expertos; el resto de componentes (24 shards densos, config, tokenizer, MTP, vision) se suman desde el repo de 2.55 bpw. La VRAM necesaria sera del orden del tamano total de los pesos mas el overhead de contexto y KV cache.
- GPU recomendadas: no disponibles. Por el tamano (mas de 150 GiB de pesos), no cabe en una GPU consumer individual; requeriria configuraciones multi-GPU o GPUs de datacenter con memoria agregada suficiente.
- GPU consumer: no cabe en una RTX 4090 (24 GB) ni en GPUs consumer de 48 GB; requeriria al menos varias GPUs de 80 GB o similar.
- Opciones de despliegue: ExLlamaV3 (formato EXL3 nativo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-EXL3-2.33bpw-alltech (este repo) | no disponible | no disponible | EXL3 2.3313 bpw (expertos) | other | Hugging Face, 0 descargas |
| Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw | no disponible | no disponible | EXL3 2.55 bpw | no disponible | Hugging Face (repo de referencia) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa posible con la informacion disponible es frente al repositorio de referencia `Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw`, del que este repo reutiliza todos los componentes no-expertos. La diferencia es la cuantizacion de los expertos (2.3313 bpw frente a 2.55 bpw) y el tamano resultante.

## Limitaciones y advertencias

- El repositorio no es autocontenido: requiere enlazar simbolica o copiar los ficheros no-expertos de `Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw` en el mismo directorio para poder cargar el modelo.
- La model card lo etiqueta como "Private", lo que puede indicar acceso restringido o un artefacto no destinado a uso publico general.
- La licencia es `other` sin texto de licencia en la informacion disponible; no se puede confirmar si permite uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- La cuantizacion a 2.3313 bpw es agresiva y puede degradar la calidad respecto a la variante de 2.55 bpw o al modelo en precision completa; no se han publicado evaluaciones que lo confirmen.
- Tamano del repositorio muy grande (171.9 GB), lo que dificulta su descarga y despliegue en entornos con espacio limitado.
- No se documentan requisitos de hardware ni opciones de despliegue; el usuario debe asumir la configuracion por su cuenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t4lus-sec/Inkling-2-Small-EXL3-2.33bpw-alltech
- Repositorio de referencia (componentes no-expertos): https://huggingface.co/Mia-AiLab/Inkling-2-Small-EXL3-2.55bpw
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
