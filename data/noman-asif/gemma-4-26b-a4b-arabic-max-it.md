# noman-asif/Gemma-4-26B-A4B-Arabic-Max-It

## Resumen

Gemma-4-26B-A4B-Arabic-Max-It es un ajuste fino especializado en arabe del modelo google/gemma-4-26B-A4B-it, desarrollado por Noman Asif. Se trata de un modelo de arquitectura Sparse Mixture-of-Experts (MoE) con 128 expertos enrutados, 25,8 mil millones de parametros totales y aproximadamente 3,8 mil millones de parametros activos por token. Su objetivo es maximizar la calidad en lengua arabe (incluyendo gramatica, cultura y dialecto saudí) sin sacrificar las capacidades generales de razonamiento, matematicas y codigo del modelo base.

El modelo se presenta como la variante "Max" de la familia Gemma-4-Arabic, orientada a obtener la maxima precision en tareas arabes de tipo legal, medico y gramatical, manteniendo el rendimiento en suites de razonamiento general como GPQA-Diamond o AIME-2026. Segun la model card, alcanza un 81,95% en MadinahQA (frente al 65,98% del base) y un 90,42% en MMMLU-Ar, con un 83,33% en GPQA-Diamond y un 89,17% en AIME-2026 en modo thinking.

El entrenamiento combina una fase de SFT sobre 30.000 filas de un dataset propio de razonamiento e instrucciones en arabe, seguida de una fase de DPO sobre 6.000 pares de preferencias. El modelo se distribuye bajo licencia Apache 2.0, soporta los idiomas arabe e ingles y esta pensado para despliegue en produccion con vLLM sobre GPU de clase A100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Mixture-of-Experts (128 expertos enrutados), transformer |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor menciona QLoRA en el pipeline de entrenamiento) |
| Idiomas soportados | arabe (ar), ingles (en); incluye dialecto saudí |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 51,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con capa MoE dispersa de 128 expertos enrutados. Con 25,8B parametros totales pero solo ~3,8B activos por token, el coste computacional de inferencia se aproxima al de un modelo denso de ese tamano, mientras que la capacidad representacional se acerca a la de un modelo mucho mayor. El autor reporta el uso de QLoRA en el pipeline de ajuste, lo que permite entrenar sobre el modelo base con requisitos de memoria reducidos.

El proceso de especializacion consta de dos etapas: una primera fase de SFT supervisado sobre el dataset noman-asif/Arabic-Reasoning-Instruct-30k (30.000 filas), orientada a instrucciones y razonamiento en arabe, y una segunda fase de DPO sobre noman-asif/Arabic-Preference-DPO-6k (6.000 pares de preferencias) para alinear las respuestas con preferencias humanas. El modelo conserva el modo thinking (chain-of-thought) del base, que se activa en las evaluaciones de razonamiento y matematicas. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de los nombres y tamanos de los mismos.

## Capacidades

- Generacion de texto conversacional en arabe e ingles, con enfasis en registro formal (MSA) y dialecto saudí.
- Razonamiento en modo thinking con cadena de pensamiento explicita, evaluado en GPQA-Diamond y AIME-2026.
- Razonamiento matematico de competicion (AIME-2026: 89,17% en avg@4).
- Generacion de codigo (LiveCodeBench-v6: 73,14% pass@1).
- Conocimiento y razonamiento en dominios arabes especializados: derecho, medicina y contabilidad (MMMLU-Ar: 90,42%).
- Gramatica y lengua arabe (MadinahQA: 81,95%).
- Comprension de cultura arabe y saudí (ACVA: 82,04% en 5-shot).
- Capacidades de seguridad y etica en arabe (AraTrust: 89,90%).
- Procesamiento image-text-to-text segun los tags del repositorio (hereda la modalidad del base Gemma 4).
- Compatible con endpoints de inferencia y con vLLM para despliegue en produccion.
- Soporte de tool calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno en arabe formal y dialecto saudí con alta correccion gramatical, adecuado para sectores bancario, telecomunicaciones y e-commerce en la peninsula arabiga.
- Asistencia legal y contable en arabe: con un 90,42% en MMMLU-Ar (derecho, medicina y contabilidad), es util para resumir contratos, responder consultas normativas o apoyar la revision documental en estudios juridicos y despachos fiscales.
- Tutoria linguistica y correccion gramatical: su 81,95% en MadinahQA lo hace apropiado para herramientas de ensenanza de arabe, correccion de textos y normalizacion de registro.
- Generacion de codigo en entornos bilingues: con 73,14% en LiveCodeBench-v6, puede integrarse en asistentes de programacion que atiendan a desarrolladores araboparlantes con instrucciones en arabe.
- Razonamiento matematico y STEM: su 89,17% en AIME-2026 permite usarlo en plataformas educativas de matematicas avanzadas o en validacion de calculos cientificos.
- Moderacion y evaluacion de seguridad en arabe: con 89,90% en AraTrust, puede emplearse como clasificador o generador de respuestas seguras en plataformas de contenido araboparlante.
- Despliegue en produccion multi-usuario: segun las mediciones del autor con vLLM sobre una A100 80GB, soporta hasta 50 usuarios concurrentes con ~2.372 tok/s de throughput total y TTFT mediano de ~909 ms.
- Localizacion de contenido: traduccion y adaptacion cultural de materiales al arabe saudí, apoyandose en su conocimiento de ACVA.

## Benchmarks y rendimiento

Resultados reportados en la model card (modo thinking donde se indica):

