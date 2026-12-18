# XformAI-india/SYSPIN-voices-xrt

## Resumen

SYSPIN-voices-xrt es un conjunto de paquetes de síntesis de voz (text-to-speech) en formato XRT derivados de los modelos VITS de SYSPIN (IISc SPIRE Lab) para hindi, inglés y gujarati. El repositorio, publicado por XformAI-india, no contiene un modelo de lenguaje sino artefactos de pesos cuantizados de seis voces TTS (tres idiomas × dos géneros) preparados para despliegue en dispositivos móviles y portátiles.

Cada voz se ofrece en seis anchuras de cuantización (16, 8, 6, 5, 4 y 3 bits), con tamaños que van de 57,1 MB en 16 bits a 35,6 MB en 3 bits, lo que permite elegir entre fidelidad espectral y ahorro de memoria. La model card incluye mediciones de inteligibilidad con reconocedores automáticos (hindi, gujarati y Whisper tiny para inglés) y de velocidad de inferencia en CPU y GPU de un Dimensity 1200.

El interés actual del repositorio radica en su enfoque de despliegue en el borde: cuantización agresiva con degradación medida, inferencia acelerada por GPU móvil (hasta 2,2 veces más rápida que tiempo real) y licencia MIT sobre los pesos derivados, con los pesos base sujetos a su licencia original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech, modelo base SYSPIN de IISc SPIRE Lab) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (formato XRT) |
| Idiomas soportados | hindi, inglés, gujarati |
| Licencia | MIT (pesos derivados; los pesos base bajo su licencia original) |
| Formato de pesos | XRT |
| Voces incluidas | 6 (hindi hombre/mujer, gujarati hombre/mujer, inglés hombre/mujer) |
| Tamano por paquete | 57,1 MB (16 bits) a 35,6 MB (3 bits) |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

Los paquetes son conversiones cuantizadas de los checkpoints VITS originales de SYSPIN (`SYSPIN/vits_<Language>_<Male|Female>`), un modelo generativo de síntesis de voz de extremo a extremo. Los paquetes de 8 bits se generaron el 2026-12-05 a partir de los checkpoints originales, y los de 6, 5, 4 y 3 bits se derivaron de los valores de los paquetes de 16 bits.

No se dispone de información sobre el entrenamiento de los modelos VITS base (número de tokens, composición del dataset, horas de audio, técnicas de ajuste). La model card no documenta detalles de arquitectura interna más allá de la referencia a VITS.

## Capacidades

- Síntesis de voz (text-to-speech) en hindi, inglés y gujarati.
- Seis voces: hombre y mujer para cada uno de los tres idiomas.
- Seis niveles de cuantización por voz para ajustar tamaño y fidelidad.
- Inferencia en CPU (multihilo) y en GPU móvil (Mali-G77 en Dimensity 1200).
- Ejecución en tiempo real o más rápida que tiempo real en móvil (hasta 2,2 veces).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un modelo TTS.

## Casos de uso

- Asistentes de voz en aplicaciones móviles en hindi, gujarati o inglés: los paquetes de 8 bits (42,8 MB) mantienen la inteligibilidad prácticamente idéntica al 16 bits (0-1 % de diferencia espectral) y se ejecutan a 1,9-2,2 veces tiempo real en un Dimensity 1200, lo que permite respuestas habladas sin latencia perceptible.
- Lectura de notificaciones y mensajes en el dispositivo: el paquete de 6 bits (41,0 MB) reduce el consumo de memoria sin degradación medible en el reconocedor (mismo número de palabras mal oídas que el 16 bits en la mayoría de voces).
- Sistemas de megafonía o anuncios en comercios y transporte para comunidades hindi y gujarati: el paquete de 16 bits (57,1 MB) ofrece la máxima fidelidad espectral y se ejecuta en portátil a 1,3-1,5 veces tiempo real.
- Integración en aplicaciones de accesibilidad para personas con discapacidad visual: la inferencia en CPU (1,4-1,5 s por frase en el móvil de referencia) es suficiente para lectura de pantalla por frases.
- Prototipado de interfaces conversacionales multilingües: el repositorio permite comparar seis voces y seis niveles de cuantización sin reentrenar, eligiendo el compromiso tamaño/calidad adecuado.
- Despliegue en dispositivos con memoria muy limitada: el paquete de 3 bits (35,6 MB) reduce el espacio a costa de una deriva espectral del 25-32 %, por lo que la model card recomienda escucharlo antes de usarlo en producción.

