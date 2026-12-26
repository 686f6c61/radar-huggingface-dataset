# Xylolabs/LegoReview-35B-A3B-MLX-8bit

## Resumen

LegoReview-35B-A3B-MLX-8bit es una cuantizacion en 8 bits, en formato MLX y en grupos de 64 pesos, del modelo LegoReview-35B-A3B de Lego-X, un ajuste fino de Qwen3.5-35B-A3B-Base orientado a la revision de codigo a nivel de repositorio. La publica Xylolabs y esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm. El modelo original usa una arquitectura MoE de la familia Qwen3.5 (35B totales con 3B activos, segun la nomenclatura A3B) y esta especializado en producir hallazgos priorizados y una decision de revision estructurada.

El modelo base se entrena sobre trayectorias verificadas de revision de codigo extraidas de historiales de pull requests. Segun la model card, LegoReview construye 168 000 tareas sobre 12 891 repositorios y ocho lenguajes, con 60 000 trayectorias verificadas para el entrenamiento del revisor. En LegoReview-Bench alcanza 56,1 de F1, frente a 5,7 del modelo base, con una tasa Clean del 90,9 %. La cuantizacion 8-bit conserva un 96,80 % de acuerdo top-1 con el modelo BF16 y una divergencia KL media de 0,0058.

La relevancia practica es que permite desplegar localmente en hardware Apple un revisor de codigo especializado, con herramientas de repositorio, sin depender de APIs externas. El repositorio ocupa 37,72 GB en disco y la torre de vision se mantiene en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen3_5_moe, base Qwen3.5-35B-A3B-Base) |
| Parametros totales | 35B segun la nomenclatura del modelo; recuento no verificado |
| Parametros activos | 3B segun la nomenclatura del modelo (A3B); recuento no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en grupos de 64 pesos para el modelo de lenguaje; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo original es un ajuste fino de Qwen3.5-35B-A3B-Base, una arquitectura MoE con 35B parametros totales y 3B activos segun la nomenclatura. La variante aqui presentada mantiene la arquitectura del modelo base y cuantiza el modelo de lenguaje en 8 bits con grupos de 64 pesos, dejando la torre de vision en BF16. El entrenamiento del modelo base se realizo sobre trayectorias verificadas de revision de codigo: LegoReview construye 168 000 tareas sobre 12 891 repositorios y ocho lenguajes, con 60 000 trayectorias verificadas seleccionadas mediante verificacion a nivel de hallazgo a partir de historiales de pull requests. No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

La innovacion principal es la verificacion a nivel de hallazgo: cada defecto reportado por un revisor se contrasta con el historial de PR para seleccionar trayectorias informativas. El escalado de datos verificados de 1 000 a 60 000 trayectorias eleva el F1 de 43,1 a 56,1. El articulo asociado (arXiv:2612.00862) tambien reporta ganancias en tareas de codigo mediante experimentos de entrenamiento conjunto.

## Capacidades

- Revision de codigo a nivel de repositorio con uso de herramientas de repositorio.
- Generacion de hallazgos priorizados y una decision de revision estructurada.
- Generacion de texto y modo conversacional (pipeline text-generation).
- Capacidad de vision heredada de Qwen3.5-35B-A3B-Base, con torre de vision en BF16.
- Integracion con agentes de programacion mediante mlx-lm.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no documentados de forma explicita, aunque el modelo usa herramientas de repositorio segun la model card.

## Casos de uso

- Revision automatizada de pull requests en CI/CD: el modelo analiza el repositorio y genera hallazgos priorizados con una decision de revision, integrable en pipelines para bloquear o aprobar cambios.
- Auditoria de repositorios completos: usando la guia de evaluacion de Lego-X, se puede revisar un repositorio entero de forma local con herramientas de repositorio.
- Asistente de revision en local para equipos con Apple Silicon: ejecucion con mlx-lm y mlx_lm.chat sin enviar codigo a servicios externos.
- Deteccion de defectos en codigo heredado: la verificacion a nivel de hallazgo y el entrenamiento sobre historiales de PR lo orientan a identificar defectos reales.
- Revision multi-lenguaje: el modelo se entrena sobre ocho lenguajes, segun la model card, lo que permite revisar proyectos poliglotas.
- Integracion en agentes de programacion: un agente puede invocar el modelo para revisiones incrementales durante el desarrollo.
- Revision con soporte visual: la torre de vision en BF16 permite analizar capturas o diagramas adjuntos a la revision, aunque no hay documentacion especifica de esta capacidad.

