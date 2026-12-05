# Xylolabs/Qwen3-4B-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-MLX-6bit es una cuantizacion en formato MLX affine de 6 bits del modelo denso Qwen/Qwen3-4B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer causal denso de 4.022 millones de parametros (3.6B no-embedding) con 36 capas y atencion GQA (32 cabezas Q, 8 KV), entrenado con pretraining y post-training orientados a razonamiento, instrucciones, agentes y multilingue.

La relevancia de esta ficha concreta es la cuantizacion: Xylolabs aplica una tecnica de cuantizacion post-entrenamiento basada en Full-Hessian 2-pass OBS con reconstruccion por bloques, que preserva la fidelidad respecto al BF16 original mucho mejor que una cuantizacion RTN ingenua. El resultado son 3.366 GB de pesos a 6.69 bits por peso, con una divergencia KL de 0.004043 en WikiText-2 y un 97.16% de acuerdo top-1, lo que lo situa como una opcion practica para inferencia local en Macs con memoria unificada limitada.

El modelo hereda del Qwen3-4B original el soporte de modo thinking y non-thinking conmutables, tool calling, agentes multi-paso y mas de 100 idiomas. La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion GQA |
| Parametros totales | 4.022.468.096 (4.0B); 3.6B no-embedding |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine 6-bit (grupo 64) para proyecciones; 8-bit para embeddings y LM head; RMSNorm en BF16 |
| Idiomas soportados | mas de 100 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Capas | 36 |
| Cabezas de atencion | 32 Q / 8 KV (GQA) |
| Tamano del repo | 3.4 GB (pesos: 3.366 GB, 6.69 bpw) |
| Libreria | mlx-lm |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso con 36 capas, atencion con query-key normalization, RoPE y GQA con 32 cabezas de query y 8 de key/value. El entrenamiento combina una fase de pretraining a gran escala seguida de post-training con datos de instrucciones, alineamiento de preferencias y refuerzo orientado a razonamiento, lo que habilita el modo thinking (cadenas de razonamiento largas para matematicas, codigo y logica) y el modo non-thinking (dialogo general eficiente) dentro del mismo modelo.

La contribucion especifica de esta publicacion es la cuantizacion: Xylolabs aplica Full-Hessian 2-pass OBS (Optimal Brain Surgeon) con reconstruccion por bloques sobre las proyecciones de atencion y MLP en 6 bits con grupo de 64, mantiene embeddings y LM head en 8 bits y deja las RMSNorm en BF16. Esta precision mixta reduce el error de cuantizacion en las capas mas sensibles. El resultado es un checkpoint MLX compatible con mlx-lm, pensado para ejecucion en Apple Silicon con memoria unificada.

## Capacidades

- Generacion de texto y dialogo multi-turno con contexto de hasta 32.768 tokens nativos (131.072 con YaRN).
- Razonamiento explicito en modo thinking: matematicas, logica y codigo con cadenas de razonamiento.
- Modo non-thinking para respuestas directas y de baja latencia.
- Generacion de codigo en multiples lenguajes y soporte de tool calling / function calling.
- Capacidades de agente: razonamiento multi-paso e integracion con herramientas externas en ambos modos.
- Multilingue: mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Escritura creativa, role-play y seguimiento de instrucciones complejas.
- Conmutacion entre thinking y non-thinking dentro del mismo modelo (etiquetas think).

## Casos de uso

