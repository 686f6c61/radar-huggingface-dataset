# Xylolabs/theta-1b-Tenstorrent-Tensix

## Resumen

theta-1b-Tenstorrent-Tensix es un export cuantizado y empaquetado en bloques (tile-packed) de los pesos de `weightspacelabs/theta-1b`, preparado por Xylolabs para ejecutarse sobre hardware Tenstorrent Tensix en los formatos `bfloat8_b` (`bfp8-packed/`) y `bfloat4_b` (`bfp4-packed/`). No es un modelo de lenguaje al uso: Theta-1B es un autoencoder de espacio de pesos (*weight-space*) de aproximadamente 1.000 millones de parametros que codifica las matrices lineales de una red neuronal en un latente compacto y diferenciable, y las reconstruye de vuelta en redes funcionales.

El checkpoint base fue entrenado sobre 50.000 modelos open-weight curados de un corpus de mas de 3,2 millones de repositorios de Hugging Face. Esta variante concreta solo cuantiza las 128 matrices lineales de transformer del encoder y del decoder; las capas AdaLN, las proyecciones de entrada/salida, las capas del sampler y la tabla LAPE (`preprocessing/lape.safetensors`) permanecen sin cuantizar.

Su relevancia ahora es de infraestructura: permite llevar un modelo de espacio de pesos a aceleradores Tensix con fidelidad casi exacta en bfp8 (PCC medio de 0,999972) y una degradacion controlada en bfp4 (PCC medio de 0,993502), reduciendo el payload de 3,5 GB del repo a 1,11 GB o 0,66 GB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de espacio de pesos (autoencoder encoder-decoder sobre matrices de pesos); 128 matrices lineales de transformer cuantizadas |
| Parametros totales | 1B (checkpoint base `weightspacelabs/theta-1b`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` tile-packed (`bfp8-packed/`, 1,11 GB) y `bfloat4_b` tile-packed (`bfp4-packed/`, 0,66 GB, ~4,5 bits) |
| Idiomas soportados | no disponible (modelo de espacio de pesos, no de texto) |
| Licencia | MIT (coincide con la del modelo base) |
| Formato de pesos | safetensors empaquetados en tiles Tensix, verificables y desempaquetables con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

Theta-1B es un transformer de 1.000 millones de parametros que opera en espacio de pesos: recibe las matrices de pesos de una red y las proyecta a un latente compacto y diferenciable, desde el que puede decodificarlas de nuevo como matrices funcionales. La variante publicada aqui no reentrena el modelo, sino que aplica una cuantizacion con aprendizaje (weight-space learning, segun los tags del repo) a las 128 matrices lineales de transformer del encoder y del decoder, empaquetandolas en el formato de tiles nativo de Tensix. El resto de componentes (AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE de `preprocessing/lape.safetensors`) se mantiene en precision original.

El modelo base se entreno sobre 50.000 modelos open-weight extraidos de un corpus de mas de 3,2 millones de modelos de Hugging Face. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre el uso de RLHF o DPO; el README del modelo base describe el objetivo como puramente reconstructivo de pesos. Como innovacion tecnica destacable, el modelo muestra propiedades emergentes de su espacio latente: modelos relacionados se agrupan juntos, la reconstruccion seguida de 10 pasos de refinamiento recupera buena parte del rendimiento de la red original, y la optimizacion directa en el latente acelera el entrenamiento frente a Adam.

## Capacidades

- Codificacion de redes neuronales completas a un latente compacto y diferenciable, y decodificacion del latente a matrices de pesos funcionales.
- Reconstruccion de pesos con fidelidad verificada: PCC minimo de 0,999932 y PCC medio de 0,999972 en bfp8-packed; PCC minimo de 0,988767 y PCC medio de 0,993502 en bfp4-packed, medido sobre las 128 matrices empaquetadas.
- Refinamiento en espacio latente: 10 pasos de refinamiento mejoran la precision top-1 de las redes decodificadas (Theta-1B pasa de 47,7% a 55,1% de media en su tabla de resultados).
- Optimizacion de pesos en el latente con aceleracion de 1,23x respecto a Adam en el checkpoint base de 1B (1,46x en Theta-3B).
- Agrupacion semantica en el latente: modelos relacionados caen cerca entre si.
- Exportacion especifica para Tenstorrent Tensix en `bfloat8_b` y `bfloat4_b` empaquetados, con herramientas de verificacion e integridad (`verify`, `unpack`).
- No es un modelo generativo de texto: no dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Despliegue de Theta-1B en aceleradores Tenstorrent (Wormhole, Blackhole): el paquete tile-packed permite cargar el modelo en el formato nativo Tensix sin reconvertir pesos manualmente, reduciendo el payload de 3,5 GB a 1,11 GB en bfp8.
- Pipelines de investigacion en espacio de pesos en entornos de memoria restringida: con 0,66 GB en bfp4-packed y un PCC medio de 0,993502, se pueden hacer experimentos de reconstruccion y analisis de latentes en hardware de borde Tensix.
- Agrupacion y comparacion de modelos: codificar checkpoints en el latente permite agrupar redes relacionadas y detectar familias de modelos o derivados sin evaluar cada uno con datos.
- Reconstruccion y refinamiento de redes: decodificar latentes de redes como ResNet-18 o ViT-S y aplicar 10 pasos de refinamiento para recuperar precision (por ejemplo, ResNet-18 CIFAR-10 de 82,0% a 82,7% top-1 con Theta-1B).
- Optimizacion de redes pequenas en el latente: usar el encoder para proyectar los pesos de un MLP o CNN pequeno y optimizar en el espacio latente, con menos pasos hasta alcanzar la misma precision que Adam (1,23x de aceleracion con el modelo base de 1B).
- Validacion de integridad de artefactos cuantizados en CI: ejecutar `python -m tensix_bfp.packed verify` sobre el directorio `model/` para comprobar los tiles antes de desplegar en produccion.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente al checkpoint upstream (medida en CPU con PyTorch 2.15.0, sobre las 128 matrices lineales de encoder y decoder):

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1,11 GB | 128 | 0,999932 | 0,999972 | 0,00741 |
| `bfp4-packed/` | 0,66 GB | 128 | 0,988767 | 0,993502 | 0,11337 |

Resultados del modelo base Theta-1B publicados en el README del checkpoint upstream (reconstruccion de redes y refinamiento):

| Metrica | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|
| Top-1 medio tras reconstruccion | 37,9% | 47,7% | 55,0% |
| Top-1 medio tras 10 pasos de refinamiento | 44,6% | 55,1% | 65,3% |
| Aceleracion de optimizacion latente frente a Adam | 1,33x | 1,23x | 1,46x |
| ResNet-18 CIFAR-10 (original 86,3%) | 79,0 -> 80,6% | 82,0 -> 82,7% | 83,0 -> 84,4% |
| ResNet-50 ImageNet (original 76,3%) | 16,2 -> 19,9% | 35,8 -> 52,7% | 60,4 -> 67,4% |
| GPT-2, LM1B, perdida next-token (original 4,75) | 7,69 -> 6,28 | 7,55 -> 6,21 | 6,49 -> 5,75 |

No se han publicado en la informacion disponible resultados de benchmarks de la variante cuantizada sobre hardware Tensix real (latencia, throughput, precision extremo a extremo); los datos anteriores son de paridad de pesos en CPU y del modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; como referencia, el repo ocupa 3,5 GB y los artefactos cuantizados 1,11 GB (bfp8) y 0,66 GB (bfp4).
- Hardware objetivo: aceleradores Tenstorrent Tensix (Wormhole, Blackhole, segun las marcas citadas en el aviso del autor); no se especifica un modelo concreto.
- GPU consumer: no disponible; no hay datos de ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: el flujo documentado es `hf download` con `--include "bfp8-packed/*" --include "preprocessing/*"`, seguido de `python -m tensix_bfp.packed verify` y `unpack` mediante el repositorio `tensix-bfp-gptq`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theta-1b-Tenstorrent-Tensix (este) | 1B | no disponible | safetensors tile-packed bfp8/bfp4 para Tensix | MIT | Hugging Face, 24 descargas |
| weightspacelabs/theta-1B | 1B | no disponible | safetensors sin cuantizar | MIT | Hugging Face |
| weightspacelabs/theta-200M | 200M | no disponible | safetensors sin cuantizar | no disponible en la informacion | Hugging Face |
| weightspacelabs/theta-3B | 3B | no disponible | safetensors sin cuantizar | no disponible en la informacion | Hugging Face |

En rendimiento de reconstruccion, el modelo base de 1B queda entre Theta-200M (47,7% frente a 37,9% de top-1 medio tras reconstruccion) y Theta-3B (55,0%). La variante cuantizada anade la ventaja de tamano (1,11 GB en bfp8 y 0,66 GB en bfp4 frente a los 3,5 GB del repo completo) a cambio de una perdida de fidelidad de pesos de 0,00741 de rel-L2 medio en bfp8 y 0,11337 en bfp4.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; su uso es la codificacion, reconstruccion y optimizacion de pesos de redes neuronales.
- La cuantizacion bfp4 introduce una degradacion apreciable de pesos (rel-L2 medio de 0,11337, PCC minimo de 0,988767); no se ha publicado su impacto en metricas de tarea final.
- El rendimiento en tensores Tensix reales no esta verificado en la informacion disponible: las metricas publicadas son de paridad de pesos en CPU con PyTorch 2.15.0.
- Solo las 128 matrices lineales de transformer estan cuantizadas; las capas AdaLN, proyecciones de E/S, sampler y la tabla LAPE deben descargarse aparte desde `preprocessing/`.
- La reconstruccion del modelo base tiene sesgos claros de dominio: cae drasticamente en arquitecturas alejadas del corpus (ViT-S ImageNet: 0,3% -> 0,6% con Theta-1B frente a 79,4% original).
- Licencia MIT heredada del modelo base; el aviso del repo declara que es un proyecto de comunidad independiente, no afiliado ni patrocinado por Tenstorrent Inc., y que Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repo con muy baja adopcion (24 descargas, 0 likes, creado en diciembre de 2026): falta validacion externa de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/theta-1b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/weightspacelabs/theta-1b/tree/6b6fbed7fe42b1e3a42753a626fa50c0ac743543
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Theta: https://weightspacelabs.ai/theta/?utm_source=huggingface&utm_medium=readme&utm_campaign=theta-release
- Paper de Theta (arXiv): https://arxiv.org/abs/2612.25075
- Codigo de Theta: https://github.com/weightspacelabs/theta
- Quickstart: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Referencias adicionales citadas en los tags: arXiv:2406.09997, arXiv:2603.23408, arXiv:2510.02096, arXiv:2607.03551, arXiv:2409.04434, arXiv:2303.04143, arXiv:2603.10090
- Otros checkpoints de la familia: https://huggingface.co/weightspacelabs/theta-200M y https://huggingface.co/weightspacelabs/theta-3B
