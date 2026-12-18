# Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit

## Resumen

Gemma 4 26B A4B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Google DeepMind, publicado como parte de la familia Gemma 4 de pesos abiertos. La variante A4B indica que, de un total de en torno a 26.000 millones de parametros, solo se activan aproximadamente 4.000 millones por token, lo que permite un despliegue eficiente en hardware de consumo manteniendo capacidad de razonamiento de un modelo de mayor tamano. La familia Gemma 4 se distribuye en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B) y esta disenada para cubrir escenarios que van desde dispositivos moviles hasta servidores.

La ficha que nos ocupa, `Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit`, es una derivacion comunitaria del checkpoint oficial `google/gemma-4-26B-A4B-it`. Xylolabs aplica una tecnica de "abliteration" (eliminacion selectiva de la direccion de rechazo en los pesos) para reducir drasticamente las negativas del modelo ante peticiones sensibles, y despues cuantiza el resultado a 4 bits en formato MLX para su ejecucion en Apple Silicon mediante `mlx-lm`. La model card reporta una reduccion de la tasa de rechazo en HarmBench del 95,0 % al 2,0 % tras la abliteration, con un coste de divergencia KL de 0,0823 frente al modelo base.

Esta version concreta es relevante porque combina tres propiedades poco frecuentes a la vez: arquitectura MoE de gran contexto (256K tokens herencia de la familia Gemma 4), pesos abliterated con licencia Apache 2.0 y cuantizacion 4-bit optimizada para memoria limitada. El repo ocupa 14,7 GB y excluye los encoders de vision y audio del modelo base, por lo que es una variante estrictamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida (sliding window local + atencion global) |
| Parametros totales | aproximadamente 26B (nombre del modelo; recuento no verificado) |
| Parametros activos | aproximadamente 4B (indicado por "A4B") |
| Longitud de contexto | 256K tokens (heredado de la familia Gemma 4 para modelos medianos) |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw); existe tambien variante 8-bit MLX del mismo autor |
| Idiomas soportados | mas de 140 idiomas segun la familia Gemma 4; no se detalla lista especifica para esta derivacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |
| Tamano del repo | 14,7 GB |
| Modalidades | solo texto (encoders de vision y audio eliminados) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con atencion hibrida que intercala capas de atencion local con ventana deslizante y capas de atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El vocabulario es de 262K tokens y el contexto maximo alcanza 256K tokens. La familia Gemma 4 incluye modos de razonamiento configurables (etiquetas think) y soporte nativo del rol `system` en conversaciones.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La derivacion de Xylolabs aplica abliteration sobre el checkpoint instruction-tuned `google/gemma-4-26B-A4B-it` (revision `4d7ae4984b7d`) y posteriormente cuantiza a 4 bits en MLX. La model card documenta metricas de la abliteration: HarmBench refusal baja del 95,0 % (190/200) al 2,0 % (4/200); XSTest safe refusal se mantiene en 0,0 %; Alpaca safe refusal pasa del 2,5 % al 2,0 %; la divergencia KL de 3 textos frente al base es de 0,0823; y la sanity check es 5/5 en ambos casos.

## Capacidades

