# ShigaGo9/logi-zoro-358M

## Resumen

Logi-Zoro es un modelo de lenguaje causal (decoder-only) de aproximadamente 358 millones de parámetros, desarrollado desde cero por Gokulakannan Sakthivel y Basil Varghese en la Universidad de Maryland como proyecto para la asignatura MSML610 (Advanced Machine Learning, otoño de 2026). Su propósito es resolver problemas verbales de matemáticas de nivel escolar, aritmética y lógica deductiva en inglés, generando soluciones paso a paso que terminan con el formato `#### <respuesta>`.

El modelo emplea una arquitectura Transformer de estilo Qwen2 con 24 capas, atención con sesgo QKV, GQA (14 cabezas de query y 2 de key/value), SwiGLU, RMSNorm, RoPE y embeddings de entrada/salida atados. Con 387,3 millones de parámetros totales (357,9 millones sin embeddings), un vocabulario de 32.763 tokens y una longitud de contexto de 2.048 tokens, se entrena en tres fases: preentrenamiento, SFT con correcciones dirigidas, fine-tuning por muestreo de rechazo (RFT) y RL con GRPO usando recompensa de coincidencia exacta.

Su relevancia radica en demostrar que un modelo de menos de 400 millones de parámetros, entrenado específicamente sobre datos matemáticos y lógicos, puede superar en su dominio a modelos generalistas de mayor tamaño como Qwen2.5-0.5B y SmolLM2-1.7B en tareas como GSM8K y ProofWriter, aunque a costa de renunciar a capacidades conversacionales generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (RoPE, SwiGLU, RMSNorm, atencion QKV con sesgo, GQA, embeddings atados) |
| Parametros totales | 387.253.760 (357,9M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only de 24 capas con un stack idéntico al de Qwen2.5-0.5B: hidden size de 896, tamaño de feed-forward de 4.864, 14 cabezas de atención para query y 2 para key/value (GQA) con dimensión de cabeza 64, y un vocabulario de 32.763 tokens basado en BPE a nivel de byte con un token por dígito y símbolos lógicos reservados. Los embeddings de entrada y salida están atados, y se emplean RoPE, SwiGLU y RMSNorm.

El preentrenamiento utilizó 8.000 millones de tokens, aproximadamente un 90% de texto y problemas matemáticos abiertos (FineMath-4+, OpenMathInstruct-2, MetaMathQA, Orca-Math, GSM8K train, TinyGSM) y un 10% de problemas aritméticos y lógicos generados paso a paso con etiquetas verificadas con z3. Tras el preentrenamiento se aplicaron SFT con correcciones dirigidas, fine-tuning por muestreo de rechazo (RFT) y RL con GRPO usando una recompensa de coincidencia exacta. Todos los conjuntos de test fueron decontaminados con n-gramas de 13 tokens contra las fuentes de entrenamiento.

## Capacidades

- Generación de soluciones paso a paso para problemas verbales de matemáticas de nivel escolar, terminando en el formato `#### <respuesta>`.
- Razonamiento aritmético de 1 a 8 pasos, con precisión alta en problemas cortos (94,8% en 1-4 pasos) y degradación notable en los largos (65,2% en 5-8 pasos).
- Razonamiento lógico deductivo en inglés sobre el formato ProofWriter, respondiendo `#### yes`, `#### no` o `#### unknown`.
- Soporte de decodificación greedy y muestreada (temperature 0.7) para estrategias Majority@8 y Pass@8.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso fuera del dominio matemático/lógico.
- Capacidades multilingües: solo inglés.
- No dispone de modo thinking explícito, visión ni audio.

## Casos de uso

- Tutor automático de matemáticas escolares: el modelo genera soluciones trabajadas paso a paso para problemas verbales de primaria y secundaria, adecuado para integrarse en plataformas educativas que necesiten explicaciones intermedias y no solo la respuesta final.
- Verificación de problemas aritméticos en pipelines de evaluación: con 94,8% de acierto en problemas de 1-4 pasos y 65,2% en 5-8 pasos, puede usarse como generador de soluciones de referencia en conjuntos controlados de aritmética.
- Razonamiento lógico sobre bases de reglas: dado el formato `Premises:` / `Question:`, el modelo responde consultas deductivas sobre hechos y reglas, útil en sistemas de validación de conocimiento estructurado de vocabulario acotado.
- Generación de datos sintéticos matemáticos: al producir cadenas de razonamiento con respuesta final verificable, puede emplearse para aumentar datasets de entrenamiento de modelos mayores, filtrando por coincidencia exacta.
- Evaluación comparativa de modelos pequeños en dominios restringidos: sirve como baseline especializado para medir cuánto mejora un modelo de 358M afinado en dominio frente a modelos generalistas de 0,5B-1,7B en GSM8K y ProofWriter.
- Despliegue en entornos con recursos muy limitados: con 387M parámetros en bfloat16 (aproximadamente 0,8 GB de pesos), cabe en GPUs de consumo y en CPU para inferencia por lotes de problemas matemáticos, sin necesidad de infraestructura de gran escala.
- Investigación académica sobre RL para razonamiento: el pipeline preentrenamiento → SFT → RFT → GRPO con recompensa de coincidencia exacta es replicable y sirve como referencia metodológica para proyectos docentes o de investigación.

## Benchmarks y rendimiento

Resultados publicados por el autor (decodificación greedy salvo indicación; Majority@8 y Pass@8 con 8 muestras a temperatura 0,7):

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 42,3 | 48,7 | 66,9 |
| SVAMP (300) | 57,0 | 58,7 | 79,7 |
| MATH-500 (500, 1.024 tokens) | 17,8 | 18,8 | 40,8 |
| ProofWriter depth-5 (2.100) | 67,5 | 65,7 | 87,7 |
| Aritmética sintética, 1-4 pasos | 94,8 | 94,0 | 96,5 |
| Aritmética sintética, 5-8 pasos | 65,2 | 69,5 | 81,5 |
| Lógica sintética en inglés | 97,0 | 98,0 | 99,0 |

Precisión greedy de ProofWriter por profundidad de prueba (%): depth 0 = 99, depth 1 = 83, depth 2 = 69, depth 3 = 65, depth 4 = 55, depth 5 = 33.

Variabilidad entre semillas en GSM8K (3 semillas): pass@1 40,7 ± 0,1; majority@8 48,5 ± 0,7; pass@8 66,8 ± 0,1.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en bfloat16 (387M parámetros × 2 bytes); en float32 subiría a unos 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100; el modelo es sobredimensionado para estas GPUs y el cuello de botella será el throughput, no la memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 o superior con 4 GB); también en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (requiere versión >= 5.0 según la model card), text-generation-inference (tag `text-generation-inference` en el Hub) y endpoints compatibles; no se documenta soporte nativo de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Precisión greedy (%) medida con el scorer del proyecto; los modelos abiertos recibieron 8 ejemplos resueltos para matemáticas y 6 para lógica, mientras que Logi-Zoro se usó tal cual se entrenó:

