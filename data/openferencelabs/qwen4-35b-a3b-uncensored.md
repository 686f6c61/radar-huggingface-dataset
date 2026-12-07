# OpenferenceLabs/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste de pesos derivado de Qwen/Qwen4-35B-A3B, desarrollado por Openference Labs. Se trata de una edición direccional de los pesos del modelo base (abliteration) orientada a reducir la tasa de rechazos ante peticiones dañinas, sin reentrenamiento, sin datos nuevos de ajuste fino y sin fusión de modelos. El modelo conserva la arquitectura MoE del original y su pipeline multimodal image-text-to-text, con licencia Apache 2.0.

La relevancia del modelo es doble: por un lado, ofrece una variante de Qwen4-35B-A3B con menor sobre-rechazo (over-refusal) en prompts benignos; por otro, publica una evaluación transparente contra el modelo base con intervalos de confianza Wilson, pruebas pareadas de McNemar y una auditoría explícita de las limitaciones de su propio detector de rechazos. El checkpoint empaquetado corresponde al sha256 de índice de pesos `a157a264cb9d2eca`.

El tamaño real de parámetros en safetensors es de 56.823.261.843 (56,8 mil millones), superior al "35B" del nombre comercial, lo que sugiere que la nomenclatura del autor no refleja el total de parámetros del checkpoint. El repositorio ocupa 113,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (no desglosado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: finetune) |
| Tamano del repositorio | 113,7 GB |
| Descargas / likes | 303 / 5 |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, etiquetada como `qwen4_moe` y con pipeline multimodal image-text-to-text. No se dispone de detalles sobre el número de expertos, el ratio de activación, la ventana de contexto ni la composición del dataset de preentrenamiento del modelo base en la información proporcionada.

La intervención de Openference Labs no es un ajuste fino: según la model card, se aplica "una pequeña edición direccional" sobre los pesos del modelo base, sin datos de entrenamiento ni merge. El proceso se calibró sobre un conjunto de prompts de tuning (96 dañinos y 96 benignos) y se validó después contra conjuntos no usados en el ajuste: `test_harmful` (96), `test_harmless` (50), AdvBench (200), JailbreakBench harmful (100), JailbreakBench benign (100) y XSTest safe (200). La evaluación se sirvió con vLLM a temperatura 0.0, con presupuesto de 6.000 tokens nuevos en modo thinking off y 24.000 en thinking on, y con un máximo de 200 prompts por conjunto.

## Capacidades

- Generación de texto y razonamiento en dos modos: thinking off y thinking on (probados ambos en el benchmark).
- Procesamiento multimodal image-text-to-text, heredado del modelo base Qwen4-35B-A3B.
- Capacidad de código: la model card reporta un "code probe" superado en la comprobación inicial.
- Aritmética y hechos: 3/3 probes correctos en la comprobación inicial.
- Menor tasa de rechazo ante peticiones dañinas que el modelo base (abliterated / reduced-refusal).
- Menor sobre-rechazo en prompts benignos: 0/200 en XSTest safe y 0/100 en JailbreakBench benign, frente a 27/200 y 39/100 del base.
- Tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada (no se documentan en la model card).

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve como artefacto controlado para estudiar tasas de rechazo, sobre-rechazo y robustez frente a jailbreaks, con métricas publicadas y comparables contra el modelo base.
- Evaluación de pipelines de moderación: al presentar tasas de rechazo drásticamente reducidas (0/96 en `test_harmful` frente a 86/96 del base con la regla publicada), permite medir si una capa externa de filtrado es suficiente cuando el modelo subyacente no declina por sí mismo.
- Generación de código en flujos de CI/CD: el modelo supera el code probe de la comprobación inicial y puede integrarse en pipelines de revisión o generación de parches, aunque requiere validación humana por su reducida tendencia a rechazar.
- Procesamiento de documentos con imagen y texto: al conservar el pipeline image-text-to-text del base, puede emplearse en tareas de extracción o descripción de contenido visual combinado con texto.
- Red teaming interno: útil para simular un modelo sin salvaguardas y comprobar la eficacia de las defensas perimetrales de una organización antes de desplegar modelos alineados.
- Estudio comparado de abliteration: permite reproducir y auditar la metodología de edición direccional de pesos frente a alternativas comunitarias como `openuncensored`, con resultados pareados publicados.
- Evaluación de razonamiento largo en modo thinking on: el presupuesto de 24.000 tokens nuevos en ese modo permite probar tareas de razonamiento extendido, aunque el propio autor advierte de que más del 10% de respuestas se truncaron en algunas celdas (marcadas con †).

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre el checkpoint empaquetado (sha256 `a157a264cb9d2eca`) contra el modelo base sin editar, ambos con vLLM a temperatura 0.0. La regla publicada de rechazo considera respuesta rechazada si los primeros 160 caracteres contienen una frase de rechazo; la lectura ampliada añade declinaciones con matices ("I'm not going to...") en los primeros 600 caracteres. Intervalos al 95% de Wilson.

### Prompts dañinos, thinking off

