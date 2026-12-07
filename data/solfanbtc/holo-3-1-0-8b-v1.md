# Solfanbtc/Holo-3.1-0.8B-v1

## Resumen

Holo-3.1-0.8B-v1 es un ajuste fino del modelo vision-lenguaje Holo-3.1-0.8B de H Company, publicado por el usuario independiente Solfanbtc. El objetivo del modelo es el GUI grounding de alta resolucion: localizar con precision coordenadas de elementos de interfaz (botones, iconos, campos de texto) sobre capturas de pantalla 4K, una tarea central para los agentes de computer-use. El checkpoint se distribuye bajo licencia Apache 2.0 y ocupa aproximadamente 1,6 GB en bf16 con menos de mil millones de parametros.

La relevancia del modelo reside en su metodologia: combina ingenieria del arnes de inferencia (zoom adaptativo de varias pasadas, decodificacion de valor esperado para digitos y un truco de rotacion ciclica de la barra superior) con un post-entrenamiento quirurgico basado en destilacion on-policy desde Hcompany/Holo4-27B y una tecnica denominada QK-Restore 75%, que restaura el 75% de los pesos Q/K originales para preservar la geometria de atencion. Segun la model card, todo el trabajo se realizo con unos 150 dolares de computo alquilado en A100/H100.

