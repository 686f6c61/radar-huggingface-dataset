# Xylolabs/Nemotron-3-Nano-4B-MLX-6bit

## Resumen

Nemotron-3-Nano-4B-MLX-6bit es una version cuantizada a 6 bits del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs para su ejecucion con MLX en hardware de Apple. El modelo original pertenece a la familia Nemotron 3 de NVIDIA y tiene 4.000 millones de parametros de escala; esta variante conserva la arquitectura híbrida nemotron_h (el identificador de arquitectura que declara el repo y los modulos custom_code configuration_nemotron_h.py y modeling_nemotron_h.py) y pesa 3,23 GB en disco.

El principal atractivo de esta ficha es su metodo de cuantizacion OBS/GPTQ aplicado sobre MLX, que mantiene una divergencia KL muy baja frente a la referencia BF16: 0,001836 en WikiText-2 y 0,001746 en un conjunto held-out, con una coincidencia top-1 del 97,82 % en este ultimo. Eso lo situa como una opcion intermedia util entre la version MLX 4-bit (2,24 GB, top-1 del 92,78 %) y la 8-bit (4,22 GB, top-1 del 98,77 %).

Es relevante para desarrolladores que quieran desplegar el Nemotron 3 Nano en portatiles o equipos Apple Silicon con mlx-lm, ya que evita la perdida de fidelidad del formato 4-bit a cambio de solo 1 GB adicional, y mantiene la API de generacion estandar de la libreria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (modelo base NVIDIA Nemotron 3 Nano; transformer hibrido con modulos custom_code) |
| Parametros totales | nombre del modelo indica 4B (4.000 millones); recuento verificado no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (OBS/GPTQ) con MLX; el repositorio incluye tambien variantes 4-bit y 8-bit de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (codigo configuration/modeling bajo Apache-2.0) |
| Formato de pesos | MLX safetensors (cuantizacion MLX 6-bit); tamano de repo 3,2 GB (3,23 GB de pesos) |

## Arquitectura y entrenamiento

La arquitectura declarada es nemotron_h, con ficheros de configuracion y modelado propios (configuration_nemotron_h.py y modeling_nemotron_h.py) bajo licencia Apache-2.0. No se detalla en la informacion disponible la composicion interna del bloque (atencion estandar, atencion lineal, Mamba o hibrido) ni el numero de capas, cabezas o tokens de entrenamiento. El modelo base es nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (commit dfaf35de), y esta variante es una conversion y cuantizacion del mismo, no un reentrenamiento.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion: pesos cuantizados a 6 bits con OBS/GPTQ (compresion basada en informacion, de tipo Optimal Brain Surgeon con GPTQ) integrados en el formato MLX. El autor reporta metricas de fidelidad frente a la referencia BF16 (KL y top-1) en tres conjuntos (WikiText-2, chat y held-out), y los ficheros de conversion cuantizada estan disponibles en el repositorio junto con un BENCHMARKS.md con resultados comparativos frente a sus propias variantes.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline_tag text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: herencia del modelo base Nemotron 3 Nano; no hay benchmarks publicados en la informacion disponible que lo cuantifiquen.
- Soporte de tool calling / function calling: no disponible en la informacion suministrada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion suministrada.
- Capacidades multilingues: no clasificadas; el campo languages no esta informado en la model card.
- Capacidad especial de cuantizacion: inferencia nativa en MLX sobre Apple Silicon con OpenMP/GPU Metal via mlx-lm.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con mlx_lm.generate y responde en turnos de chat; su tamano de 3,23 GB permite mantenerlo cargado en portatiles Apple Silicon con 16 GB de memoria unificada.
- Prototipado rapido de aplicaciones de generacion de texto: el flujo pip install -U mlx-lm seguido de un comando de generacion permite iterar en minutos, util para validar prompts y formatos antes de pasar a versiones mayores.
- Evaluacion de la familia Nemotron 3 Nano sin GPU dedicada: investigadores pueden inspeccionar el comportamiento del base BF16 en su propia estacion Apple sin instalar CUDA ni entornos de pago.
- Pipelines de agentes en local con requisitos de privacidad: el modelo corre sin trafico a la nube en el equipo del usuario, util para pruebas de integraciones con datos sensibles (siempre sujeto a los terminos de la licencia NVIDIA).
- Comparativa de calidad de cuantizacion: desarrolladores que quieran elegir entre 4, 6 y 8 bits pueden usar las metricas KL/top-1 del BENCHMARKS.md para fijar el compromiso tamano/calidad.
- Inferencia de juguete o generacion de texto de bajo volumen en perifericos: 6 bits sin perdida significativa frente a BF16 (KL 0,0018 en WikiText-2) para tareas donde la memoria es la restriccion principal.
- Rellenado y resumen de documentos en lotes pequenos en Mac Studio: el modelo genera texto con la API de mlx-lm y puede integrarse en scripts de linea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se aportan metricas de fidelidad de la propia cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % |
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % |

