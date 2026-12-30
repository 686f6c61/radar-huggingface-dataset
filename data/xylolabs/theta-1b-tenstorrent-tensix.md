# Xylolabs/theta-1b-Tenstorrent-Tensix

## Resumen

Theta-1B es el checkpoint de 1.000 millones de parametros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs que aprende del espacio de pesos en lugar de hacerlo de texto, imagenes o codigo. Codifica los pesos de una red neuronal en un espacio latente diferenciable y compacto, y los decodifica de vuelta en redes funcionales, lo que permite comparar, reconstruir y optimizar modelos directamente en el espacio de pesos.

Esta variante, `theta-1b-Tenstorrent-Tensix`, es una exportacion cuantizada de terceros realizada por Xylolabs para hardware Tenstorrent Tensix. Incluye dos conjuntos de pesos empaquetados en tiles con formatos `bfloat8_b` (bfp8, 1,11 GB) y `bfloat4_b` (bfp4, 0,66 GB), cubriendo las 128 matrices lineales de los transformadores de codificador y decodificador del modelo base `weightspacelabs/theta-1b`. Las capas AdaLN, proyecciones de entrada/salida, capas del muestreador y la tabla LAPE en `preprocessing/lape.safetensors` permanecen sin cuantizar.

Es relevante porque combina dos lineas de trabajo poco habituales: el aprendizaje en espacio de pesos (weight-space learning) y el despliegue de modelos cuantizados especificamente para aceleradores Tensix. Ademas, es una muestra de cuantizacion agresiva a 8 y 4,5 bits con paridad de pesos medida frente al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (autoencoder de espacio de pesos; codificador y decodificador con 128 matrices lineales) |
| Parametros totales | 1B (checkpoint base); tamano de repo 3,5 GB |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8-packed, 1,11 GB) y bfloat4_b (bfp4-packed, 0,66 GB) |
| Idiomas soportados | No disponible (modelo de pesos, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors, con empaquetado en tiles (`bfp8-packed/`, `bfp4-packed/`) y `preprocessing/lape.safetensors` |

## Arquitectura y entrenamiento

Theta-1B es un autoencoder transformer disenado sobre pesos de redes neuronales: un codificador transforma las matrices de pesos de una red en un vector latente compacto y un decodificador las reconstruye. El checkpoint de 3B del que deriva la familia se entreno sobre 50.000 modelos de pesos abiertos, curados a partir de mas de 3,2 millones de modelos de Hugging Face. La variante cuantizada conserva 128 matrices lineales del codificador y del decodificador (64 por rama), mientras que las capas de normalizacion adaptativa (AdaLN), las proyecciones de E/S, las capas del muestreador y la tabla LAPE quedan en precision original.

La innovacion central es el propio paradigma de aprendizaje: en lugar de predecir texto, Theta reconstruye pesos, de modo que modelos relacionados se agrupan de forma natural en el espacio latente y pueden optimizarse directamente por descenso de gradiente. No consta el uso de RLHF ni DPO en la informacion disponible. La cuantizacion se realizo con el toolkit `tensix-bfp-gptq` de Xylolabs, que empaqueta los pesos en formatos nativos de Tenstorrent Tensix (bfp8 y bfp4 por tiles) y publica verificacion de paridad frente al checkpoint original (`6b6fbed7fe42`).

## Capacidades

- Codificacion de pesos de redes neuronales en un espacio latente compacto y diferenciable.
- Decodificacion de latentes en redes funcionales con pesos reconstruidos.
- Reconstruccion de redes con precision util: paridad de pesos con PCC medio de 0,999972 en bfp8 y 0,993502 en bfp4.
- Optimizacion en espacio latente con pasos de refinamiento que recuperan precision.
- Comparacion y agrupamiento de modelos por similitud en el espacio latente.
- Entrenamiento fundacional en espacio de pesos sobre 50.000 modelos abiertos.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Reconstruccion y compresion de pesos: codificar las matrices de un modelo entrenado en un latente de menor tamano y decodificarlo despues, usando la paridad medida (PCC 0,99997 en bfp8) para decidir si la perdida de precision es aceptable.
- Despliegue en aceleradores Tenstorrent: exportar pesos empaquetados en bfp8 o bfp4 a formato Tensix para ejecutar en Blackhole o Wormhole, con verificacion previa mediante `tensix_bfp.packed verify`.
- Optimizacion de redes pequenas en espacio latente: partir del latente de una red CIFAR-10 o MLP y optimizar ahi los parametros antes de decodificar, con aceleracion de 1,23x frente a Adam en Theta-1B (1,46x en Theta-3B).
- Agrupacion y analisis de zoo de modelos: usar la similitud en el espacio latente para detectar duplicados, derivaciones o familias de modelos en catalogos grandes.
- Evaluacion de pipelines de cuantizacion: comparar bfp8 y bfp4 frente a checkpoints de referencia con las metricas publicadas (PCC minimo y rel-L2) antes de adoptar un formato en produccion.
- Inicializacion de redes: decodificar un latente como punto de partida y refinar 10 pasos para recuperar la precision del modelo original en arquitecturas conocidas como ResNet-18 o ViT-S.

## Benchmarks y rendimiento

Paridad de pesos medida en CPU (PyTorch 2.15.0) frente al checkpoint original en las 128 matrices empaquetadas:

| Carpeta | Tamano | Matrices | Min PCC | Mean PCC | Mean rel-L2 |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 `bfp8-packed/` | 1,11 GB | 128 | 0,999932 | 0,999972 | 0,00741 |
| Xylolabs BFP4 `bfp4-packed/` | 0,66 GB | 128 | 0,988767 | 0,993502 | 0,11337 |

Resultados del modelo base Theta-1B (reconstruccion de 6 redes, top-1 medio; originales 77,7%):

| Modelo | Reconstruccion top-1 | Tras 10 pasos de refinamiento | Aceleracion frente a Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,23x–1,33x* |
| Theta-1B | 47,7% | 55,1% | 1,23x |
| Theta-3B | 55,0% | 65,3% | 1,46x |

*La tabla de la model card asigna 1,33x a Theta-200M, 1,23x a Theta-1B y 1,46x a Theta-3B.

Desglose por red para Theta-1B: ResNet-18 CIFAR-10 (no vista) 82,0% → 82,7% frente a 86,3% original; ResNet-18 CIFAR-100 (no vista) 58,2% → 65,9% frente a 69,6%; ViT-S CIFAR-10 (no vista) 64,1% → 74,7% frente a 85,1%; ResNet-18 ImageNet 45,8% → 54,1% frente a 69,7%.

## Requisitos de hardware

- Inferencia con `bfp8-packed`: 1,11 GB de pesos, mas las capas no cuantizadas (AdaLN, E/S, muestreador y tabla LAPE) que elevan el total del repo a 3,5 GB. Prevision razonable de 4-6 GB de VRAM en funcion de la longitud de secuencia y el desempacado a bf16.
- Inferencia con `bfp4-packed`: 0,66 GB de pesos empaquetados, apto para GPU de 4 GB si se usan las capas auxiliares con cuidado.
- GPU recomendadas: cualquier GPU moderna con soporte de bf16 (RTX 4090, A100, H100) funciona para verificar y desempacar; la ejecucion nativa optimizada apunta a aceleradores Tenstorrent Tensix (Blackhole/Wormhole).
- En consumer GPU cabe sin problema: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090 24 GB.
- Opciones de despliegue: toolkit `tensix-bfp-gptq` para verificar y desempacar mediante `python -m tensix_bfp.packed`, con salida en formato safetensors desempacado; la model card no documenta servidores de inferencia (vLLM, TGI, llama.cpp u Ollama).
- Latencia y throughput estimados: no disponibles; solo se publica la paridad en CPU y no mediciones de velocidad en hardware Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reconstruccion top-1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Theta-1B (base) | 1B | No disponible | 47,7% (55,1% con refinamiento) | MIT | Hugging Face |
| theta-1b-Tenstorrent-Tensix (esta ficha) | 1B cuantizado | No disponible | Paridad PCC 0,999972 (bfp8) / 0,993502 (bfp4) | MIT | Hugging Face |
| Theta-200M | 200M | No disponible | 37,9% (44,6%) | No disponible en esta ficha | Hugging Face |
| Theta-3B | 3B | No disponible | 55,0% (65,3%) | No disponible en esta ficha | Hugging Face |

No se conocen modelos comparables de terceros para cuantizacion nativa en Tenstorrent Tensix en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni realiza razonamiento general; cualquier evaluacion debe hacerse sobre tareas de reconstruccion y optimizacion de pesos.
- La reconstruccion es imperfecta: incluso con Theta-1B sin cuantizar, la precision media top-1 tras decodificar es 47,7% frente al 77,7% de las redes originales; el refinamiento de 10 pasos la sube a 55,1%.
- La variante bfp4 pierde precision de forma notable: rel-L2 medio 0,11337 y PCC minimo 0,988767, frente a 0,00741 y 0,999932 en bfp8.
- Las capas AdaLN, proyecciones de E/S, capas del muestreador y la tabla LAPE no estan cuantizadas, por lo que el tamano total del repo (3,5 GB) supera ampliamente los 1,11 GB o 0,66 GB de los pesos empaquetados.
- Requiere el toolkit `tensix-bfp-gptq` para verificar y desempacar; la ejecucion nativa esta ligada al formato de tiles de Tenstorrent, no a safetensors estandar.
- La model card incluye las etiquetas think en el bloque de titulo del documento, pero no se describe ningun modo de razonamiento asociado.
- El proyecto es una iniciativa comunitaria independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los benchmarks publicados corresponden al modelo base en CPU; no hay mediciones de rendimiento en hardware Tensix.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero conviene revisar `NOTICE` para la revision de origen y las modificaciones de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/theta-1b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/weightspacelabs/theta-1b
- Toolkit de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/theta-1b-tenstorrent-tensix/
- Blog de Theta: https://weightspacelabs.ai/theta/
- Paper de Theta: https://arxiv.org/abs/2612.25075
- Codigo de Theta: https://github.com/weightspacelabs/theta
- Notebook de inicio rapido: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Theta-200M: https://huggingface.co/weightspacelabs/theta-200M
- Theta-3B: https://huggingface.co/weightspacelabs/theta-3B
