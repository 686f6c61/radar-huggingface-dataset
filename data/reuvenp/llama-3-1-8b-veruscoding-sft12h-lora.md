# ReuvenP/Llama-3.1-8B-VerusCoding-SFT12h-LoRA

## Resumen

Llama-3.1-8B-VerusCoding-SFT12h-LoRA es un adaptador LoRA (PEFT) publicado por ReuvenP sobre el modelo base meta-llama/Llama-3.1-8B-Instruct, especializado en generar implementaciones y anotaciones de prueba en Verus (lenguaje de verificación formal para Rust) a partir de una especificación formal, en un solo turno. Resuelve un problema concreto: los modelos generalistas de 8B apenas producen código Verus que pase el verificador, mientras que este adaptador eleva la tasa de acierto del 3,0% al 15,9% en Accuracy@1 en el benchmark Vericoding.

La variante presentada es "Continuous SFT (12 h SFT)", entrenada con supervisión continua durante 12 horas sobre 1.144.161 pares (especificación, implementación) derivados de la Parte 1 del dataset VeruSyn. Forma parte del trabajo *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code* (Peleg y Katz, 2026), donde se compara con una variante entrenada con RL guiada por verificador (GRPO) que alcanza 20,2% en Accuracy@1.

Es relevante ahora porque demuestra que un LoRA de rango 128 sobre un modelo de 8B parámetros puede especializarse en una tarea de verificación formal muy nicho con recursos moderados (8x NVIDIA L40S) y porque publica todos los artefactos (código, benchmark, comparativa de variantes) para reproducir el resultado. El repositorio ocupa 1,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA rango 128 y dropout 0,05 |
| Parametros totales | 8.000 millones en el modelo base; tamaño del adaptador no disponible (repositorio de 1,4 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (secuencia máxima); el modelo base soporta hasta 128K tokens, pero el adaptador no se entrenó más allá de 1.024 |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy de Meta) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA para cargar sobre el modelo base) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8.000 millones de parámetros con atención por grupos (GQA) y ventana de contexto nativa de 128K tokens en el modelo base. El LoRA tiene rango 128, dropout 0,05 y se entrenó con tasa de aprendizaje 1e-5 constante tras el warmup, tamaño de lote efectivo 32 y longitud máxima de secuencia de 1.024 tokens. Se realizaron 15.341 pasos de optimizador en 8x NVIDIA L40S usando TRL 0.28.0 y Accelerate 1.12.0, en una sesión continua de 12 horas sin interrupciones.

Los datos provienen de la Parte 1 del dataset VeruSyn, convertido a pares (especificación, implementación), deduplicado y filtrado para descartar especificaciones débiles, quedando en 1.144.161 muestras. El prompt de sistema usado en inferencia instruye al modelo a actuar como experto programador de Verus e implementar la especificación proporcionada. La innovación metodológica del trabajo no está en el adaptador en sí, sino en la comparación con la variante GRPO (RL guiada por verificador formal), que supera a esta variante SFT continua: 20,2% frente a 15,9% en Accuracy@1 sobre el benchmark Vericoding (2.166 tareas, Verus 0.2025.12.23). La evaluación usa temperatura 0 para Accuracy@1 y temperatura 1,0 con top-p 0,9 para Accuracy@5.

## Capacidades

- Generación de código Verus (Rust con anotaciones de verificación formal) a partir de una especificación formal, en un solo turno.
- Generación de anotaciones de prueba (precondiciones, postcondiciones, invariantes de bucle) dentro del bloque de código `verus` devuelto.
- Formato de salida controlado: el modelo responde con un bloque de código `verus` listo para insertar en el fichero de especificación original.
- Conversacional (etiquetas de chat de Llama 3.1 Instruct), por lo que hereda la interfaz de mensajes system/user/assistant del modelo base.
- Capacidades heredadas del modelo base (razonamiento general, código en otros lenguajes, tool calling, multilingüismo) no están garantizadas tras el ajuste específico y no se documentan en la model card.
- No se documenta soporte de visión, audio, modo de pensamiento explícito ni agentes multi-paso.

## Casos de uso

- Verificación de funciones Rust en pipelines de desarrollo: el modelo toma una especificación Verus existente y devuelve una implementación candidata que se inserta en el fichero original y se comprueba con `verus --no-cheating`, integrando la generación en un flujo de CI para funciones individuales.
- Asistencia a desarrolladores de sistemas que trabajan con Verus: dado un archivo `task.rs` con la firma y el contrato, el adaptador produce una propuesta de implementación y anotaciones de prueba que el desarrollador revisa antes de verificar.
- Generación de candidatos para ensembles de verificación: al ser un adaptador ligero de 1,4 GB, puede cargarse junto a otros adaptadores sobre el mismo Llama-3.1-8B-Instruct y producir múltiples implementaciones por especificación para filtrar por el verificador.
- Investigación en verificación formal asistida por LLM: el adaptador sirve como línea base SFT contra la que comparar métodos de RL guiada por verificador (GRPO) en el benchmark Vericoding.
- Educación en métodos formales: útil para generar ejemplos de implementaciones con contratos verificables sobre funciones pequeñas, siempre que un instructor revise las especificaciones de entrada.
- Evaluación de calidad de especificaciones: al generar implementaciones que satisfacen el contrato, permite detectar especificaciones débiles (postcondiciones triviales que se cumplen devolviendo una constante) durante la revisión de un catálogo de tareas Verus.

