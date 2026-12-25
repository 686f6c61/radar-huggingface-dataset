# SS-Labs/Synapse-2-35B

## Resumen
Synapse-2-35B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por SS-Labs, construido como un adaptador sobre el modelo base Qwen/Qwen4-35B-A3B. Su principal propuesta tecnica es una arquitectura hibrida de memoria constante O(1) en las 40 capas: convierte la atencion global residual en un estado activo fijo de 26,25 MB por secuencia (46,37 MB de buffer preasignado total), eliminando el crecimiento del KV cache (0,00 MB por token). Con 35B parametros totales y aproximadamente 3B activos por token, resuelve el problema del consumo de memoria en contextos largos sin renunciar a capacidades de razonamiento.

Es relevante ahora porque se posiciona como alternativa a modelos hibridos como NVIDIA Nemotron-3-Nano-30B-A3B, Moonshot Kimi-Linear-48B-A3B, TII Falcon-H1-34B y RWKV-7, manteniendo memoria plana en todas las capas donde estos aun dejan un 10-25% de atencion global con KV cache creciente. Ademas, ofrece razonamiento directo en una sola pasada sin tokens de etiquetas think (0 scratchpad tokens), con resultados declarados de 96,21% en GSM8K, 93,60% en MATH-500 y 92,07% en HumanEval.

Licencia Apache 2.0, pesos en safetensors, solo en ingles y 192 descargas desde su publicacion el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid sparse Mixture-of-Experts con memoria constante O(1), atencion lineal y fast-weight synaptic state (Synapse2ForCausalLM) |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 2,9 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento
Synapse-2-35B es un Mixture-of-Experts disperso hibrido de 40 capas. Cada capa con atencion completa residual se convirtio en una atencion activa fija de 26,25 MB por secuencia mas un estado sinaptico de pesos rapidos (fast-weight), con un buffer preasignado total de 46,37 MB por secuencia. El resultado es un consumo de memoria constante en todas las capas, con 0,00 MB por token de crecimiento de KV cache, frente al 10-25% de capas de atencion global que aun conservan Nemotron-3-Nano, Kimi-Linear y Falcon-H1. En cada token se activan aproximadamente 3B de los 35B parametros.

El modelo se construye como adaptador sobre Qwen/Qwen4-35B-A3B. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card destaca la generacion directa en una sola pasada sin tokens de etiquetas think y publica 15.117 trazas de evaluacion en el directorio eval_traces/ para verificar los resultados. El throughput batcheado declarado es de 550+ tok/s.

## Capacidades
- Generacion de texto en ingles con razonamiento directo en una sola pasada, sin tokens de etiquetas think.
- Razonamiento matematico competitivo: 96,21% en GSM8K, 93,60% en MATH-500, 50,00% en AIME 2026 y 33,33% en HMMT Feb 2026.
- Generacion de codigo: 92,07% pass@1 en HumanEval.
- Razonamiento cientifico y de conocimiento general: 80,12% en MMLU-Pro y 70,71% en GPQA Diamond.
- Seguimiento de instrucciones: 83,55% Prompt-Level Loose en IFEval y 29,00% en IFBench.
- Memoria constante en contextos largos, adecuada para conversaciones multi-turno prolongadas sin crecimiento de KV cache.
- No consta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno muy largas con memoria constante (46,37 MB de buffer por secuencia, sin crecimiento por token), lo que evita el coste de KV cache creciente en sesiones extensas.
- Generacion de codigo en produccion: con 92,07% pass@1 en HumanEval, puede integrarse en pipelines de revision y autocompletado de codigo; no consta soporte de tool calling en la informacion disponible.
- Tutoria matematica y resolucion de problemas: los resultados en GSM8K, MATH-500 y competiciones AIME/HMMT permiten asistir en ejercicios escolares y de olimpiadas con respuestas directas sin razonamiento visible intermedio.
- Procesamiento de documentos extensos: la ventana de memoria fija hace viable alimentar prompts largos y repetitivos en despliegues con presupuesto de VRAM acotado, sin que el coste crezca con la longitud.
- Servicios de inferencia de alto throughput: el ratio de ~3B parametros activos y los 550+ tok/s batcheados lo hacen adecuado para despliegues con multiples peticiones concurrentes en GPU moderadas.
- Evaluacion de investigacion en arquitecturas hibridas: los 15.117 traces publicados en eval_traces/ permiten reproducir y auditar los resultados como baseline para modelos de memoria constante.
- Clasificacion y extraccion de informacion en ingles: como generador de texto general con seguimiento de instrucciones (83,55% en IFEval), sirve para tareas de resumen y reformulacion en dominio ingles.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index de la model card (verificados = false):

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K | pass@1 (0 etiquetas think) | 96,21% |
| MATH-500 | pass@1 (0 etiquetas think) | 93,60% |
| HumanEval | pass@1 (0 etiquetas think) | 92,07% |
| IFEval | Prompt-Level Loose | 83,55% (80,78% Strict) |
| MMLU-Pro | pass@1 (0 etiquetas think) | 80,12% |
| GPQA Diamond | pass@1 (0 etiquetas think) | 70,71% |
| AIME 2026 | pass@1 (0 etiquetas think) | 50,00% |
| HMMT Feb 2026 | pass@1 (0 etiquetas think) | 33,33% |
| IFBench | Prompt-Level Loose | 29,00% |

