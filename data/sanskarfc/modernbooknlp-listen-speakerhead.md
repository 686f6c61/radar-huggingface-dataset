# sanskarfc/ModernBookNLP-Listen-SpeakerHead

## Resumen

ModernBookNLP-Listen-SpeakerHead es una cabeza de clasificación (scoring head) afinada sobre el modelo ModernBookNLP de gasmichel, desarrollada por el usuario sanskarfc para la aplicación iOS Listen, que lee libros en voz alta en el dispositivo asignando una voz distinta a cada personaje. No se trata de un modelo generativo completo, sino de un componente de 16,8 MB que sustituye la cabeza `speaker-head.bin` original del paquete Core ML de ModernBookNLP, manteniendo el codificador congelado y reutilizando el modelo Core ML byte a byte.

El problema que resuelve es la atribución de citas a personajes en ficción en inglés. En lugar de forzar una asignación cuando el hablante real no está entre los candidatos nombrados, esta cabeza está entrenada para abstenerse: coloca su probabilidad sobre pronombres y menciones no resueltas, de modo que el sistema pueda recurrir al narrador antes que asignar una voz incorrecta. Es relevante porque demuestra una estrategia de calibración y abstención aplicada a un componente de producción en inferencia local.

La arquitectura subyacente es ModernBERT (vía el checkpoint base ModernBookNLP), con ventanas de 2.560 subwords y un mecanismo de agregación por promedio de ventanas solapadas. El entrenamiento se realizó sobre unas 10.900 citas de 164 pasajes anotados manualmente de ficción inglesa de dominio público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (codificador congelado) con cabeza de scoring lineal; paquete Core ML |
| Parametros totales | no disponible (la cabeza pesa 16.785.410 bytes en Float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 2.560 subwords con solapamiento |
| Tipos de cuantizacion | Float16 (formato de la cabeza); el codificador se reutiliza tal cual del paquete Core ML |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | binario Float16 (`speaker-head.bin`), integrado en paquete Core ML |

## Arquitectura y entrenamiento

La cabeza se apoya en el codificador ModernBERT de ModernBookNLP, que permanece congelado. La innovación no está en la arquitectura sino en el objetivo de entrenamiento: los positivos son los candidatos que resuelven al hablante gold y, cuando ninguno lo hace, los positivos pasan a ser los candidatos no resueltos (pronombres, personajes no identificados). Sin este objetivo de abstención, el fine-tuning resultaba peor que la cabeza publicada originalmente. También se probó a afinar las seis capas superiores del codificador, sin ganancia en validación cruzada.

Los datos de entrenamiento son aproximadamente 10.900 citas de 164 pasajes anotados a mano de ficción inglesa de dominio público (Project Gutenberg), con la etiqueta del hablante para cada cita. No se reutilizaron datos de PDNC directamente; PDNC influye solo a través del checkpoint base. La receta fue de 3 épocas con AdamW a 5e-5, peso de abstención 1, entrenando sobre representaciones de frontera cacheadas del codificador congelado. En inferencia se recomienda promediar las probabilidades por mención sobre todas las ventanas solapadas de 2.560 subwords en las que cae una cita.

## Capacidades

- Atribución de hablante en citas de ficción en inglés: asigna cada cita a un personaje nombrado o a una mención no resuelta.
- Abstención calibrada: cuando el hablante real no está entre los candidatos, concentra la probabilidad en pronombres y menciones sin resolver en lugar de adivinar un nombre.
- Integración en pipeline con reglas: está diseñada para operar detrás de una atribución basada en reglas y de umbrales de confianza, rellenando solo las líneas que las reglas dejan abiertas.
- Ejecución en dispositivo: empaquetada para Core ML, apta para inferencia local en iOS sin conexión.
- No soporta generación de texto, tool calling, agentes, visión ni audio; es un componente especializado de clasificación.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Lectura en voz alta con voces por personaje en iOS: la cabeza decide qué líneas puede asignar con seguridad a un personaje y cuáles debe leer el narrador, reduciendo el riesgo de voces incorrectas en la app Listen.
- Preprocesado de corpus literarios: extracción de diálogos atribuidos a personajes en textos de dominio público para construir datasets de narrativa o análisis estilístico.
- Análisis de personajes y redes de diálogo: alimentar estudios de interacción entre personajes en obras de ficción a partir de las atribuciones con confianza alta.
- Anonimización o resaltado de diálogos: separar narración de diálogo atribuido en pipelines editoriales o de accesibilidad.
- Evaluación de calibración en modelos de atribución: servir como referencia de cómo una cabeza calibrada mejora la precisión por margen de confianza (89 %, 96 % y 98,5 % en los tramos 0,80–0,90, 0,95–0,98 y 0,99–1,00).
- Investigación en abstención selectiva: caso de estudio de objetivo de entrenamiento con abstención aplicado a un componente de producción.

## Benchmarks y rendimiento

Evaluación con validación cruzada leave-one-author-out sobre 164 pasajes de 75 autores, dentro del pipeline completo de Listen (reglas primero; el codificador solo rellena líneas abiertas tras umbrales de confianza).

| Cabeza del codificador | Voz incorrecta (de 11.461 citas) | Líneas de personaje con voz (de 9.769) |
|---|---|---|
| ninguna (solo reglas) | 16 | 4.856 (49,7 %) |
| cabeza publicada | 27 | 5.455 (55,8 %) |
| esta cabeza | 26 | 5.537 (56,7 %) |

Calibración en líneas que las reglas dejan abiertas (candidato superior correcto, por margen de confianza):

| Margen | Cabeza publicada | Esta cabeza |
|---|---|---|
| 0,80–0,90 | 66 % | 89 % |
| 0,95–0,98 | 77 % | 96 % |
| 0,99–1,00 | 94 % | 98,5 % |

## Requisitos de hardware

- Inferencia en dispositivo vía Core ML; el paquete está pensado para ejecutarse en iPhone/iPad sin GPU dedicada.
- La cabeza ocupa 16.785.410 bytes en Float16; el codificador ModernBERT del paquete Core ML añade su propio peso, no cuantificado en la información disponible.
- No requiere GPU de servidor; no se publican cifras de VRAM para despliegue en GPU.
- Opciones de despliegue: Core ML en iOS. Para PyTorch existe una reimplementación independiente del scorer en el directorio `training/` (`mbnlp.py`), publicada como referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ModernBookNLP-Listen-SpeakerHead | cabeza de atribución sobre ModernBERT | ventanas de 2.560 subwords | MIT | Hugging Face (sanskarfc) |
| ModernBookNLP (cabeza publicada) | cabeza de atribución sobre ModernBERT | ventanas de 2.560 subwords | MIT | Hugging Face (gasmichel) |
| ModernBookNLP-CoreML | paquete Core ML del modelo base | ventanas de 2.560 subwords | MIT | Hugging Face (quacklater) |

Frente a la cabeza publicada, esta versión mejora la calibración y la cobertura de líneas con voz (56,7 % frente a 55,8 %) con un error de voz ligeramente menor (26 frente a 27), a costa de perder algo de cobertura en intercambios en primera persona.

## Limitaciones y advertencias

- Solo inglés; no hay soporte multilingüe.
- El modelo base es de ficción literaria de dominio público; el dominio de aplicación queda restringido a narrativa en inglés.
- La ganancia es modesta y se concentra en escenas de grupo; los intercambios en primera persona pierden cobertura.
- Depende de la atribución por reglas previa y de umbrales de confianza; usada de forma aislada no reproduce los resultados publicados.
- Riesgo de error en personajes no nombrados o menciones ambiguas; el diseño mitiga el fallo mediante abstención, no lo elimina.
- Licencia MIT, permite uso comercial con atribución a los autores originales (Michel, Attali y Epure), a Quack Later por la conversión Core ML y a ModernBERT (Apache-2.0).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación externa más allá de la evaluación del autor.
- El paquete Core ML debe reutilizarse byte a byte; sustituir solo la cabeza, no el codificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanskarfc/ModernBookNLP-Listen-SpeakerHead
- Modelo base ModernBookNLP: https://huggingface.co/gasmichel/ModernBookNLP
- Conversión Core ML: https://huggingface.co/quacklater/ModernBookNLP-CoreML
