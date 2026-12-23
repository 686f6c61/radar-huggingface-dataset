# Xylolabs/Qwen3-4B-GGUF

## Resumen

Xylolabs/Qwen3-4B-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-4B, desarrollado por Xylolabs. Se trata de una conversión de los pesos originales en BF16 a cuantizaciones de precisión reducida optimizadas para llama.cpp, lo que permite ejecutar un modelo de 4.022 millones de parámetros en GPUs de consumo y en Apple Silicon, tanto en CUDA como en Metal o CPU.

El modelo base Qwen3-4B pertenece a la familia Qwen3 y resuelve el problema de desplegar un LLM de tamaño medio con buen equilibrio entre calidad y requisitos de memoria. La aportación de este repositorio es la calibración de las cuantizaciones: incluye ficheros `imatrix` (sidecars) y cuantizaciones reconstruidas con OBS/GPTQ por bloques y, en el caso de IQ3_XXS, con una implementación propia de GSQ (Gumbel-softmax code search) del IST Austria, con escala de salida calibrada.

Es relevante ahora porque ofrece métricas de degradación cuantitativa (KL frente a los pesos BF16 de referencia y acuerdo top-1) para cada cuantización, lo que permite elegir el compromiso tamaño/calidad con datos concretos en lugar de estimaciones. El repositorio ocupa 28,6 GB y acumula 12.680 descargas, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | hasta 32K segun la model card (ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_XXS |
| Idiomas soportados | en, ko (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el proceso de entrenamiento del modelo base; remite a la model card original de Qwen/Qwen3-4B para el informe técnico y la cita. Lo que sí documenta es el proceso de cuantización: los pesos de referencia eran BF16 y se convirtieron a GGUF con distintas precisiones, generando sidecars `Qwen3-4B-2m.imatrix` y `Qwen3-4B-imat.imatrix` de 7,75 MB cada uno para la calibración con importance matrix.

Como innovaciones técnicas del proceso de cuantización, la model card indica que Q5_K_M e IQ4_XS se reconstruyeron el 2026-12-06 con OBS/GPTQ por bloques, que Q4_K_S y Q4_K_M se reemplazaron el 2026-12-08 (eliminando el fichero IQ4_XS-imat anterior) y que IQ3_XXS se optimizó con una implementación propia de GSQ (Gumbel-softmax code search) del IST Austria, con la escala de salida calibrada. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional, con etiquetas think propias de la familia Qwen3 (la model card no las detalla, pero el modelo base las soporta).
- Ejecución en llama.cpp mediante `llama-cli` y `llama-server`, con soporte de plantilla Jinja (`--jinja`).
- Compatible con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidades multilingües limitadas a los idiomas declarados: inglés y coreano.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni razonamiento multi-paso específicas de esta cuantización.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 8 GB o superior: usando Q8_0 (4,280 GB) se puede servir el modelo con hasta 32K de contexto en una RTX 3060/4060 de 8 GB o en un Mac con Apple Silicon, según indica la model card.
- Servidor de inferencia ligero con `llama-server`: el repositorio es compatible con endpoints y con las flags de llama.cpp (`-ngl 99`, `-c 8192`), lo que permite exponer una API HTTP para prototipos y demos internas sin infraestructura de GPU dedicada.
- Aplicaciones en CPU: las cuantizaciones IQ4_XS (2,271 GB) e IQ3_XXS (1,670 GB) permiten ejecutar el modelo en equipos sin GPU, útiles para entornos de desarrollo, portátiles o contenedores con memoria limitada.
- Evaluación de compromiso calidad/memoria: las tablas de KL y top-1 frente a BF16 permiten seleccionar la cuantización adecuada para un presupuesto de VRAM concreto (por ejemplo, Q4_K_M con 93,319 % de top-1 en WikiText-2 y 2,493 GB).
- Integración en pipelines de generación de texto en inglés y coreano: el modelo declara soporte para ambos idiomas, adecuado para asistentes conversacionales o resúmenes en esos idiomas.
- Fine-tuning o experimentación con llama.cpp: al estar en GGUF y ser Apache 2.0, se puede usar como base para pruebas de cuantización, benchmarking de llama.cpp o comparativas de precisión entre cuantizaciones.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a los pesos BF16 de referencia (KL divergence y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 4,280 GB | 0,001566 | 98,407 % | 0,001625 | 98,147 % |
| Xylolabs Q6_K | 3,306 GB | 0,006034 | 96,887 % | 0,006976 | 96,676 % |
| Xylolabs Q5_K_M | 2,890 GB | 0,011236 | 95,456 % | 0,010252 | 95,980 % |
| Xylolabs Q4_K_M | 2,493 GB | 0,028130 | 93,319 % | 0,021732 | 93,912 % |
| Xylolabs Q4_K_S | 2,383 GB | 0,035409 | 92,495 % | 0,028137 | 93,284 % |
| Xylolabs IQ4_XS | 2,271 GB | 0,048621 | 91,529 % | 0,037710 | 92,441 % |
| Xylolabs IQ3_XXS | 1,670 GB | 0,198634 | 82,760 % | 0,183483 | 82,931 % |

Métricas adicionales en dominio de chat:

| Cuantizacion | Tamano | Chat KL | Chat top-1 |
|---|---:|---:|---:|
| Xylolabs Q8_0 | 4,280 GB | 0,001453 | 98,686 % |
| Xylolabs Q6_K | 3,306 GB | 0,006422 | 97,627 % |
| Xylolabs Q4_K_M | 2,493 GB | 0,028130 | 93,319 % |
| Xylolabs Q4_K_S | 2,383 GB | 0,035409 | 92,495 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,670 GB (IQ3_XXS) y 4,280 GB (Q8_0) solo de pesos; hay que sumar el overhead de contexto (KV cache) según la longitud de contexto elegida.
- GPU recomendadas: la model card indica que cabe en GPUs de 8 GB o más y en Apple Silicon Macs con hasta 32K de contexto usando Q8_0 (4,3 GB). No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060/4060 de 8 GB) con cuantizaciones Q8_0 o inferiores; con cuantizaciones de 2-3 GB también en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) en CUDA, Metal o CPU; requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es Qwen/Qwen3-4B (4.022 millones de parámetros, Apache 2.0), y este repositorio ofrece cuantizaciones GGUF del mismo; no se han aportado métricas de otros repositorios GGUF alternativos para comparar.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; deben consultarse los de Qwen/Qwen3-4B.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad factual en la información disponible; el modelo base es un LLM de 4B, con las limitaciones habituales de ese tamaño.
- Idiomas: los metadatos declaran únicamente inglés y coreano; no hay soporte declarado de español.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero `LICENSE` incluido en el repositorio.
- Las cuantizaciones de baja precisión (especialmente IQ3_XXS) degradan notablemente la fidelidad: 82,760 % de top-1 en WikiText-2 frente a 98,407 % en Q8_0. No se recomienda IQ3_XXS para producción sensible a calidad.
- Los ficheros Q4_K_S, Q4_K_M, Q5_K_M e IQ4_XS se reemplazaron en diciembre de 2026; versiones anteriores pueden diferir en calidad.
- Requiere una versión concreta o posterior de llama.cpp (`cd959bae99ff4bed22bef2604f45241c09bbb8c8`); versiones antiguas pueden no cargar correctamente las cuantizaciones reconstruidas.
- El repositorio ocupa 28,6 GB en total, aunque cada fichero individual es mucho menor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets y código de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio
