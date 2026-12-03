# ShigaGo9/logi-luffy-1.3B

## Resumen

Logi-Luffy-1.3B es un modelo de lenguaje decoder-only de aproximadamente 1.310 millones de parametros, desarrollado por el autor ShigaGo9 (usuario de Hugging Face) en el marco del proyecto de clase MSML610 (Advanced Machine Learning, University of Maryland, otono de 2026) titulado "Small Language Models for Math and Logic". El modelo esta disenado especificamente para resolver problemas matematicos expresados en lenguaje natural y tareas de razonamiento logico deductivo, y se entrena desde cero (from scratch) en lugar de partir de un modelo preentrenado generalista.

La arquitectura sigue el estilo Qwen2 (RMSNorm, RoPE, SwiGLU, atencion con query agrupadas, sesgo en QKV y embeddings atados), con 1.536 dimensiones ocultas, 28 capas, 12 cabezas de atencion (2 cabezas KV) y FFN de 8.960, una forma equivalente a la de Qwen2.5-1.5B. La longitud de contexto es de 2.048 tokens y el tokenizador es un BPE de 32k con digitos individuales, una decision que facilita el razonamiento aritmetico paso a paso.

Su relevancia actual radica en que demuestra que un modelo de tan solo 1.3B parametros, entrenado con un pipeline cuidadoso (preentrenamiento con 12B tokens mayoritariamente de datos matematicos abiertos, SFT con correcciones dirigidas, rejection-sampling fine-tuning y GRPO con recompensas de coincidencia exacta) puede alcanzar resultados competitivos en GSM8K y SVAMP dentro de su categoria, y superar a modelos mas grandes en tareas de logica formal como ProofWriter. Se distribuye con licencia CC-BY-4.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (RMSNorm, RoPE, SwiGLU, GQA, sesgo QKV, embeddings atados) |
| Parametros totales | 1.360.664.576 (~1,31B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con las mismas decisiones de diseno que la familia Qwen2: normalizacion RMSNorm, embeddings rotatorios (RoPE), activacion SwiGLU en la FFN, atencion con query agrupadas (12 cabezas de query y 2 de key/value), sesgos en las proyecciones QKV y embeddings de entrada y salida atados. La configuracion interna es de 1.536 dimensiones ocultas, 28 capas y una FFN de 8.960, practicamente identica a la de Qwen2.5-1.5B. El tokenizador es un BPE de 32k vocabulario con digitos individuales, lo que evita la fusion de numeros y facilita el calculo paso a paso.

El preentrenamiento utiliza 12.000 millones de tokens compuestos en un ~90% por datos matematicos abiertos (FineMath, OpenMathInstruct-2, MetaMathQA, Orca-Math, GSM8K, ProofWriter, TinyGSM) y un ~10% por problemas sinteticos de aritmetica y logica generados paso a paso. Sobre esa base se aplica un SFT con correcciones dirigidas a fallos observados (por ejemplo, anadir pruebas resueltas de ProofWriter y soluciones aritmeticas que reescriben la expresion restante en cada paso), seguido de rejection-sampling fine-tuning (RFT) y finalmente GRPO con recompensas de coincidencia exacta. El autor documenta que las correcciones dirigidas del SFT son las que producen la mayor mejora en ProofWriter depth-5 (+50,5 puntos) y en aritmetica de 5-8 pasos, mientras que el SFT y el RFT no elevan GSM8K de forma significativa.

## Capacidades

- Generacion de texto con resolucion de problemas matematicos verbales (math word problems) y salida estructurada terminada en `#### <respuesta>`.
- Razonamiento logico deductivo sobre premisas y reglas, con respuestas `#### yes`, `#### no` o `#### unknown`.
- Aritmetica multi-paso sintetica (1-4 pasos y 5-8 pasos) con alta precision en el rango corto.
- Razonamiento logico en ingles sintetico (97,8% de acierto en greedy).
- Generacion de soluciones paso a paso con formato de solucion trabajada.
- Capacidad de muestreo multiple para Majority@8 y Pass@8 (decodificacion a temperatura 0,7).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito.
- Capacidades multilingues limitadas al ingles; no se declaran otros idiomas.

## Casos de uso

- Tutoria automatica de matematicas de primaria y secundaria: el modelo genera soluciones paso a paso en formato `#### respuesta`, adecuado para integrarse en un corrector automatico que valide el resultado final y muestre el desarrollo al estudiante.
- Correccion de problemas verbales en plataformas educativas: con 2.048 tokens de contexto puede procesar enunciados y desarrollos de varias lineas, y su tokenizador con digitos individuales reduce errores de alineacion numerica.
- Razonamiento logico formal en entornos de investigacion: la salida controlada `#### yes/no/unknown` permite evaluar reglas y premisas de forma automatizada en benchmarks tipo ProofWriter.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir pares problema-solucion para aumentar datasets de matematicas o logica, dado su formato de salida fijo y su bajo coste de inferencia.
- Clasificacion de enunciados logicos en pipelines de validacion: con 66,0% en ProofWriter depth-5 en greedy y 90,3% en Pass@8, es utilizable como generador de candidatos en un sistema de votacion por mayoria.
- Prototipado academico y experimentacion docente: al ser un modelo pequeno entrenado desde cero con receta documentada, sirve como referencia reproducible en cursos de machine learning y como base para ablaciones sobre datos y etapas de entrenamiento.
- Evaluacion comparativa de modelos pequenos: su tamano (1,3B) y su licencia permisiva permiten desplegarlo en entornos de laboratorio para comparar estrategias de decodificacion (greedy, Majority@8, Pass@8) sin grandes recursos de GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor (precision en %, decodificacion greedy salvo indicacion; Majority@8 y Pass@8 con 8 muestras a temperatura 0,7):

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 46,3 | 53,0 | 70,0 |
| SVAMP (300) | 57,3 | 61,0 | 79,7 |
| MATH-500 (500, 1.024 tokens) | 20,0 | 25,4 | 48,2 |
| ProofWriter depth-5 (2.100) | 66,0 | 68,7 | 90,3 |
| Aritmetica sintetica, 1-4 pasos | 95,4 | 94,0 | 98,0 |
| Aritmetica sintetica, 5-8 pasos | 72,4 | 78,0 | 86,0 |
| Logica sintetica en ingles | 97,8 | 98,5 | 100,0 |

El autor reporta ademas variabilidad entre semillas en GSM8K: pass@1 45,2 ± 0,1, majority@8 53,1 ± 0,3 y pass@8 70,7 ± 0,5 (media ± desviacion tipica sobre 3 semillas).

Progresion por etapas de entrenamiento (greedy, %):

| Benchmark | Pretrained | SFT + correcciones | RFT | GRPO (publicado) |
|---|---|---|---|---|
| GSM8K | 47,5 | 46,4 | 45,9 | 46,3 |
| SVAMP | 59,3 | 56,3 | 58,0 | 57,3 |
| MATH-500 | 23,0 | 20,0 | 21,8 | 20,0 |
| ProofWriter depth-5 | 13,0 | 63,5 | 64,4 | 66,0 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB con contexto completo de 2.048 tokens.
- En cuantizacion de 8 bits cabria en torno a 1,5-2 GB; en 4 bits alrededor de 0,8-1,2 GB (estimacion a partir del numero de parametros; no se publican GGUF oficiales).
- GPU recomendadas: cualquier GPU consumer moderna con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia en precision completa; A100/H100 no son necesarias pero acelerarian el throughput en lotes grandes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas en FP16, y en tarjetas con 4 GB usando cuantizacion.
- Opciones de despliegue: transformers (requiere `transformers >= 5.0` segun la model card), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`); llama.cpp, Ollama o vLLM no estan confirmados oficialmente para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa publicada por el autor (precision greedy en %, todos medidos con el scorer del proyecto; los modelos abiertos recibieron unos pocos ejemplos resueltos en el formato de respuesta, 8 para matematicas y 6 para logica):

| Modelo | Parametros | GSM8K | SVAMP | ProofWriter depth-5 | Licencia |
|---|---|---|---|---|---|
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 | no disponible |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 | no disponible |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 | no disponible |
| SmolLM2-1.7B | 1,7B | 27,1 | 48,3 | 22,4 | no disponible |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 | no disponible |
| Logi-Luffy (este modelo) | ~1,31B | 46,3 | 57,3 | 66,0 | CC-BY-4.0 |

El autor advierte que ProofWriter favorece a los modelos de la familia Logi porque se ajustaron sobre su split de entrenamiento, mientras que los modelos abiertos solo vieron 6 ejemplos. En GSM8K y SVAMP, Qwen2.5-1.5B supera a Logi-Luffy, mientras que Logi-Luffy es claramente superior en ProofWriter depth-5.

## Limitaciones y advertencias

- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta ingles; no se declaran capacidades multilingues.
- Rendimiento modesto en MATH-500 (20,0% greedy), lo que limita su uso en matematicas de nivel avanzado.
- Riesgo de alucinacion en problemas fuera de la distribucion de entrenamiento (matematicas abiertas y logica formal); el formato de salida `#### respuesta` puede producirse aunque el razonamiento sea incorrecto.
- El modelo se entreno con fuerte sesgo hacia matematicas y logica; su comportamiento en generacion de texto general no esta evaluado.
- La comparacion con modelos abiertos en ProofWriter esta sesgada a favor de Logi-Luffy por el ajuste sobre el split de entrenamiento, tal como reconoce el autor.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero obliga a citar al autor y conservar la licencia; conviene revisar los terminos exactos antes de integrarlo en produccion.
- Requiere `transformers >= 5.0`, lo que puede complicar la integracion en stacks con versiones anteriores.
- No se publican pesos cuantizados oficiales (GGUF, AWQ, GPTQ) ni resultados de latencia/throughput, lo que anade incertidumbre al despliegue en produccion.
- Modelo de proyecto academico: no hay garantias de mantenimiento, soporte ni actualizaciones futuras.

## Enlaces

- Hugging Face: https://huggingface.co/ShigaGo9/logi-luffy-1.3B
- Repositorio de datasets citados: https://huggingface.co/datasets/HuggingFaceTB/finemath
- https://huggingface.co/datasets/TinyGSM/TinyGSM
- https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- https://huggingface.co/datasets/meta-math/MetaMathQA
- https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- https://huggingface.co/datasets/openai/gsm8k
- https://huggingface.co/datasets/tasksource/proofwriter
