# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF es la version cuantizada en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 de NVIDIA, publicada por Xylolabs. Se trata de un modelo de lenguaje de 4.116.202.816 parametros (aproximadamente 4B) con una arquitectura poco habitual: un modelo híbrido "looped" basado en Gated Delta Product (GDP) y atencion, en el que un bloque compartido de 24 capas se aplica entre una y cuatro veces por token. Esta recurrencia elástica permite intercambiar velocidad por precision en inferencia sin cambiar de fichero de pesos.

El modelo esta orientado a razonamiento de proposito general con una huella pequena, soporta contextos de hasta 256K tokens y esta entrenado unicamente en ingles. La version GGUF esta pensada para llama.cpp y emplea cuantizacion con imatrix, ofreciendo desde Q8_0 (4,39 GB) hasta IQ3_XXS (1,83 GB), lo que permite ejecutarlo en GPU de consumo e incluso en equipos con poca memoria.

Su relevancia actual radica en dos factores: por un lado, valida una arquitectura alternativa a los transformers densos y MoE que reduce el coste de memoria manteniendo capacidad de razonamiento; por otro, la cuantizacion GGUF bien documentada (con metricas de divergencia KL frente al BF16) facilita su despliegue local. No obstante, requiere compilar una rama especifica de llama.cpp, ya que ninguna release oficial lo soporta todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid Gated Delta Product (GDP) + atencion, con bloque compartido de 24 capas aplicado de 1 a 4 veces por token |
| Parametros totales | 4.116.202.816 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE; el bloque compartido se reutiliza en bucle) |
| Longitud de contexto | Hasta 256K tokens (la configuracion de ejemplo del servidor usa 32.768) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS (imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (modelo base en BF16: safetensors) |

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura hibrida que combina Gated Delta Product (GDP) con atencion y un mecanismo de "Elastic Latent Recurrence": un bloque compartido de 24 capas se ejecuta entre una y cuatro veces por token. El numero de bucles se controla en tiempo de inferencia mediante el parametro `dory2.num_loops` (valores 1 a 4; por defecto 4, aunque NVIDIA recomienda empezar con 2). Esto convierte el modelo en una especie de "modelo de profundidad variable": mas bucles implican mas computo y, segun las metricas publicadas, menor divergencia respecto al BF16 en el mismo numero de bucles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card original de NVIDIA tiene marcadores TODO en las fechas de corte de los datos. La cuantizacion se ha realizado con imatrix (importancia matricial) para minimizar la perdida de calidad en bits bajos, y se publican metricas de divergencia KL y acuerdo top-1 frente al modelo BF16 medidos sobre WikiText-2, chat, coreano y codigo en una NVIDIA H200.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento activable (`--reasoning on`).
- Razonamiento de proposito general con huella de memoria reducida, segun la model card ("General-purpose reasoning on a small footprint").
- Profundidad de computo ajustable en inferencia (1 a 4 bucles) para equilibrar latencia y precision.
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidad de codigo: la evaluacion de cuantizacion incluye texto de codigo entre los dominios medidos.
- Capacidad multilingue limitada: solo ingles declarado, aunque las metricas de KL incluyen texto en coreano como dominio de control.
- No se documenta soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Razonamiento local en equipos con GPU de consumo: con Q4_K_M (2,69 GB) el modelo cabe en GPUs de 8 GB o menos y permite ejecutar tareas de razonamiento sin depender de la nube, ajustando `num_loops` a 2 para reducir latencia.
- Asistente conversacional de contexto largo: los 256K tokens de ventana permiten mantener conversaciones multi-turno o analizar documentos extensos en ingles sin truncar el historial.
- Generacion y revision de codigo en local: el modelo se ha evaluado sobre texto de codigo y puede integrarse en editores o scripts de revision, aunque sin tool calling documentado.
- Despliegue en portatiles Apple Silicon: la model card incluye instrucciones de compilacion para Mac, lo que permite ejecutar el modelo cuantizado (IQ4_XS o Q3_K_M) en memoria unificada.
- Servidor OpenAI-compatible: `llama-server` expone el endpoint `/v1`, de modo que el modelo puede sustituir a una API remota en prototipos internos con `--jinja` y modo razonamiento.
- Evaluacion de arquitecturas looped: investigadores pueden comparar el efecto del numero de bucles (1, 2 o 4) sobre la calidad con un mismo fichero de pesos, algo util para estudiar recurrencia latente.
- Entornos con memoria muy limitada: las variantes IQ3_XXS (1,83 GB) e IQ3_M (2,05 GB) permiten ejecutar el modelo en equipos con 4 GB de VRAM o menos, a costa de mayor divergencia KL.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al BF16 (divergencia KL media sobre WikiText-2, chat, coreano y codigo; acuerdo top-1; y un test de 35 respuestas cortas a 2 bucles, donde BF16 acierta 35/35):

| Cuantizacion | Tamano | KL 1 bucle | KL 2 bucles | KL 4 bucles | Top-1 (2 bucles) | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,39 GB | 0,0012 | 0,0013 | 0,0013 | 98,38% | 35/35 |
| Q6_K | 3,39 GB | 0,0031 | 0,0031 | 0,0030 | 97,40% | 34/35 |
| Q5_K_M | 3,03 GB | 0,0063 | 0,0061 | 0,0058 | 96,61% | 35/35 |
| Q4_K_M | 2,69 GB | 0,0135 | 0,0126 | 0,0118 | 95,00% | 35/35 |
| IQ4_XS | 2,40 GB | 0,0248 | 0,0230 | 0,0221 | 93,07% | 35/35 |
| Q3_K_M | 2,29 GB | 0,0332 | 0,0315 | 0,0307 | 92,07% | 35/35 |
| IQ3_M | 2,05 GB | 0,0547 | 0,0511 | 0,0489 | 90,04% | 35/35 |
| IQ3_XXS | 1,83 GB | 0,1014 | 0,0946 | 0,0906 | 86,58% | 35/35 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,83 GB (IQ3_XXS) y 4,39 GB (Q8_0) solo para los pesos; hay que sumar la cache KV, que con contexto de 32K y arquitectura hibrida GDP puede ser considerable.
- GPU recomendadas: NVIDIA H200 es la plataforma usada para medir la divergencia KL; cualquier GPU con CUDA y al menos 4-6 GB de VRAM puede ejecutar las cuantizaciones bajas.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB (RTX 3060, RTX 4060, RTX 4070) con Q4_K_M o inferiores; Q8_0 requiere unos 6 GB o mas.
- Opciones de despliegue: llama.cpp exclusivamente por ahora. Ninguna release oficial lo soporta; hay que compilar la rama `nemotron-academia` del fork de shan18 en el commit `c7a2009584dce855eb7dece379010e89f1ceb521` (PR 32766 abierto en ggml-org/llama.cpp). El servidor se lanza con `llama-server -hf Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF:Q4_K_M -c 32768 --jinja --reasoning on --override-kv dory2.num_loops=int:2`.
- Latencia y throughput estimados: no disponible. El coste computacional escala con el numero de bucles (1 a 4), por lo que 2 bucles es el punto de partida recomendado por NVIDIA.
- Compilacion en Mac: la model card remite a las instrucciones de la card de NVIDIA para Apple Silicon.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos frente a otros modelos en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de modelos de ~4B con contexto largo y enfoque de razonamiento, pero no hay cifras que permitan compararlo con alternativas concretas (por ejemplo, modelos de 3-4B densos o MoE). La comparativa de cuantizaciones dentro del propio modelo (tabla de benchmarks) es el unico dato cuantitativo disponible.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue declarado, aunque se han medido dominios en coreano para la evaluacion de cuantizacion.
- Requiere compilacion manual de llama.cpp: ninguna release oficial ejecuta el modelo todavia; el PR 32766 sigue abierto, lo que supone un riesgo para produccion.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de veracidad ni benchmarks de razonamiento.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M, IQ3_XXS) estan destinadas a entornos con memoria limitada y presentan divergencias KL notablemente mayores (hasta 0,1014 en IQ3_XXS a 1 bucle).
- El numero de bucles afecta a la calidad: los valores de KL y top-1 varian segun se usen 1, 2 o 4 bucles, y el valor por defecto (4) es mas lento que el recomendado (2).
- Licencia OpenMDW-1.1: es una licencia de pesos abiertos con terminos propios; conviene revisar el fichero LICENSE y NOTICE antes de uso comercial.
- Sin soporte documentado de tool calling, function calling ni vision, lo que limita su uso en pipelines de agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento real.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW-1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Fork de llama.cpp con soporte (rama nemotron-academia): https://github.com/shan18/llama.cpp
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/blob/main/accuracy-by-size.csv
- Paper referenciado (arXiv:2610.12582): https://arxiv.org/abs/2610.12582
