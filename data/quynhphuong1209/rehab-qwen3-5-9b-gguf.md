# quynhphuong1209/Rehab-Qwen3.5-9B-GGUF

## Resumen

Rehab-Qwen3.5-9B-GGUF es una adaptación QLoRA del modelo base Qwen/Qwen3.5-9B, publicada por el usuario quynhphuong1209 y orientada a asistencia clínica de rehabilitación en vietnamita e inglés. Forma parte del proyecto Rehab AI Monitor, una plataforma de chat que envuelve el modelo con un recuperador E5 multilingüe, reglas deterministas de señales de alarma, redacción de PII y cuatro capas de guardrails médicos. El modelo está pensado para tareas de pregunta-respuesta clínica de rehabilitación (PHCN) y conversación general en ambos idiomas.

El artefacto publicado en Hugging Face es un GGUF cuantizado en Q4_K_M (unos 5,5 GB) para ejecución con llama.cpp. Según la model card, en el momento de la publicación el entrenamiento QLoRA seguía en curso en una GPU Tesla T4 de Google Colab (loss de validación de 0,7549 en el paso 60), y el fichero GGUF se subiría automáticamente al completarse. El repositorio se registra con licencia Apache 2.0 y el modelo base es Qwen/Qwen3.5-9B.

Resulta relevante porque muestra un pipeline reproducible (notebook de finetune incluido, script de construcción del dataset, splits con verificación de fuga de test) y un enfoque explícito de seguridad clínica, aunque su uso queda restringido a investigación y educación, no a diagnóstico ni prescripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B); no se detalla en la informacion disponible |
| Parametros totales | 9B (indicado en el nombre del modelo Qwen3.5-9B); desglose no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~5,5 GB) |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (library_name: llama.cpp); adaptadores LoRA fusionados segun el pipeline |

## Arquitectura y entrenamiento

El modelo se obtiene mediante QLoRA de 4 bits sobre Qwen/Qwen3.5-9B, usando Unsloth y TRL `SFTTrainer`, con rango r=16 y lora_alpha=32 aplicados a todas las proyecciones de atención y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento se ejecuta durante 2 épocas con lr=1,5e-4, esquema coseno, `eval_strategy="steps"` y `load_best_model_at_end=True`; después se fusionan los adaptadores y se exporta el GGUF Q4_K_M.

El dataset se preparó con el script `build_colab_qwen35_dataset.py`, incluido en el repositorio. Está compuesto por 1.500 ejemplos vietnamitas y 1.500 ingleses de Q&A de rehabilitación (PHCN) aprobados, más 166 pares únicos de chat abierto (razonamiento cotidiano, conversión de unidades, dialectos del norte/centro/sur de Vietnam, redacción cortés, abstención controlada y límites de seguridad médica) reescalados x4. Se incluye opcionalmente un *replay* de 1.500 muestras de `bkai-foundation-models/vi-alpaca` para preservar la fluidez general en vietnamita y mitigar el olvido catastrófico. El split final del proyecto tiene 3.424 filas de entrenamiento y 252 de validación, verificado contra 49 preguntas de evaluación retenidas sin fugas (`leaked_skipped: 0`).

## Capacidades

- Generación de texto en vietnamita e inglés.
- Pregunta-respuesta clínica de rehabilitación (contenido basado en ejemplos aprobados de PHCN).
- Conversación multi-turno de chat abierto: razonamiento cotidiano, conversión de unidades, redacción cortés y abstención controlada.
- Reconocimiento de variantes dialectales del vietnamita (norte, centro y sur).
- Aplicación de límites de seguridad médica y abstención ante peticiones fuera de alcance.
- Integración en el producto Rehab AI Monitor (chat panel), con selección entre variantes 2B (Fast), 4B (Balanced) y 9B (Deep).
- No se documentan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso

