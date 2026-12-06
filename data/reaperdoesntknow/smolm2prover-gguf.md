# reaperdoesntknow/SMOLM2Prover-GGUF

## Resumen

SMOLM2Prover es un ajuste fino (SFT) del modelo SmolLM2-CoT-360M de Hugging Face, especializado en la generación de demostraciones matemáticas y razonamiento paso a paso (chain of thought). Lo desarrolla el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC, y se distribuye en formato GGUF cuantizado para su uso con llama.cpp, Ollama y LM Studio. Con 361,8 millones de parámetros, es un modelo de bolsillo pensado para ejecutarse en CPU y hardware de gama baja.

El modelo parte de la arquitectura LlamaForCausalLM de SmolLM2 (32 capas, dimensión de embedding 960, atención con GQA de 15 cabezas de consulta y 5 de clave/valor) y se entrena sobre el dataset AI-MO/NuminaMath-1.5, orientado a problemas matemáticos y demostraciones. Su ventana de contexto es de 8192 tokens, suficiente para problemas de cálculo y lógica de extensión media.

Su relevancia práctica radica en el tamaño: el archivo cuantizado Q4_K_M ocupa solo 258 MB, lo que permite desplegarlo en dispositivos con recursos muy limitados. No obstante, conviene tratarlo como un experimento de investigación más que como un modelo de producción, dado el escaso soporte documental y la ausencia de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16 (sin cuantizar) y Q4_K_M (5,94 bits por peso) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo original) |
| Dimension de embedding | 960 |
| Numero de capas | 32 |
| Cabezas de atencion | 15 (Q), 5 (KV) con GQA |
| Tamano del repo | 1,0 GB |
| Modelo base | prithivMLmods/SmolLM2-CoT-360M |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia SmolLM2, con 32 capas, dimensión oculta de 960 y atención con grouped-query attention (15 cabezas de consulta frente a 5 de clave/valor), lo que reduce el coste de memoria del KV cache. Se ha ajustado mediante SFT (supervised fine-tuning) con la librería TRL sobre el dataset AI-MO/NuminaMath-1.5, un corpus de problemas matemáticos con soluciones razonadas. El modelo base ya incorpora un ajuste previo orientado a chain of thought, de modo que este segundo ajuste refuerza el estilo de demostración paso a paso.

La model card menciona que el desarrollo se enmarca en el marco teórico "Discrepancy Calculus" del autor, una propuesta de análisis del error de entrenamiento que no aporta detalles verificables sobre hiperparámetros, número de tokens de entrenamiento, composición exacta del dataset ni si hubo RLHF o DPO. No se documentan innovaciones técnicas de inferencia (decodificación especulativa, atención lineal, etc.). La información sobre el proceso de entrenamiento es, por tanto, escasa y no verificable de forma independiente.

## Capacidades

- Generación de texto en inglés con razonamiento paso a paso (chain of thought) orientado a matemáticas.
- Resolución de problemas de cálculo, lógica y demostraciones matemáticas elementales.
- Formato conversacional (etiqueta `conversational` en Hugging Face).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del CoT.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No dispone de visión, audio ni otras modalidades.
- No se documenta un modo "thinking" explícito con etiquetas think; el razonamiento se produce como texto CoT.

## Casos de uso

- Asistencia educativa en matemáticas: el modelo puede generar explicaciones paso a paso de problemas de cálculo y lógica para estudiantes, aprovechando su ajuste sobre NuminaMath y su formato CoT; su tamaño permite integrarlo en entornos con hardware modesto.
- Prototipado de tutores automáticos en local: al caber en 258 MB en Q4_K_M, se puede desplegar en portátiles o Raspberry Pi para experimentar con diálogos de resolución de problemas sin depender de la nube.
- Generación de borradores de demostraciones: útil como primer paso para que un humano revise y complete demostraciones matemáticas sencillas, dado su contexto de 8192 tokens.
- Filtrado y clasificación de problemas matemáticos: puede generar razonamientos que ayuden a etiquetar o verificar la dificultad de ejercicios en pipelines de datos educativos.
- Investigación sobre destilación y ajuste fino: sirve como caso de estudio de SFT sobre un modelo base pequeño con un dataset matemático concreto, para comparar metodologías.
- Pruebas de concepto de razonamiento en dispositivos edge: su reducido consumo de memoria permite validar flujos de generación CoT en entornos con CPU y sin GPU.
- Experimentación con llama.cpp y Ollama: útil para desarrolladores que quieran probar el ecosistema GGUF con un modelo pequeño antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo F16 (692 MB) requiere aproximadamente 1 GB de memoria; el Q4_K_M (258 MB) puede ejecutarse con menos de 1 GB, incluso en CPU.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 o superior es más que suficiente. También funciona en CPU sin GPU dedicada.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (mediante Modelfile), LM Studio, y cualquier runtime compatible con GGUF. El modelo original en safetensors puede cargarse con transformers.
- Latencia y throughput: no disponibles en la información proporcionada. Dado el tamaño, se espera una latencia baja en CPU y muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SMOLM2Prover (este) | 361,8 M | 8192 | Apache 2.0 | GGUF, safetensors | Ajuste SFT sobre NuminaMath-1.5 |
| SmolLM2-CoT-360M (base) | 361,8 M | no disponible | Apache 2.0 | safetensors | Modelo base con CoT; sin ajuste específico de demostraciones |
| Qwen2.5-Math-1.5B | 1,5 B | 32 768 | Apache 2.0 | safetensors, GGUF | Modelo matemático mayor y con más contexto, pero más exigente en hardware |
| DeepSeek-Math-7B | 7 B | 4096 | no disponible | safetensors | Mucho mayor; requiere GPU dedicada |

La comparación con Qwen2.5-Math-1.5B y DeepSeek-Math-7B es orientativa: no se dispone de benchmarks del SMOLM2Prover que permitan una comparación cuantitativa de rendimiento. La principal ventaja del SMOLM2Prover es su huella mínima (258 MB en Q4_K_M), a costa de una capacidad muy inferior.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste sobre un dataset matemático en inglés, puede presentar sesgos de dominio y de idioma.
- Riesgo de alucinación: alto en un modelo de 360 M de parámetros; las demostraciones generadas deben verificarse siempre por un humano.
- Limitaciones de contexto e idioma: solo inglés y 8192 tokens; no apto para textos largos ni para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y del dataset NuminaMath-1.5, así como las condiciones de la licencia del modelo original.
- Caveat para producción: la documentación es escasa y no hay benchmarks publicados; el marco teórico "Discrepancy Calculus" del autor no aporta garantías verificables de calidad. No se recomienda para producción sin una evaluación propia exhaustiva.
- El modelo está pensado para investigación y experimentación; su tamaño limita la fiabilidad en problemas matemáticos complejos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo original: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Discrepancy Calculus (paper): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale (paper): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Perfil del autor: https://huggingface.co/reaperdoesntknow
