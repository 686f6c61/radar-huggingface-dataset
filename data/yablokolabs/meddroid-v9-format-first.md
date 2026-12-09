# yablokolabs/meddroid-v9-format-first

## Resumen

MedDroid-v9-format-first es un ajuste fino mediante LoRA sobre MedDroid-v9, que a su vez parte de MedGemma-4B-it (la variante de 4.000 millones de parametros de Google orientada a tareas medicas). Lo publica el usuario yablokolabs y su objetivo declarado es que el modelo mantenga el contrato de respuesta de "Second Opinion" en casos clinicos complejos, priorizando el cumplimiento del formato sobre la calidad del razonamiento diagnostico. Es, por tanto, un experimento de alineacion de formato, no un modelo medico de proposito general.

El modelo parte de MedCaseReasoning (split de entrenamiento, 13.092 casos), aunque solo 833 casos (6,4%) superan el validador de codigos ICD-10-CM del arnes de evaluacion. El autor es explicito: el fine-tune mejora la latencia (de 200 s/caso a 20 s/caso) y reduce ligeramente las violaciones de formato (de 19/20 a 16/20), pero empeora el ranking del diagnostico confirmado (top-5 cae del 55% al 35%). Es relevante ahora porque documenta con transparencia un caso de estudio sobre como optimizar la estructura de salida puede degradar el razonamiento clinico.

Se distribuye como adaptador LoRA (14,9 M parametros entrenables) en safetensors y como GGUF cuantizado Q4_K_M de 2,49 GB, con licencia "other" heredada de los terminos de Health AI Developer Foundations de Google. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma), ajuste fino con LoRA/PEFT sobre MedGemma-4B-it |
| Parametros totales | 3.880.263.168 (modelo fusionado); adaptador LoRA: 14,9 M entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max sequence 4096) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); entrenamiento en 4-bit (bnb-4bit) |
| Idiomas soportados | en (ingles) |
| Licencia | other (derivada de los terminos de Health AI Developer Foundations de Google) |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre MedGemma-4B-it en cuantizacion 4-bit (unsloth/medgemma-4b-it-unsloth-bnb-4bit). El entrenamiento se realizo con Unsloth durante 3 epocas, 315 pasos, batch 1 con acumulacion de gradiente 8, learning rate 5e-5 con scheduler coseno, optimizador adamw_8bit y longitud maxima de secuencia 4096. La perdida final de entrenamiento fue 0,573. La exportacion a GGUF Q4_K_M se hizo con save_pretrained_gguf.

Los datos de entrenamiento son el split de entrenamiento de MedCaseReasoning (13.092 casos), con objetivos construidos de forma determinista usando las tablas ICD-10-CM de CMS/CDC como unica autoridad de codificacion. Los "facts" son oraciones del propio caso limitadas a 160 caracteres, el diagnostico publicado encabeza el diferencial, las alternativas son las que los autores consideraron (completadas con miembros del mismo termino principal del indice alfabetico ICD-10-CM) y cada codigo debe ser una frase del indice o contenerla. Solo 833 de 13.092 casos (6,4%) superan el validate() del arnes, principalmente porque 9.542 diagnosticos publicados son enfermedades raras no listadas con ese nombre en ICD-10-CM. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto clinico en ingles con un contrato de respuesta estructurado (formato "Second Opinion").
- Produccion de un diferencial diagnostico con codigos ICD-10-CM, sujeto a validacion mediante validate().
- Razonamiento diagnostico de soporte a decision (heredado de MedGemma-4B-it y MedDroid-v9), aunque degradado en ranking respecto al modelo base segun el propio autor.
- Generacion de preguntas y pruebas clinicas (p_qt) segun el contrato, aunque no supervisada en este fine-tune.
- Relleno de campos de anclaje (anchoring) y banderas rojas (redFlags), aunque con defectos documentados: 15 de 20 respuestas copian el texto de ejemplo del prompt en anchoring.
- Capacidades multilingues: solo ingles declarado.
- No se documenta soporte de tool calling, function calling ni modo thinking explicito.
- No se documenta capacidad de vision ni audio en esta ficha.

## Casos de uso