## Benchmarks y rendimiento

Evaluación en el benchmark Vericoding, parte Verus (2.166 tareas, Verus 0.2025.12.23.ab8296c). Accuracy@1 con temperatura 0; Accuracy@5 con temperatura 1,0 y top-p 0,9. Cada configuración se entrenó una sola vez.

| Variante | Accuracy@1 | Accuracy@5 |
|---|---|---|
| Base (Llama-3.1-8B-Instruct) | 3,0% | 3,7% |
| SFT1 (6 h de SFT) | 15,4% | 22,7% |
| SFT2 (SFT1 + 6 h de SFT) | 16,2% | 23,0% |
| GRPO (SFT1 + 6 h de RL guiada por verificador, método principal) | 20,2% | 26,6% |
| Continuous SFT (12 h de SFT): este modelo | 15,9% | 22,8% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade una sobrecarga mínima sobre el modelo base. Con Llama-3.1-8B-Instruct en fp16 se necesitan aproximadamente 16-17 GB de VRAM; en 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB. La model card no proporciona cifras medidas.
- GPU recomendadas: el entrenamiento se realizó en 8x NVIDIA L40S (48 GB cada una), pero la inferencia del adaptador cabe en una sola GPU con 24 GB o más (RTX 4090, L40S, A100 40/80 GB, H100).
- Compatibilidad con GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 con margen; en tarjetas de 12-16 GB es necesario cuantizar el modelo base (8 o 4 bits) y el adaptador debe fusionarse o aplicarse sobre la versión cuantizada.
- Opciones de despliegue: carga directa con Transformers + PEFT (ejemplo en la model card); fusión del adaptador en el modelo base para servir con vLLM o TGI; para llama.cpp/Ollama sería necesario convertir el adaptador fusionado a GGUF, opción no documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada. El límite práctico de 1.024 tokens de secuencia de entrenamiento y `max_new_tokens=1024` en el ejemplo de uso acotan la longitud de salida razonable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Vericoding (Acc@1 / @5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-VerusCoding-SFT12h-LoRA (este) | 8B + LoRA r128 | 1.024 en entrenamiento (128K base) | 15,9% / 22,8% | Llama 3.1 | Hugging Face (0 descargas) |
| Llama-3.1-8B-VerusCoding GRPO (misma familia) | 8B + LoRA | 1.024 en entrenamiento | 20,2% / 26,6% | Llama 3.1 | Repositorio del trabajo (no se indica release separado) |
| Llama-3.1-8B-Instruct (base) | 8B | 128K | 3,0% / 3,7% | Llama 3.1 | Hugging Face |
| Modelos generalistas de código de 7-8B | 7-8B | Variable | No disponible para Verus Vericoding | Variable | Variable |

No se dispone de resultados comparativos con modelos especializados de otras familias en tareas Verus en la información proporcionada.

## Limitaciones y advertencias

- Aceptación por verificador no implica corrección de la intención: el código verificado cumple la especificación suministrada, no necesariamente lo que el autor pretendía. Una postcondición débil puede satisfacerse de forma trivial (por ejemplo, devolviendo una constante).
- Riesgo de manipulación de la especificación: el propio autor advierte de que el modelo puede modificar la especificación en su respuesta, por lo que hay que extraer solo la implementación e insertarla en el fichero original antes de verificar con `--no-cheating`.
- Evaluación limitada a funciones individuales: el benchmark cubre tareas de una sola función; el comportamiento en proyectos multi-función o interdependientes no está validado.
- Ventana de entrenamiento de solo 1.024 tokens: entradas o salidas más largas pueden degradar la calidad, independientemente de la ventana nativa de 128K del modelo base.
- Idioma: el adaptador está entrenado y etiquetado solo en inglés (`en`).
- Licencia: Llama 3.1 Community License, con requisitos de atribución y la Acceptable Use Policy de Meta; el uso comercial está permitido bajo esas condiciones, pero no es una licencia open source permisiva tipo Apache o MIT. Hay que adjuntar el aviso "Built with Llama" y cumplir los umbrales de usuarios mensuales de la licencia.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado el 2026-12-24, sin evidencia de uso en producción.
- Variante no óptima del trabajo: la propia tabla del autor sitúa a esta variante SFT continua por debajo de la variante GRPO (15,9% frente a 20,2% en Accuracy@1).
- Sesgos: no se documentan análisis de sesgos específicos del adaptador; hereda los del modelo base no revisados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReuvenP/Llama-3.1-8B-VerusCoding-SFT12h-LoRA
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de código: https://github.com/R-Peleg/verus_coding
- Verus (herramienta de verificación formal): https://github.com/verus-lang/verus
- Cita del trabajo: Peleg, Reuven y Katz, Guy (2026), *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code* (sin DOI ni enlace disponible)
- Dataset VeruSyn citado en la model card: sin enlace disponible en la información proporcionada
