# sanz7/ai-lang-v2.4.0-gemma4-e4b-oplora

## Resumen

AI-Lang v2.4.0 Gemma-4-E4B OPLoRA es un adaptador PEFT de tipo OPLoRA (Orthogonal Projected LoRA) publicado por el usuario sanz7 sobre el modelo base google/gemma-4-E4B-it. No se trata de un modelo completo, sino de un delta de pesos de aproximadamente 0,2 GB que debe combinarse con el modelo base de Google para su uso. Su objetivo declarado es habilitar un flujo de trabajo multiagente heterogéneo (colaboración entre Gemma-4-E4B y Qwen3.5-4B) con capacidades de verificación de prefill paralelo (PARSE), reparación de prefijos truncados (MASPrism) y relay asimétrico entre agentes.

El adaptador se entrena con el objetivo explícito de "zero-forgetting": según la model card, preserva las capacidades del modelo base (MMLU 70,5%, ARC-Challenge 89,0%, BBH 58,7%) sin degradación medible tras el merge, con una caída del 0,000% en la evaluación de tres dominios. La innovación técnica principal es la ortogonalidad bilateral exacta de las matrices del adaptador (max_rho_k de 5,935e-15) y la congelación total de los parámetros PLE del modelo base.

Es relevante porque propone una arquitectura de adaptación que aspira a modificar el comportamiento del modelo sin sacrificar rendimiento general, y porque documenta métricas de auditoría poco habituales en adaptadores de este tamaño. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, y su validación independiente es inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT OPLoRA sobre transformer Gemma-4-E4B-it (258 capas lineales del decoder) |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; los parametros del modelo base no se detallan) |
| Parametros activos | No disponible (el modelo base es E4B; no se confirma si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El ejemplo de uso emplea 4-bit NF4 con BitsAndBytes; no se listan otras opciones |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Gemma Terms of Use (license: other, license_name: gemma); el codigo de entrenamiento es Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it mediante PEFT y afecta a 258 capas lineales del decoder. La técnica OPLoRA impone ortogonalidad bilateral exacta entre las matrices del adaptador, con un max_rho_k medido de 5,9347e-15 (umbral declarado de 1e-12, media de 1,079e-15). Los parámetros PLE del modelo base permanecen congelados (ple_modified_count = 0), lo que según el autor garantiza que no se altera esa parte del modelo.

El entrenamiento se realiza sobre un corpus declarativo verificado (sanz7/ai-lang-v2.4.0-declarative-corpus) y utiliza los datasets openai/gsm8k, DigitalLearningGmbH/MATH-lighteval y ChilleD/SVAMP. La model card declara aislamiento estricto entre modelos: el adaptador nunca vio salidas de Qwen3.5-4B durante el entrenamiento (strict_isolation_cross_model_outputs = 0) y no hay solapamiento de contaminación con los conjuntos de evaluación. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento declarativo, heredado del modelo base Gemma-4-E4B-it.
- Razonamiento matemático en dominios de GSM8K, MATH-lighteval y SVAMP, según los datasets de entrenamiento declarados.
- Verificación de prefill paralelo (PARSE) con latencia declarada de ~89,8 ms para B=1.
- Reparación de prefijos truncados mediante MASPrism (root-cause truncated prefix repair).
- Relay asimétrico entre agentes heterogéneos (Gemma-4-E4B ↔ Qwen3.5-4B).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-step: el adaptador está diseñado para flujos multiagente, aunque no se detallan las primitivas concretas.
- Capacidades multilingües limitadas a inglés y coreano.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Orquestación multiagente heterogénea: el adaptador permite que un agente basado en Gemma-4-E4B colabore con otro basado en Qwen3.5-4B mediante relay asimétrico, con una tasa declarada de 100,0% en Task1B-Relay y 91,67% en role-swap bidireccional zero-shot. Adecuado para pipelines donde se quiere combinar modelos de distintos proveedores sin reentrenar.
- Razonamiento matemático verificado: al haberse entrenado sobre GSM8K, MATH-lighteval y SVAMP, puede emplearse en sistemas de resolución de problemas con verificación de pasos intermedios, aprovechando la reparación de prefijos truncados de MASPrism.
- Reparación de contexto truncado en producción: cuando una petición llega cortada o un agente pierde parte de su historial, MASPrism permite reconstruir el prefijo truncado en lugar de descartar la conversación.
- Evaluación de adaptadores con zero-forgetting: sirve como referencia para equipos que necesitan medir si un fine-tuning degrada las capacidades generales del modelo base, dado que publica métricas de MMLU, ARC-Challenge y BBH antes y después del merge.
- Despliegue en GPU de consumo: con cuantización 4-bit NF4 y un pico de VRAM declarado de 8,42 GB durante el merge, es viable en GPUs consumer de gama alta (por ejemplo, RTX 4080/4090) para prototipos y entornos de desarrollo.
- Investigación en adaptación ortogonal: útil para estudiar técnicas OPLoRA y su efecto sobre la estabilidad del entrenamiento, gracias a las métricas de ortogonalidad publicadas (max_rho_k, mean rho_k).
- Asistentes conversacionales en inglés y coreano: el soporte bilingüe declarado permite desplegarlo en atención al cliente o asistentes para esos dos idiomas, aunque sin datos de latencia conversacional multi-turno.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado | Referencia |
|---|---|---|
| MMLU | 70,5% | Base: no disponible por separado |
| ARC-Challenge | 89,0% | Base: no disponible por separado |
| BBH | 58,7% | Base: no disponible por separado |
| Media macro (3 benchmarks) | 72,72% | Base: 70,17% (+2,56 pp) |
| Caída en merge 3 dominios | 0,000% (79,375% → 79,375%) | Peak VRAM 8,42 GB |
| 3-Dom Math (AI-Lang 2.4.0 + Kernel) | 85,77% a 2,51x | — |
| 5-Dom Overall | 92,40% a 3,60x | — |
| Task1B-Relay | 100,0% (44,25 B wire) | — |
| Role-swap bidireccional (N=120 zero-shot) | 91,67% (110/120) a 491,85 ms | 2,18x vs TextMAS |

Los datos provienen exclusivamente de la model card del autor y de los ficheros de auditoría citados (merge_parity_audit.json, v2_4_0_release_eval.json). No se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo ocupa 0,2 GB; el modelo base Gemma-4-E4B-it en 4-bit NF4 requiere aproximadamente entre 4 y 8 GB según configuración. El pico de VRAM declarado durante el merge es de 8,42 GB.
- GPU recomendadas: no se especifican en la model card. Por el tamaño del adaptador y la cuantización empleada, cabría esperar viabilidad en RTX 4080/4090 y GPUs de datacenter como A100 o H100, aunque no hay confirmación oficial.
- GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más de VRAM en cuantización 4-bit, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: el ejemplo oficial usa transformers + peft + bitsandbytes. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la compatibilidad con ellos no está confirmada.
- Latencia y throughput: se declara ~89,8 ms para PARSE con B=1 y 491,85 ms para role-swap bidireccional con N=120. No hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-Lang v2.4.0 Gemma-4-E4B OPLoRA (este) | Adaptador sobre Gemma-4-E4B-it | No disponible | MMLU 70,5%, ARC-C 89,0%, BBH 58,7% | Gemma Terms of Use | Hugging Face (0 descargas) |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | Media macro 70,17% según el autor | Gemma Terms of Use | Hugging Face (oficial) |
| sanz7/ai-lang-v2.4.0-qwen3.5-4b | Modelo fusionado sobre Qwen3.5-4B | No disponible | Role-swap 91,67% en colaboración con este adaptador | No disponible | Hugging Face |
| Adaptadores LoRA genéricos sobre Gemma | Variable | Heredado del base | Sin métricas de zero-forgetting publicadas | Gemma Terms of Use | Hugging Face |

La comparativa se limita a los modelos citados en la propia model card. No se dispone de datos de benchmarks independientes que permitan contrastar con alternativas de la misma categoría fuera del ecosistema del autor.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar google/gemma-4-E4B-it, lo que añade peso y dependencia del modelo base.
- Validación independiente inexistente: cero descargas y cero likes en el momento de la ficha; todas las métricas proceden del autor.
- Idiomas limitados a inglés y coreano; el castellano no está soportado de forma declarada.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a los términos de Google, que imponen restricciones y obligaciones de atribución. El código de entrenamiento es Apache-2.0, pero los pesos derivados no.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de tasas de alucinación.
- Sesgos: no se documentan análisis de sesgo demográfico, cultural o lingüístico.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en conversaciones largas ni en tareas que requieran ventanas extensas.
- Compatibilidad de despliegue limitada: solo se documenta el flujo transformers + peft + bitsandbytes; no hay soporte confirmado para vLLM, llama.cpp u Ollama.
- Fecha de creación futura (2026-12-09) y ecosistema muy reciente: la madurez y el mantenimiento del proyecto no están contrastados.
- Las métricas de "zero-forgetting" se basan en tres benchmarks; no cubren todas las capacidades del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sanz7/ai-lang-v2.4.0-gemma4-e4b-oplora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio GitHub del proyecto: https://github.com/SYLforge/ai-lang
- Modelo Qwen3.5-4B fusionado + HSRM: https://huggingface.co/sanz7/ai-lang-v2.4.0-qwen3.5-4b
- Corpus SFT declarativo verificado: https://huggingface.co/sanz7/ai-lang-v2.4.0-declarative-corpus
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