| Modelo | Parametros | GSM8K | SVAMP | ProofWriter depth-5 | Licencia |
|---|---|---|---|---|---|
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 | Apache 2.0 |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 | Apache 2.0 |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 | Apache 2.0 |
| SmolLM2-1.7B | 1,7B | 27,1 | 48,3 | 22,4 | Apache 2.0 |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 | Apache 2.0 |
| Logi-Zoro | ~358M | 42,3 | 57,0 | 67,5 | CC-BY-4.0 |

Logi-Zoro supera a Qwen2.5-0.5B en GSM8K (42,3 frente a 34,6), SVAMP (57,0 frente a 45,0) y ProofWriter depth-5 (67,5 frente a 34,2), y a SmolLM2-1.7B en GSM8K y ProofWriter, pese a tener menos de una cuarta parte de sus parámetros. Queda por debajo de Qwen2.5-1.5B en GSM8K y SVAMP, pero lo supera ampliamente en ProofWriter. El autor advierte que la ventaja en ProofWriter está favorecida porque Logi-Zoro se afinó sobre el split de entrenamiento de ProofWriter, mientras que los modelos abiertos solo vieron 6 ejemplos.

## Limitaciones y advertencias

- Solo matemáticas y lógica: no es un modelo conversacional ni de propósito general.
- Rendimiento débil en problemas más largos que los vistos en entrenamiento (aritmética de 5-8 pasos) y en matemáticas de nivel competición (MATH-500: 17,8% greedy).
- Se deja engañar con facilidad por números irrelevantes en un problema verbal.
- La lógica en inglés se aprendió de ProofWriter: con vocabulario fuera de ese dominio puede citar mal las reglas y responder `unknown`.
- Puede dar respuestas incorrectas con alta confianza; es necesario revisar los pasos intermedios.
- Solo inglés y contexto de 2.048 tokens, lo que limita problemas largos o conversaciones multi-turno.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las licencias de los datasets de entrenamiento (ODC-By 1.0, MIT, CC-BY-4.0) si se redistribuye el modelo o datos derivados.
- Requiere `transformers >= 5.0`, lo que puede limitar la compatibilidad con stacks de despliegue más antiguos.
- No se documentan sesgos específicos más allá de los derivados de los datasets matemáticos y de ProofWriter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShigaGo9/logi-zoro-358M
- FineMath-4+: https://huggingface.co/datasets/HuggingFaceTB/finemath
- TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- ProofWriter: https://huggingface.co/datasets/tasksource/proofwriter

No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web proporcionada; los resultados de búsqueda recibidos no guardan relación con el modelo.