| Benchmark | Metrica | Modo | Gemma-4-26B-A4B-it | Arabic-Max-It |
|---|---|---|---|---|
| ArabicMMLU (40 materias) | acc_norm | 0-shot | 76,51 | 77,05 |
| MadinahQA | acc_norm | 0-shot | 65,98 | 81,95 |
| AlGhafa | acc_norm | 0-shot | 76,92 | 77,12 |
| ACVA | acc_norm | 5-shot | 81,82 | 82,04 |
| EXAMS-AR | acc_norm | 0-shot | 59,96 | 59,78 |
| AraTrust | acc_norm | 0-shot | 91,65 | 89,90 |
| MMMLU-Ar | accuracy | 0-shot (Thinking) | 90,04 | 90,42 |
| MMLU-Pro | exact_match | 5-shot (Thinking) | 79,44 | 78,02 |
| GPQA-Diamond | accuracy | 0-shot (Thinking) | 79,29 | 83,33 |
| AIME-2026 | avg@4 | 0-shot (Thinking) | 89,17 | 89,17 |
| LiveCodeBench-v6 | pass@1 | 0-shot (Thinking) | 73,14 | 73,14 |

Rendimiento de servicio con vLLM en 1x NVIDIA A100 80GB PCIe (512 tokens de prompt arabe, 256 generados, bfloat16):

| Usuarios concurrentes | TTFT mediano | Velocidad por usuario | Throughput total | VRAM activa |
|---|---|---|---|---|
| 1 | 48,4 ms | 131,0 tok/s | 131,0 tok/s | 49,9 GB (63,0%) |
| 10 | 258,6 ms | 70,0 tok/s | 699,5 tok/s | 51,5 GB (65,0%) |
| 30 | 688,6 ms | 53,3 tok/s | 1.600,1 tok/s | 55,1 GB (69,5%) |
| 40 | 909,1 ms | 59,3 tok/s | 2.372,3 tok/s | 56,9 GB (71,8%) |

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 49,9 GB activos en una A100 80GB segun las mediciones del autor (los pesos en safetensors ocupan 51,6 GB en el repo).
- GPU recomendadas: NVIDIA A100 80GB (medida oficial), H100 80GB para mayor throughput; el modelo no cabe en GPU de consumo de 24 GB en bfloat16.
- Cuantizacion: no se publican pesos GGUF ni cuantizaciones oficiales; para GPU de consumo seria necesario cuantizar a 4-8 bits, lo que reduciria el modelo a un rango de ~13-26 GB, aunque no hay datos de rendimiento publicados en ese regimen.
- Despliegue: vLLM (soportado y medido por el autor, con tensor_parallel_size=1), transformers; Ollama/llama.cpp requeririan conversion a GGUF no disponible en el repo.
- Latencia: TTFT de 48,4 ms con un usuario y 131 tok/s por usuario; con 10 usuarios concurrentes, 258,6 ms de TTFT y 70 tok/s por usuario.
- Throughput maximo medido: 2.372 tok/s totales con 40 usuarios concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | MadinahQA | MMMLU-Ar | Licencia |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Arabic-Max-It | 25,8B / ~3,8B | no disponible | 81,95 | 90,42 | Apache 2.0 |
| Gemma-4-26B-A4B-it (base) | 25,8B / ~3,8B | no disponible | 65,98 | 90,04 | Apache 2.0 |
| Gemma-4-26B-A4B-Arabic-It | 25,8B / ~3,8B | no disponible | 68,20 | 90,29 | Apache 2.0 |
| Gemma-4-E4B-Arabic-Max-It | 4,5B / 4,0B (denso) | no disponible | 73,82 | 74,84 | Apache 2.0 |

La comparativa se limita a la propia familia Gemma-4-Arabic del autor, ya que no se dispone de datos de otros modelos arabes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un ajuste fino de un modelo base de Google; hereda los sesgos presentes en los datos de preentrenamiento del base, no documentados en la model card.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en dominios legales y medicos donde el modelo puede producir respuestas plausibles pero incorrectas; se recomienda validacion humana en esos casos.
- La especializacion en dialecto saudí puede reducir la calidad en otros dialectos arabes (magrebi, egipcio, levantino) no cubiertos explicitamente por los datasets de entrenamiento.
- El rendimiento en benchmarks generales (MMLU-Pro, EXAMS-AR, AraTrust) es ligeramente inferior al del base en algunos casos, lo que sugiere un posible olvido catastrofico parcial tras el ajuste.
- No se publican datos sobre longitud de contexto, cuantizaciones oficiales ni soporte de tool calling; verificar antes de usarlo en pipelines que dependan de esas capacidades.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma-4 puede estar sujeto a terminos adicionales de Google que conviene revisar.
- El modelo tiene 641 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.
- Los benchmarks y mediciones de vLLM proceden exclusivamente del autor, sin replicacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-Max-It
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante balanced: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-It
- Variante compacta Max: https://huggingface.co/noman-asif/Gemma-4-E4B-Arabic-Max-It
- Variante compacta balanced: https://huggingface.co/noman-asif/Gemma-4-E4B-Arabic-It
- Dataset SFT: https://huggingface.co/datasets/noman-asif/Arabic-Reasoning-Instruct-30k
- Dataset DPO: https://huggingface.co/datasets/noman-asif/Arabic-Preference-DPO-6k
- Repositorio de codigo y pipeline: https://github.com/nnoman-asif/Gemma-4-Arabic
- Perfil del autor: https://huggingface.co/noman-asif
