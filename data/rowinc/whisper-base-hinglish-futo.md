# Rowinc/whisper-base-hinglish-futo

## Resumen
`Rowinc/whisper-base-hinglish-futo` es una adaptación del modelo de reconocimiento automático del habla Oriserve/Whisper-Hindi2Hinglish-Swift, construido sobre la arquitectura Whisper de OpenAI y ajustado para transcribir voz en Hinglish (hindi hablado mezclado con inglés) escribiendo el resultado en alfabeto latino. El autor es Rowinc y el modelo se distribuye en formato GGML para su uso dentro de FUTO Keyboard, un teclado de código abierto con entrada por voz.

La adaptación aplica el método ACFT (audio-conditioned fine-tuning) de FUTO sobre 891 fragmentos de 10 segundos sin etiquetar, procedentes de un único pódcast en hindi. El modelo resultante, cuantizado en q8_0 con un tamaño de 78 MB, está pensado para inferencia en móviles con whisper.cpp y no para cargas de servidor.

Su relevancia es práctica: cubre un caso de uso concreto, la dictación por voz en Hinglish con escritura en romano, con un artefacto de bajo coste computacional y licencia Apache 2.0. No obstante, no aporta benchmarks propios ni mejoras de precisión demostradas frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en variante base, adaptado con ACFT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | correspondiente a ventanas de audio de 30 segundos en Whisper; no disponible de forma explícita |
| Tipos de cuantizacion | q8_0 (única incluida en el repositorio, 78 MB) |
| Idiomas soportados | hindi (hi), inglés (en); Hinglish escrito en alfabeto latino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (`hinglish-acft-q8_0.bin`) para whisper.cpp |

## Arquitectura y entrenamiento
El punto de partida es Oriserve/Whisper-Hindi2Hinglish-Swift, un modelo de la familia Whisper base cuyo objetivo es recibir audio Hinglish y emitir transcripción en escritura romana. Sobre ese modelo se aplicó el método ACFT de FUTO, cuyo código está publicado en el repositorio futo-org/whisper-acft, y el resultado se convirtió a GGML.

El ajuste se realizó sobre 891 clips sin etiquetar de 10 segundos, extraídos de un único pódcast en hindi, durante 6 épocas, con tasa de aprendizaje 1e-6 y acumulación de gradiente de 8. Las etiquetas de entrenamiento se generaron con el modelo base congelado, por lo que se trata de un esquema de destilación/autodistribución sobre datos de audio. No se informa del número de parámetros, del cómputo utilizado ni del volumen total de audio.

## Capacidades
- Reconocimiento automático del habla para audio en hindi, inglés y Hinglish.
- Transcripción de Hinglish en alfabeto latino (romanización), que es el rasgo diferenciador del modelo base.
- Funcionamiento en local en un teléfono mediante whisper.cpp, sin llamadas a servicios externos.
- Integración directa con FUTO Keyboard como modelo de entrada de voz en la configuración de idiomas.
- Compatibilidad con un diccionario de sugerencias externo (`main_hi_zz.dict`) para autocompletado al escribir en Hinglish.
- No se documentan otras capacidades (traducción, diarización, marcas de tiempo, visión o audio a otro idioma distinto del original).

## Casos de uso
- Dictado por voz en Hinglish en el móvil: el usuario habla mezclando hindi e inglés y el teclado inserta texto en alfabeto latino, gracias al modelo GGML de 78 MB que cabe en cualquier dispositivo.
- Aplicaciones de mensajería en Android con FUTO Keyboard: importación del archivo `.bin` desde los ajustes y asignación a la variante Hinglish del teclado, sin depender de la nube.
- Alternativa offline a servicios de reconocimiento en escenarios con conectividad escasa: whisper.cpp ejecuta la inferencia en el propio dispositivo con el fichero cuantizado q8_0.
- Prototipado de asistentes de voz para usuarios indios que escriben en romanizado: el modelo evita la transliteración manual Devanagari a latino.
- Generación de borradores de notas y transcripciones de audio corto: el entrenamiento ACFT está orientado específicamente a clips breves de alrededor de 10 segundos.
- Integración en teclados o aplicaciones de dictado personalizadas con whisper.cpp como backend, aprovechando la licencia Apache 2.0 y el formato GGML estándar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica en la sección de pruebas un "TODO" pendiente del número de clips no vistos, la duración de los clips, el modelo de teléfono empleado y la comparación de resultados con el modelo Swift original.

## Requisitos de hardware
- Inferencia en CPU: el fichero q8_0 ocupa 78 MB, por lo que cabe holgadamente en memoria de cualquier smartphone actual.
- Por arquitectura Whisper base, el espacio de trabajo con whisper.cpp es del orden de unos pocos cientos de megabytes; no se han publicado mediciones concretas.
- GPU recomendadas: no aplica para el uso previsto (CPU móvil con whisper.cpp); no se documentan requisitos de GPU.
- Opciones de despliegue: whisper.cpp y FUTO Keyboard. No se confirma la disponibilidad de conversiones a otros formatos (por ejemplo, vLLM o TGI no son aplicables a Whisper en este caso).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma/objetivo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rowinc/whisper-base-hinglish-futo | no disponible (Whisper base) | Hinglish en alfabeto latino | ventanas de audio de Whisper | Apache 2.0 | GGML q8_0 (78 MB) |
| Oriserve/Whisper-Hindi2Hinglish-Swift | no disponible (Whisper base) | Hinglish en alfabeto latino | ventanas de audio de Whisper | Apache 2.0 según el modelo base | Hugging Face, pesos originales |
| OpenAI Whisper base | ~74 millones (referencia de la familia base) | Multilingüe, salida en idioma nativo | ventanas de 30 s | MIT | safetensors y múltiples conversiones |

Los datos de parámetros del modelo de Rowinc no están publicados en la ficha; los de Whisper base se indican como referencia de la familia. No hay cifras comparativas de precisión entre los tres modelos.

## Limitaciones y advertencias
- Los datos de ACFT provienen de un único pódcast en hindi, lo que introduce un sesgo de dominio y de locutor.
- Según la model card, ACFT está pensado para corregir el comportamiento en clips cortos, no para mejorar la precisión del modelo base.
- No existen resultados de evaluación publicados: el apartado de pruebas queda como TODO pendiente, por lo que no hay evidencia cuantificada de la calidad frente al modelo Swift original.
- Como todo modelo Whisper, es susceptible de alucinar texto en segmentos con silencio, ruido o música.
- Solo se admiten hindi e inglés y la salida se orienta a Hinglish en romano; otros idiomas o la transcripción en Devanagari no están soportados por esta configuración.
- El fichero incluido es solo q8_0; no se ofrecen variantes q4, q5 ni fp16 en el repositorio.
- La licencia Apache 2.0 permite uso comercial, siempre que se conserven los avisos de atribución correspondientes a Oriserve, OpenAI y FUTO.
- Las descargas y "likes" registrados en el momento de la consulta son cero, lo que sugiere un modelo recién publicado y sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/Rowinc/whisper-base-hinglish-futo
- Modelo base: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Swift
- Método ACFT de FUTO (whisper-acft): https://github.com/futo-org/whisper-acft
- Diccionario externo de sugerencias: https://codeberg.org/Helium314/aosp-dictionaries/src/branch/main/dictionaries/main_hi_zz.dict