## Benchmarks y rendimiento

La model card proporciona métricas de inteligibilidad (palabras oídas de forma diferente por un reconocedor automático) y de similitud espectral frente al paquete de 16 bits. Se resumen por voz y anchura de bits:

| Voz | Bits | Tamano | Palabras distintas (portatil) | Palabras distintas (movil) | Deriva espectral | Velocidad movil (x tiempo real) |
|---|---|---|---|---|---|---|
| Hindi hombre | 16 | 57,1 MB | 3 de 29 | 1 de 11 | referencia | 1,5 |
| Hindi hombre | 8 | 42,8 MB | 3 de 29 | 1 de 11 | 0-0 % | 2,1 |
| Hindi hombre | 6 | 41,0 MB | 3 de 29 | 1 de 11 | 0-1 % | 2,0 |
| Hindi hombre | 5 | 39,2 MB | 3 de 29 | 1 de 11 | 1-1 % | 2,0 |
| Hindi hombre | 4 | 37,4 MB | 3 de 29 | 1 de 11 | 7-8 % | 2,0 |
| Hindi hombre | 3 | 35,6 MB | 4 de 29 | 1 de 11 | 27-30 % | 2,0 |
| Hindi mujer | 16 | 57,1 MB | 4 de 29 | 0 de 11 | referencia | 1,4 |
| Hindi mujer | 8 | 42,8 MB | 3 de 29 | 0 de 11 | 0-0 % | 2,2 |
| Hindi mujer | 4 | 37,4 MB | 4 de 29 | 0 de 11 | 8-8 % | 2,0 |
| Hindi mujer | 3 | 35,6 MB | 3 de 29 | 0 de 11 | 27-30 % | 2,0 |
| Gujarati hombre | 16 | 57,1 MB | 4 de 29 | 0 de 11 | referencia | 1,4 |
| Gujarati hombre | 8 | 42,8 MB | 3 de 29 | 0 de 11 | 1-1 % | 2,1 |
| Gujarati hombre | 4 | 37,4 MB | 3 de 29 | 0 de 11 | 7-8 % | 2,0 |
| Gujarati hombre | 3 | 35,6 MB | 3 de 29 | 0 de 11 | 31-32 % | 2,0 |
| Gujarati mujer | 16 | 57,1 MB | 3 de 29 | 1 de 11 | referencia | 1,4 |
| Gujarati mujer | 8 | 42,8 MB | 3 de 29 | 1 de 11 | 0-1 % | 2,2 |
| Gujarati mujer | 4 | 37,4 MB | 3 de 29 | 1 de 11 | 6-7 % | 2,0 |
| Gujarati mujer | 3 | 35,6 MB | 3 de 29 | 1 de 11 | 25-26 % | 2,2 |
| Ingles hombre | 16 | 57,1 MB | 2 de 42 | 1 de 13 | referencia | 1,3 |
| Ingles hombre | 8 | 42,8 MB | 2 de 42 | 1 de 13 | 0-1 % | 1,9 |
| Ingles hombre | 4 | 37,4 MB | 1 de 42 | 1 de 13 | 6-7 % | 1,9 |
| Ingles hombre | 3 | 35,6 MB | 1 de 42 | 0 de 13 | 28-30 % | 1,9 |
| Ingles mujer | 16 | 57,1 MB | 1 de 42 | 0 de 13 | referencia | 1,3 |
| Ingles mujer | 8 | 42,8 MB | 1 de 42 | 0 de 13 | 0-0 % | 2,0 |
| Ingles mujer | 4 | 37,4 MB | 2 de 42 | 0 de 13 | 7-8 % | 1,9 |
| Ingles mujer | 3 | 35,6 MB | 1 de 42 | 0 de 13 | 30-31 % | 1,9 |

