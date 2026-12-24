# Xylolabs/AREX-2-MLX-4bit

## Resumen

AREX-2-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo BAAI/AREX-2, publicada por Xylolabs en diciembre de 2026. Se trata de una distribución pensada para ejecutar inferencia de imagen-texto-a-texto sobre Apple Silicon, aprovechando el framework MLX y la librería mlx-lm. El modelo base pertenece a la familia arquitectónica Qwen 3.5, según las etiquetas del repositorio, y está distribuido bajo licencia Apache 2.0.

La ficha del modelo indica que el repositorio ocupa 15,49 GB en disco, lo que permite ejecutar el modelo en equipos Mac con 24 GB de memoria unificada y ventanas de contexto de hasta 8K, ampliables a 32K en configuraciones de 36 GB o superiores. La cuantización utiliza un esquema mixto de 4, 6 y 8 bits con cuantización afín y agrupación de 64, manteniendo normas, escalas y sesgos en BF16 para limitar la pérdida de precisión frente a la referencia BF16.

La relevancia de esta ficha reside en que ofrece una alternativa concreta para desarrolladores que necesitan desplegar un modelo multimodal conversacional en hardware Apple sin conexión a la nube, con una penalización de precisión cuantificada de forma explícita (divergencia KL media de 0,023979 en WikiText-2 y acuerdo top-1 del 93,31 %) frente a la versión de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en qwen3_5 (según etiquetas del repositorio); multimodal imagen-texto-a-texto |
| Parametros totales | No disponible (recuento no verificado; no inferir del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 32K según la tabla de hardware del autor (8K en equipos de 24 GB de memoria unificada) |
| Tipos de cuantizacion | 4 bits mixto (4-bit/6-bit/8-bit, cuantización afín con grupo g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base BAAI/AREX-2 más allá de la etiqueta `qwen3_5`, que sugiere una arquitectura de transformador de la familia Qwen 3.5 adaptada a tareas de imagen-texto-a-texto. El repositorio confirma que el modelo es una cuantización del base BAAI/AREX-2 sobre el commit `d4e3502f`, realizada con el método de cuantización post-entrenamiento de Xylolabs sobre el stack MLX de Apple.

La cuantización emplea un esquema mixto: los pesos se representan con 4, 6 y 8 bits según el tensor, con cuantización afín de grupo 64, y las normas, escalas y sesgos se conservan en BF16. Esta elección reduce el tamaño a 15,49 GB frente a los 28,58 GB de la versión de 8 bits del mismo autor, a cambio de una degradación medida en divergencia KL y acuerdo top-1 frente a la referencia BF16. No se dispone de información sobre datos de entrenamiento del modelo base, número de tokens, composición del dataset, ni técnicas de ajuste como RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, con etiqueta de pipeline `conversational`.
- Procesamiento multimodal imagen-texto-a-texto: el modelo recibe entradas de imagen y texto y genera texto, según el pipeline declarado.
- Cuantización optimizada para inferencia local en Apple Silicon mediante MLX y mlx-lm.
- Compatibilidad con la herramienta `mlx_lm.generate` para ejecución directa desde línea de comandos.
- Capacidades específicas de razonamiento, código, matemáticas o tool calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual local en Mac: el modelo puede procesar imágenes junto a texto para tareas de descripción, pregunta-respuesta visual o extracción de información, ejecutándose íntegramente en memoria unificada de Apple Silicon sin enviar datos a la nube.
- Chat conversacional multi-turno en un MacBook Pro: con 15,49 GB de tamaño, cabe en equipos de 24 GB de memoria unificada y permite mantener conversaciones con hasta 8K de contexto; en equipos de 36 GB o más se amplía a 32K.
- Prototipado de aplicaciones multimodales con privacidad: desarrolladores que trabajan con imágenes sensibles pueden desplegar el modelo en local usando MLX y mlx-lm, evitando proveedores externos.
- Validación de pipelines de cuantización: el repositorio incluye métricas reproducibles (KL divergencia y acuerdo top-1 frente a BF16 en WikiText-2 y held-out prose) que permiten comparar el impacto de la cuantización de 4 bits frente a la de 8 bits en aplicaciones reales.
- Evaluación de calidad en ~15 GB de pesos: útil para entornos con presupuesto de almacenamiento y memoria limitado que no pueden alojar la versión de 8 bits (28,58 GB).
- Integración en flujos de trabajo sobre Apple Silicon con el comando `mlx_lm.generate --model Xylolabs/AREX-2-MLX-4bit --prompt "..."`, adecuado para pruebas rápidas y scripts automatizados.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad de cuantización frente a la referencia BF16, medidas en WikiText-2 y texto en prosa held-out:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (mixto 4/6/8 bits afín, g=64) | 15,49 GB | 0,023979 | 93,31 % | 0,047571 | 92,84 % |
| Xylolabs MLX 8-bit | 28,58 GB | 0,001616 | 98,42 % | 0,001663 | 98,80 % |

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K, entre otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 15,49 GB; el autor indica que cabe en Mac con 24 GB de memoria unificada (contexto 8K), y en configuraciones de 36, 48, 64, 128 y 256 GB con contexto hasta 32K.
- Hardware de referencia: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con Apple Silicon (MLX requiere hardware Apple, no GPU NVIDIA).
- Cabe en GPU de consumo: no aplica en el sentido convencional; está orientado a Apple Silicon, no a GPUs discretas.
- Opciones de despliegue: MLX y mlx-lm (comando `mlx_lm.generate`), según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | WikiText-2 top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-MLX-4bit | 4 bits mixto afín | 15,49 GB | 93,31 % | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/AREX-2-MLX-8bit | 8 bits | 28,58 GB | 98,42 % | Apache 2.0 (según base) | Hugging Face, MLX |
| BAAI/AREX-2 (base) | BF16 | No disponible | Desconocido en esta ficha | Apache 2.0 (no confirmado en la información) | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce una pérdida de fidelidad no despreciable: acuerdo top-1 del 93,31 % en WikiText-2 y 92,84 % en held-out, con divergencia KL de 0,023979 y 0,047571 respectivamente; en aplicaciones sensibles a la precisión puede ser preferible la versión de 8 bits (28,58 GB).
- Solo es ejecutable en hardware Apple Silicon mediante MLX; no está pensado para GPUs NVIDIA ni para entornos de servidor convencionales.
- El contexto máximo de 32K requiere configuraciones de 36 GB o más; en equipos de 24 GB el autor indica un límite de 8K.
- Idiomas soportados: no disponibles. No se puede asumir calidad multilingüe sin evaluación adicional.
- No hay resultados de benchmarks de calidad (MMLU, HumanEval, etc.) publicados en la información disponible; las métricas del repositorio miden únicamente la fidelidad de la cuantización.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo a partir del tamaño de los pesos.
- Licencia Apache 2.0 según la model card; conviene verificar la licencia del modelo base BAAI/AREX-2 antes de uso comercial, ya que no aparece explícita en la información proporcionada.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.

## Enlaces

- [Hugging Face: Xylolabs/AREX-2-MLX-4bit](https://huggingface.co/Xylolabs/AREX-2-MLX-4bit)
- [Modelo base: BAAI/AREX-2](https://huggingface.co/BAAI/AREX-2)
- [Versión de 8 bits: Xylolabs/AREX-2-MLX-8bit](https://huggingface.co/Xylolabs/AREX-2-MLX-8bit)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/arex-2-mlx-4bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- BENCHMARKS.md (incluido en el repositorio, no enlazado de forma directa en la información disponible)
