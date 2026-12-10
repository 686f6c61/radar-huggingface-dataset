# sbdn1234/Qwen4-35B-A3B-JA-Saba-GGUF

## Resumen

Saba es un ajuste fino supervisado (SFT) en japonés del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por Alibaba Qwen. El autor, sbdn1234, parte de la variante sin censura `OpenUncensored/Qwen4-35B-A3B-Uncensored` y aplica tres etapas de SFT con LoRA para mejorar la calidad del japonés: eliminar caracteres simplificados chinos infiltrados, forzar que el proceso de razonamiento se exprese en japonés y corregir la precisión en llamadas a herramientas. Esta ficha corresponde a la versión GGUF, convertida para su uso con llama.cpp.

El modelo resuelve un problema concreto y frecuente: los modelos base multilingües tienden a mezclar caracteres chinos simplificados en textos japoneses y a razonar en inglés aunque se les pida en japonés. Saba se entrena íntegramente con datos sintéticos generados por Gemma 4 31B como profesor, sin reutilizar datasets públicos, y demuestra mejoras medibles en sus evaluaciones internas (de 12/299 respuestas con caracteres simplificados a 1/299, y de 49/60 razonamientos en inglés a 4/60).

La relevancia actual radica en dos aspectos: por un lado, es un ejemplo de destilación sintética controlada con auditoría humana; por otro, documenta con honestidad una limitación importante: la cuantización Q4_K_M y Q8_0 degrada el razonamiento japonés a inglés, por lo que solo la versión F16 (unos 113 GB) mantiene el comportamiento esperado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (arquitectura `qwen4exp` en llama.cpp) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos por token (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (recomendada), Q4_K_M y Q8_0 (desaconsejadas por el autor) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16, Q4_K_M, Q8_0); adaptador LoRA separado en el repo del adaptador |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atención lineal, identificado en llama.cpp con la arquitectura `qwen4exp`. El ajuste se realizó mediante LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre las proyecciones q/k/v/o, las proyecciones de la atención lineal (in_proj_qkv, in_proj_z, out_proj) y el experto compartido (gate/up/down). Los expertos enrutados, el router y la tabla de n-gramas permanecieron congelados. Los pesos de los expertos se mantuvieron en INT4 con cuantización simétrica por grupo de 128, mientras que el resto del modelo permaneció en BF16 durante el entrenamiento.

El entrenamiento consta de tres etapas con datos sintéticos generados por Gemma 4 31B (google/gemma-4-31B-it-qat-w4a16-ct): una primera etapa de japonés básico con 29.994 ejemplos (conversación, keigo, redacción, lectura, resumen, traducción); una segunda etapa de razonamiento y herramientas con 5.427 ejemplos, donde el proceso de pensamiento se generó por racionalización inversa estilo STaR; y una tercera etapa de corrección de defectos con 5.752 ejemplos, en la que se regeneraron las muestras de razonamiento con la misma configuración de inferencia usada en evaluación para eliminar la deriva al inglés. El entrenamiento usó learning rate 2e-5 en la primera etapa y 1e-5 en las dos siguientes, una época por etapa, con batches efectivos de 16 y longitud máxima de 1024.

## Capacidades

- Generación de texto en japonés e inglés con calidad controlada y sin mezcla de caracteres simplificados chinos en la gran mayoría de casos.
- Razonamiento con modo de pensamiento explícito (etiquetas think), con el proceso de razonamiento expresado en japonés en el 93 % de los casos del spot check (56/60 no centrados en inglés).
- Llamada a herramientas (tool calling / function calling) con precisión de 9/10 en la validación interna, incluyendo casos de envío de correo y consulta de calendario.
- Conversación multi-turno con registro formal japonés (keigo).
- Tareas de redacción, resumen, lectura comprensiva y traducción entre japonés e inglés.
- Razonamiento de múltiples pasos con capacidad de alcanzar la respuesta final en el 50/50 de las tareas en prosa evaluadas.
- Capacidad de mantener la respuesta en japonés incluso cuando el contexto incluye definiciones de herramientas o logs en inglés (10/10 en la prueba interna).

## Casos de uso

- Atención al cliente en japonés: el modelo gestiona conversaciones multi-turno con registro formal y evita la infiltración de caracteres chinos simplificados, un defecto habitual en modelos multilingües que resulta inaceptable en producción para empresas japonesas.
- Generación de correos corporativos en japonés: la tercera etapa de entrenamiento corrige errores sistemáticos como confundir una petición de envío de correo con una consulta de calendario, lo que lo hace adecuado para asistentes de correo empresarial.
- Asistentes con tool calling en japonés: con precisión de 9/10 en la validación interna, puede integrarse en flujos donde el usuario pide en japonés acciones como enviar un correo, consultar una agenda o recuperar datos.
- Razonamiento visible en japonés para auditoría: al mantener el proceso de pensamiento en japonés, es útil en entornos donde se requiere trazabilidad del razonamiento en ese idioma (por ejemplo, cumplimiento normativo o revisión humana).
- Traducción y localización ja-en: entrenado con datos de traducción y con capacidad bilingüe, puede emplearse en pipelines de localización de documentación técnica.
- Resumen y lectura comprensiva de documentos japoneses: la primera etapa incluye lectura, resumen y redacción, lo que lo hace apto para resumir informes o extraer información de textos largos.
- Prototipado de agentes en japonés: su soporte de razonamiento multi-paso y tool calling permite construir agentes que operen en japonés, aunque con la advertencia de usar F16 y repetition penalty.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son evaluaciones internas sobre un conjunto de validación de 299 ejemplos y un spot check de 60 casos con razonamiento activado.