Comparaciones declaradas por el autor en la model card: MMLU-Pro 80,12% frente a 73,6% de OpenAI gpt-oss-20b y 78,0% de Mistral Small 4; MATH-500 93,60% frente a 85,0% de DeepSeek-V3.2 (685B-A37B, Non-Thinking); HumanEval 92,07% frente a 76,8% de Google Gemma 4 (31B Dense).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el repo ocupa 2,9 GB en safetensors, pero no consta el desglose por precision ni el tamano completo de los 35B parametros.
- Estado activo de memoria: 26,25 MB por secuencia de atencion y 46,37 MB de buffer preasignado total, con 0,00 MB por token de crecimiento de KV cache.
- GPU recomendadas: no disponibles. No se especifican modelos (A100, H100, RTX 4090, etc.) en la informacion.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (biblioteca declarada). No consta soporte confirmado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 550+ tok/s en modo batcheado, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria KV | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synapse-2-35B (SS-Labs) | 35B total / ~3B activos | O(1) en 40 capas, 0 MB/tok | 80,12% | Apache 2.0 | Hugging Face (SS-Labs/Synapse-2-35B) |
| NVIDIA Nemotron-3-Nano | 30B-A3B | 10-25% capas con KV creciente | no disponible | no disponible | no disponible |
| Moonshot Kimi-Linear | 48B-A3B | 10-25% capas con KV creciente | no disponible | no disponible | no disponible |
| TII Falcon-H1 | 34B | 10-25% capas con KV creciente | no disponible | no disponible | no disponible |
| RWKV-7 | no disponible | O(1) | no disponible (GPQA 33,7%) | no disponible | no disponible |
| OpenAI gpt-oss-20b | 20B | no disponible | 73,6% | no disponible | no disponible |

Nota: los valores de los modelos comparados provienen de las afirmaciones de la model card de Synapse-2-35B; no se dispone de datos independientes verificados.

## Limitaciones y advertencias
- Solo soporta ingles; no consta capacidad multilingue.
- Todos los benchmarks tienen el campo verified a false: son resultados declarados por el autor y no verificados de forma independiente.
- No se documenta la longitud de contexto soportada; la ventaja de memoria constante debe validarse en el contexto objetivo antes de produccion.
- Riesgo de alucinacion no cuantificado en la informacion; como modelo generativo de 35B en modo de una sola pasada sin tokens de razonamiento, la verificacion de salidas es responsabilidad del integrador.
- No consta soporte de tool calling, agentes, vision ni audio, lo que limita su uso en pipelines agenticos.
- Licencia Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus terminos; el modelo base Qwen/Qwen4-35B-A3B impone sus propias condiciones que deben revisarse.
- El modelo se distribuye como adaptador sobre el modelo base; el despliegue requiere cargar la base y el adaptador correspondiente.
- Con solo 192 descargas y publicado el 21 de diciembre de 2026, no existe aun validacion comunitaria extensa.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni proceso de alineacion (RLHF/DPO).

## Enlaces
- Hugging Face: https://huggingface.co/SS-Labs/Synapse-2-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Trazas de evaluacion: https://huggingface.co/SS-Labs/Synapse-2-35B/tree/main/eval_traces
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos o demos) adicionales.
