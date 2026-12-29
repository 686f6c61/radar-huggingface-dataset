# Xylolabs/Nemotron-3-Nano-4B-MLX-3bit

## Resumen

Nemotron-3-Nano-4B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs para su ejecucion en Apple Silicon mediante mlx-lm. Concretamente, se trata de una compresion por GPTQ publicada bajo la licencia NVIDIA Nemotron Open Model License, con pesos en safetensors y un tamano de repositorio de 1,8 GB, lo que reduce drásticamente la huella de memoria frente al modelo base BF16.

El modelo base es un SLM entrenado desde cero por NVIDIA como modelo unificado para tareas de razonamiento y no razonamiento. Se comprimio desde NVIDIA-Nemotron-Nano-9B-v2 mediante los datos del paper Nemotron Elastic, y emplea una arquitectura hibrida nemotron_h compuesta principalmente por capas Mamba-2 y MLP con solo cuatro capas de atencion. El corte de datos de preentrenamiento es septiembre de 2024.

Su relevancia radica en que ofrece el comportamiento de Nemotron-3-Nano en un paquete de 1,741 GB con un acuerdo top-1 del 83,89 % en WikiText-2 frente a la referencia BF16, lo que lo hace atractivo para entornos con memoria restringida en hardware Apple. La cuantizacion sacrifica precision (KL de 0,092511 en WikiText-2) a cambio de un ahorro de memoria frente a las variantes de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida nemotron_h (Mamba-2 + MLP + 4 capas Attention) |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (OBS/GPTQ, MLX) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (MLX, cuantizacion 3-bit) |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 es un lenguaje de pequeno tamano entrenado desde cero por NVIDIA, disenado como modelo unificado para tareas de razonamiento y no razonamiento. Genera, por defecto, un rastro de razonamiento antes de la respuesta final, controlable mediante el prompt de sistema; desactivarlo reduce ligeramente la precision en tareas dificiles. Fue comprimido desde NVIDIA-Nemotron-Nano-9B-v2 mediante el framework Nemotron Elastic (arXiv:2511.16664).

La arquitectura nemotron_h combina principalmente capas Mamba-2 y MLP con solo cuatro capas de atencion (segun el informe tecnico Nemotron-H, arXiv:2504.03624). Los datos de preentrenamiento tienen fecha de corte en septiembre de 2024. Esta ficha corresponde a la conversion a MLX y cuantizacion 3-bit realizada por Xylolabs sobre el checkpoint BF16 (revision dfaf35de3e30), aplicando OBS/GPTQ.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, etiqueta conversational).
- Razonamiento controlable mediante prompt de sistema, con o sin rastro de razonamiento.
- Codigo y matematicas: no disponible detalle explicito en la informacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Despliegue local en Apple Silicon: el formato MLX 3-bit (1,741 GB) permite ejecutar el modelo en portatiles y equipos Mac con memoria limitada mediante mlx-lm, sin depender de GPU dedicada.
- Prototipado rapido de asistentes conversacionales: el pipeline text-generation con etiqueta conversational sirve para construir chatbots basicos en local con `mlx_lm.generate`.
- Evaluacion comparativa de cuantizaciones: con los datos KL y top-1 por cuantizacion (3, 4, 6 y 8 bits) se puede medir la perdida de calidad al reducir memoria en un caso concreto.
- Pipelines de generacion en memoria restringida: el ahorro de 1,741 GB frente a BF16 lo hace adecuado para entornos donde el modelo base no cabe.
- Investigacion sobre architectures hibridas Mamba-2/Attention: al incluir `configuration_nemotron_h.py` y `modeling_nemotron_h.py`, facilita estudiar o adaptar el modelo.
- Integracion en flujos con agentes de codigo: la model card incluye un prompt de arranque rapido para codificadores agenticos que ejecutan el modelo en mlx-lm.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al checkpoint BF16 de referencia en mlx-lm (WikiText-2 80x512, chat 37x512 y held-out 40x512). Son metricas de cuantizacion (KL divergence y acuerdo top-1), no benchmarks de capacidades tipo MMLU o HumanEval.