| Métrica (validación 299, sin razonamiento) | Antes | Etapa 1 | Etapa 2 | Etapa 3 (este modelo) |
|---|---|---|---|---|
| Caracteres simplificados (total) | 70 | 1 | 0 | 1 |
| Respuestas con simplificados | 12/299 | 1/299 | 0/299 | 1/299 |
| Respuestas tipo rechazo | 0 | 0 | 0 | 0 |
| Bucles de repetición | 0 | 3 | 2 | 3 |
| Caracteres totales generados | 72.308 | 92.935 | 80.836 | 99.717 |

| Métrica (spot check 60, con razonamiento) | Etapa 1 | Etapa 2 | Etapa 3 (este modelo) |
|---|---|---|---|
| Bloque de pensamiento abierto y cerrado | 58/60 | 58/60 | 59/60 |
| Respuesta alcanzada (tareas en prosa) | 49/50 | 50/50 | 50/50 |
| Bucles o cortes | 4/60 | 3/60 | 1/60 |
| Razonamiento mayoritariamente en inglés | 49 | 49 | 4 |
| Acierto en tareas de capacidad (con/sin razonamiento) | 30/30 y 28/30 | 30/30 y 28/30 | 28/30 y 28/30 |
| Llamada a herramienta válida | 8/10 | 8/10 | 9/10 |
| Respuesta en japonés con valores clave | 9/10 | 10/10 | 10/10 |

## Requisitos de hardware

- VRAM estimada: la versión F16 ocupa aproximadamente 113 GB, por lo que requiere múltiples GPU o una GPU con 141 GB (H200) o superior.
- GPU recomendadas: para F16, H200 (141 GB) o varias H100/A100 de 80 GB en paralelo. Para cuantizaciones Q4_K_M o Q8_0, una sola A100 80 GB o H100 80 GB podría bastar, pero el autor desaconseja estas cuantizaciones porque el razonamiento pasa al inglés.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 con 24 GB) en F16. En Q4_K_M podría caber en una RTX 4090 o en dos RTX 3090, pero con la degradación documentada del razonamiento japonés.
- Opciones de despliegue: llama.cpp (llama-cli), con arquitectura `qwen4exp`. El autor menciona que en máquinas de 16 GB de memoria hay que usar motores con streaming desde SSD.
- Latencia y throughput: no disponibles. Solo se confirma que llama-cli carga y genera correctamente con F16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Saba (este modelo) | 35B totales, ~3B activos | no disponible | Apache-2.0 | SFT japonés sobre Qwen4-35B-A3B sin censura | GGUF F16, Q4_K_M, Q8_0 |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache-2.0 | Modelo base original de Alibaba Qwen | Pesos originales en safetensors |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, ~3B activos | no disponible | Apache-2.0 (heredada) | Variante sin censura del base | Safetensors |
| Gemma 4 31B (profesor) | 31B | no disponible | Apache-2.0 | Modelo denso usado como profesor para generar datos | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Bucles de repetición: persisten en 3 de 299 casos de validación (repetición de "towards" en correos formales y de "もし" en conversación). Se recomienda repetition penalty de 1,05 a 1,1, aunque no lo elimina por completo.
- Caracteres simplificados residuales: queda 1 carácter simplificado ("过") en una respuesta de conversación.
- Deriva al inglés en contextos con mucho inglés: aunque el razonamiento es japonés en la mayoría de casos, contextos con definiciones de herramientas o logs en inglés pueden empujarlo al inglés.
- Baja tolerancia a la cuantización: Q4_K_M y Q8_0 hacen que el razonamiento pase al inglés; solo F16 mantiene el comportamiento. Esto limita seriamente el despliegue en hardware asequible.
- Evaluación limitada: los resultados provienen de 299 ejemplos internos y 60 casos de spot check, sin benchmarks estándar ni evaluación humana de fluidez.
- Herencia del modelo base sin censura: conserva las características de OpenUncensored, por lo que no hay garantía de precisión ni de seguridad en las salidas.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el contenido generado recae en el usuario.
- Riesgo de alucinación: no evaluado explícitamente; como todo modelo de lenguaje, puede generar información incorrecta con apariencia de verosimilitud.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-JA-Saba-GGUF
- Adaptador LoRA: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-JA-Saba-Adapter
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
