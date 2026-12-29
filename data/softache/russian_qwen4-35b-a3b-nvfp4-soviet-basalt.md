# softache/Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt

## Resumen

Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt es una adaptación experimental del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario softache el 19 de diciembre de 2026. El modelo parte de una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos, en un formato cuantizado NVFP4 y empaquetado para la librería Basalt. Su objetivo es corregir los problemas de deriva lingüística que presentan las versiones base al generar texto en ruso, donde tienden a insertar tokens en latín, ideogramas o transcripciones forzadas de términos ingleses.

La propuesta destaca porque aplica una corrección más suave que el enfoque previo Russian Fix LoRA: en lugar de forzar la probabilidad de los tokens cirílicos, reentrena detectores en la capa de salida que ajustan la corrección según el contexto y deciden en qué idioma continuar el siguiente token. Según los datos del autor, esto reduce las inserciones extrañas en respuestas rusas del 40,05 % al 3,49 % con T=0,7 y reasoning off, y del 7,26 % al 0,81 % con T=1,0 y reasoning xhigh, manteniendo la capacidad de cambiar a inglés cuando se solicita y de conservar términos técnicos en su idioma original.

Es relevante ahora porque demuestra una vía de ajuste lingüístico menos invasiva que los LoRA de penalización de tokens, con reducciones de divergencia KL del 94,4 % en programación, 85,4 % en matemáticas y 71,4 % en inglés respecto a Russian Fix v1. Se trata, no obstante, de una compilación experimental optimizada exclusivamente para NVFP4 Basalt, con builds de release (versión GGUF y variante Soviet completa) anunciadas pero aún no publicadas en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B; expertos en NVFP4, capa `lm_head` en INT8 |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos), INT8 (capa de salida), BF16 original corregido en FP32 antes de cuantizar |
| Idiomas soportados | Ruso (principal); capacidad multilingüe heredada del modelo base, no detallada |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (librería basalt); GGUF anunciado pero no publicado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 35.000 millones de parámetros totales de los cuales 3.000 millones se activan por token. Los expertos se almacenan en NVFP4 y la capa `lm_head` se mantiene en INT8 tras aplicar la corrección. La adaptación se construye sobre los pesos originales de Qwen/Qwen4-35B-A3B y sobre la compilación NVFP4 para Basalt de jesdga (fechada el 8 de diciembre).

El ajuste no consiste en un LoRA clásico de reponderación de tokens, sino en una corrección más suave: se modifican las probabilidades de tokens y se reentrenan detectores en la capa de salida que regulan la fuerza de la corrección según el contexto y deciden el idioma del siguiente token. La corrección se aplica sobre la capa `lm_head` original en BF16 a precisión FP32, y el resultado se cuantiza a INT8. Según el autor, esto corrige tanto las inserciones de latín en palabras rusas como la aparición de tokens rusos en términos y nombres extranjeros (por ejemplo, "Qвен" en lugar de "Qwen"), problemas que degradaban la calidad del código, la traducción y el trabajo con datos.

## Capacidades