Interpretacion: la variante 6-bit reduce la divergencia KL un orden de magnitud respecto a la 4-bit (0,001836 frente a 0,019778 en WikiText-2) y gana casi cinco puntos de top-1 (97,63 % frente a 92,65 %), a cambio de 0,99 GB adicionales. Frente a la 8-bit, la 6-bit se queda a 0,0009 de KL y 0,88 puntos de top-1 en WikiText-2, ahorrando 0,99 GB. Los resultados confirman que la 6-bit es un compromiso razonable, pero no sustituyen a una evaluacion de tareas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 3,2 GB (pesos 3,23 GB); con caché KV y overhead de MLX se puede asumir un rango del orden de 4-5 GB de memoria unificada para contextos cortos, dato estimado, no publicado por el autor.
- GPU recomendadas: MLX esta disenado para Apple Silicon (series M1, M2, M3, M4); no hay soporte CUDA en esta variante.
- Cabe en consumer GPU: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; 16 GB recomendado para contexto amplio y otras aplicaciones abiertas. En hardware NVIDIA esta variante no es directamente compatible (habria que recurrir a la version BF16 o a convertidores GGUF).
- Opciones de despliegue: mlx-lm (biblioteca oficial), y el Model Zoo de Xylolabs con su run guide; vLLM, llama.cpp, Ollama y TGI no estan soportados para este repo MLX segun la informacion disponible.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B-MLX-6bit | 4B (nombre) | no disponible | MLX 6-bit | NVIDIA Nemotron Open Model License | Hugging Face, 609 descargas |
| Xylolabs Nemotron-3-Nano-4B-MLX-4bit | 4B (nombre) | no disponible | MLX 4-bit | NVIDIA Nemotron Open Model License | Hugging Face |
| Xylolabs Nemotron-3-Nano-4B-MLX-8bit | 4B (nombre) | no disponible | MLX 8-bit | NVIDIA Nemotron Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B (nombre) | no disponible | BF16 | NVIDIA Nemotron Open Model License | Hugging Face (referencia) |

No se dispone de comparativas frente a otros modelos de la misma categoria (por ejemplo, otras familias de 4B en MLX) en la informacion suministrada. La comparativa interna entre las tres cuantizaciones de Xylolabs se detalla en la seccion de benchmarks.

## Limitaciones y advertencias

- Licencia: NVIDIA Nemotron Open Model License, no es una licencia permisiva tipo Apache-2.0 ni MIT. Hay que revisar condiciones y obligaciones de uso comercial antes de desplegar (el enlace esta en la model card). Los ficheros de codigo de la arquitectura si estan bajo Apache-2.0.
- Idiomas: el campo languages de la model card no esta informado; no hay confirmacion de cobertura multilingue ni de calidad en castellano.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Alucinacion: al ser una cuantizacion de un modelo de 4B de escala, la probabilidad de alucinacion y errores facticos es mayor que en modelos de mayor tamano; la informacion no incluye evaluaciones de seguridad ni de verdad.
- Sesgos: no se reportan analisis de sesgos del modelo base ni de la version cuantizada.
- Dependencia de plataforma: los pesos MLX solo se ejecutan en Apple Silicon; no son portables directamente a CUDA ni a GGUF sin conversion adicional.
- Sin benchmark de tareas: no hay resultados de MMLU, HumanEval, GSM8K ni tool calling, por lo que el rendimiento en tareas downstream no esta verificado en esta informacion.
- Versionado de cuantizacion: las metricas de referencia se miden frente a BF16 y dependen de la version del modelo base (commit dfaf35de); conviene fijar esa revision al integrar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4-bit de Xylolabs: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 8-bit de Xylolabs: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- BENCHMARKS.md y graficas del repo: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit/blob/main/BENCHMARKS.md
- Run guide del Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio del pipeline de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