- Asistente de codigo local en Mac: con 3.366 GB de pesos, el modelo cabe en un MacBook con 8-16 GB de memoria unificada y permite autocompletado, explicacion de codigo y refactorizacion sin enviar codigo a la nube.
- Atencion al cliente en dispositivo: el contexto de 32.768 tokens permite gestionar conversaciones multi-turno con historial largo e integrar tool calling para consultas a APIs internas.
- Procesamiento de documentos en local: resumen y extraccion de informacion de contratos o informes de hasta decenas de miles de tokens usando YaRN para extender el contexto.
- Agentes automatizados de escritorio: el soporte de function calling y razonamiento multi-paso permite construir agentes que ejecuten tareas sobre herramientas locales en entornos macOS.
- Traduccion y localizacion multilingue: cobertura de mas de 100 idiomas con instrucciones de estilo, util para pipelines de traduccion en lote.
- Prototipado e investigacion en Apple Silicon: al ser un checkpoint MLX nativo, sirve para experimentar con tecnicas de cuantizacion y evaluar la degradacion respecto al BF16 en tareas reales.
- Educacion y tutoria: modo thinking para explicar paso a paso problemas de matematicas y ciencias, con la ventaja de ejecutarse sin conexion.

## Benchmarks y rendimiento

Resultados de fidelidad frente al Qwen3-4B BF16 publicados por el autor (KL divergence menor es mejor; top-1 es acuerdo de token contra BF16, step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4.274 | 0.001937 | 97.88 | 0.001736 | 97.89 | no disponible |
| Xylolabs MLX 6-bit | 3.366 | 0.004043 | 97.16 | 0.003486 | 97.42 | 6/7 |
| Xylolabs MLX 4-bit | 2.318 | 0.060429 | 89.18 | 0.067858 | 88.93 | no disponible |
| Xylolabs MLX 3-bit | 2.039 | 0.157093 | 84.89 | 0.138248 | 85.34 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion concreta. Los benchmarks del modelo base Qwen3-4B se pueden consultar en el blog y repositorio oficiales de Qwen.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 3.4-4 GB para los pesos en 6 bits; se recomienda al menos 8 GB de memoria unificada para dejar margen a KV cache y contexto.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es un checkpoint para CUDA sin conversion previa.
- GPU consumer: cabe en Macs con 8 GB o mas de memoria unificada; en GPUs NVIDIA requeriria conversion a otro formato (por ejemplo GGUF) porque el formato nativo es MLX.
- Despliegue: mlx-lm (comando `mlx_lm.generate` o API Python); Ollama y llama.cpp no consumen directamente safetensors MLX, habria que reconvertir.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple Silicon y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-6bit | 4.0B | 32.768 (131.072 YaRN) | MLX 6-bit | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-4B-MLX-4bit | 4.0B | 32.768 (131.072 YaRN) | MLX 4-bit | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-4B-MLX-8bit | 4.0B | 32.768 (131.072 YaRN) | MLX 8-bit | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-4B | 4.0B | 32.768 (131.072 YaRN) | BF16 | Apache 2.0 | Hugging Face (transformers) |

Frente al 4-bit, el 6-bit multiplica por 15 la fidelidad en KL (0.004 frente a 0.060) a costa de 1 GB adicional. Frente al 8-bit, sacrifica algo de fidelidad a cambio de 0.9 GB menos. El BF16 original requiere aproximadamente 8 GB y no es practico en Macs de gama baja.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion respecto al BF16; el 6-bit mantiene un 97.16% de acuerdo top-1, pero tareas sensibles pueden verse afectadas.
- Riesgo de alucinacion inherente al modelo base, especialmente en modo non-thinking y en dominios poco representados.
- El modo thinking puede generar cadenas de razonamiento largas que consumen muchos tokens y aumentan la latencia.
- El contexto nativo es de 32.768 tokens; superarlo requiere activar YaRN, lo que puede degradar la calidad.
- La model card del autor no documenta sesgos especificos; aplican los sesgos conocidos del modelo base Qwen3-4B.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y las dependencias de mlx-lm.
- El checkpoint es exclusivamente MLX; no es directamente usable en CUDA, vLLM o TGI sin reconversion.
- El autor advierte sobre repeticiones sin fin en el modelo base y recomienda `presence_penalty` de 1.5 y los parametros de muestreo de las buenas practicas de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper OBS: https://arxiv.org/abs/2309.00071
- Paper Qwen3: https://arxiv.org/abs/2505.09388