- Generación de texto en ruso con menor tasa de inserciones de otros alfabetos que el modelo base.
- Cambio controlado a inglés cuando el usuario lo solicita (50/55 con T=0,7 reasoning off; 47/55 con T=1,0 reasoning xhigh).
- Preservación de términos técnicos en inglés dentro de respuestas en ruso (50/50 y 49/50 en los respectivos regímenes).
- Razonamiento con modo `reasoning xhigh`, escenario principal recomendado por el autor, con menor tasa de errores e inserciones que reasoning off.
- Matemáticas simples: 25/25 en ambos regímenes evaluados.
- Generación de código Python simple: 25/25 en corrección funcional en ambos regímenes; coincidencia literal con referencia 22/25 (T=1,0) y 25/25 (T=0,7).
- Capacidad multilingüe y de código heredada del modelo base, si bien el autor advierte de que el impacto exacto sobre la calidad del código aún no está cuantificado.
- Soporte de tool calling, agentes y multimodalidad: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en ruso: la reducción de inserciones extrañas (del 40,05 % al 3,49 % con reasoning off) permite generar respuestas en ruso más consistentes en conversaciones multi-turno, aunque la ventana de contexto no está documentada.
- Soporte técnico bilingüe ruso-inglés: la capacidad de cambiar a inglés bajo solicitud (50/55) y de conservar términos técnicos en su idioma original (50/50) facilita explicaciones que mezclan terminología inglesa con prosa rusa.
- Generación de documentación técnica en ruso con identificadores en inglés: al evitar transcripciones forzadas de nombres de librerías ("Qвен" por "Qwen"), el modelo es adecuado para manuales que citan APIs y nombres de producto.
- Pipelines de generación de código en entornos rusófonos: mantiene 25/25 en corrección funcional de funciones Python simples sin degradación observable frente al modelo base en las pruebas del autor.
- Traducción asistida entre ruso e inglés: aunque el autor reconoce que la calidad de traducción debe evaluarse con más detalle, el modelo retiene 43/55 respuestas con traducción de referencia en T=1,0 xhigh y 46/55 en el original, con menor intrusión de alfabetos cruzados.
- Asistentes de razonamiento en ruso con modo xhigh: el escenario recomendado por el autor reduce la tasa de error del 7,26 % (base) al 0,81 %, lo que lo hace preferible para tareas de análisis de varios pasos donde la deriva lingüística es costosa de corregir a posteriori.
- Investigación sobre ajustes lingüísticos en modelos MoE: sirve como referencia reproducible de un método de corrección de salida más suave que los LoRA de penalización de tokens, documentado con métricas de KL y tasas de inserción.

## Benchmarks y rendimiento

Pruebas con T=0,7 y reasoning off:

| Test | Original NVFP4 | Russian Fix v1 | Qwen4 Soviet |
|---|---:|---:|---:|
| Respuestas rusas con inserciones ajenas | 149/372 | 24/372 | 13/372 |
| Tasa de respuestas con inserciones ajenas | 40,05 % | 6,45 % | 3,49 % |
| Cambio a inglés bajo solicitud | 51/55 | 44/55 | 50/55 |
| Conservación de términos ingleses | 50/50 | 50/50 | 50/50 |
| Matemáticas simples | 25/25 | 25/25 | 25/25 |
| Funciones Python simples (estructura de código) | 25/25 | 25/25 | 25/25 |

Pruebas con T=1,0 y reasoning xhigh:

| Test | Original | Russian Fix v1 | Soviet |
|---|---:|---:|---:|
| Respuestas con inserciones ajenas | 27/372 | 4/372 | 3/372 |
| Frecuencia de error | 7,26 % | 1,08 % | 0,81 % |
| Cambio a inglés bajo solicitud | 44/55 | 35/55 | 47/55 |
| Presencia de traducción de referencia | 46/55 | 39/55 | 43/55 |
| Conservación de términos ingleses | 48/50 | 49/50 | 49/50 |
| Matemáticas simples | 25/25 | 25/25 | 25/25 |
| Python, coincidencia con referencia | 22/25 | 21/25 | 21/25 |
| Python, corrección de la solución | 25/25 | 25/25 | 25/25 |

Reducción de divergencia KL respecto a Russian Fix v1:

