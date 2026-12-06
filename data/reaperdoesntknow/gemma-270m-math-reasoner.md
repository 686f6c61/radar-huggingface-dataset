# reaperdoesntknow/gemma-270m-math-reasoner

## Resumen

gemma-270m-math-reasoner es un ajuste fino experimental del modelo google/gemma-3-270m, publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC). El modelo parte de la arquitectura Gemma 3 de texto con 268.098.176 parámetros reales (270M nominales) y se ha entrenado para producir razonamiento matemático paso a paso. Su objetivo declarado por el autor es servir como prueba de capacidad: comprobar hasta qué punto el formato de razonamiento se transfiere a escalas muy pequeñas.

Se trata de un artefacto de investigación, no de un modelo de producción. La propia model card advierte que el modelo ha aprendido la forma del razonamiento (escribe pasos y llega a una respuesta final) pero a menudo no puede sostener la aritmética, generando cadenas que parecen seguras y fallan a mitad de camino, especialmente en problemas de varias etapas. Es relevante ahora como referencia para experimentos en dispositivo, estudios de destilación y comparación contra modelos mayores.

El checkpoint está publicado con licencia Apache 2.0, en formato safetensors, con un tamaño de repositorio de 1,1 GB y cerca de 3.000 descargas. El autor anuncia una variante de 1B como trabajo futuro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, `gemma3_text`) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; sin GGUF oficial) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-3-270m, un transformer decoder-only de la familia Gemma 3 orientado a texto. No se ha modificado la arquitectura base: se mantiene el mismo tokenizador y la misma estructura de pesos, con 268 millones de parámetros densos. El pipeline declarado es text-generation y la integración es mediante `transformers` y TGI (text-generation-inference), con compatibilidad con endpoints.

Los detalles de entrenamiento no están publicados: la model card deja sin rellenar los campos de dataset, método (SFT o destilación), épocas, tasa de aprendizaje y hardware. Únicamente se indica que el objetivo era entrenar el formato de razonamiento paso a paso y que el modelo se concibió como una prueba rápida de capacidad. No hay información sobre RLHF, DPO ni sobre el volumen de tokens empleado. Tampoco se documenta ninguna innovación técnica más allá del propio ajuste de formato.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Producción de razonamiento matemático en formato paso a paso, con cadena de pasos y respuesta final.
- Razonamiento aritmético básico y problemas verbales simples, con fiabilidad limitada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fiable.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Estudio del formato de razonamiento a escala pequeña: usar el modelo como sujeto de experimentos para medir cuánto del formato de cadena de pasos se aprende con 270M parámetros y qué tipo de errores aparecen.
- Baseline en experimentos de destilación: comparar sus cadenas de razonamiento contra las de modelos mayores destilados y cuantificar la brecha de precisión aritmética.
- Pruebas en dispositivo y edge: con 268M parámetros y pesos de aproximadamente 1,1 GB en safetensors, es viable para prototipos de inferencia local en hardware modesto, siempre que no se exija corrección matemática.
- Generación de datos sintéticos de formato: producir ejemplos de estructura "pasos + respuesta" para pipelines de entrenamiento, filtrando después por verificación automática de la respuesta.
- Evaluación de técnicas de verificación: integrar el modelo en un pipeline con un verificador externo de expresiones matemáticas para medir cuántos fallos detecta el verificador sobre cadenas plausibles pero incorrectas.
- Docencia y divulgación: mostrar de forma tangible las limitaciones de los modelos pequeños en razonamiento, comparando sus cadenas con las de un modelo grande sobre el mismo problema.
- Pruebas de integración con TGI y endpoints: validar despliegues de modelos pequeños en infraestructura de serving antes de escalar a checkpoints mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Not yet formally evaluated" y deja pendiente una ejecución sobre un subconjunto de GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, menos de 2 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,3 GB de pesos; en 4 bits, en torno a 0,15 GB (sin cuantizaciones oficiales publicadas).
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 o superiores no suponen ningún problema. También es viable en CPU.
- Cabe holgadamente en GPU consumer y en hardware integrado con suficiente memoria.
- Opciones de despliegue: `transformers` (ruta documentada), TGI (tag `text-generation-inference` y `endpoints_compatible`). Para llama.cpp u Ollama sería necesario convertir los pesos a GGUF, conversión no publicada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-270m-math-reasoner | 268M | No disponible | Ajuste fino de razonamiento matemático | Apache 2.0 | Hugging Face |
| google/gemma-3-270m (base) | 270M | No disponible | Modelo base de texto | Gemma license | Hugging Face |
| Gemma-3-270m-Opus-Distil (mismo autor) | 270M | No disponible | Destilación | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor la califica como experimental y como artefacto de investigación, no como modelo de producción.
- Errores aritméticos frecuentes: produce cadenas de razonamiento con apariencia correcta que fallan en pasos intermedios, especialmente en problemas verbales de varias etapas.
- Riesgo alto de alucinación en la respuesta final, derivado de la falta de capacidad para sostener el cálculo.
- No hay evaluación formal publicada; se desconoce su precisión real en GSM8K u otros conjuntos.
- Sesgos conocidos: no documentados; al derivar de Gemma 3 puede heredar sesgos del modelo base, pero no hay análisis publicado.
- Idiomas soportados no documentados; el comportamiento fuera del inglés es incierto.
- Longitud de contexto no documentada en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación y la fiabilidad aritmética limitada desaconsejan su uso en producción matemática.
- No se publican cuantizaciones GGUF ni versiones para llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/gemma-270m-math-reasoner
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Gemma-3-270m-Opus-Distil (mismo autor): https://huggingface.co/reaperdoesntknow/Gemma-3-270m-Opus-Distil
- Qwen3.5-0.8-Cyber-GGUF (mismo autor): https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Qwen3.5-2B-CyberSec-GGUF (mismo autor): https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Symiotic-14B (mismo autor): https://huggingface.co/reaperdoesntknow/Symiotic-14B
