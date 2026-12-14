# VoiceHub/DACFlow-EN-10k

## Resumen

DACFlow-EN-10k es un modelo de texto-a-voz (TTS) en inglés con clonación de voz zero-shot desarrollado por VoiceHub. Genera audio a 48 kHz en la voz de una persona a partir de una grabación de referencia de 3 a 10 segundos (junto con la transcripción exacta de esa grabación) y el texto que se desea leer. La voz no tiene que estar en los datos de entrenamiento.

El modelo tiene 206 millones de parámetros y se entrenó desde cero exclusivamente con datos sintéticos en inglés: 9.543 horas (3.400.911 clips y 3.587 voces) procedentes del dataset SynDataLab-EN/echo-clones-4m-en. La arquitectura combina generación de latentes del códec de audio Semantic-DACVAE mediante flow matching y un diffusion transformer. Es un proyecto de aficionado con licencia Apache 2.0.

La versión publicada corresponde a los pesos EMA del paso 100k del entrenamiento principal más un ajuste de calidad posterior de 300 actualizaciones ("EN-45"). Es relevante porque ofrece clonación de voz de alta fidelidad (48 kHz) con un modelo pequeño y licencia permisiva, aunque con limitaciones documentadas de generalización a voces reales fuera del dominio sintético.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow matching sobre latentes de Semantic-DACVAE con diffusion transformer |
| Parámetros totales | 206 M |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (prompt de voz de 3-10 s; longitud de texto no especificada) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería audioseal; tamaño de repo 17,6 GB) |

## Arquitectura y entrenamiento

El modelo genera latentes del códec de audio Semantic-DACVAE mediante flow matching, empleando un diffusion transformer como red generadora. La salida es audio a 48 kHz. El condicionamiento de la voz se realiza mediante un prompt de audio corto (3-10 s) con su transcripción, lo que permite clonación zero-shot sin ajuste fino.

El entrenamiento se realizó desde cero con 9.543 horas de habla sintética en inglés (3.400.911 clips, 3.587 voces) del dataset SynDataLab-EN/echo-clones-4m-en, sin otros datos. El entrenamiento principal estaba planificado para 200k pasos y se detuvo en el paso 194.271 el 2026-10-04. La versión publicada usa los pesos EMA del paso 100k más 300 actualizaciones de post-entrenamiento de calidad. El autor documenta que los checkpoints posteriores mejoran en voces sintéticas retenidas pero degradan la similitud de hablante en voces reales (SIM-o cae de 0,50 en el paso 100k a 0,22 en el 190k). No se menciona RLHF ni DPO.

## Capacidades

- Síntesis de voz en inglés a 48 kHz a partir de texto.
- Clonación de voz zero-shot con prompts de 3 a 10 segundos y su transcripción exacta.
- Generación de habla con prosodia natural evaluada mediante UTMOS y DNSMOS.
- Manejo de números, fechas, abreviaturas y texto conversacional (según los ejemplos de la model card).
- Salida de audio de alta fidelidad (48 kHz).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada más allá del prompt de voz, ni multilingüismo.

## Casos de uso

- Audiolibros y narración: leer textos largos en inglés con una voz clonada a partir de una grabación breve, manteniendo la identidad vocal a 48 kHz.
- Doblaje y localización de contenido: generar versiones en inglés de guiones con la voz del hablante original usando un prompt de 3-10 s.
- Asistentes de voz y atención al cliente: producir respuestas habladas con una voz de marca consistente a partir de un prompt de referencia.
- Accesibilidad: convertir texto en audio con la voz del propio usuario para personas con dificultades del habla.
- Creación de contenido y podcasts: generar locuciones con voces sintéticas o clonadas para prototipado y producción.
- Investigación en TTS: servir como base reproducible (Apache 2.0, 206 M parámetros) para experimentos de flow matching y clonación zero-shot.
- Pruebas de calidad de audio: evaluar modelos de evaluación (UTMOS, DNSMOS, SIM-o) con audio sintético controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta métricas internas de evaluación: frente al paso 100k solo, la versión publicada mejora UTMOS +0,048 en echo-dev v2 y +0,058 en seed-dev, mejora SIM-o +0,010 en seed-dev y mantiene el WER (0,00 puntos en seed-dev, -0,02 en echo-dev v2). Con la condición de ancho de banda automática, el paso 100k obtiene SIM-o 0,526 en seed-dev con un 2,4 % de salidas por debajo de 0,2.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 206 M de parámetros, la inferencia en precisión completa ocupa del orden de 1-2 GB, aunque el repo de 17,6 GB incluye otros artefactos (decodificadores, muestras).
- GPU recomendadas: no disponible. Por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4090 o superiores.
- Cabe en GPU de consumo: sí, por el número de parámetros (206 M).
- Opciones de despliegue: librería `audioseal` (según los tags) y el paquete Python `mytts` del repositorio `kadirnar/dacvae-next`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Entrenado exclusivamente con habla sintética; el autor documenta que la similitud de hablante en voces reales se degrada en checkpoints posteriores (SIM-o 0,50 en el paso 100k frente a 0,22 en el 190k).
- Riesgo de alucinación y errores de pronunciación en números, fechas y abreviaturas no cuantificado fuera de los ejemplos.
- Requiere la transcripción exacta del prompt de voz; una transcripción incorrecta puede degradar la clonación.
- Es un proyecto de aficionado; no hay garantías de soporte ni de estabilidad de la API.
- Licencia Apache 2.0 permite uso comercial, pero la clonación de voces reales plantea riesgos legales y éticos (consentimiento, suplantación) que deben gestionarse en producción.
- No se documentan sesgos específicos ni límites de longitud de texto.

## Enlaces

- Hugging Face: https://huggingface.co/VoiceHub/DACFlow-EN-10k
- Dataset de entrenamiento: https://huggingface.co/datasets/SynDataLab-EN/echo-clones-4m-en
- Dataset de datos del modelo: https://huggingface.co/datasets/VoiceHub/DACFlow-EN-10k-data
- Código: https://github.com/kadirnar/dacvae-next/tree/roadmap/tr-v2
- Issue sobre la base (paso 100k): https://github.com/kadirnar/dacvae-next/issues/177
- Issue sobre el post-entrenamiento: https://github.com/kadirnar/dacvae-next/issues/69