- Evaluacion de investigacion sobre alineacion de formato: sirve como caso de estudio controlado para medir como un ajuste fino orientado a estructura afecta al ranking diagnostico, comparando contra MedDroid-v9 con el mismo arnes.
- Prototipado de asistentes de segunda opinion en entornos de hackathon: el GGUF Q4_K_M de 2,49 GB permite ejecutar el contrato de respuesta en hardware modesto con latencia de unos 20 s/caso, adecuado para demos.
- Pruebas de validacion de pipelines ICD-10-CM: el modelo emite codigos que pueden pasarse por validate() para ejercitar el validador y detectar casos de formato invalido en el arnes.
- Generacion de diferenciales estructurados para anotacion asistida: util para prellenar plantillas de diferencial que un revisor humano corrige, dado que el autor advierte que no es para diagnostico.
- Benchmarking de latencia en inferencia local: al ser diez veces mas rapido que MedDroid-v9 en el mismo arnes, sirve para comparar motores de inferencia (transformers, llama.cpp) en tareas clinicas estructuradas.
- Docencia e investigacion sobre defectos de prompt: los fallos documentados (copia del texto de ejemplo en anchoring, diferenciales de una sola entrada) son material concreto para estudiar diseno de prompts en dominios medicos.

## Benchmarks y rendimiento

Resultados sobre las mismas 20 casos abiertos (meddroid_eval.load_medcasereasoning(n=20, seed=42, split="test")), con el mismo arnes:

| Modelo | top-1 | top-3 | top-5 | Problemas de formato | Errores | s/caso |
|---|---|---|---|---|---|---|
| MedDroid-v9 | 40% | 55% | 55% | 19/20 | 0 | 200 |
| format-first | 35% | 35% | 35% | 16/20 | 0 | 20 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M pesa 2,49 GB; con overhead de contexto de 4096 tokens se estima un uso de VRAM en torno a 3-4 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); en A100/H100 el modelo queda sobredimensionado para el hardware.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM en cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (via GGUF), transformers con el adaptador LoRA, y el arnes meddroid_eval. El autor advierte que los wheels precompilados de llama-cpp-python son CUDA 12 y fallan en la imagen CUDA 13 de Kaggle, por lo que uso transformers en su evaluacion.
- Latencia y throughput: 20 s/caso medidos en el arnes descrito, frente a 200 s/caso de MedDroid-v9.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-5 (20 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9-format-first | 3,88 B | no disponible | 35% | other | Hugging Face (GGUF + LoRA) |
| MedDroid-v9 | 3,88 B (base) | no disponible | 55% | other | Hugging Face (LoRA) |
| MedGemma-4B-it | 4 B | no disponible | no evaluado en este arnes | Health AI Developer Foundations | Hugging Face |

## Limitaciones y advertencias

- El propio autor declara que el modelo es peor que MedDroid-v9 en el ranking del diagnostico confirmado: top-5 cae del 55% al 35%.
- 15 de 20 respuestas copian el texto de ejemplo del prompt en el campo anchoring; es un defecto de diseno del prompt que el fine-tune hereda.
- 4 de 20 respuestas emiten un diferencial de una sola entrada, por lo que top-3 no puede superar a top-1.
- Solo el 6,4% de los casos de entrenamiento (833 de 13.092) superan el validador; el sesgo de seleccion es severo y limita la generalizacion.
- El fine-tune no supervisa la mitad del contrato (preguntas y pruebas), y los campos anchoring y redFlags se entrenaron como null o lista vacia.
- Riesgo de alucinacion en codigos ICD-10-CM y en diagnosticos: no debe usarse para diagnostico clinico, solo como soporte a decision para un medico cualificado.
- Licencia "other" derivada de los terminos de Health AI Developer Foundations de Google; restricciones para uso comercial no detalladas en la informacion disponible, pero el autor indica que se publica para investigacion y evaluacion de hackathon, no para uso clinico.
- Idioma limitado a ingles; sin soporte documentado de otros idiomas.
- No se documenta contexto maximo de inferencia mas alla de los 4096 tokens usados en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yablokolabs/meddroid-v9-format-first
- Modelo base del adaptador: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Modelo base original: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- Resultados por caso: scores.json incluido en el repositorio del modelo
- Terminos de Health AI Developer Foundations de Google: no disponible en la informacion proporcionada
- Paper de MedCaseReasoning: no disponible en la informacion proporcionada
