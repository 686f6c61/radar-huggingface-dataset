# Xylolabs/Ling-3.2-air-MLX-3bit

## Resumen
Ling-3.2-air-MLX-3bit es una cuantizacion a 3 bits en formato MLX de Ling-3.2-air, el modelo base de inclusionAI. La variante publicada por Xylolabs pesa 59,4 GB en el repositorio, se puede ejecutar con mlx-lm en silicio de Apple, y hereda las caracteristicas de Ling-3.2-air: un modelo MoE hibrido de 124B parametros totales con 5,5B activos.

El modelo base esta orientado a automatizacion de flujos de trabajo y razonamiento sobre documentos profesionales, y comparte arquitectura multimodal nativa con Ling-3.0-flash-VL y Ling-3.2-air. La cuantizacion reducida a 3 bits permite acercar un modelo de 124B a maquinas con memoria acotada, a cambio de una perdida de precision medida por KL divergence y top-1 agreement.

Su interes actual reside en la combinacion de dos factores: la arquitectura KDA (kernelized sparse attention) y MLA (Multi-head Latent Attention) con routing MoE de 512 expertos, y una cuantizacion que baja el consumo de memoria de 134 GB (8 bits) a 59,4 GB. Tiene licencia MIT, lo que facilita el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con capas lineales (bailing_hybrid): 35 KDA + 7 Gated MLA (ratio 5:1), 2 capas densas |
| Parametros totales | 124B |
| Parametros activos | 5,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits MLX (tambien existen variantes 4, 6 y 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con sidecar MTP `model-mtp.safetensors` (1,78 GB) |

## Arquitectura y entrenamiento
El modelo base Ling-3.2-air usa una arquitectura MoE hibrida con 35 capas KDA y 7 capas Gated MLA (ratio 5:1), 2 capas densas, 512 expertos enrutados, 1 experto compartido y 8 expertos activados. La dimension oculta es 2560, el tamano intermedio de experto es 768 y el tamano intermedio denso es 6144. El vocabulario es de 157.184 tokens y hay 32 cabezas de atencion.

No se han proporcionado detalles sobre el dataset de entrenamiento, el numero de tokens, si hubo RLHF o DPO, ni innovaciones tecnicas especificas. La model card indica que el modelo comparte una arquitectura multimodal nativa con Ling-3.0-flash-VL. Esta cuantizacion concreta aplica compresion a 3 bits via el pipeline de Xylolabs, con clamps SwiGLU aplicados a traves del codigo del modelo y de `config.json`. Se incluye un sidecar MTP para decodificacion especulativa con oMLX.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Razonamiento y analisis cuantitativo de datos.
- Automatizacion de flujos de trabajo y razonamiento sobre documentos profesionales.
- Evaluacion legal (criterios Harvey LAB-AA) y data analysis (GDP.pdf).
- Tasks en terminal (Terminal-Bench 4.0).
- Compatible con mlx-lm 0.32.2 o superior y con el backend MLX CUDA.
- Soporte de MTP para decodificacion especulativa mediante el sidecar `model-mtp.safetensors`.
- Capacidades multimodales nativas del modelo base (segun la model card de Ling-3.2-air), aunque esta variante es text-only.
- Tool calling y function calling: no disponible explicito en la informacion proporcionada.

## Casos de uso
- **Analisis cuantitativo de datos**: el modelo evalua con metricas especificas el analisis de datos y puede procesar informes estructurados; adecuado para agentes que extraen y verifican cifras en documentos largos.
- **Trabajo legal asistido**: Harvey LAB-AA v1.1 mide 87,7% de criterios cumplidos y 0,8% todo-pass tras la comprobacion de alucinacion de material; util para tareas de revision documental asistida con verificacion manual.
- **Automatizacion de flujos de trabajo**: AutomationBench-AA sube a 61% (desde 15,7% en versiones anteriores), lo que permite integrar al modelo en pipelines de agentes que resuelven tareas de varios pasos.
- **Operaciones en terminal**: Terminal-Bench 4.0 muestra 27% de exito en tareas de terminal, adecuado para scripts de apoyo en entornos CLI con supervision.
- **Razonamiento sobre documentos profesionales**: GDP.pdf todo-pass 16% indican utilidad en extraccion estructurada de informes, con verificacion posterior.
- **Evaluacion en entornos con memoria limitada**: las cuantizaciones 3-bit MLX reducen el peso a 59,4 GB frente a 134,3 GB en 8 bits, y encajan en servidores con limitaciones de memoria o en Mac con Apple Silicon.
- **Comparativa de precision para deployment**: la informacion de KL divergence permite elegir el nivel de cuantizacion segun calidad percibida; por ejemplo, 4-bit puede preferirse si se dispone de 74,5 GB.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion a traves de WikiText-2, chat y texto de validacion, con base en H200 sobre el backend MLX CUDA (mlx 0.32.5, mlx-lm 0.32.3.dev27+g7b35ab571). Se compara cada cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 59,418 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 |
| Xylolabs MLX 4-bit | 74,518 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 |
| Xylolabs MLX 6-bit | 104,717 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 |
| Xylolabs MLX 8-bit | 134,287 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 |

Concernientes al modelo base Ling-3.2-air, la informacion cita: AutomationBench-AA 61% (antes 15,7%), GDP.pdf 16% all-pass (antes 8,4%), AA-Briefcase v1.1 Elo 1340 (+353), Terminal-Bench 4.0 27%, Artificial Analysis Intelligence Index v5.0.1 puntuacion 23, Harvey LAB-AA v1.1 87,7% criteriorium pass rate. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada**: la cuantizacion 3-bit ocupa 59,4 GB de pesos, mas overhead de KV cache y activaciones. No se ha proporcionado un calculo oficial de VRAM de inferencia.
- **GPU recomendadas**: para el modelo base, la model card sugiere SGLang sobre NVIDIA Hopper (H100/H200); el autor cita pruebas de cuantizacion en H200. Las cuantizaciones 4-bit (74,5 GB), 6-bit (104,7 GB) y 8-bit (134,3 GB) requieren GPUs de mayor memoria.
- **Consumer GPU**: no disponible. Las cuantizaciones de 59 GB a 134 GB no caben en GPUs consumer tipicas (RTX 4090 de 24 GB) sin offload; la orientacion nativa de MLX es silicio de Apple.
- **Opciones de despliegue**: mlx-lm (recomendado, version 0.32.2 o posterior), ml-explore/mlx-lm, backend MLX CUDA, oMLX (para el sidecar MTP) y SGLang en el modelo base.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-3bit | 124B totales / 5,5B activos | no disponible | Mean KL 0,1030; top-1 medio 88,94% (held-out) | MIT | HF (mlx) |
| Ling-3.2-air-MLX-4bit | 124B / 5,5B | no disponible | Mean KL 0,0412; top-1 medio 93,30% (held-out) | MIT | HF (mlx) |
| Ling-3.2-air-MLX-6bit | 124B / 5,5B | no disponible | Mean KL 0,0162; top-1 medio 95,75% (held-out) | MIT | HF (mlx) |
| Ling-3.2-air-MLX-8bit | 124B / 5,5B | no disponible | Mean KL 0,0136; top-1 medio 95,75% (held-out) | MIT | HF (mlx) |

No se han identificado modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion 3-bit sacrifica precision: Mean KL 0,102960 frente a 0,013633 en 8 bits; top-1 en WikiText-2 cae del 96,11% al 85,41%.
- El modelo base tiene una tasa de alucinacion de material significativa en tareas legales (0,8% todo-pass tras la comprobacion frente a 8,3% antes).
- Esta ficha corresponde a la variante text-only; las capacidades multimodales nativas del modelo base no estan disponibles en esta cuantizacion.
- No se han publicado idiomas soportados ni longitud de contexto oficiales.
- El uso en produccion debe validar la precision frente a metricas de referencia, ya que las variantes 3-bit estan destinadas a entornos con memoria limitada.
- La licencia MIT permite uso comercial con atribucion; el modelo base pertenece a inclusionAI y no se han indicado restricciones adicionales.

## Enlaces
- Model card en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Guia de la model card: https://modelzoo.xylolabs.com/m/ling-3.2-air-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- Modelos relacionados: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit, https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit, https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit, https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Hugging Face de inclusionAI: https://huggingface.co/inclusionAI
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