Mediciones adicionales en Dimensity 1200 (Mali-G77), 2026-12-02: el paquete hindi hombre de 16 bits generó 4,3 s de audio en 2,89 s en CPU (4 hilos) y 1,81 s en GPU, con las mismas palabras reconocidas. En la aplicación, la voz inglesa sintetizó una frase escrita en 0,64-0,70 s con GPU y 1,4-1,5 s en CPU.

No se han publicado resultados de benchmarks estándar (MOS, WER sobre corpus completos) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 35,6 MB (3 bits) y 57,1 MB (16 bits) por voz; el repo completo ocupa 1,5 GB.
- GPU recomendadas: cualquier GPU móvil moderna con soporte de cómputo gráfico (probado en Mali-G77); en escritorio no se especifican modelos concretos.
- Cabe en cualquier GPU de consumo, móvil e incluso en CPU; no requiere GPU dedicada.
- Opciones de despliegue: formato XRT con ejecución en CPU multihilo y GPU (el repositorio no detalla el runtime concreto); no se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: en Dimensity 1200, 1,3-2,2 veces tiempo real en móvil; en portátil, 1,3-1,5 veces tiempo real con 16 bits. En la app, 0,64-0,70 s por frase con GPU y 1,4-1,5 s en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYSPIN-voices-xrt | TTS VITS cuantizado (XRT) | hindi, ingles, gujarati | 35,6-57,1 MB por voz | MIT (derivados) | Hugging Face |
| SYSPIN VITS original | TTS VITS | hindi, ingles, gujarati | no disponible | licencia original SYSPIN | Hugging Face (SYSPIN) |
| Coqui TTS / VITS multilingue | TTS VITS | multilingue | variable | MPL 2.0 / otras | GitHub, Hugging Face |
| Piper TTS | TTS VITS optimizado | multilingue | decenas de MB | MIT | GitHub, Hugging Face |

La ventaja diferencial de SYSPIN-voices-xrt frente a los VITS originales es la disponibilidad de seis anchuras de cuantización con métricas de degradación medidas y velocidad en móvil; frente a Piper, el soporte específico de hindi y gujarati con voces masculinas y femeninas.

## Limitaciones y advertencias

- El reconocedor automático comete errores propios; la model card advierte que la comparación debe hacerse contra la fila de 16 bits de cada voz, no de forma absoluta.
- Los paquetes de 3 bits presentan una deriva espectral del 25-32 % respecto al 16 bits y la model card recomienda escucharlos antes de usarlos en producción.
- La evaluación de inteligibilidad se limita a 29 palabras (portátil) y 11 palabras (móvil) por voz, una muestra muy pequeña.
- Solo tres de las seis voces (hindi hombre, inglés mujer y gujarati mujer) están integradas en la aplicación de referencia; las otras tres no tienen fila en la app.
- Los pesos base pertenecen a SYSPIN y están sujetos a su licencia original; la licencia MIT del repositorio cubre los derivados, pero conviene verificar la licencia de los checkpoints originales para uso comercial.
- No hay información sobre sesgos, calidad prosódica subjetiva (MOS) ni comportamiento fuera de los tres idiomas soportados.
- El formato XRT no es estándar; requiere el runtime adecuado y no es directamente compatible con ecosistemas como ONNX, GGUF o PyTorch.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/SYSPIN-voices-xrt
- Modelos base SYSPIN (referenciados en la model card): `SYSPIN/vits_<Language>_<Male|Female>` en Hugging Face (no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
