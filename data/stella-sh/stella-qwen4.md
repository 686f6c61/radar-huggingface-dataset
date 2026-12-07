# stella-sh/stella-qwen4

## Resumen

stella-qwen4 es un conjunto de pesos pre-empaquetados del modelo Qwen/Qwen4-35B-A3B-FP8, distribuidos por stella-sh para su uso exclusivo con el motor de inferencia nativo stella-qwen4, desarrollado por Stella (FROMYOU, LLC). Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales y 3.000 millones de parametros activos, del que se derivan varias versiones cuantizadas orientadas a entornos con poca VRAM, desde tarjetas de 16 GB hasta Macs de 8 GB.

El problema que resuelve este repositorio no es el entrenamiento de un nuevo modelo, sino la distribucion de pesos comprimidos con un formato propietario (`.stella`) que no es compatible con GGUF ni safetensors. Los packs emplean tecnicas como LUT3 con calibracion GPTQ, cuantizacion vectorial (VQ2P5) y mezclas de expertos para reducir el peso a entre 3,058 y 3,455 bits por peso (bpw) en el ambito GSQ, permitiendo mantener todos los expertos residentes en memoria o transmitirlos desde NVMe.

La relevancia actual reside en la compresion agresiva con preservacion de calidad: el pack `lut3_gptq` recupera el 97,7% del rendimiento en AIME25 y GPQA-Diamond respecto al modelo base, con una divergencia KL (teacher-forced) de 0,175 frente al FP8 oficial (0,078). El repositorio ocupa 65 GB y se publica bajo licencia Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LUT3 + GPTQ (3,455 bpw), LUT3 + VQ2P5 + cabeza de salida 4-bit (3,240 bpw), VQ mixto + GPTQ (3,058 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.stella` (propietario del motor stella-qwen4; no es GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura MoE que activa 3.000 millones de parametros de un total de 35.000 millones por token. El checkpoint de referencia del que parten estos packs es la version oficial en FP8 (Qwen/Qwen4-35B-A3B-FP8). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card del repositorio stella-sh se centra exclusivamente en el empaquetado y no documenta el entrenamiento del modelo base.

La innovacion tecnica de este repositorio es el proceso de cuantizacion y empaquetado. Los packs se construyen con herramientas como `tools/pack_stella.py` y `tools/splice_pack.py`. El pack `lut3_gptq` emplea tablas de consulta (LUT3) calibradas con GPTQ para los expertos y mantiene las capas densas en FP8. El pack `t325` combina LUT3 con 14 capas interiores en VQ2P5 y una cabeza de salida de 4 bits. El pack `mixed_vq_gptq` usa expertos con cuantizacion vectorial mixta calibrada con GPTQ. Los sidecars incluyen una tabla de n-gramas FP8 sin perdida (`ple_host.bin`) y los embeddings de tokens (`embed_host.bin`), necesarios en todos los packs.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation, orientado a conversacion multi-turno mediante el modo `--chat` del motor.
- Razonamiento y matematicas: los benchmarks reportados (AIME25, GPQA-Diamond) indican capacidad de razonamiento matematico y cientifico, heredada del modelo base Qwen4-35B-A3B.
- Eficiencia en memoria: los packs permiten ejecutar el modelo con expertos en RAM o transmitidos desde NVMe, con un minimo de 4,5-5,5 GB de VRAM en el pack `mixed_vq_gptq`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs de gama consumer con poca VRAM: el pack `mixed_vq_gptq` permite ejecutar un modelo MoE de 35B con solo 4,5-5,5 GB de VRAM, transmitiendo los expertos desde NVMe. Es adecuado para estaciones de trabajo con RTX 3060/4060 o similares que no pueden alojar el modelo completo en memoria.
- Inferencia en Apple Silicon de gama baja: el modo de 8 GB del pack `mixed_vq_gptq` esta pensado para Macs con 8 GB de memoria unificada, lo que habilita probar un modelo de 35B en portatiles de entrada.
- Equipos con 16 GB de VRAM: el pack `lut3_gptq` mantiene todos los expertos residentes en aproximadamente 15 GiB, adecuado para tarjetas de 16 GB y Macs de 24 GB, con la mejor recuperacion de calidad de los tres packs (97,7% en AIME25 + GPQA-Diamond).
- Prototipado de asistentes conversacionales: el modo `--chat` del motor permite conversaciones multi-turno con prompts largos; el tiempo hasta el primer token con prompt de 4K es de 1,86 s en RTX 5090 con el pack `mixed_vq_gptq`.
- Evaluacion de modelos de razonamiento en hardware limitado: dado que los benchmarks reportados incluyen AIME25 y GPQA-Diamond, el modelo sirve para experimentar con tareas de razonamiento matematico y cientifico sin necesidad de GPUs de datacenter.
- Investigacion sobre cuantizacion extrema: los packs y los informes (`plan.json`, `splice_report.json`) documentan el proceso de ensamblado, lo que permite reproducir y comparar estrategias de compresion (LUT3, VQ2P5, GPTQ) sobre un mismo modelo base.
- Despliegue en entornos Windows y Linux: el motor stella-qwen4 soporta ambas plataformas en GPUs NVIDIA RTX 30/40/50, lo que facilita su uso en equipos de desarrollo no basados en Linux.

## Benchmarks y rendimiento

| Metrica | lut3_gptq | Base (FP8 oficial) | mixed_vq_gptq |
|---|---|---|---|
| AIME25 | 92,0 | 95,33 | no disponible |
| GPQA-Diamond | 87,9 | 88,72 | no disponible |
| Recuperacion combinada (AIME25 + GPQA-Diamond) | 97,7% | 100% | no disponible |
| KL teacher-forced vs BF16 (169K tokens) | 0,175 | 0,078 | 0,205 |

| Metrica de inferencia | Valor |
|---|---|
| Throughput en RTX 5090 (400 W, NVMe 13,7 GB/s, proceso en frio, pack mixed_vq_gptq) | 38-62 tok/s |
| Tiempo hasta el primer token con prompt de 4K en RTX 5090 | 1,86 s |
| Throughput en MacBook Air M4 (24 GB) en modo 8 GB | 6,0-7,9 tok/s |
| Tiempo hasta el primer token con prompt de 4K en MacBook Air M4 | 29,6 s |

El pack `t325` no tiene resultados de tareas publicados; frente al tier FP8 sin perdida, cuesta +0,009 de KL sobre `lut3_gptq` con el mismo top-1. La model card senala que, con un tamano similar, el IQ3_XXS de GSQ-RCO publica una recuperacion mayor (99,2%), por lo que la calidad por bit sigue siendo un aspecto abierto.

## Requisitos de hardware

- VRAM estimada: 4,5-5,5 GB con el pack `mixed_vq_gptq` (expertos en RAM o transmitidos desde NVMe); aproximadamente 14 GiB con el pack `t325`; aproximadamente 15 GiB con el pack `lut3_gptq`.
- GPUs recomendadas: NVIDIA RTX 30/40/50 (el motor soporta Linux y Windows). Los datos medidos corresponden a una RTX 5090 a 400 W.
- Cabe en GPU consumer: si. El pack `mixed_vq_gptq` esta disenado para tarjetas de 4,5-5,5 GB de VRAM; `t325` para tarjetas de unos 14 GiB; `lut3_gptq` para tarjetas de 16 GB. En Apple Silicon, `lut3_gptq` esta pensado para Macs de 24 GB y `mixed_vq_gptq` para el modo de 8 GB.
- Opciones de despliegue: exclusivamente el motor stella-qwen4 (no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.stella` es propietario). El motor se invoca con `--storage-mode ssd`, `--direct-io` y `--expert-cache-mb` para gestionar la cache de expertos.
- Almacenamiento: se recomienda NVMe; los datos de throughput en RTX 5090 se midieron con NVMe a 13,7 GB/s.
- Latencia y throughput: 38-62 tok/s en RTX 5090 con `mixed_vq_gptq`; 6,0-7,9 tok/s en MacBook Air M4 en modo 8 GB. Tiempo hasta el primer token con prompt de 4K: 1,86 s en RTX 5090 y 29,6 s en MacBook Air M4.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| stella-qwen4 (packs) | 35B / 3B | no disponible | Apache-2.0 | `.stella` (propietario) | Hugging Face, motor stella-qwen4 |
| Qwen4-35B-A3B-FP8 (base) | 35B / 3B | no disponible | Apache-2.0 | FP8 (safetensors) | Hugging Face, motores estandar |
| GSQ-RCO IQ3_XXS (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card compara la recuperacion de calidad por bit con el cuantizado IQ3_XXS de GSQ-RCO (99,2% de recuperacion frente al 97,7% de `lut3_gptq`), aunque no se detallan sus especificaciones completas. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos solo funcionan en el motor stella-qwen4; no son compatibles con GGUF, safetensors, vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue a una herramienta concreta.
- Perdida de calidad por cuantizacion: el pack `lut3_gptq` recupera el 97,7% del rendimiento en las tareas medidas, y `mixed_vq_gptq` presenta una KL de 0,205 frente al FP8 oficial, mas del doble que `lut3_gptq`. El pack `t325` no tiene resultados de tareas publicados.
- Dependencia de almacenamiento: los packs de menor VRAM requieren transmitir expertos desde NVMe, por lo que el rendimiento depende de la velocidad del disco (medido con 13,7 GB/s); discos mas lentos degradaran el throughput y el tiempo hasta el primer token.
- Latencia alta en hardware de gama baja: en MacBook Air M4 en modo 8 GB, el tiempo hasta el primer token con prompt de 4K es de 29,6 s, lo que puede ser inadecuado para aplicaciones interactivas.
- Idiomas soportados no documentados: la model card no especifica la cobertura linguistica, por lo que no se puede garantizar un rendimiento multilingue sin evaluacion previa.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al ser una cuantizacion de un modelo base, hereda los sesgos y riesgos del mismo, que no estan documentados en este repositorio.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B-FP8, ya que la model card no detalla obligaciones adicionales.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta, y creado en diciembre de 2026; se trata de una publicacion muy reciente sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stella-sh/stella-qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor de inferencia stella-qwen4: https://github.com/stella-sh/stella-qwen4
