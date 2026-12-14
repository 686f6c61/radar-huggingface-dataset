# ZzzYitiAn/SpinA-Qwen4-35B-A3B-Strata-LoRA

## Resumen

SpinA es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen4-35B-A3B en su variante Strata Ultra, un empaquetado cuantizado del modelo MoE de 35B parámetros totales de Qwen. Lo desarrolla el usuario ZzzYitiAn y está especializado en extracción estructurada de evidencia científica a partir de fragmentos de literatura sobre materiales de espinela: condiciones experimentales, temperaturas, tiempos, atmósferas y su correspondencia con el número de página y el identificador de la fuente original.

El problema que resuelve es concreto: en un mismo artículo conviven varios samples y rutas de preparación con pasos de secado, recocido y calcinación distintos, y el modelo base tiende a mezclar valores entre samples o a omitir la cita de procedencia. SpinA asocia cada valor extraído a su sample, a su etapa y a su fuente, y lo hace con una tasa de aprobación automática del 89,35% en 413 tareas estructuradas retenidas, frente al 54,48% del modelo base, reduciendo además la longitud media de salida un 53,2%.

La relevancia actual del modelo es doble: por un lado demuestra que un adaptador de apenas 4 millones de parámetros (16 MB) puede transformar el comportamiento de un modelo de 35B en una tarea de dominio muy específica; por otro, introduce un formato de adaptador no estándar (coordenadas rotadas del proyector de salida) que requiere un script de fusión propio y un runtime específico (Strata), lo que lo aleja del ecosistema PEFT convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 16 sobre proyector de salida de un transformer MoE (Qwen4-35B-A3B empaquetado como Strata) |
| Parametros totales | 4.005.888 parámetros en el adaptador (modelo base: 35B totales) |
| Parametros activos | no disponible para el adaptador; el base Qwen4-35B-A3B es MoE con 3B activos según su nomenclatura |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; el base se usa en formato Strata Ultra y PLE Q8_0; motor de referencia strata-q4-lite |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | no disponible en la ficha del adaptador; el modelo base y el pack Strata upstream están marcados como Apache-2.0 por sus publicadores |
| Formato de pesos | safetensors (lora_A y lora_B en FP32); requiere fusión con merge.py y runtime Strata |

## Arquitectura y entrenamiento

El adaptador opera exclusivamente sobre la proyección de salida del modelo base, en las coordenadas rotadas del empaquetado Strata, con rango 16 y un multiplicador de 2,0 aplicado en la fusión. No es un LoRA PEFT convencional: los tensores entrenados se recombinan con una multiplicación matricial FP32 en CPU y el resultado se escribe en un fichero `.strata` que solo el runtime Strata (implementación propia, con motor `strata-q4-lite` sobre CUDA) puede cargar. El proceso de fusión valida el SHA-256 antes y después y se comprobó contra las 248.320 filas del proyector de salida del modelo evaluado.

El entrenamiento usó 3.984 entradas procedentes de 115 artículos, con un conjunto de desarrollo de 410 preguntas de 17 artículos y un test ciego de 20 artículos. La separación entre splits se hizo por identificador de artículo, DOI y digest de fichero para evitar filtración. Se seleccionó el checkpoint de la época 6 por rendimiento en desarrollo. La evaluación se realizó con prompts tokenizados idénticos entre base y adaptador, límite de 300 tokens de salida y decodificación greedy con el modo de razonamiento desactivado.

## Capacidades

- Extracción de condiciones experimentales de literatura de materiales: temperatura, tiempo y atmósfera por sample y por etapa (secado, recocido, calcinación).
- Atribución de cada valor extraído a su fuente mediante identificadores de artículo, fuente y página física.
- Diferenciación de múltiples samples dentro de un mismo fragmento y de múltiples pasos térmicos dentro de una misma ruta de preparación.
- Comparación de condiciones entre varios artículos manteniendo registros separados con su procedencia.
- Detección de errores en registros experimentales: valores asignados al sample o etapa equivocados, con indicación de los campos a revisar.
- Generación de texto estructurado en formato Markdown con listas y citas inline.
- Soporte de tool calling y verificación de parámetros de herramienta según el evaluador descrito (el scoring incluye comprobación de parámetros de herramienta).
- Capacidades multilingües limitadas a chino e inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido; de hecho, la inferencia de referencia usa thinking desactivado.

## Casos de uso

- Extracción de condiciones de síntesis en pipelines de revisión sistemática: dado un fragmento de artículo con identificador y página, el modelo devuelve una tabla de sample, etapa, temperatura, tiempo, atmósfera y cita, lista para volcar a una base de datos de materiales.
- Control de calidad de bases de datos experimentales: se le pasan registros ya extraídos y señala discrepancias entre el valor y el sample o la etapa a la que se atribuyó, indicando qué campos requieren relectura del original.
- Comparación de rutas de síntesis entre estudios: con fragmentos de dos o más artículos, genera listas separadas por fuente conservando la cita de cada parámetro, útil para meta-análisis de espinelas.
- Asistente integrado en un agente de investigación (SpinA): el agente recupera los fragmentos y el adaptador se encarga de la fase de estructuración y citación, reduciendo la carga de post-procesado.
- Verificación de tablas en manuscritos: comprobar que las condiciones declaradas en una tabla coinciden con las descritas en el texto y que cada una apunta a la página correcta.
- Normalización de unidades y detección de omisiones: el evaluador comprueba conversión de unidades y juicio de campo ausente, por lo que el modelo puede usarse para marcar registros incompletos antes de su publicación.
- Extracción asistida en flujos de laboratorio: prellenar fichas de experimento a partir de literatura previa, dejando siempre la validación final a un investigador.

