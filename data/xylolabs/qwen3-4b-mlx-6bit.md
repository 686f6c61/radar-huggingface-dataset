# Xylolabs/Qwen3-4B-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-MLX-6bit es una cuantizacion en formato MLX affine de 6 bits del modelo Qwen/Qwen3-4B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin embeddings) desarrollado por el equipo Qwen, con 36 capas, atencion GQA (32 cabezas de consulta y 8 de clave-valor) y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

La relevancia de esta variante reside en la combinacion de tamano reducido y cuantizacion de 6 bits: ocupa 3,366 GB, lo que permite ejecutar un modelo de la familia Qwen3 en portatiles y equipos de sobremesa con chip Apple (M1, M2, M3, M4 y variantes Pro/Max/Ultra) sin depender de GPU dedicadas. El proceso de cuantizacion emplea OBS/GPTQ con grupos de 64 elementos, manteniendo embeddings y LM head en 8 bits y los RMSNorm en BF16 para preservar la fidelidad numerica en las capas mas sensibles.

Frente a alternativas de 4 bits, la variante de 6 bits ofrece una divergencia KL de 0,004043 en WikiText-2 y un 97,16 % de acuerdo top-1 con el modelo BF16 de referencia, lo que la situa en un punto de compromiso razonable entre calidad y huella de memoria para despliegues locales en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion GQA |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine 6-bit (grupo 64, OBS/GPTQ); embeddings y LM head en 8-bit; RMSNorm en BF16 |
| Idiomas soportados | no disponible en la ficha del cuantizador; el modelo base declara soporte de mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 3,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso con 36 capas, 32 cabezas de atencion de consulta y 8 de clave-valor (GQA), disenado para razonamiento, generacion de codigo, matematicas y dialogo multilingue. Qwen3 introduce un modo de razonamiento conmutables dentro de un mismo modelo: modo thinking (para tareas logicas complejas) y modo non-thinking (para dialogo general), seleccionables mediante etiquetas think en el prompt. El entrenamiento del modelo base incluye fases de preentrenamiento y postentrenamiento con alineacion de preferencias humanas (no se detalla en la informacion disponible si se empleo RLHF, DPO u otra tecnica concreta).

