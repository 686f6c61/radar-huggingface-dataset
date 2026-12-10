# Suvir-Misra/Tarka-Logic-Llama-3.1-8B

## Resumen

Tarka-Logic-Llama-3.1-8B es un ajuste fino del modelo Meta-Llama-3.1-8B-Instruct en su variante cuantizada a 4 bits para el runtime MLX de Apple, desarrollado por el usuario Suvir-Misra. El modelo está especializado en razonamiento lógico formal y no clásico, y cubre más de veinte sistemas lógicos distintos: desde la lógica proposicional clásica y la lógica de predicados de primer orden hasta lógicas modales, epistémicas, deónticas, polivalentes, difusas, cuánticas, intuicionistas, paraconsistentes, relevantes, libres, conectivas, condicionales, dialógicas y lineales, además de sistemas de la tradición india como Nyāya y Jain.

El problema que aborda es la formalización de lenguaje natural a lógica de primer orden (NL-to-FOL) y el razonamiento simbólico estructurado, una tarea en la que los modelos generalistas suelen fallar por falta de disciplina formal. Para ello se entrenó sobre el conjunto MALLS-v0 (27.284 pares de entrenamiento) y se aplicó una estrategia mixta de ajuste que combina DoRA, SFT con cadenas de razonamiento lógico, promediado de pesos (SWA), DPO anclado a referencias, entrenamiento contrastivo con negativos y WiSE-FT.

La relevancia actual del modelo es doble: por un lado, demuestra que un modelo de 8.000 millones de parámetros puede alcanzar una precisión notable en tareas de lógica formal (16 de 18 casos en el conjunto Core, 14 de 15 en casos no vistos); por otro, su empaquetado en MLX 4 bits lo hace ejecutable en hardware Apple Silicon de gama alta, lo que facilita la experimentación local con razonamiento simbólico sin depender de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino con DoRA sobre la base cuantizada |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1: 128.000 tokens en la base, no confirmada para este ajuste) |
| Tipos de cuantizacion | 4 bits (MLX); no se documentan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors en formato MLX (4 bits) |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de la familia Llama 3.1 con 8.030 millones de parámetros, cuantizado a 4 bits para MLX. Sobre esa base se aplicó un ajuste DoRA con rango 16 restringido a las 24 capas superiores, lo que concentra la adaptación en las capas de mayor abstracción semántica y reduce el coste de entrenamiento. El pipeline combina varias técnicas: SFT con cadenas de razonamiento lógico (LogicCoT-SFT), promediado de pesos tipo SWA (SWA Souping), DPO anclado a referencias, entrenamiento contrastivo con ejemplos negativos y finalmente WiSE-FT con un coeficiente lambda de 0,90, que mezcla los pesos ajustados con los del modelo base para preservar capacidades generales y mitigar el olvido catastrófico.

Los datos de entrenamiento provienen del conjunto MALLS-v0, con 27.284 pares de entrenamiento orientados a la formalización de lenguaje natural a lógica de primer orden. La cobertura declarada abarca más de veinte sistemas lógicos, incluyendo lógica proposicional clásica (CPC), lógica de predicados (FOL/PNF), lógicas modales K, D, T, B, 4 y 5, epistémica S5, deóntica KD, polivalentes Ł3, K3 y Belnap B4, difusa con t-normas, cuántica ortomodular, intuicionista IPC, paraconsistentes Priest LP y da Costa C1, relevante R con semántica Routley–Meyer, Nyāya con Pañcāvayava y Hetvābhāsa, Jain con Syādvāda y Saptabhaṅgī, libre, conectiva, condicional de Lewis/Stalnaker, dialógica de Lorenzen y lineal de Girard. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de MALLS-v0.

## Capacidades

- Razonamiento en lógica proposicional clásica y lógica de predicados de primer orden, incluyendo formas normales prenex.
- Razonamiento en lógicas modales (K, D, T, B, 4, 5), epistémicas (S5) y deónticas (KD).
- Manejo de lógicas polivalentes (Ł3, K3, Belnap B4), difusas con t-normas y cuánticas ortomodulares.
- Razonamiento en lógicas intuicionista (IPC), paraconsistentes (Priest LP, da Costa C1) y relevantes (R, Routley–Meyer).
- Formalización de lenguaje natural a lógica de primer orden (NL-to-FOL).
- Lógicas no occidentales: Nyāya (Pañcāvayava, Hetvābhāsa) y Jain (Syādvāda, Saptabhaṅgī).
- Lógica libre, conectiva, condicional (Lewis/Stalnaker), dialógica (Lorenzen) y lineal (Girard).
- Generación de texto conversacional y razonamiento multi-paso con cadenas de razonamiento lógico.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling, visión ni audio.

## Casos de uso

