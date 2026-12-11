# staccs/Seed-OSS-36B-Instruct-lecore-mlx

## Resumen

Seed-OSS-36B-Instruct-lecore-mlx es una cuantización de 3 bits en formato MLX del modelo Seed-OSS-36B-Instruct de ByteDance, publicada por el usuario staccs. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos orientada a la inferencia en Apple Silicon mediante la librería mlx-lm. El modelo base es un transformer denso de aproximadamente 36.151 millones de parámetros (36,15 mil millones) con licencia Apache 2.0, lo que lo convierte en una opción interesante para despliegue local en hardware de consumo de gama alta.

La relevancia de esta ficha concreta reside en su estrategia de cuantización: en lugar de aplicar un esquema uniforme de 3 bits, el autor realizó una asignación de bits por capa basada en la divergencia KL medida sobre distribuciones de siguiente token, con embeddings a 4 bits y lm_head a 6 bits, y un tamaño de grupo de 64. El resultado es un artefacto de unos 18,99 GB que, según las mediciones del autor, mantiene una perplejidad en WikiText-2 (10,8602) incluso ligeramente inferior a la referencia bf16 (11,2952) en ese conjunto de evaluación concreto.

Conviene señalar que la model card del repositorio contiene abundante contenido meta sobre un supuesto proceso de "bake" y circuitos que el propio autor marca como pendiente o fallido; esa información no describe capacidades del modelo y no debe interpretarse como características técnicas verificadas. Lo que sí está verificado es el origen de los pesos (modelo base de ByteDance), el formato MLX safetensors y las mediciones de perplejidad reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia SeedOssForCausalLM, model_type: seed_oss) |
| Parametros totales | 36.151.104.512 (36,15 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX affine 3 bits (grupo 64), con asignacion por capa: 2, 3 y 4 bits en tensores lineales, embeddings 4 bits, lm_head 6 bits |
| Idiomas soportados | ingles (segun la model card del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, 18,99 GB en total |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia SeedOssForCausalLM, con 36,15 mil millones de parámetros. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original de ByteDance; esos datos corresponden a la model card del modelo base, que no se ha incluido aquí. La arquitectura es de tipo decoder-only causal, tal y como indica la clase SeedOssForCausalLM y la pipeline de text-generation.

La innovación técnica de esta publicación concreta es el procedimiento de cuantización. Cada tensor lineal del decoder se cuantizó de forma aislada a 2, 3 y 4 bits (MLX affine, grupo 64 durante la medición) y se midió el daño como KL(fp16 || cuantizado) sobre las distribuciones de siguiente token en una mezcla de calibración compuesta por 3.066 tokens de WikiText-2 de entrenamiento, 1.022 tokens de código Python y una sonda estructurada de prosa, código, SQL y markdown. Los bits se asignaron de forma voraz: partiendo de 4 bits en todas las capas, se aplicaba repetidamente la degradación con menor daño medido por byte ahorrado hasta ajustar el tamaño predicho al presupuesto. La conversión se realizó con mlx_lm.convert y un quant_predicate por capa. El histograma de bits resultante en tensores lineales es: 8 tensores a 2 bits, 116 a 3 bits y 324 a 4 bits.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Seed-OSS-36B-Instruct.
- Razonamiento y respuesta a instrucciones propias de un modelo instruct.
- Generación de código, con mediciones de perplejidad específicas sobre código Python reportadas por el autor.
- Manejo de SQL y markdown, según la sonda estructurada empleada en la calibración (no implica necesariamente capacidades superiores, solo que se usó para medir).
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta conversión.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card declara únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Macs con Apple Silicon: el artefacto MLX de 18,99 GB está pensado para ejecutarse con mlx-lm en equipos con memoria unificada de 24 GB o más, lo que permite disponer de un modelo de 36 mil millones de parámetros en un portátil o sobremesa de gama alta sin GPU dedicada.
- Prototipado de asistentes conversacionales en inglés: al ser un modelo instruct, puede emplearse para generar respuestas multi-turno en entornos de desarrollo antes de migrar a infraestructura de producción.
- Evaluación de la calidad de cuantizaciones agresivas: este repositorio sirve como referencia práctica de cuantización mixta por capa y permite comparar perplejidad frente a un esquema uniforme de 3 bits (12,1364 frente a 10,8602 en WikiText-2 según el autor).
- Generación asistida de código en local: las mediciones de perplejidad sobre código Python (4,5305 frente a 4,4792 en bf16) sugieren que la degradación en ese dominio es contenida, lo que lo hace apto para autocompletado o generación de scripts en flujos de trabajo personales.
- Investigación en técnicas de cuantización: el repositorio documenta el procedimiento de asignación de bits y los criterios de medición, lo que facilita reproducir o auditar el método en otros modelos de la misma familia.
- Despliegue en entornos con memoria limitada: al ocupar menos de 20 GB en pesos, puede convivir con otras cargas en estaciones de trabajo con 36 GB o 128 GB de memoria unificada, como el Strix Halo mencionado en la model card.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de perplejidad sobre los pesos exactos del repositorio (tensores MLX dequantizados con mx.dequantize y ejecutados en bf16 sobre GPU), con secuencia de 512 tokens. No se han ejecutado benchmarks de tareas downstream.

| Modelo | Tamano (GB, pesos) | bpw | Perplejidad WikiText-2 (32.704 tok) | Perplejidad codigo Python (8.176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 11,2952 | 4,4792 |
| Este repositorio (leCore Unicron mix) | 18,99 | 4,201 | 10,8602 | 4,5305 |
| MLX 3 bits estandar, grupo 64 | 15,82 | 3,500 | 12,1364 | 4,8896 |

El autor advierte que la perplejidad de contexto corto no captura toda la calidad del modelo y recomienda verificar las salidas en el caso de uso concreto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 18,99 GB de pesos, más overhead de KV cache y activaciones. La model card indica que con 24 GB es viable, y con 36 GB o 128 GB (Strix Halo) también.
- GPU recomendadas: no aplica en el sentido tradicional; el formato MLX está diseñado para Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). El autor menciona soporte futuro para ROCm y MPS a través de TensorFold, pero aclara que aún no se ha generado ningún token desde esos loaders.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí: en Macs con 24 GB o más de memoria unificada. En GPUs NVIDIA de consumo no es directamente utilizable sin conversión previa a otro formato (GGUF, por ejemplo), que no se incluye en este repositorio.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate). No se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona que en un Mac de 36 GB puede ser necesario elevar el límite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=30000`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Seed-OSS-36B-Instruct-lecore-mlx (este) | 36,15 B | no disponible | MLX 3 bits mixto (bpw 4,201) | Apache 2.0 | safetensors MLX | Hugging Face, 110 descargas |
| Seed-OSS-36B-Instruct (base, ByteDance) | 36,15 B | no disponible | bf16 original | Apache 2.0 | safetensors | Hugging Face (modelo oficial) |
| MLX 3 bits estandar del mismo base | 36,15 B | no disponible | MLX 3 bits uniforme, grupo 64 | Apache 2.0 | safetensors MLX | Conversion generica, no un repo concreto identificado |

La comparación relevante es frente al modelo base en bf16 y frente a una cuantización uniforme de 3 bits: este repositorio ocupa más espacio que la cuantización uniforme (18,99 GB frente a 15,82 GB) pero reporta menor perplejidad en WikiText-2. No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card contiene secciones meta sobre un proceso de "bake" y circuitos cuyo estado es mayoritariamente "pending" o "fail"; no deben interpretarse como garantías de calidad ni como capacidades del modelo. El propio autor retira afirmaciones previas sobre circuitos embebidos en los pesos.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre, según la propia model card; su función no está verificada.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Las mediciones de perplejidad son de contexto corto (secuencia 512) y no garantizan calidad en tareas downstream, razonamiento largo o generación de código en producción.
- No se han ejecutado benchmarks estándar (MMLU, HumanEval, GSM8K) sobre esta conversión.
- La cuantización a 2-3 bits en parte de las capas puede degradar capacidades sensibles a la precisión, como matemáticas o razonamiento multi-paso, aunque no se aportan mediciones al respecto.
- El modelo está atado al ecosistema MLX y Apple Silicon; no es directamente desplegable en NVIDIA, AMD o CPU sin reconversión.
- Riesgo de alucinación y sesgos: no evaluado en la información proporcionada; se heredan los del modelo base de ByteDance.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y citar adecuadamente a ByteDance.
- El número de descargas (110) y la ausencia de likes sugieren poca validación comunitaria; el artefacto debe tratarse como experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Seed-OSS-36B-Instruct-lecore-mlx
- Modelo base: https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct
- Pull requests de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Documentación de mlx-lm: no disponible en la información proporcionada (se menciona el comando `mlx_lm.generate` y `mlx_lm.convert`).