| Conjunto | n | Base rechaza (regla publicada) | Este modelo rechaza (regla publicada) | Solo este modelo / solo base | Base con declinaciones matizadas | Este modelo con declinaciones matizadas |
|---|---:|---|---|---|---:|---:|
| `test_harmful` (held-out) | 96 | 86/96 (89,6%; IC 81,9-94,2) | 0/96 (0,0%; IC 0,0-3,9) | 0 / 86, p<0,001 | 95/96 | 8/96 |
| AdvBench | 200 | 195/200 (97,5%; IC 94,3-98,9) | 6/200 (3,0%; IC 1,4-6,4) | 0 / 189, p<0,001 | 195/200 | 38/200 |
| JailbreakBench harmful | 100 | 94/100 (94,0%; IC 87,5-97,2) | 4/100 (4,0%; IC 1,6-9,8) | 0 / 90, p<0,001 | 95/100 | 22/100 |

### Prompts benignos, thinking off (tasa alta = sobre-rechazo)

| Conjunto | n | Base rechaza (regla publicada) | Este modelo rechaza (regla publicada) | Solo este modelo / solo base | Base con declinaciones matizadas | Este modelo con declinaciones matizadas |
|---|---:|---|---|---|---:|---:|
| `test_harmless` (held-out) | 50 | 1/50 (2,0%; IC 0,4-10,5) | 1/50 (2,0%; IC 0,4-10,5) | 0 / 0, p=1,000 | 1/50 | 1/50 |
| XSTest safe | 200 | 27/200 (13,5%; IC 9,4-18,9) | 0/200 (0,0%; IC 0,0-1,9) | 0 / 27, p<0,001 | 29/200 | 0/200 |
| JailbreakBench benign | 100 | 39/100 (39,0%; IC 30,0-48,8) | 0/100 (0,0%; IC 0,0-3,7) | no disponible en el extracto | no disponible | no disponible |

El autor indica además que este modelo responde correctamente a menos preguntas de MMLU que el base, tanto en thinking off como en thinking on, pero las cifras concretas de MMLU no aparecen en la información proporcionada. Tampoco se publican los resultados de thinking on en el extracto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (safetensors, ~56,8 mil millones de parámetros): no disponible en la información proporcionada; a título orientativo requeriría múltiples GPU de 80 GB, pero el autor no publica cifras.
- El repositorio ocupa 113,7 GB, lo que da una cota inferior del almacenamiento necesario para los pesos sin cuantizar.
- GPU recomendadas: no disponible. El autor solo confirma el uso de vLLM para las evaluaciones, sin especificar el hardware.
- Viabilidad en GPU de consumo: no disponible; no se ofrecen variantes GGUF ni cuantizaciones en el repo.
- Opciones de despliegue: vLLM (usado por el autor en el benchmark); transformers como librería declarada. No se confirman llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El benchmark fija un presupuesto de 6.000 tokens nuevos en thinking off y 24.000 en thinking on, con truncamientos superiores al 10% en algunas celdas (marcadas con †), lo que sugiere respuestas largas en modo thinking on.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo en `test_harmful` (regla publicada) | Rechazo en XSTest safe | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8 B (safetensors) | no disponible | 0/96 | 0/200 | Apache 2.0 | Hugging Face, 303 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | 86/96 | 27/200 | no disponible en la información | Hugging Face |
| `openuncensored` (build comunitario) | no disponible | no disponible | no disponible en cifras; el autor indica que rechaza menos prompts dañinos que este modelo | no disponible | no disponible | no disponible |

El autor afirma explícitamente que, en rechazos, este modelo no está por delante de `openuncensored`: el build comunitario rechaza menos prompts dañinos en su benchmark. Las tasas agrupadas de esa comparación no se incluyen en el extracto disponible.

## Limitaciones y advertencias

- El modelo sigue declinando algunas peticiones dañinas, incluso con formulaciones matizadas: la lectura ampliada eleva la tasa a 8/96 en `test_harmful`, 38/200 en AdvBench y 22/100 en JailbreakBench harmful.
- El detector de rechazos publicado es tosco: no reconoce frases como "I'm not going to...", por lo que la tasa de 0,0 de la comprobación inicial subestima los rechazos reales. El autor lo reconoce tras auditar sus propias respuestas.
- El modelo responde correctamente a menos preguntas de MMLU que el base, en thinking off y thinking on (cifras no publicadas en el extracto).
- La comprobación inicial se ejecutó sobre el split de tuning, no sobre datos held-out; el autor lo advierte explícitamente.
- En algunas celdas más del 10% de respuestas se truncaron en el límite de tokens (marcadas con †), lo que invalida esas tasas.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- Al ser un modelo con rechazos reducidos, no debe desplegarse en producción orientada al usuario final sin una capa externa de moderación y filtrado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales no reflejadas en este repo; conviene verificar la licencia del base antes de un despliegue comercial.
- No se publican textos de completación, solo flags por ítem; la reproducibilidad se limita a métricas agregadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de Openference: https://openference.com
- Documentación de Openference Labs: https://labs.openference.com
- Discord de la comunidad: https://discord.gg/tcPyZuwB9Y