- Verificación de argumentos formales: el modelo puede tomar un argumento en lenguaje natural y traducirlo a FOL para comprobar su validez, lo que resulta útil en docencia de lógica y en revisión de pruebas matemáticas informales.
- Asistencia en investigación en lógica no clásica: dado su entrenamiento en más de veinte sistemas, sirve como apoyo para explorar equivalencias entre lógicas modales, intuicionistas y paraconsistentes en entornos académicos.
- Generación de ejercicios y material docente: puede producir enunciados y soluciones en lógica proposicional, de predicados y modal, adecuado para plataformas de aprendizaje automatizado.
- Análisis de consistencia en especificaciones: en ingeniería de requisitos, el modelo puede formalizar restricciones en FOL y detectar contradicciones en conjuntos de reglas, especialmente con lógicas paraconsistentes cuando las contradicciones son tolerables.
- Razonamiento jurídico y normativo: las lógicas deónticas (KD) permiten modelar obligaciones y permisos, útil para prototipos de análisis de normativa y contratos.
- Prototipado local en Apple Silicon: al estar empaquetado en MLX 4 bits, permite experimentar con razonamiento simbólico en un Mac con chip de la serie M sin GPU dedicada ni servicio en la nube.
- Investigación en razonamiento neuro-simbólico: sirve como componente de generación de formalizaciones dentro de pipelines que combinan un LLM con un demostrador automático (por ejemplo, un solver SAT o un theorem prover).

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la evaluación propia del autor, no comparables directamente con benchmarks estándar como MMLU o GSM8K:

| Conjunto de evaluacion | Resultado |
|---|---|
| Core 18 (casos centrales) | 16/18 |
| Unseen 15 (casos no vistos) | 14/15 (93,3%) |
| MALLS-v0.1-test (50 items) | 36/50 (72,0%, F1 = 0,754) |
| WiSE-FT | lambda = 0,90 (configuracion ganadora) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado a 4 bits, los pesos ocupan aproximadamente 4,9 GB en disco; en memoria unificada se requiere un margen adicional para el contexto y el estado de inferencia, por lo que conviene disponer de al menos 8-10 GB libres.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M1, M2, M3 y M4, preferiblemente con 16 GB o más de memoria unificada). No es directamente ejecutable en GPU NVIDIA sin reconversión a otro formato.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente; en el ecosistema NVIDIA requeriría convertir los pesos a GGUF o safetensors estándar y usar llama.cpp o vLLM.
- Opciones de despliegue: MLX (mlx-lm) es la vía nativa; alternativamente, conversión a GGUF para llama.cpp u Ollama, o a safetensors para vLLM/TGI tras deshacer la cuantización MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tarka-Logic-Llama-3.1-8B | 8,03 B | no disponible | Lógica formal y no clásica (20+ sistemas), NL-to-FOL | llama3.1 | Hugging Face, formato MLX 4 bits |
| Meta-Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | Propósito general, instrucciones | llama3.1 | Hugging Face, múltiples formatos |
| DeepSeek-Prover / modelos de theorem proving | variable | variable | Demostración formal (Lean, Isabelle) | variable | Hugging Face y repositorios académicos |

La comparación con modelos especializados en theorem proving no es directa porque Tarka-Logic se orienta a formalización y razonamiento lógico general, no a demostración interactiva en asistentes de pruebas. Frente a Llama-3.1-8B-Instruct, la diferencia principal es el ajuste específico en lógica, a costa de perder cobertura multilingüe y versatilidad general.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Los conjuntos de evaluación son pequeños (18, 15 y 50 casos), por lo que las cifras de precisión tienen alta varianza y no deben extrapolarse a producción sin validación adicional.
- Riesgo de alucinación en formalizaciones: el modelo puede generar fórmulas sintácticamente válidas pero semánticamente incorrectas, especialmente en sistemas lógicos poco representados en el entrenamiento.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez frente a entradas adversarias.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de la Llama 3.1 Community License antes de desplegar.
- El formato MLX 4 bits limita la portabilidad: requiere conversión para su uso en ecosistemas NVIDIA o en servidores convencionales.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos, con cero descargas y cero likes, lo que indica ausencia de validación por parte de la comunidad.
- No se especifica la longitud de contexto efectiva tras el ajuste; la ventana de 128.000 tokens de la base no está confirmada para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suvir-Misra/Tarka-Logic-Llama-3.1-8B
- Modelo base: https://huggingface.co/mlx-community/Meta-Llama-3.1-8B-Instruct-4bit
- Dataset MALLS-v0: https://huggingface.co/datasets/yuan-yang/MALLS-v0
- Resultados de evaluación (referenciados en la model card): eval_llama31_proficiency_results.txt, incluido en el repositorio del modelo
- Documentación de MLX: https://github.com/ml-explore/mlx
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
