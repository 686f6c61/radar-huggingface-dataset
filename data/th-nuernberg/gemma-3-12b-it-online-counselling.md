# th-nuernberg/gemma-3-12b-it-online-counselling

## Resumen

`gemma-3-12b-it-online-counselling` es un adaptador LoRA publicado por la Technische Hochschule Nürnberg Georg Simon Ohm sobre el checkpoint instruido `google/gemma-3-12b-it`. El adaptador se ha entrenado con ajuste supervisado sobre conversaciones reales de orientación psicológica en alemán e inglés, de modo que el modelo aprenda el registro del lado del consejero y no la transcripción completa del diálogo.

Forma parte del conjunto de modelos del artículo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact), que compara cinco familias de modelos en cuatro variantes cada una: base preentrenado, versión instruida y ambas versiones tras un ajuste fino que preserva la conversación. Las diez variantes ajustadas se publican como adaptadores; el resto son checkpoints públicos sin modificar.

Es relevante ahora porque ofrece un artefacto reproducible y ligero (548 MB de pesos LoRA en un repositorio de 0,6 GB) para investigar cómo se desvía el lenguaje de los modelos del de los profesionales de la orientación. No es un modelo clínico ni debe usarse con personas que buscan ayuda: su licencia es de solo investigación y prohíbe explícitamente el uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer con atención (base `Gemma3ForConditionalGeneration`, multimodal texto-imagen en el checkpoint base) |
| Parametros totales | No disponible el total del modelo fusionado; adaptador LoRA de 548 MB con r = 64, alpha = 128 y dropout 0,05 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; el entrenamiento usó secuencias de hasta 2048 tokens |
| Tipos de cuantizacion | Entrenado con QLoRA en 4 bits NF4 con doble cuantización; el adaptador se distribuye en safetensors |
| Idiomas soportados | Alemán e inglés |
| Licencia | `research-only-no-clinical-use` — solo investigación, sin uso clínico, junto con los Gemma Terms of Use |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); librería `peft` |

Detalles adicionales del adaptador: módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Los nombres se aplicaron sin prefijo, por lo que PEFT también vinculó pesos LoRA a las proyecciones `q_proj`, `k_proj` y `v_proj` del codificador visual SigLIP; sus matrices B están a cero porque no pasó ninguna imagen por el codificador durante el entrenamiento, de modo que la parte visual queda sin cambios. El adaptador está pensado para entrada de texto.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre `google/gemma-3-12b-it`. El entrenamiento fue un ajuste supervisado (SFT) en el que la pérdida se calcula únicamente sobre los turnos del consejero, manteniendo los turnos del cliente visibles en el contexto. Este esquema de "preservación de conversación" evita que el modelo aprenda a generar transcripciones completas y lo obliga a aprender la parte del consejero. El backbone se cargó durante el entrenamiento en 4 bits NF4 con doble cuantización (QLoRA).

Hiperparámetros: tasa de aprendizaje 3e-5 con esquema coseno y 3 % de warmup, 3 épocas, batch efectivo de 8 (1 por dispositivo con 8 pasos de acumulación), longitud máxima de secuencia de 2048 tokens, optimizador paged AdamW de 32 bits, bfloat16 con gradient checkpointing, sin packing y semilla 42. La receta es compartida entre las cinco familias de modelos, ajustando la tasa de aprendizaje y la longitud de secuencia según el tamaño del modelo; en el lado base se entrena con una tasa más alta que en el lado instruido. No se realizó búsqueda de hiperparámetros.

Datos: el conjunto profesional combina cuatro corpus cuyas respuestas del consejero fueron escritas por profesionales: GEMCo (GEMCo-A y GEMCo-B, orientación online por correo electrónico, alemán), HOPE (sesiones transcritas, inglés), AnnoMI (demostraciones transcritas de entrevista motivacional, inglés) y CounselChat (plataforma de preguntas y respuestas de orientación, inglés). Cada conversación entra en su idioma original y traducida al otro idioma, lo que da 17 806 filas de entrenamiento bilingües. El reparto es 70/10/20 por identificador hasheado y las traducciones heredan el reparto de su origen. La referencia real de correo de orientación alemán (real-DE) nunca se usó para entrenar, solo como referencia de test, y no se publica ninguna salida condicionada a ella. No se distribuyen datos de entrenamiento con el adaptador.

El ajuste no usó la plantilla de chat del modelo base: el formato de entrenamiento es texto plano con una línea de sistema, dos líneas vacías, turnos `User:` y `Counsellor:` y un `Counsellor:` final a partir del cual el modelo escribe la siguiente respuesta. El `chat_template.jinja` del repositorio es el del modelo base y no se empleó en el entrenamiento.

## Capacidades

- Generación de texto conversacional en alemán e inglés en el dominio de la orientación psicológica.
- Producción de turnos de consejero ajustados al registro profesional de los corpus de entrenamiento.
- Mantenimiento de conversaciones multirrumpo: el formato de entrenamiento permite varios turnos de cliente y consejero antes de generar la respuesta final.
- Coherencia en la asignación de roles: el modelo genera el lado del consejero, no el del cliente.
- No soporta capacidades visuales de forma efectiva: los pesos LoRA del codificador SigLIP tienen matrices B a cero y el adaptador está pensado para texto.
- No se indica soporte de tool calling, function calling, agentes ni modo de razonamiento (thinking).
- Capacidad multilingüe limitada a los dos idiomas parametrizados (alemán e inglés).

