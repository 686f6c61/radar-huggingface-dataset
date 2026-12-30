# Xylolabs/Qwen3.5-27B-MLX-3bit

## Resumen

Qwen3.5-27B-MLX-3bit es una cuantizacion en 3 bits del modelo Qwen3.5-27B de Alibaba/Qwen, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion con `mlx-lm` en hardware Apple Silicon. Reduce el peso del modelo original a unos 11,99 GB (frente a los 29,08 GB de la variante de 8 bits) mediante cuantizacion afin con asignacion selectiva de precision por capa, lo que permite ejecutar un modelo de 27.000 millones de parametros en equipos con memoria unificada moderada.

El modelo base combina una arquitectura hibrida de Gated Delta Networks (atencion lineal) y atencion con compuertas, con una fundacion multimodal de fusion temprana que integra el codificador de vision. Destaca por su cobertura linguistica de 201 idiomas y un entrenamiento de refuerzo escalado en entornos multi-agente. La ficha esta orientada a desarrolladores que necesitan evaluar el coste de calidad de una cuantizacion agresiva (3 bits) frente a alternativas de 4, 6 y 8 bits, con metricas de divergencia KL y acuerdo top-1 medidas contra BF16.

La relevancia de esta version es concreta: consigue un tamano de repo de 12,0 GB con un acuerdo top-1 del 88,45% en WikiText-2 y del 90,39% en chat respecto al modelo BF16, lo que la convierte en una opcion viable para inferencia local en Mac con GPU de memoria unificada limitada. Incluye ademas un drafter de 8 bits para decodificacion especulativa (MTP) en `oMLX >= 0.8.6rc1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con codificador de vision (fusion temprana) |
| Parametros totales | 27B (modelo base Qwen3.5-27B); 11,990 GB de pesos cuantizados a 3 bits |
| Parametros activos | no disponible (el modelo base no se describe como MoE en la informacion disponible; la model card de Qwen menciona arboles Mixture-of-Experts dispersos dentro de la familia Qwen3.5) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (group_size=64 en atencion y group_size=128 en MLP), 4-bit en embeddings y lm_head, 8-bit en proyecciones `linear_attn.{in_proj_a,in_proj_b}`, BF16/FP32 en pesos de normalizacion y GatedDeltaNet (`A_log`, `dt_bias`, `conv1d`) |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; el repo cuantizado no declara lista propia |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); incluye `model-mtp.safetensors` como drafter |

Detalles arquitectonicos del modelo base (Qwen3.5-27B): dimension oculta de 5120, 64 capas, embedding de 248.320 tokens (padded), layout de 16 bloques con patron `3 x (Gated DeltaNet -> FFN) + 1 x (Gated Attention -> FFN)`. Gated DeltaNet con 48 cabezas lineales para V y 16 para QK, dimension de cabeza 128; Gated Attention con 24 cabezas.

## Arquitectura y entrenamiento

La arquitectura del modelo base es un hibrido que alterna capas de Gated DeltaNet (una variante de atencion lineal con estado recurrente y compuertas) con capas de atencion completa con compuertas. El patron de repeticion es de 3 bloques Gated DeltaNet por cada bloque de Gated Attention dentro de cada uno de los 16 grupos de capas, lo que reduce el coste cuadratico de la atencion en contextos largos manteniendo la capacidad de recuperacion exacta en las capas de atencion completa. El FFN se intercala tras cada bloque atencional. El modelo base se presenta como una fundacion multimodal unificada con entrenamiento de fusion temprana sobre tokens multimodales.

En cuanto al entrenamiento, la model card del modelo base indica fase de pre-entrenamiento y post-entrenamiento, con un regimen de aprendizaje por refuerzo escalado a entornos de millones de agentes y distribuciones de tareas de complejidad progresiva. No se detallan el numero exacto de tokens de entrenamiento ni la composicion del dataset en la informacion disponible. El modelo es causal de lenguaje con codificador de vision.

La cuantizacion de esta ficha se ha realizado con OBS (Optimization-Based Quantization, segun la model card) sobre el checkpoint `81a287ca484a` de Qwen/Qwen3.5-27B. La precision se asigna por grupo de capas segun el mapa de precision: 3 bits para la mayoria de proyecciones de atencion y MLP, 4 bits para embeddings y lm_head sin compartir, y 8 bits para las proyecciones `in_proj_a` e `in_proj_b` de la atencion lineal, que son mas sensibles a la cuantizacion. Los pesos de normalizacion y los parametros discretos de GatedDeltaNet se mantienen en BF16/FP32. El 2026-12-20 se anadio el drafter `model-mtp.safetensors` en 8 bits para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en modo texto (la version cuantizada es de pipeline `text-generation`; el repo no incluye el codificador de vision en su mapa de precision, por lo que las capacidades visuales del base no estan garantizadas aqui).
- Razonamiento y resolucion de problemas en cadenas multi-paso.
- Generacion de codigo segun las capacidades declaradas del modelo base Qwen3.5.
- Capacidades multilingues de hasta 201 idiomas y dialectos segun el modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no confirmado de forma explicita en la model card del cuantizado).
- Soporte de agentes y entornos multi-agente, segun el entrenamiento de refuerzo declarado del base.
- Decodificacion especulativa mediante el drafter MTP de 8 bits incluido (`mtp_enabled = true` en `oMLX >= 0.8.6rc1`).
- Ejecucion nativa en Apple Silicon via `mlx-lm`.

## Casos de uso

- **Asistente local en Mac sin GPU dedicada**: el modelo ocupa 11,99 GB de pesos y se ejecuta con `mlx-lm.generate` en hardware Apple Silicon con memoria unificada, lo que permite tener un modelo de 27.000 millones de parametros funcionando en portatiles MacBook Pro de gama alta sin conexion a red.
- **Prototipado de agentes con tool calling**: su soporte de llamadas a herramientas heredado del modelo base permite construir agentes de varios pasos en entornos de desarrollo local antes de desplegar en produccion con la version completa.
- **Chat conversacional multilingue**: 201 idiomas declarados en el modelo base lo hacen adecuado para asistentes de soporte en mercados con varias lenguas, aunque la perdida de calidad de la cuantizacion a 3 bits debe medirse en el idioma destino.
- **Generacion de codigo en editor local**: como backend local para extensiones de autocompletado o explicacion de codigo en `mlx-lm`, con latencia baja gracias a la API unificada de MLX en Apple Silicon.
- **Evaluacion de trade-offs de cuantizacion**: util como referencia para decidir entre modelos de 12 GB (3-bit), 16 GB (4-bit), 23 GB (6-bit) y 29 GB (8-bit) segun el presupuesto de memoria y la tolerancia a perdida de calidad que marca la tabla de KL y top-1.
- **Inferencia offline con decodificacion especulativa**: el drafter MTP de 8 bits incluido permite acelerar la generacion en `oMLX >= 0.8.6rc1` sin recurrir a un modelo draft externo.
- **Aplicaciones de razonamiento en entornos con restricciones de presupuesto**: el modelo mantiene un acuerdo top-1 del 88,45% (WikiText-2) y del 90,39% (chat) frente a BF16, lo que resulta util cuando se prefiere un modelo grande cuantizado a uno mas pequeno en precision completa.

## Benchmarks y rendimiento

Tabla de calidad de la cuantizacion, medida en NVIDIA H200 con `mlx-lm` contra BF16 sobre WikiText-2, chat y texto reservado (held-out):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 11,990 | 0,072723 | 88,45% | 0,059633 | 90,39% | 0,089828 | 88,05% |
| Xylolabs MLX 4-bit | 15,995 | 0,017967 | 93,84% | 0,013345 | 95,18% | 0,019931 | 94,05% |
| Xylolabs MLX 6-bit | 22,998 | 0,003230 | 97,97% | 0,001296 | 98,42% | 0,001827 | 98,24% |
| Xylolabs MLX 8-bit | 29,080 | 0,002319 | 98,41% | 0,000775 | 98,69% | 0,000902 | 98,64% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible para esta ficha. La model card del modelo base remite a una figura de resultados comparativos publicada en el blog de Qwen, pero no se proporcionan numeros concretos.

## Requisitos de hardware

- **VRAM/memoria unificada para inferencia**: los pesos ocupan 11,990 GB. A ellos hay que sumar la cache KV, el overhead del runtime MLX y la activaciones intermedias; para contexto corto conviene reservar al menos 14-16 GB de memoria unificada total para un funcionamiento estable.
- **GPU con soporte MLX**: `mlx-lm` esta disenado para Apple Silicon (M-series). La model card incluye mediciones realizadas en NVIDIA H200 con `mlx-lm`, por lo que hay trayectoria de ejecucion en GPU de centro de datos con ese backend; no se proporcionan datos de rendimiento sobre GPU Nvidia consumer (RTX 4090, etc.).
- **Cabe en consumer GPU**: si; en Apple Silicon con 16 GB o mas de memoria unificada entra sin cuantizar mas alla de los 3 bits. En RTX 4090 (24 GB) cabria por memoria, pero `mlx` no es el backend habitual para Nvidia, por lo que habria que recurrir al modelo base con otros motores (vLLM, SGLang), no a este repo.
- **Opciones de despliegue**: `mlx-lm` (linea de comandos y Python API) y `oMLX >= 0.8.6rc1` para el drafter especulativo MTP. La model card del modelo base menciona compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers, pero esos formatos no aplican directamente al repo MLX cuantizado.
- **Latencia y throughput estimados**: no disponibles en los datos proporcionados.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-3bit | 27B (base) | 11,990 GB | no disponible | Apache 2.0 | MLX, `mlx-lm` |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B (base) | 15,995 GB | no disponible | Apache 2.0 | MLX, `mlx-lm` |
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B (base) | 22,998 GB | no disponible | Apache 2.0 | MLX, `mlx-lm` |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B (base) | 29,080 GB | no disponible | Apache 2.0 | MLX, `mlx-lm` |
| Qwen/Qwen3.5-27B (BF16, base) | 27B | no disponible | no disponible | Apache 2.0 | Transformers, vLLM, SGLang, KTransformers |

No se dispone de comparativas frente a modelos de otros proveedores (Llama, Mistral, Gemma) en la informacion aportada, ya que el repo solo publica metricas internas frente al BF16 del mismo modelo. La comparativa mas informativa es frente a las otras cuantizaciones de la misma serie: la variante de 4 bits cuesta 4 GB mas y eleva el acuerdo top-1 de 88,45% a 93,84% en WikiText-2, mientras que la de 6 bits duplica casi el tamano (22,998 GB) para alcanzar el 97,97%.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida de calidad medible: KL de 0,072723 en WikiText-2 y top-1 del 88,45% frente a BF16. No es recomendable para tareas donde la precision de matiz importa (resumenes factueltos, razonamiento matematico estricto, codigo de produccion).
- La model card describe explicitamente esta variante como pensada para uso con memoria limitada ("below 4.5 bits per weight: for memory-limited use"), no como la opcion recomendada por defecto.
- Aunque el modelo base es multimodal con codificador de vision, el mapa de precision de este repo no menciona pesos del codificador de vision; asumir que este cuantizado conserva capacidades visuales no esta respaldado por la informacion disponible.
- Idioma: la model card del modelo base declara 201 idiomas, pero el repo cuantizado no indica que idiomas se han evaluado tras la cuantizacion; el rendimiento en idiomas distintos del ingles o del chino puede degradarse mas de lo que muestra la tabla de KL, que no esta desglosada por idioma.
- Riesgo de alucinacion: como todo LLM de 27B, puede inventar hechos, citas y codigo; la cuantizacion agrava el riesgo en tareas sensibles a la fidelidad.
- Sesgos: no se documenta una evaluacion de sesgos del modelo base en la informacion disponible; hereda los del dataset de entrenamiento, no publicados.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; conviene conservar el fichero `LICENSE` y las notas de copyright al redistribuir el cuantizado.
- La cuantizacion es especifica de MLX: los pesos no son portables a vLLM, SGLang, llama.cpp u Ollama sin reconvertir; si necesitas estos motores, usa el modelo base o solicita a Xylolabs un formato compatible.
- La decodificacion especulativa con el drafter MTP requiere `oMLX >= 0.8.6rc1` (version candidata, no estable) y no esta soportada en configuraciones mas antiguas.
- El recipiente del repo pesa 12,0 GB; asegurate de tener espacio en disco y una version reciente de `mlx-lm` antes de descargarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-27b-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