| Formato | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,741 | 0,092511 | 83,89 % | 0,102855 | 85,31 % | 0,092186 | 84,03 % |
| Xylolabs MLX 4-bit | 2,237 | 0,020118 | 91,87 % | 0,021866 | 92,60 % | 0,019649 | 91,97 % |
| Xylolabs MLX 6-bit | 3,230 | 0,001872 | 97,41 % | 0,001837 | 97,96 % | 0,001803 | 97,65 % |
| Xylolabs MLX 8-bit | 4,223 | 0,000697 | 98,41 % | 0,000639 | 98,88 % | 0,000662 | 98,55 % |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/Memoria: el repositorio ocupa 1,8 GB y el archivo cuantizado mide 1,741 GB; la memoria de inferencia real no esta medida.
- Hardware objetivo: Apple Silicon con soporte MLX (libreria mlx y mlx-lm); no es un formato ejecutable en GPU NVIDIA.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible para NVIDIA; en Apple Silicon depende de la memoria unificada del equipo, que no se especifica.
- Opciones de despliegue: mlx-lm (`pip install -U mlx-lm` y `mlx_lm.generate`); vLLM, llama.cpp, Ollama y TGI no aplican a este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano (GB) | WikiText-2 top-1 | Licencia |
|---|---|---:|---:|---|
| Xylolabs Nemotron-3-Nano-4B MLX 3-bit | 3-bit | 1,741 | 83,89 % | NVIDIA Nemotron Open Model License |
| Xylolabs Nemotron-3-Nano-4B MLX 4-bit | 4-bit | 2,237 | 91,87 % | NVIDIA Nemotron Open Model License |
| Xylolabs Nemotron-3-Nano-4B MLX 6-bit | 6-bit | 3,230 | 97,41 % | NVIDIA Nemotron Open Model License |
| Xylolabs Nemotron-3-Nano-4B MLX 8-bit | 8-bit | 4,223 | 98,41 % | NVIDIA Nemotron Open Model License |

Frente al checkpoint BF16 de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, este formato reduce el tamano a 1,741 GB con un top-1 del 83,89 % en WikiText-2. No hay datos disponibles de comparacion con modelos de otros autores.

## Limitaciones y advertencias

- Perdida de calidad notable: la cuantizacion 3-bit alcanza un acuerdo top-1 del 83,89 % en WikiText-2 frente al 91,87 % del 4-bit y el 98,41 % del 8-bit; la model card la recomienda para uso con memoria limitada.
- La cuantizacion es especifica de MLX; no es portable directamente a ecosistemas CUDA.
- Sin datos de sesgos, idiomas, contexto o parametros verificados en la informacion disponible.
- Riesgo de alucinacion: no hay datos especificos en la model card; al ser un SLM de 4B y con cuantizacion agresiva, debe validarse en produccion.
- Licencia NVIDIA Nemotron Open Model License: es una licencia "other" con terminos propios; hay que revisar el acuerdo antes de uso comercial.
- Los componentes de codigo `configuration_nemotron_h.py` y `modeling_nemotron_h.py` estan bajo Apache-2.0, distinta de la licencia de los pesos.
- Corte de datos de preentrenamiento en septiembre de 2024: el modelo no conoce informacion posterior.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Run guide: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Nemotron Elastic (arXiv:2511.16664): https://arxiv.org/pdf/2511.16664
- Nemotron-H tech report (arXiv:2504.03624): https://arxiv.org/abs/2504.03624
- Referencias adicionales citadas en tags: arXiv:2512.20856, arXiv:2512.20848, arXiv:2412.02595
- Nemotron developer page: https://developer.nvidia.com/nemotron
- Pre-training datasets: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Post-training datasets: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Variantes del autor: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit, https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit, https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
