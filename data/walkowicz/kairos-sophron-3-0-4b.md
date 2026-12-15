# Walkowicz/kairos-sophron-3.0-4b

## Resumen

Kairos Sophron 3.0 4B es un modelo de decisión para ingeniería de software desarrollado por Walkowicz y afinado a partir del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16`. Su propósito es generar parches deterministas y verificables en entornos de código, con un enfoque explícito en código limpio y reducción del "blast radius" de tokens modificados. Se distribuye en formatos GGUF, Ollama y MLX, lo que facilita su ejecución local en hardware de consumo.

El modelo emplea una arquitectura recurrente con enrutamiento de profundidad configurable (k = 1, 2, 4), lo que permite ajustar el equilibrio entre calidad y coste computacional en inferencia. Con 3.975.229.440 parámetros (aproximadamente 4B) y un tamaño de 2,84 GB en cuantización Q5_K_M, está diseñado para ser ligero y desplegable en GPU de gama media como la RTX 3060. Su entrenamiento combina LoRA SFT con GRPO RLVR (refuerzo con recompensas verificadas por ejecución), lo que prioriza la corrección funcional de los parches generados.

Es relevante ahora porque propone un enfoque alternativo a los modelos generalistas: en lugar de escalar parámetros, optimiza el proceso de decisión sobre cambios de código mediante verificación ejecutiva y recompensas basadas en resultados reales. El modelo es bilingüe inglés y portugués de Brasil (50/50), con licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con enrutamiento de profundidad (k = 1, 2, 4), derivado de NVIDIA Nemotron-Labs Dory1.0 4B |
| Parametros totales | 3.975.229.440 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q5_K_M, UD-Q3), MLX, BF16 (modelo base) |
| Idiomas soportados | Ingles, portugues (Brasil), reparto 50/50 |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF, MLX, safetensors (BF16 en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura del NVIDIA Nemotron-Labs Dory1.0 4B, un transformer con capacidad de profundidad recurrente. Kairos Sophron 3.0 explota esta característica mediante enrutamiento de profundidad configurable con tres modos: k = 1, k = 2 y k = 4. El modo k = 2 se identifica como el óptimo en la model card, con 17,2 tok/s en una RTX 3060, frente a 25,8 tok/s en k = 1. Esta flexibilidad permite adaptar el coste de inferencia según la precisión requerida en cada tarea de decisión sobre código.

El entrenamiento se realizó mediante un proceso denominado "Two-Phase Zero-Distillation Engine", que combina una fase de LoRA SFT (supervisión fina) con una fase de GRPO RLVR (Group Relative Policy Optimization con recompensas verificadas por ejecución). La verificación ejecutiva implica que las recompensas del RL se basan en la ejecución real de los parches generados, no en juicios humanos o modelos de recompensa aproximados. Esto se traduce en un enfoque de "zero-distillation" donde no se destila conocimiento de un modelo mayor, sino que se optimiza directamente la capacidad de generar cambios de código funcionalmente correctos.

## Capacidades

- Generación de parches de código deterministas y verificables, orientados a ingeniería de software.
- Decisiones de código limpio (clean-code) con reducción del alcance de modificación (blast radius de tokens reducido en un 64,4% según la model card).
- Razonamiento multi-paso para tareas de verificación y corrección de código.
- Capacidad bilingüe inglés y portugués de Brasil.
- Modo de profundidad recurrente ajustable (k = 1, 2, 4) para equilibrar latencia y calidad.
- Integración con Ollama, GGUF y MLX para despliegue local.
- No se menciona soporte de tool calling, function calling, visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Generación de parches en pipelines de CI/CD: el modelo puede producir cambios de código acotados y verificables que se validan automáticamente mediante ejecución de tests, reduciendo el riesgo de regresiones gracias a su entrenamiento con recompensas verificadas por ejecución.
- Asistente de revisión de código en entornos locales: con 2,84 GB en Q5_K_M y 25,8 tok/s en una RTX 3060, puede ejecutarse en estaciones de trabajo de desarrollo sin GPU de gama alta para sugerir correcciones de código limpio.
- Automatización de tareas de refactorización acotada: el enfoque en reducción del blast radius de tokens lo hace adecuado para cambios quirúrgicos en bases de código donde se requiere minimizar el diff.
- Verificación de cambios en entornos de integración continua: su entrenamiento con RLVR orientado a recompensas ejecutivas permite usarlo como filtro previo a la ejecución completa de la suite de tests.
- Desarrollo en equipos con requisitos de privacidad: al ejecutarse localmente en formatos GGUF y MLX, permite asistencia de código sin enviar código propietario a servicios en la nube.
- Soporte bilingüe para equipos en Brasil y mercados de habla inglesa: el reparto 50/50 inglés/portugués permite atender documentación y comentarios de código en ambos idiomas.
- Evaluación de decisiones de código en investigación: el modelo sirve como base para experimentos de RLVR y verificación ejecutiva en el dominio de ingeniería de software.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| suite_v1 Clean-Code | 25/40 (62,5%) | Q5_K_M: 24/40; UD-Q3: 16/40 |
| Unseen RLVR Holdout | 0,813 recompensa media | 9/15 perfectos; -64,4% blast radius de tokens |
| Throughput RTX 3060 | 25,8 tok/s (k=1) | 17,2 tok/s (k=2, óptimo) |
| Huella de memoria local | 2,84 GB (Q5_K_M) | UD-Q3: 2,14 GB; BF16: no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores provienen de la model card del autor y corresponden a evaluaciones propias del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,84 GB en cuantización Q5_K_M; 2,14 GB en UD-Q3; el modelo base BF16 requeriría aproximadamente 8 GB (no confirmado en la información disponible).
- GPU recomendadas: RTX 3060 (datos de throughput reportados: 25,8 tok/s en k=1, 17,2 tok/s en k=2); cabe en GPU de consumo con 4 GB o más de VRAM en cuantizaciones Q5_K_M y UD-Q3.
- Cabe en GPU de consumo: sí, en RTX 3060 y superiores; también en Apple Silicon mediante la edición MLX.
- Opciones de despliegue: Ollama, llama.cpp (GGUF), MLX (Apple Silicon), y potencialmente vLLM o TGI si se dispone de pesos en safetensors (no confirmado para esta versión).
- Latencia y throughput estimados: 25,8 tok/s (k=1) y 17,2 tok/s (k=2) en RTX 3060 según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Sophron 3.0 4B | ~4B | No disponible | Decision de codigo con RLVR ejecutivo | OpenMDW 1.1 | GGUF, MLX, Ollama |
| NVIDIA Nemotron-Labs Dory1.0 4B (base) | ~4B | No disponible | Modelo base generalista | No disponible en la informacion | BF16 en Hugging Face |
| Alternativas de 4B para codigo (p. ej. Qwen2.5-Coder 3B/7B) | 3B-7B | No disponible en la informacion | Generacion de codigo generalista | No disponible en la informacion | Multiples formatos |

La comparativa se limita al modelo base y a alternativas genéricas de tamaño similar, ya que no se dispone de datos de benchmarks comparativos en la información proporcionada. La principal diferencia de Kairos Sophron frente al modelo base es el afinado específico para decisiones de código con verificación ejecutiva y la reducción del blast radius de tokens.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo bilingüe inglés/portugués, su cobertura en otros idiomas es limitada.
- Riesgo de alucinación: como todo modelo generativo, puede producir parches incorrectos; el entrenamiento con RLVR reduce pero no elimina este riesgo, por lo que se recomienda verificación ejecutiva en producción.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible, lo que impide garantizar el manejo de bases de código extensas.
- Restricciones de licencia: OpenMDW 1.1; es necesario revisar los términos completos en el enlace de licencia para uso comercial, ya que la licencia se etiqueta como "other" en los metadatos del Hub.
- Caveat para producción: los benchmarks reportados (suite_v1, RLVR Holdout) son evaluaciones propias del autor y no han sido verificados de forma independiente; el rendimiento en k=2 (17,2 tok/s) es inferior al de k=1, lo que implica un compromiso entre calidad y latencia.
- El modelo está especializado en decisiones de código; su rendimiento en tareas generales de lenguaje o razonamiento fuera de ese dominio no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-sophron-3.0-4b
- Edición MLX: https://huggingface.co/Walkowicz/kairos-sophron-3.0-4b-mlx
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
