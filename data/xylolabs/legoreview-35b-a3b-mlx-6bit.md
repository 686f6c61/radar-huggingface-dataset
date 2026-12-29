# Xylolabs/LegoReview-35B-A3B-MLX-6bit

## Resumen

LegoReview-35B-A3B-MLX-6bit es la version cuantizada a 6 bits en formato MLX del modelo LegoReview-35B-A3B, un revisor de codigo a nivel de repositorio desarrollado por Lego-X y derivado de Qwen3.5-35B-A3B-Base. La cuantizacion la firma Xylolabs y esta pensada para ejecutar el modelo en hardware Apple Silicon mediante la libreria ml-explore/mlx-lm. El modelo original se entrena sobre trayectorias verificadas de revision de codigo extraidas de historiales de pull requests, de modo que produce hallazgos priorizados y una decision estructurada de revision.

El modelo base emplea una arquitectura MoE (tag `qwen3_5_moe`) de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la convencion de nombres. La cuantizacion se aplica en grupos de 64 pesos al modelo de lenguaje, mientras que la torre de vision se mantiene en BF16. El repositorio ocupa 29,4 GB y se publica bajo licencia Apache-2.0, la misma que el modelo original.

Es relevante porque cubre una tarea especializada (revision automatica de codigo con herramientas de repositorio) que rara vez se aborda con modelos abiertos, y lo hace con un peso moderado al ser MoE, lo que facilita su despliegue en equipos de desarrollo. La cuantizacion MLX de 6 bits pierde poco frente al BF16 de partida: la propia tarjeta reporta una divergencia KL media de 0,0085 y un 96,03% de concordancia top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_5_moe`), con torre de vision |
| Parametros totales | 35B (segun denominacion del modelo base; no verificado en la informacion) |
| Parametros activos | 3B (segun denominacion del modelo base; no verificado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en grupos de 64 pesos (modelo de lenguaje); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base LegoReview-35B-A3B es un fine-tune de Qwen3.5-35B-A3B-Base, un modelo MoE con 35B parametros totales y 3B activos. Incluye una torre de vision, que en esta cuantizacion permanece en BF16. El modelo se entrena sobre trayectorias de revision de codigo verificadas a nivel de hallazgo: LegoReview construye 168.000 tareas sobre 12.891 repositorios en ocho lenguajes de programacion, con 60.000 trayectorias verificadas para el entrenamiento del revisor. El revisor usa herramientas de repositorio para emitir hallazgos priorizados y una decision estructurada de revision.

La cuantizacion de Xylolabs aplica 6 bits con grupos de 64 pesos al modelo de lenguaje y mantiene la torre de vision en BF16. La tarjeta publica metricas de fidelidad frente al modelo BF16 (WikiText-2, chat y texto reservado): divergencia KL media de 0,0085 y 96,03% de concordancia top-1 para la version de 6 bits, frente a 0,0058 y 96,80% para la version MLX de 8 bits. No se detalla en la informacion disponible si el fine-tune empleo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Revision de codigo a nivel de repositorio con hallazgos priorizados y decision estructurada de revision.
- Uso de herramientas de repositorio para inspeccionar el codigo durante la revision.
- Generacion de texto conversacional (pipeline `text-generation`).
- Capacidades de vision por la presencia de torre de vision en BF16 (alcance concreto no disponible).
- Razonamiento sobre trayectorias de revision verificadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Revision automatica de pull requests: el modelo analiza el diff y el historial del repositorio para emitir hallazgos priorizados y una decision de revision, integrándose en el flujo de CI/CD antes de la revision humana.
- Revision de repositorios completos en local: la guia de evaluacion de Lego-X describe como revisar repositorios enteros sirviendo el modelo uno mismo, adecuado para equipos que no pueden enviar codigo a servicios externos.
- Triaje de defectos en pipelines de integracion continua: filtrar automaticamente cambios con riesgo alto y reducir la carga de revision manual.
- Formacion de revisores: usar los hallazgos estructurados como material de ejemplo para revisores humanos.
- Auditoria de codigo en entornos con requisitos de privacidad: al ejecutarse en local con MLX sobre Apple Silicon, el codigo no sale del equipo.
- Analisis de historial de PRs para extraer patrones de defectos recurrentes por repositorio o lenguaje.

## Benchmarks y rendimiento

El modelo base LegoReview-35B-A3B reporta 56,1 de F1 en LegoReview-Bench (frente a 5,7 del modelo base) y un 90,9% de Clean Rate. Escalar los datos verificados de 1.000 a 60.000 trayectorias eleva el F1 de 43,1 a 56,1. La cuantizacion MLX de 6 bits publica fidelidad frente al BF16:

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit | 37,72 GB | 0,0058 | 96,80% |
| Xylolabs MLX 6-bit | 29,38 GB | 0,0085 | 96,03% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Repositorio de 29,4 GB en formato MLX; el modelo requiere memoria unificada suficiente para cargar esos pesos.
- Orientado a Apple Silicon mediante ml-explore/mlx-lm (version 0.32.2 indicada en la tarjeta).
- No hay datos de VRAM para GPU NVIDIA ni de rendimiento en GPU consumer en la informacion disponible.
- Despliegue local con `mlx_lm.chat --model Xylolabs/LegoReview-35B-A3B-MLX-6bit`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| LegoReview-35B-A3B-MLX-6bit | 35B (3B activos, no verificado) | MLX safetensors 6 bits | Apache-2.0 | Este modelo; fidelidad KL 0,0085 |
| LegoReview-35B-A3B | 35B (3B activos, no verificado) | BF16 | Apache-2.0 | Modelo base original de Lego-X |
| LegoReview-35B-A3B-MLX-8bit | 35B (3B activos, no verificado) | MLX safetensors 8 bits | Apache-2.0 | 37,72 GB; KL 0,0058; top-1 96,80% |
| Qwen3.5-35B-A3B-Base | 35B (3B activos, no verificado) | safetensors | no disponible | Modelo base de partida |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una divergencia KL media de 0,0085 frente a BF16; puede afectar a casos límite en revisiones muy sensibles.
- Las metricas de calidad del revisor (F1 56,1) se reportan sobre LegoReview-Bench; el rendimiento en otros repositorios o lenguajes no esta verificado.
- Riesgo de alucinacion en hallazgos de codigo no presentes en el repositorio; se recomienda revision humana de los hallazgos.
- Idiomas soportados no disponibles; los ocho lenguajes de programacion del dataset de entrenamiento no se enumeran en la informacion proporcionada.
- Requiere hardware Apple Silicon para ejecucion nativa con MLX; no se proporcionan pesos GGUF ni ONNX.
- La licencia Apache-2.0 permite uso comercial, pero el NOTICE del cuantizador debe respetarse.
- El recuento de parametros procede de la denominacion del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Lego-X/LegoReview-35B-A3B
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Version MLX 8-bit: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-8bit
- Paper: https://arxiv.org/abs/2612.00862
- Blog: https://intellegox.net
- Codigo: https://github.com/LegoX/LegoReview
- Guia de evaluacion: https://github.com/LegoX/LegoReview/blob/main/docs/evaluation.md#evaluate-a-local-checkpoint
- Coleccion de datos y modelos: https://huggingface.co/collections/Lego-X/legoreview-6ae3817be62c45404407dfdb
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/legoreview-35b-a3b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
