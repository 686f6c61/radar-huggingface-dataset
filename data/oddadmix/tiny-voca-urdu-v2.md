# oddadmix/tiny-voca-urdu-v2

## Resumen

tiny-voca-urdu-v2 es un modelo de síntesis de voz (text-to-speech) en urdu desarrollado por oddadmix, con 4,54 millones de parámetros y dos voces predefinidas: femenina (`ur_female`) y masculina (`ur_male`). Está construido sobre la arquitectura y el código de entrenamiento de tiny-voca, de Muhammed Nazeem, bajo licencia Apache-2.0, y se entrenó desde cero sin pesos preentrenados.

La versión v2 añade 156 horas de habla sintética filtrada con un reconocedor automático, amplía la cobertura de palabras y sonidos poco frecuentes y mejora el front end de urdu: corrige espacios ausentes o sobrantes, interpreta la ں escrita como vocal nasal, deja de leer el ء tras un año (2018ء) y aplica pronunciaciones corregidas a 14 palabras habituales. Su relevancia radica en que ofrece TTS en urdu con un tamaño que cabe en CPU y con una licencia permisiva, algo poco común en un idioma con pocos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (arquitectura propia de TTS; detalles internos no disponibles) |
| Parametros totales | 4.535.179 (4,54 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (síntesis por frases, sin límite de contexto declarado) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante; no se documentan formatos cuantizados) |
| Idiomas soportados | urdu (ur), solo escritura árabe |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) y safetensors (`.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura tiny-voca, de la que no se publican detalles internos de capas o mecanismos de atención en la información disponible. Se entrenó desde cero, sin pesos preentrenados, con 156 horas de habla sintética generada por modelos cerrados no publicados. Durante la preparación de datos se descartaron los clips en los que un reconocedor de voz transcribía algo distinto del texto de entrada, y se añadieron frases nuevas para palabras y sonidos poco representados en la versión anterior.

El front end de texto a fonemas se apoya en la voz de urdu de eSpeak NG (GPL-3.0, cargada mediante el paquete `espeakng-loader`). Respecto a v1, el front end repara espacios entre palabras (ہرایک se lee como ہر ایک), interpreta la ں escrita como vocal nasal, omite el ء tras un año y aplica pronunciaciones corregidas a 14 palabras frecuentes. No se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Síntesis de voz en urdu a partir de texto en escritura árabe, con salida a 24 kHz.
- Dos voces seleccionables: `ur_female` y `ur_male`.
- Control de velocidad (`speed`, con 1.0 como valor normal), desplazamiento de tono (`pitch_shift`) y semilla (`seed`) para reproducibilidad.
- Procesamiento de texto de cualquier longitud: `speak_text` divide la entrada frase a frase.
- Normalización de texto en el front end: corrección de espaciado, tratamiento de la ں nasal, omisión del ء tras años y pronunciaciones corregidas de 14 palabras.
- Ejecución en CPU sin necesidad de GPU.
- No soporta tool calling, function calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros y lectura de artículos en urdu: `speak_text` procesa texto de cualquier longitud frase a frase, por lo que permite narrar documentos completos en CPU sin infraestructura de GPU.
- Avisos y notificaciones de voz en aplicaciones: con 4,54 M de parámetros y ejecución en CPU, puede integrarse en servicios ligeros para leer confirmaciones de pedidos o alertas en urdu.
- Accesibilidad para personas con discapacidad visual: la síntesis local en CPU permite leer contenido en urdu sin depender de servicios en la nube de pago.
- Sistemas de atención al cliente con respuestas habladas: las dos voces permiten alternar entre interlocutor femenino y masculino en guiones predefinidos, con ajuste de velocidad y tono.
- Generación de contenido educativo y locuciones para vídeo: el control de `pitch_shift`, `speed` y `seed` facilita producir variantes coherentes de una misma locución.
- Prototipado e investigación en TTS para idiomas de bajos recursos: el modelo es entrenado desde cero y publicado con código de inferencia y front end, lo que sirve de base reproducible para experimentos con urdu.
- Pruebas de doblaje y material de demostración: la carpeta `samples/` incluye los mismos textos en ambas voces, útil para evaluar calidad antes de integrar el modelo.

## Benchmarks y rendimiento

La evaluación se midió con la tasa de error de palabras (WER, menor es mejor), transcribiendo el audio con Omnilingual ASR 7B v2 y puntuando con los scripts de Open TTS Leaderboard en la máquina del autor.

| Frases | Voz | v1 | v2 |
|---|---|---|---|
| Higgs-Multilingual-Eval, urdu (100) | femenina | 3,83 % | 2,70 % |
| Higgs-Multilingual-Eval, urdu (100) | masculina | 3,77 % | 3,49 % |
| Web y Wikipedia reservadas (443) | femenina | 7,23 % | 6,66 % |
| Web y Wikipedia reservadas (443) | masculina | 11,23 % | 10,33 % |

Ninguna de las frases evaluadas estaba en los datos de entrenamiento. Dos salvedades declaradas por el autor: los clips de entrenamiento se filtraron con el mismo reconocedor que puntúa la evaluación, y algunas correcciones del front end se eligieron tras revisar los errores de v1 en las 100 frases de Higgs-Multilingual-Eval. La diferencia de la voz masculina en esas 100 frases está dentro del ruido. No se publican resultados de MMLU, HumanEval ni GSM8K, por no ser benchmarks aplicables a un modelo de síntesis de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo declara ejecución en CPU y un tamaño de 4,54 M de parámetros, por lo que la huella de memoria es mínima.
- GPU recomendadas: ninguna específica; al ejecutarse en CPU, cualquier GPU consumer es suficiente e innecesaria.
- Cabe en GPU consumer: sí, con margen amplio, aunque no es requisito.
- Opciones de despliegue: inferencia directa con PyTorch mediante el código incluido en `code/tiny_voca/` y `huggingface_hub.snapshot_download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Dependencias de despliegue: `torch`, `numpy`, `soundfile` y `espeakng-loader==0.2.4`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-urdu-v2 | 4,54 M | urdu | 2 (femenina y masculina) | Apache-2.0 | Hugging Face |
| tiny-voca-urdu (v1) | 4,54 M | urdu | 2 (femenina y masculina) | no disponible en la información | Hugging Face |
| tiny-voca (n4ze3m) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparación con otros modelos de TTS en urdu (por ejemplo, sistemas multilingües de mayor tamaño) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo acepta urdu en escritura árabe; las palabras en alfabeto latino se omiten.
- La pronunciación depende de la voz de urdu de eSpeak NG (GPL-3.0, cargada vía `espeakng-loader`), por lo que palabras sin vocales que el motor no conoce pueden recibir vocales cortas incorrectas. Añadir zabar, zer o pesh a esas palabras corrige el problema.
- Ambas voces son sintéticas: el habla de entrenamiento se generó con modelos cerrados que no se publican.
- Debe usarse el código de este repositorio con el checkpoint v2: el código de v1 lee algunas palabras de forma distinta, lo que puede degradar la salida.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el front end basado en reglas y en eSpeak NG puede producir pronunciaciones erróneas en palabras desconocidas o poco frecuentes.
- Las cifras de WER pueden estar optimistas porque el filtro de datos y la evaluación comparten el mismo reconocedor, y parte del ajuste del front end se hizo mirando errores de v1 sobre el conjunto de evaluación.
- La licencia del paquete de inferencia es Apache-2.0, pero la dependencia eSpeak NG es GPL-3.0: conviene revisar la compatibilidad antes de distribuir un producto comercial que la incluya.
- El repositorio indica un tamaño de 0.0 GB y 0 descargas, sin historial de uso en el Hub; no hay evidencia pública de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddadmix/tiny-voca-urdu-v2
- Versión anterior: https://huggingface.co/oddadmix/tiny-voca-urdu
- tiny-voca original (n4ze3m): https://huggingface.co/n4ze3m/tiny-voca
- Omnilingual ASR 7B v2: https://huggingface.co/hf-audio/omniasr-llm-7b-v2
- Open TTS Leaderboard: https://github.com/huggingface/open-tts-leaderboard
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
