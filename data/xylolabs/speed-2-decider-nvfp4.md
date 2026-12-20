# Xylolabs/Speed-2-Decider-NVFP4

## Resumen

Speed-2-Decider-NVFP4 es una cuantización en formato NVFP4 (grupo de 16) del modelo Speed-2-Decider, desarrollado por Xylolabs a partir del modelo base sKT-Ai-Labs/Speed-2-Decider. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) entrenado desde cero para realizar decisiones tipadas: dado un estado y un conjunto de opciones, el modelo selecciona la opción óptima y devuelve probabilidades calibradas para cada alternativa.

El modelo original se implementa con la clase personalizada `Speed2CausalLM`, y esta versión lo remapea de forma sin pérdidas a la clase estándar `MixtralForCausalLM` de transformers (con una correlación PCC de 1.000000), lo que facilita su integración en ecosistemas estándar. Los embeddings atados, las proyecciones de atención y los routers MoE permanecen sin cuantizar.

La relevancia de esta versión radica en su tamaño reducido (0,625 GB de pesos en NVFP4) y en su orientación a tareas de decisión estructurada con probabilidades calibradas, lo que la hace adecuada para enrutamiento, clasificación y sistemas de decisión automatizados en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), con group_size=16; también disponibles GGUF, MLX 8-bit, 6-bit, 4-bit y 3-bit en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4); GGUF y MLX en repositorios alternativos |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con implementación original `Speed2CausalLM`, remapeada de forma sin pérdidas a `MixtralForCausalLM` (PCC = 1.000000). La cuantización NVFP4 utiliza `group_size=16` mediante ModelOpt, manteniendo sin cuantizar los embeddings atados, las proyecciones de atención y los routers MoE. El modelo base fue entrenado desde cero específicamente para decisiones tipadas, no como un modelo de propósito general.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. La model card indica que el modelo está diseñado para seleccionar una opción óptima de un conjunto de candidatas y proporcionar probabilidades calibradas, lo que sugiere un entrenamiento orientado a tareas de clasificación y decisión estructurada.

## Capacidades

- Generación de texto orientada a decisiones tipadas: selecciona la opción óptima entre un conjunto de alternativas proporcionadas en el prompt.
- Cálculo de probabilidades calibradas sobre las opciones candidatas mediante normalización de log-probabilidades.
- Soporte de formato de prompt estructurado con secciones `### User:` y `### Assistant:` y bloque `Options:`.
- Compatibilidad con la librería transformers y con text-generation-inference (endpoints_compatible).
- Capacidad de ejecución con cuantización NVFP4 (W4A16 y W4A4) para reducir el uso de memoria.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking o visión.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el mensaje del cliente como estado y una lista de equipos o categorías como opciones, devolviendo la opción más probable junto con probabilidades calibradas para cada alternativa. Es adecuado por su diseño específico para decisiones tipadas y su bajo coste de inferencia.
- Clasificación de decisiones binarias en flujos de negocio: por ejemplo, decidir si se debe aprobar un reembolso con opciones `true` y `false`, aprovechando la salida de probabilidades para establecer umbrales de confianza.
- Sistemas de triaje automatizado: asignación de prioridad o categoría a incidencias en función de un estado textual y un conjunto de opciones predefinidas, con probabilidades que permiten derivar casos ambiguos a revisión humana.
- Decisiones de moderación de contenido: evaluar si un texto cumple o no una política concreta, utilizando las probabilidades calibradas para ajustar la sensibilidad del sistema.
- Enrutamiento en pipelines de datos: seleccionar entre múltiples transformaciones o destinos para un registro dado, integrando el modelo como componente de decisión en un flujo de procesamiento.
- Despliegue en entornos con recursos limitados: gracias a su tamaño de 0,625 GB en NVFP4, puede ejecutarse en GPUs de consumo para tareas de decisión de baja latencia en producción.
- Evaluación de alternativas con incertidumbre: cuando el sistema necesita no solo una decisión sino también una medida de confianza, las probabilidades normalizadas permiten priorizar o escalar decisiones con baja certeza.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización respecto al modelo base:

| Modo | Pesos (GB) | Mean KL | Mean top-1 | Decision 64 prompts |
|---|---:|---:|---:|---:|
| NVFP4 (W4A16) | 0.625 | 0.021227 | 89.43% | 62/64 (96.9%) |
| NVFP4 (W4A4) | 0.625 | 0.052786 | 79.52% | 59/64 (92.2%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,625 GB de pesos en NVFP4; el consumo total dependerá del contexto y de los buffers de inferencia, no disponible con precisión.
- GPU recomendadas: no disponible información específica; el tamaño reducido permite su ejecución en GPUs de consumo.
- Cabe en GPU de consumo: sí, dado el tamaño de 0,625 GB en NVFP4; no se especifican modelos concretos.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; transformers con `trust_remote_code=True`; text-generation-inference (endpoints_compatible). También existen formatos GGUF y MLX para otros entornos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo está orientado a decisiones tipadas con arquitectura MoE y cuantización NVFP4, una combinación poco común; no se han identificado alternativas directas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible información sobre sesgos del modelo.
- Riesgo de alucinación: no disponible información específica; al ser un modelo de decisión tipada, el riesgo se manifiesta como selección incorrecta de opciones.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; la model card no proporciona datos al respecto.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin restricciones significativas.
- Caveats para producción: la cuantización W4A4 reduce la precisión (Mean top-1 del 79,52% frente al 89,43% de W4A16); se recomienda W4A16 para aplicaciones sensibles a la precisión. El modelo requiere `trust_remote_code=True` en transformers para el modelo base, aunque esta versión usa la clase estándar `MixtralForCausalLM`. El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Repositorio GitHub de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4/blob/main/BENCHMARKS.md