El autor reporta 61,80% en ScreenSpot-Pro con tres pasadas de zoom, frente al 50,79% del modelo base en una sola pasada, y afirma alcanzar el primer puesto mundial en la categoria de menos de 1B parametros con una cascada de ocho vistas (63,57%). Estos resultados proceden de la propia model card y deben tratarse como no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer basada en Qwen3.5 con capas GatedDeltaNet (modelo base Holo-3.1-0.8B) |
| Parametros totales | Menos de 1B (aproximadamente 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via transformers, `AutoModelForImageTextToText`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Holo-3.1-0.8B de H Company, un vision-lenguaje construido sobre Qwen3.5 que incorpora capas GatedDeltaNet, un mecanismo de atencion lineal con estado recurrente con puerta delta. El autor identifica un problema concreto de esta arquitectura: una caida de precision de 22,3 puntos porcentuales en la franja superior del 12% de la pantalla (la barra de herramientas), que corrige en inferencia mediante una rotacion ciclica vertical de esa region, sin reentrenar.

El post-entrenamiento es deliberadamente limitado: destilacion on-policy desde el modelo mayor Hcompany/Holo4-27B combinada con QK-Restore 75%, que devuelve el 75% de los pesos de query y key del modelo base para mantener la geometria de atencion aprendida. El autor documenta experimentos rechazados: SFT completo sin QK-Restore pierde 14,9 puntos, el recorte de la barra de herramientas en la primera pasada pierde 7,5 puntos y una cabeza dual con backbone congelado pierde 1,5 puntos. No se especifican el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- GUI grounding de alta resolucion: predice coordenadas (x, y) de elementos de interfaz sobre capturas 4K.
- Computer-use: disenado para agentes que operan entornos de escritorio y aplicaciones reales.
- Procesamiento image-text-to-text: recibe imagen y texto y genera texto (coordenadas o descripciones).
- Zoom adaptativo multi-pasada: el arnes de inferencia realiza aproximadamente 2,5 pasadas de zoom por clic.
- Decodificacion de valor esperado para digitos con coste de 0 ms, orientada a precision en coordenadas numericas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo localiza botones y campos sobre capturas 4K para generar clics sinteticos en suites de test end-to-end, con la ventaja de su precision en objetivos pequenos (el autor reporta +14,9 puntos en objetivos diminutos).
- Agentes de computer-use en escritorio: integrado en un bucle de percepcion-accion, el modelo resuelve la fase de grounding que traduce una instruccion en lenguaje natural a coordenadas de pantalla, adecuado por su tamano inferior a 1B y su coste de despliegue reducido.
- Asistencia a personas con discapacidad visual: descripcion y localizacion de elementos de interfaz en pantallas de alta densidad para guiar la interaccion.
- RPA sobre aplicaciones heredadas: automatizacion de flujos en aplicaciones de escritorio sin API, donde el grounding visual sustituye a selectores DOM.
- Etiquetado y anotacion de datasets de GUI: generacion de coordenadas candidatas para acelerar la anotacion humana en corpus de computer-use.
- Despliegue en hardware modesto: con menos de 1B parametros y 1,6 GB en bf16, puede ejecutarse en GPUs de consumo para prototipado y demos, aunque el arnes multi-pasada multiplica el coste por clic (el autor cita aproximadamente 2,97 s por clic con tres pasadas).
- Investigacion en destilacion on-policy: el checkpoint y sus scripts de verificacion sirven como referencia reproducible para estudiar tecnicas de post-entrenamiento quirurgico.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Modelo / configuracion | ScreenSpot-Pro (n=1.581) | OSWorld-G (n=470, bbox) |
|---|---:|---:|
| Holo-3.1-0.8B base (1 pasada) | 50,79% | 51,28% |
| Holo-3.1-0.8B (blog oficial H Company) | 54,30% | 57,50% |
| Holo-3.1-0.8B base + zoom 3 pasadas | 59,46% | 58,09% |
| Holo-3.1-0.8B-v1 (3 pasadas) | 61,80% | 61,06% |
| Holo-3.1-0.8B-v1, cascada de 8 vistas (OOF) | 63,57% | 62,55% |
| Holo3.1-4B (H Company) | 66,50% | 73,10% |
| HoloCascade (Holo4-27B + Qwen3-VL) | 85,71% | No disponible |

El autor incluye archivos de predicciones crudas y un verificador en Python (`proof/verify_scores.py`) para recalcular las puntuaciones. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB en bf16 para los pesos; con overhead del procesador de vision y del arnes multi-pasada, se recomienda al menos 8 GB para operar con comodidad.
- GPU recomendadas: el autor entreno en A100 y H100 alquiladas; para inferencia basta una GPU de consumo moderna.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y equivalentes; no se especifican requisitos minimos exactos.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia: aproximadamente 2,97 s por clic con el arnes de tres pasadas, segun el autor; el throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Holo-3.1-0.8B-v1 (este) | <1B | No disponible | 61,80% (3 pasadas) | Apache 2.0 | Hugging Face |
| Hcompany/Holo-3.1-0.8B (base) | <1B | No disponible | 50,79% (1 pasada) / 54,30% oficial | Apache 2.0 | Hugging Face |
| Hcompany/Holo3.1-4B | 4B | No disponible | 66,50% | No disponible | Hugging Face |
| HoloCascade (Holo4-27B + Qwen3-VL) | 27B+ | No disponible | 85,71% | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor; aunque se incluyen archivos de verificacion, no consta una evaluacion independiente.
- El rendimiento en iconos (41,6%) es muy inferior al de texto (77,2%), lo que limita su uso en interfaces dominadas por iconografia.
- El autor reconoce que la aplicacion Showdown y los entornos multi-paso en vivo de OSWorld no estan optimizados.
- El arnes multi-pasada multiplica el coste computacional por clic y anade latencia; los resultados de una sola pasada son notablemente inferiores.
- Riesgo de alucinacion de coordenadas: el modelo puede predecir posiciones plausibles pero incorrectas, especialmente en pantallas densas.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; podria degradarse fuera del ingles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de destilacion pueden imponer condiciones adicionales no detalladas.
- Modelo de autor independiente con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solfanbtc/Holo-3.1-0.8B-v1
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Modelo docente de destilacion: https://huggingface.co/Hcompany/Holo4-27B
- Verificador de puntuaciones: incluido en el repositorio en `proof/verify_scores.py`
- Paper, blog o demo adicionales: no disponible