- Asistente informativo de rehabilitación para pacientes y cuidadores: el modelo responde preguntas frecuentes sobre ejercicios y cuidados en vietnamita o inglés, aprovechando los 3.000 ejemplos aprobados de PHCN.
- Formación de estudiantes de fisioterapia: como apoyo educativo en modo chat, con las limitaciones de seguridad explícitas que impiden emitir diagnósticos o prescripciones.
- Atención bilingüe a comunidades vietnamitas: la cobertura de vietnamita e inglés permite atender a usuarios que preguntan en cualquiera de los dos idiomas, incluyendo variantes dialectales.
- Backend de chat en Rehab AI Monitor: el modelo se configura mediante `REHAB_OWN_WRITER_MODEL` y `REHAB_OPEN_WRITER_MODEL` en `backend/own_writer.py`, con el recuperador E5 y las cuatro capas de guardrails médicos por delante.
- Despliegue local con llama.cpp: el GGUF Q4_K_M de ~5,5 GB puede ejecutarse en estaciones de trabajo modestas para prototipado y pruebas de integración sin depender de la nube.
- Investigación sobre QLoRA en dominios clínicos: el repositorio documenta el pipeline completo (script de dataset, notebook de finetune, splits verificados), útil como referencia reproducible.
- Evaluación comparativa de variantes 2B/4B/9B: la propia interfaz de Rehab AI Monitor permite alternar entre las tres para medir latencia y calidad en el chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un dato de entrenamiento: loss de validación de 0,7549 en el paso 60 del QLoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa ~5,5 GB, por lo que se necesita ese tamaño más el overhead de la ventana de contexto; con contexto moderado, alrededor de 6-7 GB.
- GPU recomendadas: Google Colab Tesla T4 / L4 / A100 figuran como entornos de entrenamiento en la model card; para inferencia del GGUF, cualquier GPU con ≥8 GB de VRAM es suficiente, sin datos concretos de throughput.
- Cabe en GPU de consumo: sí, en tarjetas con ≥8 GB de VRAM (p. ej. RTX 3060 Ti 8 GB, RTX 4060 Ti 8/16 GB, RTX 4090) con Q4_K_M.
- Opciones de despliegue: llama.cpp (library_name declarado), Ollama mediante importación de GGUF y, en general, cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.
- Entrenamiento: el QLoRA cabe en una Tesla T4 de Google Colab (la propia model card indica que el entrenamiento se ejecutó allí).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rehab-Qwen3.5-9B-GGUF | 9B | no disponible | sin benchmarks publicados (val loss 0,7549) | Apache 2.0 | Hugging Face (GGUF, llama.cpp) |
| Rehab-Qwen3.5-2B (variante del mismo autor) | 2B | no disponible | no disponible | no disponible | segun la model card, en Rehab AI Monitor |
| Rehab-Qwen3.5-4B (variante del mismo autor) | 4B | no disponible | no disponible | no disponible | segun la model card, en Rehab AI Monitor |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

Las variantes 2B y 4B son las alternativas naturales dentro del mismo proyecto; el modelo base Qwen/Qwen3.5-9B es la referencia de partida. No hay datos suficientes en la información proporcionada para comparar contra otros modelos clínicos o de 9B de terceros.

## Limitaciones y advertencias

- Modelo de investigación y educativo: la model card prohíbe explícitamente su uso para diagnóstico médico autónomo, dosificación de medicamentos o triaje de emergencias.
- No se recomienda usar el GGUF aislado en atención al paciente: sin el recuperador E5, las reglas de alarma, la redacción de PII y las cuatro capas de guardrails de Rehab AI Monitor, el riesgo de respuestas inseguras aumenta.
- Sesgos conocidos: no documentados en la información disponible; el sesgo puede heredarse del modelo base Qwen y del dataset.
- Riesgo de alucinación: presentes en cualquier modelo generativo de 9B; los guardrails médicos del producto están pensados para mitigarlo, no para eliminarlo.
- Limitaciones de idioma: cobertura solo vietnamita e inglés; el replay con vi-alpaca mitiga el olvido, pero la calidad en otros idiomas no está garantizada.
- Estado de entrenamiento: en la publicación, el entrenamiento seguía en curso; el GGUF se subiría al completarse, por lo que la versión publicada puede no ser definitiva.
- Licencia Apache 2.0: permite uso comercial del modelo base, pero la finalidad clínica declarada excluye la atención médica sin supervisión humana.
- Descargas y likes a cero en el momento de la captura: no hay evidencia pública de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/Rehab-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Producto Rehab AI Monitor: https://rehab-ai-monitor.com
- Dataset de replay citado: bkai-foundation-models/vi-alpaca (en Hugging Face; enlace directo no proporcionado en la información disponible)
