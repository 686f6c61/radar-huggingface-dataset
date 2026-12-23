# Vk-codes/clinical-notes-qlora-adapter

## Resumen

`Vk-codes/clinical-notes-qlora-adapter` es un adaptador LoRA/QLoRA entrenado sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct` que convierte una conversación médico-paciente en una nota clínica estructurada en JSON con cinco campos: `chief_complaint`, `history`, `medications`, `assessment` y `plan`. Lo desarrolla el usuario de Hugging Face Vk-codes como demostración de investigación, y se publica bajo licencia Apache 2.0 con el código, el prompt y el análisis de errores en un repositorio de GitHub asociado.

El adaptador se entrenó con QLoRA (rango 16, alpha 16, learning rate 2e-4) mediante Unsloth sobre 101 encuentros del corpus ACI-Bench (CC BY 4.0), sin datos reales de pacientes. En el conjunto de test retenido de 79 encuentros alcanza un 86,1 % de JSON válido con los cinco campos y un ROUGE-L F1 de 0,313. Su relevancia es acotada: sirve como ejemplo reproducible de ajuste fino eficiente en parámetros para una tarea de extracción estructurada en el dominio clínico, no como herramienta lista para producción.

El propio autor advierte de que es solo una demo de investigación y no debe usarse en entornos clínicos, ya que el modelo sigue inventando hechos, incluidas dosis de medicación y alergias. El tamaño del repositorio es de 0,1 GB y el pipeline declarado es `text-generation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el modelo base tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 16 acoplado al modelo base `unsloth/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parámetros. El ajuste se realizó con QLoRA mediante la librería Unsloth, con una tasa de aprendizaje de 2e-4 y selección del mejor checkpoint entre 4 épocas (la época 3 resultó la mejor). No se especifican en la información disponible la longitud de contexto efectiva, el número de tokens de entrenamiento ni detalles sobre el dataset más allá de su origen.

Los datos de entrenamiento proceden de ACI-Bench (101 encuentros, licencia CC BY 4.0), un corpus de conversaciones médico-paciente sintéticas o anonimizadas sin datos reales de pacientes. La tarea de salida es la generación de una nota clínica en JSON con cinco campos fijos. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación adicionales. El autor recomienda decodificación greedy con penalización de repetición de 1,1, ya que sin ella el modelo tiende a entrar en bucles.

## Capacidades

- Generación de texto conversacional en inglés orientada a la extracción estructurada de información clínica.
- Conversión de transcripciones de diálogos médico-paciente en notas clínicas JSON con cinco campos: `chief_complaint`, `history`, `medications`, `assessment` y `plan`.
- Generación de JSON válido en el 86,1 % de los casos del conjunto de test retenido.
- Capacidad multilingüe: limitada al inglés según la etiqueta de idioma del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo de pensamiento): no disponibles.

## Casos de uso

- Prototipado de pipelines de documentación clínica: el adaptador puede usarse para explorar la extracción automática de notas estructuradas a partir de transcripciones, evaluando la calidad del JSON generado antes de plantear cualquier integración real.
- Investigación sobre ajuste fino eficiente en parámetros: sirve como referencia reproducible de QLoRA con Unsloth sobre un modelo de 1,5B para una tarea de dominio específico, con código y prompt publicados.
- Generación de datasets sintéticos de notas clínicas: el modelo puede producir notas JSON de ejemplo a partir de conversaciones de prueba para construir conjuntos de datos de evaluación o entrenamiento en entornos controlados.
- Evaluación de métricas de extracción estructurada: útil para comparar ROUGE-L y tasa de JSON válido frente a baselines en tareas de resumen clínico, como hace el repositorio del autor.
- Docencia y formación en NLP clínico: ejemplo práctico para ilustrar las limitaciones de los modelos pequeños en dominios sensibles, incluida la invención de dosis y alergias.
- Integración en entornos de bajo recurso: al ser un adaptador LoRA sobre un modelo de 1,5B, puede ejecutarse en GPU de consumo para pruebas de concepto y experimentos académicos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| JSON válido con cinco campos (test retenido, 79 encuentros) | 86,1 % |
| ROUGE-L F1 (test retenido) | 0,313 |
| Mejor época de entrenamiento | Época 3 (de 4) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 1,5B, la inferencia en precisión completa o cuantizada cabe en GPU de consumo, aunque no se proporcionan cifras.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo base, cabría en RTX 3060/4070/4090 y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM según cuantización, aunque el dato no está confirmado en la ficha.
- Opciones de despliegue: PEFT con la librería `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros adaptadores o modelos de la misma categoría.

## Limitaciones y advertencias

- El autor declara explícitamente que es una demo de investigación y no debe usarse en entornos clínicos.
- El modelo inventa hechos en conversaciones retenidas, incluidas dosis de medicación y alergias, lo que supone un riesgo grave en cualquier aplicación sanitaria.
- Solo admite inglés.
- Sin penalización de repetición (1,1) y decodificación greedy, el modelo tiende a entrar en bucles.
- El conjunto de entrenamiento es pequeño (101 encuentros) y procede de un único corpus (ACI-Bench), lo que limita la generalización.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base y el corpus ACI-Bench tienen sus propias condiciones que deben respetarse.
- No se documentan sesgos específicos, pero el dominio clínico y el tamaño reducido del modelo base hacen previsible una fiabilidad limitada en casos fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/Vk-codes/clinical-notes-qlora-adapter
- Repositorio GitHub (código, prompt, baseline y análisis de errores): https://github.com/Vk-codes/Clinical-notes-qlora
- Corpus ACI-Bench: https://github.com/wyim/aci-bench
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
