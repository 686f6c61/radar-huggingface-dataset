# r0mario/MamayLM-4B-Math-LoRA

## Resumen

MamayLM-4B-Math-LoRA es un adaptador LoRA (PEFT) entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4B parametros derivado de la familia Gemma 3 de Google. El adaptador lo publica el usuario r0mario y su objetivo concreto es resolver problemas matematicos de enunciado verbal (math word problems) de quinto grado del sistema educativo ucraniano mediante la generacion de codigo Python ejecutable, siguiendo el paradigma Program-of-Thought.

El modelo no es un LLM autonomo: es un delta de pesos que debe cargarse junto al checkpoint base. El adaptador se entrena con QLoRA de 4 bits sobre 1.133 ejemplos verificados de Python, de los cuales 933 se destilaron de Qwen/Qwen3-4B y 200 son programas sinteticos generados para cuatro subcategorias de problemas (N-DIVREM, N-ROUND, U-MASS, F-REDUCE). La validacion reportada por el autor alcanza un 97,50% (195/200) sobre un split fijo.

Su relevancia es acotada pero clara: demuestra una tecnica de bajo coste (un solo adaptador de 0,7 GB, entrenamiento QLoRA con Unsloth) para especializar un modelo multilingue pequeno en una tarea matematica concreta y en un idioma de bajos recursos como el ucraniano, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre el modelo base; el adaptador emplea PEFT/QLoRA |
| Parametros totales | No disponible para el adaptador; el modelo base MamayLM-Gemma-3-4B-IT-v1.0 tiene aproximadamente 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso max sequence length de 2048 tokens |
| Tipos de cuantizacion | Entrenado en 4 bits (QLoRA); el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | Ucraniano (tarea objetivo); el modelo base es multilingue, pero no se detalla la cobertura |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con aproximadamente 4B parametros. El entrenamiento se realizo con QLoRA de 4 bits mediante Unsloth, con rango r=16, lora_alpha=32, lora_dropout=0.0, 2 epocas, tasa de aprendizaje 5e-5 y longitud maxima de secuencia de 2048 tokens. No se especifica que modulos se adaptan ni si se uso RLHF o DPO; el autor solo describe el ajuste supervisado sobre ejemplos de codigo Python.

El dataset consta de 1.133 ejemplos verificados de Python-tool: 933 destilados de Qwen/Qwen3-4B sobre train_split.csv y 200 programas sinteticos generados especificamente para cuatro subcategorias de problemas (N-DIVREM, N-ROUND, U-MASS y F-REDUCE, 50 ejemplos cada una). La innovacion principal es el enfoque Program-of-Thought: el modelo aprende a emitir codigo Python ejecutable que resuelve el problema aritmetico, en lugar de producir directamente la respuesta numerica. El adaptador tiene un tamano de repositorio de 0,7 GB.

## Capacidades

- Generacion de codigo Python ejecutable a partir de enunciados matematicos en ucraniano (Program-of-Thought).
- Resolucion de problemas aritmeticos de quinto grado: division con resto (N-DIVREM), redondeo (N-ROUND), conversiones de masa (U-MASS) y reduccion de fracciones (F-REDUCE).
- Razonamiento matematico de varios pasos expresado como programa.
- Herencia de las capacidades del modelo base Gemma 3 4B IT: generacion de texto, instrucciones y conversacion (no evaluadas de forma especifica en este adaptador).
- Capacidades multilingues del modelo base, con foco declarado en ucraniano.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Tutoria matematica en ucraniano: el adaptador recibe un problema de enunciado verbal de primaria y devuelve un programa Python que, al ejecutarse, produce la respuesta; util para generar explicaciones paso a paso verificables.
- Generacion de datasets de problemas resueltos: se puede usar para sintetizar pares (enunciado, programa) en ucraniano y ampliar corpus de entrenamiento o evaluacion para modelos mayores.
- Verificacion automatica de ejercicios: integrado en una plataforma educativa, el codigo generado se ejecuta en un sandbox y se compara con la respuesta del alumno, aportando trazabilidad del razonamiento.
- Evaluacion de modelos pequenos en idiomas de bajos recursos: sirve como referencia para medir cuanto puede especializarse un modelo de 4B en ucraniano con un adaptador de bajo coste.
- Prototipado de asistentes educativos: al ser un adaptador de 0,7 GB sobre un base de 4B, permite desplegar un asistente matematico en infraestructura modesta para pilotos en aulas.
- Investigacion en Program-of-Thought: permite reproducir y comparar la estrategia de generar codigo frente a la de generar la respuesta directa en un dominio acotado y con datos publicos.
- Generacion de ejercicios con variantes: los cuatro patrones sinteticos (N-DIVREM, N-ROUND, U-MASS, F-REDUCE) permiten generar problemas parametrizados para practicas de refuerzo.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Precision de validacion | 97,50% (195/200) | Split de validacion fijo del autor |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval u otros) en la informacion disponible. El unico dato de rendimiento es la precision de validacion reportada en la model card, sin comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en 4 bits ocupa aproximadamente 2,5-3 GB de pesos; en FP16, unos 8 GB. El adaptador anade una fraccion minima (0,7 GB en disco).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). En FP16 requiere al menos 8-10 GB.
- Opciones de despliegue: el adaptador es PEFT y se puede cargar con transformers + peft; para inferencia con cuantizacion, llama.cpp u Ollama requieren convertir el adaptador y fusionarlo con el modelo base; vLLM y TGI admiten adaptadores LoRA sobre el modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-Math-LoRA | ~4B (base) + adaptador | No disponible (entrenado a 2048) | Program-of-Thought en ucraniano | Apache 2.0 | Hugging Face (adaptador) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | ~4B | No disponible | Modelo base multilingue IT | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen3-4B | ~4B | No disponible | LLM generalista y razonamiento | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 y la libreria PEFT.
- Dominio muy restringido: entrenado solo con 1.133 ejemplos y cuatro subcategorias de problemas de quinto grado; el rendimiento fuera de ese dominio no esta evaluado.
- La precision del 97,50% procede de un split de validacion fijo del propio autor, no de un benchmark independiente; puede no generalizar a otros conjuntos.
- Riesgo de alucinacion: aunque el modelo genera codigo ejecutable, puede producir programas sintacticamente validos pero logicamente incorrectos; se recomienda ejecutar y verificar el codigo en un sandbox.
- Idioma: el foco es el ucraniano; el comportamiento en castellano u otros idiomas no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos destilados de Qwen/Qwen3-4B antes de un despliegue en produccion.
- Sin datos de sesgos, evaluaciones de seguridad ni latencia; no apto para produccion sin una evaluacion propia.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/r0mario/MamayLM-4B-Math-LoRA
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo usado para destilacion: https://huggingface.co/Qwen/Qwen3-4B
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (libreria del adaptador): https://github.com/huggingface/peft