## Benchmarks y rendimiento

| Métrica | Qwen4-35B-A3B Ultra (base) | SpinA · época 6 |
|---|---:|---:|
| Tasa de aprobación de tarea estructurada completa | 225/413 (54,48%) | 369/413 (89,35%) |
| Alineación campo–fuente | 517/606 (85,31%) | 570/606 (94,06%) |
| Finalización dentro del presupuesto de tokens | 282/413 (68,28%) | 402/413 (97,34%) |
| Longitud media de salida (tokens) | 206,4 | 96,6 |

En las 58 tareas de extracción de condiciones en dos artículos con material proporcionado, la aprobación pasó de 33 a 58. El incremento neto es de 144 tareas aprobadas y la reducción de longitud de salida del 53,2%, lo que explica buena parte de la mejora por menor truncamiento. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 16 MB; el coste real está en el modelo base Strata Ultra, que requiere aproximadamente 80 GB de disco para los ficheros originales más el modelo reconstruido.
- La fusión de referencia se ejecutó en CPU con FP32 (torch 2.12.1, numpy 2.5.1, safetensors 0.8.0) sobre Linux x86-64 y Python 3.12; no requiere GPU para el merge.
- La inferencia de referencia se validó en una NVIDIA L20 con el motor `strata-q4-lite`; el empaquetado cuantizado q4_lite sugiere un consumo de VRAM muy inferior al de FP16, aunque no se publica la cifra exacta.
- GPU recomendadas: no disponible de forma explícita; por el formato cuantizado y el tamaño del base, cabría esperar viabilidad en GPUs de 24 GB en adelante, pero no está confirmado en la información.
- Opciones de despliegue: únicamente el runtime Strata (repositorio github.com/Niko1221/Strata) con el fichero `.strata` fusionado, el PLE Q8_0 sin modificar y el tokenizer correspondiente. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpinA (este) | 4M adaptador sobre base 35B MoE | no disponible | Extracción estructurada de evidencia en ciencia de materiales | no disponible (base Apache-2.0) | Hugging Face, runtime propio |
| Qwen4-35B-A3B Strata Ultra (base) | 35B totales, 3B activos | no disponible | Modelo generalista empaquetado | Apache-2.0 según publicador | Hugging Face |
| Adaptadores PEFT estándar sobre Qwen | variable | heredado | Ajuste genérico | según autor | Hugging Face, ecosistema PEFT |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (extracción científica estructurada) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un LoRA PEFT estándar: los cargadores convencionales no pueden leerlo y es obligatorio usar `merge.py` y el runtime Strata.
- Solo funciona con la revisión exacta del base indicada (`7075570aadec5c33168c9295521d032bc2b83c48`); otras revisiones o cuantizaciones pueden invalidar la fusión.
- Diferencias de redondeo en coma flotante o cuantización entre máquinas pueden alterar el digest del modelo fusionado; si el SHA-256 no coincide, el fichero no debe usarse.
- El modelo asume que el sistema de recuperación le entrega los fragmentos con identificador de artículo, fuente y página; no realiza búsqueda bibliográfica ni responde preguntas abiertas por sí mismo.
- Los resultados reportados corresponden a un conjunto cerrado de 413 tareas estructuradas; no hay evidencia publicada sobre su rendimiento en preguntas abiertas o en otros dominios de materiales.
- Riesgo de alucinación en citas y valores: aunque la alineación campo–fuente es del 94,06%, sigue habiendo un 5,94% de campos mal emparejados, por lo que toda condición experimental debe verificarse contra el original.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano.
- Licencia del adaptador no disponible; la licencia Apache-2.0 del base no cubre automáticamente los pesos derivados, por lo que el uso comercial del adaptador requiere aclaración con el autor.
- El repositorio no incluye la biblioteca de artículos ni datos privados de laboratorio, y el ejemplo incluido es sintético.
- El modo de razonamiento está desactivado en la configuración de referencia; no se ha evaluado su comportamiento con thinking activado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZzzYitiAn/SpinA-Qwen4-35B-A3B-Strata-LoRA
- Pesos del adaptador: https://huggingface.co/ZzzYitiAn/SpinA-Qwen4-35B-A3B-Strata-LoRA/resolve/main/spina-epoch6.safetensors
- Script de fusión: https://huggingface.co/ZzzYitiAn/SpinA-Qwen4-35B-A3B-Strata-LoRA/blob/main/merge.py
- Ejemplo de inferencia: https://huggingface.co/ZzzYitiAn/SpinA-Qwen4-35B-A3B-Strata-LoRA/blob/main/example.py
- Resultados de evaluación: https://huggingface.co/ZzzYitiAn/SpinA-Qwen4-35B-A3B-Strata-LoRA/blob/main/evaluation.json
- Modelo base Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Revisión fijada del base: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/tree/7075570aadec5c33168c9295521d032bc2b83c48
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Strata: https://github.com/Niko1221/Strata
- Licencia del base: https://huggingface.co/ZzzYitiAn/SpinA-Qwen4-35B-A3B-Strata-LoRA/blob/main/LICENSE.base
- Aviso de modificación: https://huggingface.co/ZzzYitiAn/SpinA-Qwen4-35B-A3B-Strata-LoRA/blob/main/NOTICE.md
