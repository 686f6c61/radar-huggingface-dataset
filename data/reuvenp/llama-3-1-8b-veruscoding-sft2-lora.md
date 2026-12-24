# ReuvenP/Llama-3.1-8B-VerusCoding-SFT2-LoRA

## Resumen

Llama-3.1-8B-VerusCoding-SFT2-LoRA es un adaptador LoRA (PEFT) desarrollado por ReuvenP que convierte a un modelo base Llama 3.1 de 8B en un generador especializado de código Verus: implementaciones en Rust anotadas con pruebas formales a partir de una especificación dada. Verus es un lenguaje y verificador formal que extiende Rust con anotaciones de corrección que se comprueban estáticamente, por lo que la tarea exige generar simultáneamente código compilable y aserciones de prueba verificables.

El adaptador se monta sobre el checkpoint intermedio `ReuvenP/Llama-3.1-8B-VerusCoding-SFT1` y corresponde a la variante SFT2 (SFT1 más 6 horas adicionales de ajuste supervisado) del trabajo *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code*, de Peleg y Katz (2026). El interés práctico reside en que demuestra una mejora sustancial sobre el modelo base sin instrucciones específicas (de 3,0 % a 16,2 % en Accuracy@1 en el benchmark Vericoding), y sirve como línea base frente a la variante principal del paper, que emplea RL guiado por verificador (GRPO) y alcanza el 20,2 %.

Se distribuye como safetensors PEFT con licencia Llama 3.1 y solo soporta inglés. El repositorio ocupa 1,4 GB y no registra descargas ni "me gusta" en el momento de la consulta, lo que indica un uso muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no declara número de parámetros propio (rango 128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens de longitud máxima de secuencia durante el entrenamiento; el contexto nativo de Llama 3.1 8B es 128K tokens |
| Tipos de cuantizacion | No disponible (no se publican variantes cuantizadas del adaptador) |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy de Meta) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1 8B-Instruct estándar (transformer decoder-only con atención causal) al que se ha aplicado ajuste supervisado mediante LoRA de rango 128 y dropout 0,05. El entrenamiento de SFT2 consistió en 6 horas adicionales sobre el checkpoint SFT1, con tasa de aprendizaje 1e-5 constante tras el calentamiento, tamaño de lote efectivo 32 y longitud máxima de secuencia 1.024. Se realizaron 6.663 pasos de optimizador en 8 GPU NVIDIA L40S, con TRL 0.28.0 y Accelerate 1.12.0.

Los datos de entrenamiento proceden de la parte 1 de VeruSyn, convertidos a pares (especificación, implementación), deduplicados y filtrados para eliminar especificaciones débiles, resultando en 1.144.161 muestras. No se menciona RLHF, DPO ni RL en esta variante; la variante GRPO del paper, con 6 horas de RL guiado por verificador, es la que incorpora esa fase y obtiene mejores resultados. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación en una sola turno de implementaciones en Verus (Rust con anotaciones de prueba formal) a partir de una especificación formal dada.
- Generación de anotaciones de prueba destinadas al verificador Verus (versión 0.2025.12.23.ab8296c en la evaluación).
- Conversación multi-turno y plantilla de chat de Llama 3.1 (rol de sistema, usuario y asistente).
- Soporte de generación determinista (temperatura 0) y estocástica (temperatura 1,0, top-p 0,9) según la evaluación.
- Capacidad multilingüe limitada: solo inglés en los datos y la etiqueta del modelo.
- No se documenta tool calling, function calling, uso como agente ni modo de razonamiento extendido.

## Casos de uso

- Generación de implementaciones verificadas en Rust: dado un archivo `.rs` con una firma y una especificación Verus, el modelo devuelve un bloque de código `verus` con la implementación y las anotaciones de prueba; el desarrollador inserta únicamente la implementación y la valida con Verus en modo `--no-cheating`.
- Asistencia a proyectos de sistemas críticos: útil para prototipar funciones con postcondiciones formales en componentes donde se exige corrección demostrada (criptografía, controladores, estructuras de datos concurrentes).
- Evaluación comparativa de técnicas de entrenamiento: sirve como línea base SFT2 frente a variantes GRPO o SFT continuo en investigación sobre verificación formal y LLMs.
- Filtrado previo en pipelines de generación de código verificado: el modelo puede proponer múltiples candidatos (muestreo a temperatura 1,0) que luego se verifican automáticamente, descartando los que no pasan el verificador.
- Educación en verificación formal: como ejemplo de cómo traducir una especificación matemática en código anotado, revisando después manualmente las pruebas generadas.
- Integración en entornos de investigación sobre assurance de LLMs: el propio paper lo enmarca en el proyecto europeo RobustifAI, y el adaptador permite reproducir los experimentos de SFT del trabajo.