## Benchmarks y rendimiento

| Metrica | 8-bit | 6-bit | BF16 (referencia) |
|---|---:|---:|---:|
| Tamano | 37,72 GB | 29,38 GB | no disponible |
| Divergencia KL media | 0,0058 | 0,0085 | referencia |
| Acuerdo top-1 | 96,80 % | 96,03 % | referencia |
| Respuestas correctas (7 preguntas) | 7/7 | 7/7 | 6/7 |

| Metrica (modelo base) | Valor |
|---|---:|
| F1 en LegoReview-Bench | 56,1 (base: 5,7) |
| Clean Rate | 90,9 % |
| F1 con 1k trayectorias verificadas | 43,1 |

Las metricas de KL y top-1 se calculan frente al modelo BF16 sobre WikiText-2, chat y texto reservado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 37,72 GB para los pesos en 8-bit; la alternativa 6-bit ocupa 29,38 GB.
- El formato MLX esta orientado a Apple Silicon (memoria unificada); no es compatible directamente con GPU NVIDIA sin conversion.
- GPUs recomendadas para el modelo base en BF16: no disponible; el repositorio cuantizado esta pensado para Mac con memoria unificada suficiente para alojar 37,72 GB.
- Cabe en Mac de gama alta con memoria unificada de 48 GB o superior; no se especifica el modelo concreto de chip.
- Despliegue: mlx-lm 0.32.2 mediante `mlx_lm.chat --model Xylolabs/LegoReview-35B-A3B-MLX-8bit`.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LegoReview-35B-A3B-MLX-8bit | 35B totales / 3B activos (no verificado) | no disponible | KL 0,0058; top-1 96,80 % vs BF16 | Apache-2.0 | Hugging Face (MLX) |
| LegoReview-35B-A3B-MLX-6bit | 35B totales / 3B activos (no verificado) | no disponible | KL 0,0085; top-1 96,03 % vs BF16 | Apache-2.0 | Hugging Face (MLX) |
| LegoReview-35B-A3B (BF16) | 35B totales / 3B activos (no verificado) | no disponible | F1 56,1 en LegoReview-Bench | Apache-2.0 | Hugging Face |
| Qwen3.5-35B-A3B-Base | 35B totales / 3B activos (no verificado) | no disponible | F1 5,7 en LegoReview-Bench | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce una divergencia KL media de 0,0058 y pierde un 3,20 % de acuerdo top-1 frente a BF16; no es identica al modelo original.
- El modelo esta especializado en revision de codigo; su rendimiento en tareas generales de generacion de texto o codigo no esta documentado en esta ficha.
- Riesgo de alucinacion en hallazgos de revision: no se dispone de datos especificos sobre tasas de falsos positivos.
- Los idiomas soportados no estan disponibles; el modelo se entrena sobre ocho lenguajes de programacion, pero no se detalla el soporte de lenguajes naturales.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse los avisos del archivo NOTICE y la licencia del modelo base.
- El formato MLX limita el despliegue a entornos Apple; para otros entornos debe usarse el modelo base o convertirlo.
- Las notas de cuantizacion y cambios deben consultarse en NOTICE y LICENSE del repositorio.
- La torre de vision en BF16 incrementa el consumo de memoria respecto a una cuantizacion completa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Lego-X/LegoReview-35B-A3B
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Repositorio 6-bit: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-6bit
- Paper: https://arxiv.org/abs/2612.00862
- Blog: https://intellegox.net
- Codigo: https://github.com/LegoX/LegoReview
- Guia de evaluacion: https://github.com/LegoX/LegoReview/blob/main/docs/evaluation.md#evaluate-a-local-checkpoint
- Coleccion de datos y modelos: https://huggingface.co/collections/Lego-X/legoreview-6ae3817be62c45404407dfdb
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
