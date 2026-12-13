# Xylolabs/Qwen3-4B-MLX-6bit

## Resumen

Qwen3-4B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen3-4B de Alibaba Qwen, publicada por Xylolabs para su ejecucion eficiente en Apple Silicon (chips M-series). El modelo base es un transformer causal denso de 4.022 millones de parametros (3.6B sin embeddings), 36 capas y atencion GQA con 32 cabezas de consulta y 8 de clave-valor, entrenado con un contexto nativo de 32.768 tokens ampliable a 131.072 mediante YaRN.

La cuantizacion emplea el algoritmo Full-Hessian 2-pass OBS con reconstruccion por bloques, manteniendo atencion y proyecciones MLP en 6 bits (group size 64), embeddings y LM head en 8 bits, y RMSNorms en BF16. El resultado ocupa 3.366 GB (6.69 bits por peso) y conserva una divergencia KL de 0.004043 frente al BF16 en WikiText-2, con un 97,16 % de acuerdo top-1, lo que lo situa muy cerca del modelo original en calidad de generacion.

Es relevante para desarrolladores que quieran ejecutar un modelo conversacional y de razonamiento de ultima generacion en un Mac sin GPU dedicada, con licencia Apache 2.0 y soporte nativo de modo thinking, tool calling y mas de 100 idiomas heredados del Qwen3 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion GQA |
| Parametros totales | 4.022.468.096 (4.0B; 3.6B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine 6 bits (atencion y MLP, group size 64); 8 bits en embeddings y LM head; BF16 en RMSNorms |
| Idiomas soportados | mas de 100 idiomas y dialectos (heredado de Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3.366 GB, 6.69 bits por peso |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso con 36 capas, normalizacion RMSNorm, activacion SwiGLU en el MLP y atencion con grouped-query attention (32 cabezas Q, 8 cabezas KV). Qwen3 se entreno en dos fases (pretraining y post-training) e incorpora un modo thinking con etiquetas think que permite alternar entre razonamiento extendido y respuesta directa dentro del mismo modelo. El post-training incluye alineamiento de preferencias humanas orientado a escritura creativa, role-playing, dialogo multi-turno y seguimiento de instrucciones, ademas de refuerzo de capacidades de agente y tool calling.

La version de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con Full-Hessian 2-pass OBS (Optimal Brain Surgeon) y reconstruccion por bloques sobre los pesos BF16 del commit fijado `1cfa9a720891` de Qwen/Qwen3-4B. La asignacion de precision es mixta: atencion y proyecciones MLP a 6 bits, embeddings y LM head a 8 bits, y capas de normalizacion en BF16. Esta estrategia preserva mejor la calidad que una cuantizacion uniforme, como refleja la KL de 0.004 frente al original.

## Capacidades

- Generacion de texto conversacional multi-turno con alineamiento de preferencias humanas.
- Razonamiento logico, matematicas y generacion de codigo, con modo thinking activable mediante etiquetas think.
- Cambio dinamico entre modo thinking (razonamiento profundo) y modo no-thinking (dialogo eficiente) en el mismo modelo.
- Tool calling y function calling para integracion con herramientas externas.
- Capacidades de agente y razonamiento multi-paso, incluido en tareas complejas de agente.
- Soporte multilingue de mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Escritura creativa, role-playing y seguimiento de instrucciones.
- Inferencia optimizada en Apple Silicon via mlx-lm.

## Casos de uso

- Asistente de desarrollo local en Mac: ejecutar el modelo con `mlx_lm.generate` para autocompletado, explicacion de codigo y refactorizacion sin conexion ni GPU dedicada, aprovechando los 3.4 GB de pesos que caben en memoria unificada.
- Atencion al cliente automatizada: gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto nativo (131.072 con YaRN) para mantener historial largo de cliente y politicas de empresa en el mismo prompt.
- Agente con tool calling en pipelines internos: conectar el modelo a APIs de CRM, calendario o busqueda mediante function calling y modo thinking para planificar pasos intermedios.
- Generacion de codigo en produccion ligera: integrar en scripts de CI/CD o pre-commit hooks que analicen diffs y sugieran correcciones, usando el modo no-thinking para baja latencia.
- Procesamiento de documentos multilingues: traduccion y resumen de contratos o informes en mas de 100 idiomas, con contexto suficiente para documentos de decenas de paginas.
- Prototipado de investigacion en razonamiento: comparar el comportamiento del modo thinking frente al no-thinking en tareas de matematicas y logica sin coste de API, con licencia Apache 2.0.
- Educacion y tutoria: explicaciones paso a paso con razonamiento visible (etiquetas think) para estudiantes, ejecutandose en portatiles Apple sin infraestructura cloud.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son de fidelidad de cuantizacion frente al modelo BF16 (step=1024):

| Cuantizacion | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 (%) | KL held-out | Top-1 held-out (%) | Answer check |
|---|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4.274 | 0.001937 | 97.88 | 0.001736 | 97.89 | no disponible |
| Xylolabs MLX 6-bit | 3.366 | 0.004043 | 97.16 | 0.003486 | 97.42 | 6/7 |
| Xylolabs MLX 4-bit | 2.318 | 0.060429 | 89.18 | 0.067858 | 88.93 | no disponible |
| Xylolabs MLX 3-bit | 2.039 | 0.157093 | 84.89 | 0.138248 | 85.34 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion concreta. El autor remite a BENCHMARKS.md del repositorio para la comparacion completa con rivales de la comunidad y baselines RTN.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3.4 GB para los pesos en 6 bits, mas overhead de contexto y KV cache; con 32.768 tokens de contexto el consumo adicional puede situarse en varios GB segun lote.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en Mac consumer: cualquier Mac con 8 GB o mas de memoria unificada puede ejecutarlo; 16 GB recomendable para contextos largos.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python). No compatible directamente con vLLM, TGI ni llama.cpp por el formato MLX; para esos motores habria que usar los pesos originales de Qwen o conversiones GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple concreto.
- Alternativas de cuantizacion del mismo autor: 8-bit (4.274 GB), 4-bit (2.318 GB) y 3-bit (2.039 GB) para entornos con memoria muy limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-6bit | 4.0B | 32.768 (131.072 YaRN) | MLX 6-bit | Apache 2.0 | Objetivo Apple Silicon; KL 0.004 |
| Xylolabs/Qwen3-4B-MLX-8bit | 4.0B | 32.768 (131.072 YaRN) | MLX 8-bit | Apache 2.0 | Mayor fidelidad (KL 0.0019), 4.274 GB |
| Xylolabs/Qwen3-4B-MLX-4bit | 4.0B | 32.768 (131.072 YaRN) | MLX 4-bit | Apache 2.0 | Menor tamano (2.318 GB), KL 0.060 |
| Qwen/Qwen3-4B (original) | 4.0B | 32.768 (131.072 YaRN) | safetensors BF16 | Apache 2.0 | Referencia de calidad; requiere mas memoria |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce degradacion medible: KL de 0.004 y 97,16 % de acuerdo top-1 frente al BF16, con 6/7 en la comprobacion de respuesta; no es identico al original.
- El formato MLX solo funciona en Apple Silicon con `mlx-lm`; no es portable a CUDA, ROCm ni CPU generica sin reconversion.
- Riesgo de repeticiones infinitas en generacion: la model card de Qwen3 recomienda ajustar los parametros de muestreo y fijar `presence_penalty` a 1.5.
- Riesgo de alucinacion inherente al modelo base, especialmente en modo no-thinking y en tareas factuales; no hay mitigacion especifica en esta cuantizacion.
- Sesgos conocidos del modelo base Qwen3 no documentados en la informacion disponible; se recomienda evaluacion propia antes de produccion.
- El contexto nativo es de 32.768 tokens; superar esa longitud requiere configuracion YaRN y puede degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias de MLX.
- El repositorio tiene pocas descargas (255) y cero likes en el momento de la consulta; es una cuantizacion de terceros, no oficial de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Cuantizacion 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Repositorio de la herramienta de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper MLX (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper Qwen3 (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