## Benchmarks y rendimiento

Evaluación en el benchmark Vericoding, parte Verus (2.166 tareas), con Verus 0.2025.12.23.ab8296c. Accuracy@1 con temperatura 0 y Accuracy@5 con temperatura 1,0 y top-p 0,9; cada configuración se entrenó una vez.

| Variante | Accuracy@1 | Accuracy@5 |
|---|---|---|
| Base (Llama-3.1-8B-Instruct) | 3,0 % | 3,7 % |
| SFT1 (6 h de SFT) | 15,4 % | 22,7 % |
| SFT2 (SFT1 + 6 h de SFT) — este modelo | 16,2 % | 23,0 % |
| GRPO (SFT1 + 6 h RL guiado por verificador) | 20,2 % | 26,6 % |
| SFT continuo (12 h de SFT) | 15,9 % | 22,8 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- Modelo base Llama 3.1 8B en precisión FP16/BF16: aproximadamente 16-17 GB de VRAM para pesos, más memoria para la caché KV según la longitud de contexto efectiva.
- En cuantización de 8 bits: unos 9-10 GB; en 4 bits: unos 5-6 GB. No obstante, no se publican variantes cuantizadas oficiales del adaptador.
- GPU recomendadas por el autor para entrenamiento: 8x NVIDIA L40S (48 GB cada una). Para inferencia, una sola A100 40 GB, H100 80 GB o L40S es suficiente para FP16 con secuencias de hasta 1.024 tokens.
- Cabe en GPU de consumo: en FP16 no cabe en tarjetas de 16 GB; en 8 o 4 bits puede caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB) en cualquier caso, y en GPUs de 8-12 GB solo con cuantización agresiva no oficial.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan soportes específicos en vLLM, llama.cpp, Ollama o TGI, aunque el formato PEFT puede adaptarse o fusionarse con el modelo base para su uso en frameworks que lo requieran.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vericoding Verus Acc@1 | Licencia |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (base) | 8B | 128K | 3,0 % | Llama 3.1 |
| SFT1 (ReuvenP) | 8B + LoRA | 128K | 15,4 % | Llama 3.1 |
| **SFT2 (este modelo)** | 8B + LoRA | 128K | 16,2 % | Llama 3.1 |
| GRPO (mismo paper) | 8B + LoRA | 128K | 20,2 % | Llama 3.1 |

No se dispone de datos de modelos comparables de otros autores especializados en Verus en la información proporcionada.

## Limitaciones y advertencias

- La aceptación por el verificador demuestra que el código cumple la **especificación proporcionada**, no que la especificación refleje la intención real; una postcondición débil puede cumplirse trivialmente (por ejemplo, devolviendo una constante).
- La evaluación se limitó a funciones únicas; no se ha comprobado el comportamiento en programas extensos o con múltiples funciones interdependientes.
- La salida debe revisarse antes de ejecutarla: el modelo puede haber modificado la especificación original, por lo que el flujo recomendado es extraer solo la implementación, insertarla en el archivo de especificación y verificar con `--no-cheating`.
- Riesgo de alucinación presente como en cualquier LLM, agravado por la especificidad del dominio (Verus y anotaciones de prueba).
- Solo soporta inglés en la información disponible.
- La licencia Llama 3.1 Community License impone restricciones de uso (incluida la Acceptable Use Policy de Meta) y debe revisarse antes de uso comercial.
- Proyecto muy reciente y sin tracción (0 descargas, 0 likes); el autor no garantiza soporte ni actualizaciones.
- No es un modelo de propósito general: para tareas de código ajenas a Verus conviene usar el modelo base o adaptadores específicos.

## Enlaces

- Hugging Face: https://huggingface.co/ReuvenP/Llama-3.1-8B-VerusCoding-SFT2-LoRA
- Checkpoint base del adaptador: https://huggingface.co/ReuvenP/Llama-3.1-8B-VerusCoding-SFT1
- Código del proyecto: https://github.com/R-Peleg/verus_coding
- Verus (lenguaje y verificador): https://github.com/verus-lang/verus
- Paper: "Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code", Peleg, R. y Katz, G., 2026 (cita BibTeX incluida en la model card; sin URL directa disponible)