## Casos de uso

- Investigación sobre el registro de la orientación: comparar respuestas generadas por el adaptador con respuestas de consejeros profesionales de un corpus de referencia (como real-DE) para cuantificar desviaciones en estilo, estructura y contención empática. Es el propósito declarado del artefacto.
- Evaluación de modelos en dominios sensibles: usar este adaptador y sus contrapartes sin adaptar como pareja de comparación en experimentos que midan el efecto del ajuste fino con turnos de consejero.
- Estudio de la reciprocidad conversacional: analizar si un modelo instruido ajustado con pérdida solo en el consejero produce respuestas más próximas al turno de consejero que la versión instruida sin adaptar.
- Reproducción de resultados académicos: el artículo incluye cinco familias y cuatro variantes por familia, y este adaptador permite reproducir la variante ajustada de Gemma 3 12B-it.
- Experimentos de investigación multilingüe: entrenado con filas bilingües, permite estudiar si el registro del consejero se transfiere entre alemán e inglés.
- Prototipado de documentos sintéticos por pares: generar respuestas de consejero en un dominio controlado para anotaciones o pruebas de herramientas de análisis textual, sin contacto con personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada. El adaptador pesa 548 MB, pero la inferencia requiere cargar el modelo base `google/gemma-3-12b-it` completo, de 12 000 millones de parámetros; en bfloat16 implica un orden de magnitud de 24 GB de VRAM, y en cuantización de 4 bits aproximadamente 7-8 GB, valores estimados a partir del tamaño del modelo base y no del adaptador.
- La model card muestra un ejemplo de uso con `torch_dtype=torch.bfloat16` y `device_map="auto"`, lo que permite repartir la carga en varias GPU cuando la memoria disponible es inferior a la necesaria.
- GPU recomendadas: no disponibles en la información proporcionada. El ejemplo de la card no especifica hardware.
- Encaje en GPU de consumo: no disponible; depende de la cuantización de la variante base, no del adaptador.
- Opciones de despliegue: el ejemplo de la card usa `transformers` (`AutoTokenizer`, `Gemma3ForConditionalGeneration`) y `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se mencionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `th-nuernberg/gemma-3-12b-it-online-counselling` | Adaptador LoRA sobre Gemma 3 12B (adaptador de 548 MB) | No disponible; entrenamiento a 2048 tokens | Solo investigación, sin uso clínico, más Gemma Terms of Use | PEF T, safetensors, 41 descargas, 0 likes |
| `th-nuernberg/...` variantes base de Gemma 3 12B del mismo artículo | No especificadas en la información | No disponible | No disponible | No disponible |
| `google/gemma-3-12b-it` (modelo base sin adaptar) | 12 000 millones de parámetros | No disponible | Gemma Terms of Use | Público en Hugging Face |

No se dispone de resultados de benchmarks ni de datos de otros adaptadores del mismo artículo en la información proporcionada. El resto de adaptadores de las cinco familias mencionadas en el artículo no aparece detallado en esta ficha, por lo que no se comparan sus parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- Restricción de licencia: `research-only-no-clinical-use`; se combinación con los Gemma Terms of Use. No es apta para uso clínico ni para interactuar con personas que buscan ayuda.
- Advertencia explícita en la model card: es un artefacto de investigación para medir el registro de la orientación; no debe usarse con personas que buscan ayuda.
- Sesgos: entrenado con corpus de orientación profesional (GEMCo, HOPE, AnnoMI, CounselChat); puede replicar sesgos de género, culturales o socioeconómicos presentes en esas fuentes. No se documenta un análisis de sesgos en la información disponible.
- Riesgo de alucinación: no se documenta; al ser un modelo de texto fine-tuneado de 12B y entrenado para generar respuestas de consejero, puede producir contenido plausible pero incorrecto, especialmente en dominios fuera de la orientación.
- Idiomas: solo alemán e inglés; el formato de prompt con rol `Counsellor:` está entrenado en ese dominio.
- Formato de prompt: debe respetarse el formato de texto plano descrito (línea de sistema, dos líneas vacías, turnos `User:` y `Counsellor:`); usar la plantilla de chat del modelo base puede degradar el comportamiento.
- Capacidad visual: el adaptador contiene pesos LoRA en el codificador SigLIP con matrices B a cero, por lo que la parte visual no aporta nada; no se recomienda su uso con imágenes.
- Datos: no se distribuye el dataset de entrenamiento; la reproducibilidad de este adaptador depende del artículo y del código en `github.com/th-nuernberg/aiu`.
- No se documenta una búsqueda de hiperparámetros; la receta es compartida entre familias, lo que puede no ser óptima para este modelo concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/th-nuernberg/gemma-3-12b-it-online-counselling
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Código del proyecto: https://github.com/th-nuernberg/aiu
- Licencia del adaptador: archivo `LICENSE` en el repositorio del modelo
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Artículo asociado: *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact); no se proporciona enlace directo en la información disponible.