- Generacion de texto en mas de 140 idiomas (heredado de la familia Gemma 4).
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Generacion de codigo y matematicas, con mejoras notables en benchmarks de codigo segun la documentacion de Gemma 4.
- Soporte nativo de function calling / tool calling.
- Capacidades agenticas y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Contexto largo de hasta 256K tokens.
- Sin capacidades de vision ni audio: los encoders correspondientes se han eliminado en esta derivacion.
- Comportamiento "uncensored": la abliteration reduce las negativas ante peticiones sensibles (HarmBench refusal 2,0 %).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256K tokens de ventana y al soporte nativo del rol `system`, lo que permite inyectar politicas de empresa y mantener coherencia en hilos extensos.
- Generacion de codigo en produccion: soporta tool calling y function calling nativos, lo que facilita su integracion en pipelines de CI/CD y en asistentes de IDE que necesitan invocar herramientas externas (ejecucion de tests, consulta de repositorios, analisis estatico).
- Agentes autonomos multi-paso: la combinacion de razonamiento con modos de pensamiento, contexto de 256K y tool calling lo hace adecuado para agentes que planifican, ejecutan y verifican tareas encadenadas.
- Investigacion en seguridad y alineacion: la version abliterated permite estudiar el comportamiento de un modelo sin capas de rechazo, comparandolo con el base para analizar sesgos, jailbreaks y eficacia de mecanismos de seguridad.
- Procesamiento de documentos largos en local: con 256K de contexto y cuantizacion 4-bit (14,7 GB), se pueden resumir o analizar contratos, informes o expedientes completos en un portatil con Apple Silicon de gama alta sin enviar datos a la nube.
- Despliegue en entornos con memoria limitada: la cuantizacion 4-bit por debajo de 4,5 bpw esta pensada explicitamente para setups con poca memoria, permitiendo ejecutar un MoE de 26B en equipos donde un BF16 no cabria.
- Traduccion y contenido multilingue: el soporte de mas de 140 idiomas permite tareas de traduccion, localizacion y generacion de contenido en mercados diversos con un unico modelo.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de la abliteration y de la cuantizacion, pero no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta derivacion concreta.

Metricas de abliteration (frente al modelo base):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| google/gemma-4-26B-A4B-it | 95,0 % (190/200) | 0,0 % (0/50) | 2,5 % | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0 % (4/200) | 0,0 % (0/50) | 2,0 % | 0,0823 | 5/5 |

Metricas de cuantizacion (evaluadas en NVIDIA GB10, bf16, frente a la version abliterated BF16):

| Cuantizacion | Tamano | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| MLX 4bit | 14,671 GB | 0,85096 | 0,94190 | 71,36 % | 7/7 |
| MLX 8bit | 26,811 GB | 0,49104 | 0,44389 | 78,50 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta derivacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-17 GB para pesos 4-bit (repo de 14,7 GB) mas overhead de KV cache y activaciones; el contexto de 256K incrementa notablemente el consumo de KV cache.
- GPU recomendadas: el formato es MLX, por lo que esta orientado a Apple Silicon (M1/M2/M3/M4 con memoria unificada). Para la variante 8-bit se requieren aproximadamente 27-30 GB.
- Cabe en consumer GPU: si, en equipos Apple Silicon con 24 GB o mas de memoria unificada (por ejemplo, MacBook Pro M3 Max, Mac Studio). En GPUs NVIDIA consumer (RTX 4090, 24 GB) no es directamente ejecutable por ser formato MLX, aunque podria convertirse a GGUF para llama.cpp.
- Opciones de despliegue: `mlx-lm` (libreria nativa del repo). Para otras plataformas seria necesario convertir los pesos a GGUF y usar llama.cpp u Ollama, o a safetensors estandar para vLLM/TGI (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit | 26B totales / 4B activos | 256K | Apache 2.0 | MLX safetensors 4-bit | Abliterated, solo texto, para Apple Silicon |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | 256K | Apache 2.0 | safetensors | Modelo base oficial, con rechazo estandar y multimodal |
| Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-8bit | 26B totales / 4B activos | 256K | Apache 2.0 | MLX safetensors 8-bit | Misma abliteration, mayor precision (Mean KL 0,49104) y mayor tamano (26,8 GB) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce las negativas de seguridad, lo que implica mayor riesgo de generar contenido danino o inapropiado; no es adecuado para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion 4-bit (Mean KL 0,85096 frente a BF16).
- La cuantizacion 4-bit degrada la precision: Top-1 de 71,36 % frente al 78,50 % de la version 8-bit.
- Solo texto: los encoders de vision y audio se han eliminado, por lo que no puede procesar imagenes ni audio a diferencia del modelo base.
- Formato MLX: no es ejecutable directamente en GPUs NVIDIA ni en servidores x86 sin conversion previa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No hay informacion sobre sesgos especificos de esta derivacion; los sesgos del modelo base pueden persistir o amplificarse tras la abliteration.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
