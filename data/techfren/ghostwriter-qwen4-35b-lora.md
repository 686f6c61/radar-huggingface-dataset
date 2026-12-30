# techfren/ghostwriter-qwen4-35b-lora

## Resumen

Ghostwriter es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario techfren (creador de contenido bajo el alias AJ / TechFren). Su función es redactar el texto que rodea a un vídeo corto de tecnología: la descripción para TikTok, Instagram o YouTube Shorts, el gancho de texto en pantalla, el título del Short y una publicación para X. El adaptador aprende la voz concreta de AJ a partir de ejemplos de su propio contenido publicado.

Se trata de la versión 5 del ajuste fino y pesa 0,3 GB en el repositorio (solo los pesos del adaptador, no el modelo completo). El modelo base Qwen4-35B-A3B es un MoE de aproximadamente 35.000 millones de parámetros totales con un número reducido de parámetros activos, y el adaptador se entrenó sobre la build de 4 bits de Unsloth con rango 64. La relevancia actual radica en que demuestra un flujo de trabajo de dos pasos (primero un brief breve escrito por el modelo base, después la redacción con el adaptador) que, en pruebas ciegas del propio creador, batió a Claude Opus y a las publicaciones originales del autor en la elección de textos.

El proyecto está pensado para un nicho muy concreto (contenido sobre programación con IA, modelos locales y herramientas de desarrollo, en primera persona y tono informal) y su licencia Apache 2.0 coincide con la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre MoE Qwen/Qwen4-35B-A3B; 310 módulos objetivo (atención q/k/v/o, proyecciones de atención lineal, MLP de expertos compartidos) |
| Parametros totales | No disponible para el adaptador (repo de 0,3 GB); modelo base de aproximadamente 35.000 millones |
| Parametros activos | No disponible de forma detallada; el modelo base es MoE con nombre A3B (aproximadamente 3.000 millones activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados para el adaptador; el entrenamiento se realizó sobre la build de 4 bits de Unsloth |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (librería peft, LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 64 y alpha 64 sobre 310 módulos del modelo base Qwen4-35B-A3B, que combina atención estándar y atención lineal en un diseño MoE con expertos compartidos. Los pesos del adaptador coinciden en claves con los pesos oficiales del modelo base, lo que permite cargarlo directamente en servidores compatibles (vLLM, por ejemplo, con `--enable-lora`).

El conjunto de entrenamiento consta de 3.273 ejemplos. Cada ejemplo empareja una entrada (un prompt de clip con transcripción y descripción de lo que aparece en pantalla, o un brief) con el texto real que AJ publicó para ese clip: descripciones, publicaciones de X, títulos de Shorts y ganchos en pantalla. Las descripciones y publicaciones de X truncadas por los límites de plataforma (120 y unos 280 caracteres) se restauraron a partir del texto completo o se descartaron. El entrenamiento continuó desde un ajuste fino anterior: tasa de aprendizaje 1e-4, 1,2 épocas, parada temprana, mejor checkpoint en el paso 200, con 2 GPU T4 en Kaggle. La pérdida en datos reservados fue de 1,459 en clips no vistos y 1,123 en publicaciones de X no vistas.

## Capacidades

- Generación de texto creativo y de marketing para formatos cortos: descripciones para TikTok/Instagram/Shorts, ganchos en pantalla, títulos y publicaciones para X.
- Adaptación de estilo: reproduce la voz concreta de un creador (tono casual, primera persona, temática de programación con IA y herramientas de desarrollo).
- Flujo de dos pasos: el modelo base genera primero un brief de una o dos frases en primera persona y el adaptador redacta a partir de él; esto mejora la calidad frente a usar la transcripción cruda.
- Generación de múltiples variantes por tarea (el script `draft.py` permite pedir varias opciones por tarea).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible; el autor recomienda desactivar el modo de razonamiento (etiquetas think) durante el muestreo.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: ninguna documentada más allá del ajuste de estilo; el script recomienda temperatura 0,8 para la copia y 0,3 para el brief.

## Casos de uso

- Descripciones para vídeos cortos de tecnología: a partir del brief de un clip, el adaptador produce variantes de descripción para TikTok, Instagram o Shorts en el estilo del creador, listas para publicar.
- Ganchos de texto en pantalla: genera titulares breves que captan la atención en los primeros segundos del vídeo, tareas para las que el autor realizó 22 rondas de evaluación ciega.
- Títulos de Shorts: produce títulos optimizados para búsqueda y clic, tarea en la que el adaptador empató con Claude equipado con una guía de estilo completa.
- Publicaciones para X: redacta textos de unas 280 caracteres con el tono del creador, entrenado con publicaciones reales y con pérdida de 1,123 en datos reservados.
- Automatización de un calendario editorial: el script `draft.py` procesa transcripciones de clips y produce varias opciones por tarea, que se pueden revisar por lotes antes de programar la publicación.
- Producción de variantes A/B: al generar varias opciones con temperatura 0,8, el creador puede elegir la más adecuada o compararlas, como en las pruebas ciegas del propio autor.
- Redacción para creadores del mismo nicho (programación con IA, modelos locales, herramientas de desarrollo): el adaptador es transferible a otros creadores con voz similar, aunque el autor advierte de que su rendimiento cae fuera del nicho.
- Integración en un servidor compatibles con OpenAI: usando vLLM con `--enable-lora --max-lora-rank 64 --lora-modules ghostwriter=<repo>`, el adaptador se expone como un modelo más disponible por API.

## Benchmarks y rendimiento

El autor publicó resultados de pruebas ciegas con un único evaluador (AJ) sobre 40 Shorts propios de junio a diciembre de 2026, con 102 rondas (40 descripciones, 40 títulos y 22 ganchos), que no son un benchmark estándar.

Prueba 1 (62 elecciones: publicación real, Claude Opus y dos versiones del adaptador):

| Redactor | Elegido |
|---|---|
| Ghostwriter a partir de brief | 30 (48 %) |
| Publicación real de AJ | 14 (23 %) |
| Claude Opus | 10 (16 %) |
| Ghostwriter desde prompt de clip completo | 8 (13 %) |

La versión con brief ganó 16 de 24 descripciones.

Prueba 2 (33 elecciones: habilidades activadas y desactivadas):

| Redactor | Elegido |
|---|---|
| Ghostwriter a partir de brief | 11 (33 %) |
| Publicación real de AJ | 10 (30 %) |
| Claude Opus + guía de estilo de AJ | 8 (24 %) |
| Ghostwriter a partir de brief + guía de estilo de AJ | 4 (12 %) |

Claude con guía de estilo empató con el adaptador en títulos de Short (6 victorias cada uno sobre 17). El autor señala explícitamente que se trata de una muestra pequeña de preferencia personal y no de un benchmark.

## Requisitos de hardware

- VRAM para el adaptador: el repositorio ocupa 0,3 GB; la VRAM total depende del modelo base Qwen4-35B-A3B cuantizado (no se detalla en la información disponible).
- GPU recomendadas: el entrenamiento se hizo en 2× T4 de Kaggle; el ejemplo de despliegue usa vLLM con `--enable-lora --max-lora-rank 64`, lo que requiere una GPU compatible con vLLM capaz de alojar el modelo base.
- Cabe en GPU de consumo: no disponible de forma explícita; el modelo base MoE de ~35B totales con ~3B activos y cuantización de 4 bits puede plantear requisitos significativos de VRAM, pero no se aportan cifras.
- Opciones de despliegue: vLLM con soporte LoRA (flujo oficial documentado con `draft.py`), y cualquier servidor compatible con OpenAI que sirva el modelo base y el adaptador bajo dos nombres; el script requiere dos modelos disponibles (base y adaptador).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (prueba ciega del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ghostwriter (este adaptador) | Adaptador LoRA sobre Qwen4-35B-A3B | No disponible | 48 % (prueba 1); 33 % (prueba 2) | Apache 2.0 | Hugging Face (techfren/ghostwriter-qwen4-35b-lora) |
| Claude Opus | No disponible | No disponible | 16 % (prueba 1); 24 % con guía de estilo (prueba 2) | Propietaria | API de Anthropic |
| Publicación real del creador | No aplica | No aplica | 23 % (prueba 1); 30 % (prueba 2) | No aplica | Contenido publicado por AJ |
| Ghostwriter con guía de estilo extensa | Adaptador LoRA | No disponible | 12 % (prueba 2) | Apache 2.0 | Mismo repositorio |

No se dispone de comparaciones con otros adaptadores LoRA o modelos abiertos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Inventa detalles: el autor documenta que en una ocasión afirmó que AJ "había estado leyendo investigaciones durante semanas" cuando el clip no mencionaba nada semejante. Hay que verificar cada afirmación, cifra y nombre contra el clip antes de publicar.
- Voz y nicho únicos: reproduce el estilo de un solo creador y un nicho concreto (programación con IA, modelos locales, herramientas de desarrollo, primera persona informal); fuera de ese ámbito escribe peor.
- Suplantación de identidad: el adaptador escribe como AJ; el autor advierte de que no debe usarse para hacer pasar textos por suyos.
- El paso del brief requiere un modelo base capaz: si el entorno no puede ejecutar dos modelos, hay que escribir el brief manualmente (`--brief`).
- La transcripción cruda como entrada del adaptador empeora los resultados, ya que tiende a copiar fragmentos completos; conviene pasar siempre por el brief.
- Una guía de estilo larga en el prompt del sistema degrada el rendimiento: redujo las victorias del adaptador del 33 % al 12 % en la prueba 2.
- El modelo está entrenado en inglés; no se documenta soporte de otros idiomas.
- No se han publicado datos sobre sesgos, alucinaciones en otros dominios ni sobre longitud de contexto.
- Las pruebas de calidad son de un único evaluador sobre su propio contenido, con muestra pequeña; no constituyen un benchmark reproducible.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones de suplantación del autor son éticas, no legales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/techfren/ghostwriter-qwen4-35b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de ejemplo citado en la model card: `draft.py` (incluido en el repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
