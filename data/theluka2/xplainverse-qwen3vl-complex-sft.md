# theluka2/xplainverse-qwen3vl-complex-sft

## Resumen

XPlainVerse Pass-2 complex SFT es un adaptador LoRA para Qwen/Qwen3-VL-8B-Instruct, desarrollado por el usuario theluka2 en el contexto del reto académico XPlainVerse (paper presentado en MRAC '26). El modelo resuelve una tarea muy concreta: dado un image RGB y una prompt condicionada por una etiqueta (real o fake), genera una explicación forense detallada y fundamentada, terminando con una línea de veredicto que contiene la etiqueta. Es decir, no es un detector de deepfakes autónomo, sino un generador de explicaciones sobre una clasificación que ya viene dada en la entrada.

El adaptador se entrena sobre Qwen3-VL-8B-Instruct, un modelo vision-language de 8.000 millones de parámetros con torre de visión congelada durante el fine-tuning. La innovación del trabajo no está en la arquitectura, sino en el pipeline de datos y prompts: se mezclan prompts primarias con variantes hipotéticas (fake/real) en una proporción aproximada del 50%, y se filtran las referencias complejas de la clase fake exigiendo al menos tres frases y 80 palabras.

Es relevante ahora porque forma parte de una línea de trabajo en explicabilidad de detección de imágenes manipuladas: el adaptador SFT es la primera etapa de un pipeline que continúa con un modelo afinado mediante GRPO (xplainverse-qwen3vl-complex-grpo). El repo es pequeño (0,1 GB, solo el adaptador) y la licencia del adaptador es Apache-2.0, aunque el modelo base arrastra la licencia Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-language Qwen3-VL-8B-Instruct |
| Parámetros totales | 8.000 millones (modelo base); el adaptador LoRA añade un conjunto reducido no especificado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar de Qwen3-VL) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el base Qwen3-VL es multilingüe) |
| Licencia | Apache-2.0 para el adaptador; el modelo base usa licencia Qwen |
| Formato de pesos | safetensors (adapter_model.safetensors) + prompt_v2.txt |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango r=16 y alpha=32 aplicado únicamente sobre el modelo de lenguaje; la torre de visión permanece congelada. El modelo base es Qwen3-VL-8B-Instruct, un transformer vision-language de 8.000 millones de parámetros que procesa imagen y texto y genera texto. La tarea de entrenamiento es image-text-to-text con prompt condicionada por etiqueta: la etiqueta real o fake se inyecta en la prompt del usuario y el modelo debe producir una explicación compleja más la línea de veredicto.

El entrenamiento usa el split de train del dataset Abhijeet8901/XPlainVerse, construido con el script dataset/build_swift_jsonl_v2.py que genera train_vlm_v2.jsonl. Las prompts (prompt_v2.txt) combinan una prompt primaria con variantes hipotéticas fake/real en una mezcla aproximada del 50%. Las referencias complejas de la clase fake se conservan solo si tienen al menos 3 frases y 80 palabras. El schedule es de 1 época, batch efectivo de 32 sobre 4 GPUs, learning rate 1,5e-4, con checkpoint en el paso 1655. La validación se hace sobre un subconjunto de val_vlm_v2.jsonl. No se documentan en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO en esta etapa (el pipeline continúa con una etapa GRPO separada).

## Capacidades

- Generación de explicaciones forenses detalladas a partir de una imagen y una etiqueta dada (real o fake).
- Razonamiento multimodal image-text-to-text sobre imágenes RGB.
- Generación de texto fundamentado con estructura de explicación compleja y veredicto final embebido en la salida.
- Manejo de prompts condicionadas por etiqueta, incluyendo variantes hipotéticas de la clase opuesta.
- Capacidades multilingües heredadas del modelo base Qwen3-VL (no declaradas explícitamente en la model card).
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico en la información disponible.
- No se documenta modo thinking explícito, audio ni otras modalidades adicionales.

## Casos de uso