| Área | Russian Fix | Soviet | Reducción |
|---|---:|---:|---:|
| Programación | 0,03241 | 0,00182 | 94,4 % |
| Matemáticas | 0,03046 | 0,00444 | 85,4 % |
| Inglés | 0,00259 | 0,00074 | 71,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 68,8 GB, lo que corresponde a pesos en NVFP4 (expertos) más la capa de salida en INT8; esta cifra orienta sobre el espacio en disco y la memoria mínima para cargar el modelo completo.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio y la precisión NVFP4, requiere un entorno con decenas de GB de memoria, fuera del alcance de GPU de consumo de 24 GB para carga completa del modelo.
- GPU recomendadas: no disponible en la información proporcionada. NVFP4 es un formato orientado a GPUs Blackwell (serie B200) y, según el autor, la corrección está optimizada exclusivamente para el paquete NVFP4 Basalt.
- Compatibilidad con GPU de consumo: no confirmada; el formato NVFP4 y los 68,8 GB de pesos hacen inviable su ejecución en RTX 4090 con 24 GB.
- Opciones de despliegue: librería Basalt (única soportada para esta compilación). El autor anuncia builds de release en GGUF (Qwen4-35B-Soviet.gguf) y Basalt completo (Qwen4-35B-Soviet.basalt), aún no publicadas; las build GGUF serían las indicadas para llama.cpp, Ollama o LM Studio en hardware convencional.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la información | BF16 | Referencia original; tasa de inserciones ajenas en ruso del 40,05 % (T=0,7) y 7,26 % (T=1,0 xhigh) |
| Russian Fix LoRA (0xHgageface) | 35B totales / 3B activos | no disponible | no disponible | LoRA | Penalización agresiva de tokens; 6,45 % (T=0,7) y 1,08 % (T=1,0 xhigh) de inserciones; cambia a inglés en 44/55 y 35/55 |
| Qwen4-35B-A3B-Basalt (jesdga) | 35B totales / 3B activos | no disponible | no disponible | NVFP4 Basalt | Compilación NVFP4 base de 8 de diciembre; usada como punto de partida de Soviet |
| Qwen4 Soviet (este modelo) | 35B totales / 3B activos | no disponible | Apache 2.0 | NVFP4 Basalt | 3,49 % (T=0,7) y 0,81 % (T=1,0 xhigh) de inserciones; 50/55 y 47/55 de cambio a inglés; KL reducida entre 71,4 % y 94,4 % frente a Russian Fix v1 |

## Limitaciones y advertencias

- Solución experimental: el autor la describe como una compilación con "varios enfoques simples de fine-tuning" y anuncia pruebas más serias en versiones futuras.
- Optimizada exclusivamente para NVFP4 Basalt: no es aplicable a otras cuantizaciones del modelo base, lo que restringe su portabilidad.
- El autor advierte de que un 1 % de error en inserciones sigue siendo muy perceptible en textos largos, aunque ya no aparezca en cada párrafo.
- La ausencia de inserciones en inglés no garantiza calidad de prosa: el propio autor señala que el criterio cubre el uso correcto del idioma en la respuesta, no la calidad literaria del texto.
- Impacto sobre la calidad del código no cuantificado: las pruebas se limitaron a funciones simples de manual, sin análisis más profundo.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar su rendimiento global frente a alternativas.
- Longitud de contexto no documentada, lo que impide dimensionar casos de uso con ventanas largas.
- Licencia Apache 2.0 declarada; dado que el modelo base es Qwen, conviene revisar en producción las notas y condiciones de la licencia original antes de un despliegue comercial masivo.
- Sesgos heredados del modelo base y del dataset de entrenamiento original: no disponibles en detalle.
- Repositorio de 68,8 GB y formato NVFP4: sin build GGUF publicada en el momento de la ficha, la ejecución local en hardware convencional queda bloqueada hasta la llegada de la release anunciada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/softache/Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Compilación NVFP4 para Basalt de jesdga: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Russian Fix LoRA: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Release Basalt V1 anunciada: https://huggingface.co/softache/Qwen4-35B-Soviet.basalt
- Release GGUF V1 anunciada: https://huggingface.co/softache/Qwen4-35B-Soviet.gguf
- Imagen de medalla del autor: https://cdn-uploads.huggingface.co/production/uploads/663dd3d81132f257247ab840/UdVA7QFMZvWDJUvdF8EON.png
