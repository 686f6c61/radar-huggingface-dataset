# srimanthhh/qwen2.5-1.5b-clinical-notes-lora

## Resumen

`srimanthhh/qwen2.5-1.5b-clinical-notes-lora` es un adaptador LoRA (entrenado con QLoRA y Unsloth) sobre el modelo instructivo Qwen2.5-1.5B, publicado en Hugging Face por el usuario `srimanthhh`. Su propósito es convertir una conversación de tipo médico-paciente en una nota clínica estructurada en JSON con cinco campos: `chief_complaint`, `history`, `medications`, `assessment` y `plan`.

El adaptador se entrenó con 107 visitas simuladas procedentes de ACI-Bench (licencia CC BY 4.0), sin datos reales de pacientes. La relevancia práctica reside en que el ajuste fino consigue que el modelo base, que apenas producía JSON válido de forma consistente (0 % con los cinco campos completos), genere el esquema correcto en el 100 % de los casos de test, con un aumento de ROUGE-L de 0,190 a 0,354. El proyecto se publica como ejercicio de fin de curso, no como producto clínico.

El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador (formato safetensors con PEFT), no el modelo base completo. No consta ningún tipo de descarga ni interacción en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parámetros totales | 1,5 mil millones (modelo base); parámetros del adaptador no disponibles |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | El adaptador se entrenó con QLoRA (cuantización de 4 bits del base); cuantizaciones propias del adaptador no disponibles |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parámetros. Sobre él se ha entrenado un adaptador LoRA de rango 16 y alpha 16 mediante QLoRA con la librería Unsloth, partiendo del checkpoint ya cuantizado en 4 bits `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`. La configuración de entrenamiento usó una tasa de aprendizaje de 2e-4, 3 épocas y una Tesla T4, con un tiempo total de 6,6 minutos y un pico de VRAM de 12,67 GB.

Los datos de entrenamiento provienen de 80 visitas de la parte de test de ACI-Bench (107 visitas simuladas en total, licencia CC BY 4.0), consistentes en diálogos generados mediante role-play y sin información real de pacientes. El objetivo de salida es un objeto JSON con los cinco campos mencionados. No consta el uso de RLHF ni DPO. Una innovación práctica relevante es la regla de decodificación `StopRepeats`, descrita en el cuaderno de ejecución: cierra un campo cuando una misma frase aparece por tercera vez. Esta regla no forma parte del adaptador, sino del código de inferencia.

## Capacidades

- Generación de texto conversacional en inglés, orientada a resúmenes estructurados.
- Conversión de diálogos médico-paciente en notas clínicas JSON con cinco campos fijos.
- Generación coherente de JSON con el esquema solicitado (100 % de JSON válido con los cinco campos en los 80 casos de test, frente al 0 % del modelo base).
- Razonamiento básico y resumen extractivo: mejora sustancial de ROUGE-L respecto al modelo base (0,354 frente a 0,190).
- Capacidad multi-turno derivada del modelo base.
- No consta soporte específico de tool calling ni de agentes; el modelo base Qwen2.5 sí lo ofrece, pero no se ha evaluado para el adaptador.
- No consta capacidad de visión ni de audio.

## Casos de uso

- Prototipado de asistentes de transcripción clínica: a partir de una transcripción de consulta en inglés, el adaptador genera un JSON con estructura fija (motivo de consulta, historia, medicación, valoración y plan), útil como prueba de concepto académica.
- Corpus sintético para investigación en NLP clínico: permite generar notas anotadas sintéticas a partir de diálogos de ACI-Bench para entrenar o evaluar otros extractores.
- Evaluación comparativa de técnica de ajuste: sirve de referencia para medir el impacto de QLoRA sobre un modelo de 1,5 B en una tarea de extracción estructurada.
- Pipelines de postprocesado de texto médico en laboratorio: integrar la salida JSON en un sistema de búsqueda o indexación de documentos clínicos sintéticos.
- Ejercicio docente en ingeniería de IA: ejemplo reproducible de ajuste eficiente en GPU consumer o en una T4.
- Detección de alucinaciones en resúmenes: su tasa de notas con cifras o fármacos no mencionados (46 %) lo convierte en material de estudio de alucinación en tareas clínicas.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre 80 visitas de test:

| Métrica | Base | Fine-tuned | Fine-tuned sin StopRepeats |
|---|---|---|---|
| JSON válido con los cinco campos | 0 % | 100 % | 46 % |
| Igual, tras eliminar bloques de código | 95 % | 100 % | 46 % |
| ROUGE-L | 0,190 | 0,354 | 0,256 |
| Notas con una cifra o fármaco no mencionado | 9 % | 46 % | 45 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador en inferencia: el repositorio del adaptador ocupa 0,1 GB; el base Qwen2.5-1.5B-Instruct en BF16 requiere aproximadamente 3 GB de VRAM y en cuantización de 4 bits alrededor de 1-2 GB.
- Para reproducir el entrenamiento se usó una Tesla T4 con 12,67 GB de pico de VRAM, por lo que cualquier GPU con al menos 16 GB (RTX 4060 Ti 16GB, RTX 4090, A10, L4) es suficiente; en la T4 el entrenamiento completo tardó 6,6 minutos.
- Cabe con holgura en GPU consumer de 8 GB en cuantización de 4 bits del modelo base.
- Opciones de despliegue: transformers + PEFT (según la model card), y, dado que el adaptador puede fusionarse sobre un modelo Qwen2.5-1.5B estándar, también es compatible con llama.cpp, Ollama o vLLM tras dicha fusión y conversión a GGUF (no se documenta explícitamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `srimanthhh/qwen2.5-1.5b-clinical-notes-lora` | 1,5 B (base) + LoRA | no disponible | ROUGE-L 0,354; JSON válido 100 % | Apache 2.0 | Repositorio público de HF |
| Qwen2.5-1.5B-Instruct (base) | 1,5 B | no disponible | ROUGE-L 0,190; JSON válido con cinco campos 0 % (95 % tras limpiar bloques de código) | Apache 2.0 | Repositorio público de HF |
| Adaptadores clínicos de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone del modelo base como comparación directa en la información proporcionada; no se han localizado modelos equivalentes de tamaño similar y tarea idéntica en la descripción del repositorio.

## Limitaciones y advertencias

- El propio autor declara que es un proyecto personal de fin de curso y no un producto médico: no debe usarse en atención real a pacientes.
- Riesgo de alucinación elevado: el 46 % de las notas del modelo ajustado incluyó una cifra o fármaco no mencionado en el diálogo, frente al 9 % del modelo base; el dato inventado más habitual es la edad del paciente.
- Puede equivocarse en nombres de medicamentos o en afirmaciones de tipo "denies".
- Sin la regla `StopRepeats` en la decodificación, el modelo puede entrar en bucles repitiendo una frase y producir JSON incompleto (solo 46 % de JSON válido con los cinco campos).
- Solo soporta inglés; no hay datos para otros idiomas.
- Licencia Apache 2.0 en el adaptador, pero los datos ACI-Bench utilizados tienen licencia CC BY 4.0; conviene verificar la atribución en caso de redistribución del contenido generado.
- La longitud de contexto efectiva y el comportamiento con diálogos largos superiores a los de ACI-Bench no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/srimanthhh/qwen2.5-1.5b-clinical-notes-lora
- Repositorio de código y análisis: https://github.com/srimanthadep/DocGlassesAI
- ACI-Bench: https://github.com/wyim/aci-bench
- Modelo base (checkpoint cuantizado): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
