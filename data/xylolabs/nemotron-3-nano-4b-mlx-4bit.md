# Xylolabs/Nemotron-3-Nano-4B-MLX-4bit

## Resumen

Nemotron-3-Nano-4B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs. La cuantizacion se ha realizado con OBS/GPTQ y esta pensada para su ejecucion en Apple Silicon mediante la libreria mlx-lm de ml-explore, lo que permite desplegar un modelo de 4.000 millones de parametros en equipos con memoria unificada de gama alta.

El modelo base pertenece a la familia Nemotron 3 Nano de NVIDIA y utiliza la arquitectura nemotron_h (transformer hibrido), con un checkpoint BF16 de referencia. Esta version 4-bit reduce el peso en disco a unos 2,24 GB, lo que facilita la inferencia local en portatiles Mac y estaciones de trabajo Apple sin GPU dedicada.

Su relevancia actual radica en que ofrece una alternativa cuantizada y verificada (con metricas de divergencia KL frente al BF16 original) para desarrolladores que quieren ejecutar modelos conversacionales de NVIDIA en el ecosistema MLX, un entorno donde la oferta de checkpoints cuantizados de calidad sigue siendo limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer hibrido, segun el tag del modelo) |
| Parametros totales | 4.000 millones (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (OBS/GPTQ en formato MLX); existen variantes 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (codigo de configuracion y modelado bajo Apache-2.0) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura nemotron_h, una variante hibrida de transformer que combina capas de atencion con mecanismos recurrentes o de estado, segun la nomenclatura del checkpoint. El autor de la cuantizacion no detalla la configuracion interna de capas, numero de cabezas ni dimensiones de atencion, por lo que estos datos no estan disponibles en la informacion proporcionada.

El proceso de cuantizacion aplica OBS/GPTQ para obtener pesos de 4 bits a partir del checkpoint BF16 de NVIDIA (commit dfaf35de). El autor publica metricas de fidelidad frente al BF16: divergencia KL de 0,019778 en WikiText-2 con un 92,65 % de coincidencia top-1, KL de 0,020367 en el conjunto de chat con 93,30 % top-1, y KL de 0,018886 en held-out con 92,78 % top-1. Una prueba de respuesta ("Answer check") supera 7 de 7. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion (RLHF, DPO) del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (idiomas no confirmados).
- Inferencia local en Apple Silicon mediante mlx-lm (`mlx_lm.generate`).
- Compatible con el pipeline text-generation de Hugging Face.
- Uso como base para agentes de programacion, segun el prompt de inicio rapido incluido en la model card.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Ejecucion local en Mac con mlx-lm: el modelo se carga con `mlx_lm.generate` y permite generar texto sin conexion en equipos Apple Silicon con memoria unificada suficiente para 2,24 GB de pesos.
- Prototipado de asistentes conversacionales en portatil: gracias a su tamano reducido, un desarrollador puede iterar sobre prompts y flujos conversacionales en un MacBook sin depender de servicios en la nube.
- Integracion en agentes de programacion: la model card incluye un prompt pensado para que un agente de codigo ejecute el modelo en mlx-lm, lo que facilita su inclusion en flujos de trabajo automatizados sobre macOS.
- Evaluacion comparativa de cuantizaciones: al publicarse junto a variantes 6-bit y 8-bit con metricas KL, sirve para medir el impacto de la cuantizacion en calidad antes de elegir un checkpoint para produccion.
- Inferencia en entornos con restricciones de memoria: el peso de 2,24 GB permite desplegar el modelo en dispositivos donde un BF16 de 4B no cabria comodamente.
- Investigacion en eficiencia de inferencia: los datos de KL y coincidencia top-1 frente a BF16 permiten estudiar el compromiso entre tamano y fidelidad en cuantizaciones MLX con GPTQ.

## Benchmarks y rendimiento

| Metrica | Xylolabs MLX 4-bit (2,24 GB) | Xylolabs MLX 6-bit (3,23 GB) | Xylolabs MLX 8-bit (4,22 GB) |
|---|---:|---:|---:|
| WikiText-2 KL | 0,019778 | 0,001836 | 0,000684 |
| WikiText-2 top-1 | 92,65 % | 97,63 % | 98,51 % |
| Chat KL | 0,020367 | 0,001770 | 0,000598 |
| Chat top-1 | 93,30 % | 98,28 % | 99,02 % |
| Held-out KL | 0,018886 | 0,001746 | 0,000621 |
| Held-out top-1 | 92,78 % | 97,82 % | 98,77 % |
| Answer check | 7/7 | 7/7 | 7/7 |

Todas las metricas se miden frente al checkpoint BF16 de referencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 2,24 GB solo para los pesos en 4-bit; con overhead de inferencia se recomienda reservar entre 3 y 4 GB.
- GPU recomendadas: chips Apple Silicon (series M) por el requisito de MLX; no aplica para CUDA sin conversion previa.
- Compatibilidad con GPU de consumo: cabe en Mac con memoria unificada de 8 GB o superior, aunque el margen operativo es mayor con 16 GB.
- Opciones de despliegue: mlx-lm (unica libreria declarada en la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B-MLX-4bit | 4B (no verificado) | no disponible | MLX 4-bit | NVIDIA Nemotron Open Model License | HF (274 descargas) |
| Xylolabs Nemotron-3-Nano-4B-MLX-6bit | 4B (no verificado) | no disponible | MLX 6-bit | NVIDIA Nemotron Open Model License | HF |
| Xylolabs Nemotron-3-Nano-4B-MLX-8bit | 4B (no verificado) | no disponible | MLX 8-bit | NVIDIA Nemotron Open Model License | HF |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | BF16 | NVIDIA Nemotron Open Model License | HF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- Al ser una cuantizacion a 4 bits, la fidelidad frente al BF16 disminuye: la coincidencia top-1 baja al 92,65 % en WikiText-2 y la divergencia KL es aproximadamente 29 veces mayor que en la variante de 8 bits.
- No se documentan sesgos conocidos ni riesgos especificos de alucinacion del modelo base.
- La longitud de contexto y los idiomas soportados no estan disponibles; no se deben asumir capacidades multilingues ni ventanas largas.
- La licencia NVIDIA Nemotron Open Model License impone condiciones adicionales para uso comercial; es obligatorio revisar el texto completo antes de desplegar en produccion.
- El modelo esta atado al ecosistema MLX; para desplegarlo en CUDA o en servidores Linux con GPU habria que reconvertir los pesos.
- Las etiquetas de configuracion de MLX pueden fijar contextos por defecto inferiores a los del checkpoint original; conviene verificarlo antes de usarlo en tareas que requieran contexto extenso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-4bit/
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks extensos del autor: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit/blob/main/BENCHMARKS.md