La cuantizacion de esta variante aplica un esquema affine de 6 bits con tamano de grupo 64 sobre las proyecciones de atencion y MLP (gate/up/down_proj), usando OBS/GPTQ para minimizar el error de reconstruccion. Las proyecciones de atencion y recurrencia se mantienen en 6 bits, mientras que los embeddings de tokens y la LM head se elevan a 8 bits y los RMSNorm permanecen en BF16. El resultado son 6,69 bits por peso efectivos y un peso total de 3,366 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo thinking y non-thinking.
- Razonamiento logico y matematicas, con mejoras declaradas por Qwen respecto a QwQ y Qwen2.5 instruct.
- Generacion de codigo y asistencia en tareas de programacion.
- Soporte de tool calling y function calling en ambos modos (thinking y non-thinking).
- Capacidades de agente para tareas de varios pasos con integracion de herramientas externas.
- Multilingue: el modelo base declara soporte de mas de 100 idiomas y dialectos, con traduccion e instrucciones multilingues.
- Alineacion de preferencias orientada a escritura creativa, role-play y seguimiento de instrucciones.
- Sin capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente local en portatiles Apple Silicon: el modelo cabe en 3,4 GB de memoria y puede ejecutarse con `mlx-lm` en equipos con 8 GB o mas de memoria unificada, lo que permite asistentes de texto sin conexion a red ni GPU dedicada.
- Generacion de codigo en entornos de desarrollo locales: con soporte de tool calling y 32.768 tokens de contexto, puede integrarse en editores o scripts de automatizacion para autocompletado, refactorizacion y generacion de tests en maquinas de desarrollo macOS.
- Atencion al cliente automatizada: la ventana de 32.768 tokens y el soporte multilingue permiten gestionar conversaciones multi-turno con historial extenso y clientes en varios idiomas.
- Agentes de automatizacion de tareas: el soporte de function calling y razonamiento multi-paso hace viable construir agentes que consulten APIs, ejecuten herramientas y encadenen decisiones dentro de un flujo local.
- Analisis de documentos largos: con la extension YaRN hasta 131.072 tokens, puede procesar informes extensos, contratos o articulos tecnicos para resumen y extraccion de informacion.
- Prototipado e investigacion en Apple Silicon: al ser una cuantizacion MLX con metricas de fidelidad publicadas (KL y acuerdo top-1 frente a BF16), es util para evaluar el impacto de la cuantizacion en tareas de investigacion sin requerir hardware NVIDIA.
- Educacion y tutoria: el modo thinking permite explicaciones paso a paso en matematicas y ciencias, mientras el modo non-thinking ofrece respuestas directas para consultas rapidas.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a Qwen/Qwen3-4B BF16 (step=1024), publicadas por Xylolabs:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,001937 | 97,88 | 0,001736 | 97,89 | no disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004043 | 97,16 | 0,003486 | 97,42 | 6/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,060429 | 89,18 | 0,067858 | 88,93 | no disponible |
| Xylolabs MLX 3-bit | 2,039 | 0,157093 | 84,89 | 0,138248 | 85,34 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada. El modelo base Qwen3-4B remite a su blog y documentacion para evaluaciones completas.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 3,4 GB para los pesos en 6 bits, mas overhead de contexto y buffers KV; con contexto largo (32K-131K) el consumo de memoria crece de forma significativa.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es un formato pensado para GPU NVIDIA; para esas plataformas conviene usar los pesos originales en safetensors o cuantizaciones GGUF.
- Cabe en GPU de consumo: si, en equipos Apple con 8 GB o mas de memoria unificada; en configuraciones de 16 GB o mas se puede trabajar con contextos mas largos.
- Opciones de despliegue: `mlx-lm` (libreria oficial para MLX); el modelo esta etiquetado con `library_name: mlx`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-6bit | 4,0B | 32.768 (131.072 con YaRN) | MLX 6-bit, Apple Silicon | Apache 2.0 | 3,366 GB; KL 0,004043 en WikiText-2 |
| Xylolabs/Qwen3-4B-MLX-8bit | 4,0B | 32.768 (131.072 con YaRN) | MLX 8-bit, Apple Silicon | Apache 2.0 | 4,274 GB; KL 0,001937 |
| Xylolabs/Qwen3-4B-MLX-4bit | 4,0B | 32.768 (131.072 con YaRN) | MLX 4-bit, Apple Silicon | Apache 2.0 | 2,318 GB; KL 0,060429 |
| Qwen/Qwen3-4B (BF16) | 4,0B | 32.768 (131.072 con YaRN) | safetensors, multiplataforma | Apache 2.0 | Referencia de calidad; requiere mas memoria |

La comparativa se limita a variantes del mismo modelo base y a su version BF16, ya que en la informacion disponible no se detallan modelos de otros autores con caracteristicas directamente comparables.

## Limitaciones y advertencias

- La cuantizacion de 6 bits introduce una divergencia no nula respecto al BF16 (KL 0,004043 en WikiText-2); en tareas sensibles a precision puede ser preferible la variante de 8 bits.
- El formato MLX esta orientado a Apple Silicon; no es directamente portable a entornos CUDA sin conversion.
- Riesgo de alucinacion inherente a modelos de 4B: en tareas de conocimiento factual o razonamiento complejo la fiabilidad es menor que en modelos de mayor tamano.
- El modelo base recomienda ajustar parametros de muestreo y usar `presence_penalty` de 1,5 para evitar repeticiones infinitas.
- La ficha del cuantizador no detalla sesgos conocidos ni evaluaciones de seguridad; deben consultarse las del modelo base Qwen3-4B.
- El soporte de 131.072 tokens requiere configuracion YaRN y consume memoria adicional; no esta activo por defecto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3-4B por si anaden condiciones adicionales.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; los datos de tamano proceden del repositorio y de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