- Auditoría de sistemas de detección de deepfakes: dado un veredicto ya emitido por un clasificador, el adaptador genera la justificación textual que se adjunta al informe, lo que facilita la revisión humana de decisiones automatizadas.
- Generación de informes de peritaje: en un flujo de análisis forense de imágenes, el modelo produce explicaciones estructuradas y fundamentadas que pueden incorporarse a un documento técnico, gracias a la prompt condicionada por etiqueta que fija el sentido del veredicto.
- Investigación en explicabilidad multimodal: el adaptador sirve como línea base reproducible para estudiar cómo varía la calidad de la explicación según la etiqueta de entrada y el prompt hipotético.
- Evaluación de datasets de explicación: se puede usar para generar explicaciones de referencia sobre el conjunto XPlainVerse y compararlas con las anotaciones humanas, midiendo cobertura y consistencia.
- Formación y divulgación: en entornos educativos sobre verificación de imágenes, el modelo puede ilustrar por qué una imagen se clasifica como manipulada, siempre que la etiqueta la aporte un sistema externo.
- Segunda etapa de un pipeline de alignment: el adaptador SFT es el punto de partida documentado para el fine-tuning con GRPO (xplainverse-qwen3vl-complex-grpo), por lo que sirve como referencia para reproducir la etapa supervisada antes del refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de la tarea XPlainVerse.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; para inferencia hay que cargar el modelo base Qwen3-VL-8B-Instruct completo.
- VRAM estimada para el base en precisión completa (BF16): en torno a 16 GB solo para pesos, más overhead de activaciones y visión; se recomienda 24 GB o más.
- En cuantización de 8 bits, el base ronda los 8-9 GB de pesos; en 4 bits, alrededor de 5-6 GB, lo que permite ejecución en GPUs consumer con suficiente VRAM.
- GPUs recomendadas: A100 40/80 GB o H100 para producción y batch alto; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en BF16 ajustada; GPUs de 16 GB solo con cuantización agresiva.
- Opciones de despliegue: el adaptador es compatible con PEFT; para servir el base se puede usar vLLM, TGI o llama.cpp/Ollama si se convierte a GGUF, aunque la información disponible no confirma soporte verificado de todas estas rutas para este adaptador concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XPlainVerse Pass-2 complex SFT (este) | 8B (base) + LoRA | no disponible | Explicación forense condicionada por etiqueta | Apache-2.0 (adaptador) / Qwen (base) | Hugging Face, 38 descargas |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible en esta ficha | Vision-language general | Qwen | Hugging Face, ampliamente usado |
| theluka2/xplainverse-qwen3vl-complex-grpo | 8B (base) + LoRA | no disponible | Explicación forense tras GRPO | Apache-2.0 (adaptador) / Qwen (base) | Hugging Face, misma línea de trabajo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo no detecta deepfakes por sí mismo: la etiqueta real o fake se le pasa en la prompt; su función es explicar, no clasificar.
- Riesgo de alucinación en las explicaciones: al ser un modelo generativo, puede producir justificaciones plausibles pero no fundamentadas en la imagen.
- La model card no declara idiomas soportados; el comportamiento multilingüe depende del base y no está validado para esta tarea.
- No se documentan sesgos específicos del adaptador; el dataset XPlainVerse y el base Qwen3-VL pueden introducir sesgos propios que no se han caracterizado.
- La licencia Apache-2.0 cubre solo el adaptador; el uso comercial del conjunto requiere cumplir la licencia Qwen del modelo base.
- El adaptador está entrenado con una prompt concreta (prompt_v2.txt) y un formato de etiqueta específico; desviarse de ese formato puede degradar la calidad de la salida.
- Solo se ha validado sobre un subconjunto de val_vlm_v2.jsonl; no hay evidencia de generalización a otros dominios de imágenes.
- El repo tiene muy poca tracción (38 descargas, 0 likes) y no se han publicado benchmarks, por lo que su robustez en producción no está contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theluka2/xplainverse-qwen3vl-complex-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Continuación GRPO: https://huggingface.co/theluka2/xplainverse-qwen3vl-complex-grpo
- Dataset: https://huggingface.co/datasets/Abhijeet8901/XPlainVerse
- Paper (MRAC '26): https://doi.org/10.1145/3840474.3840547
- Código: https://github.com/TheLukaDragar/XPlainVerse-ACMChallenge
