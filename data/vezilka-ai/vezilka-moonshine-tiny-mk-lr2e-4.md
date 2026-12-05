# vezilka-ai/vezilka-moonshine-tiny-mk-lr2e-4

## Resumen

vezilka-moonshine-tiny-mk-lr2e-4 es un modelo de reconocimiento automático del habla (ASR) para macedonio, desarrollado por VEZILKA, la antena nacional de la factoría de IA de Macedonia del Norte, liderada por la Facultad de Ingeniería Informática de la Universidad Ss. Cyril y Methodius de Skopje. El modelo se obtiene mediante ajuste fino completo de Moonshine Tiny sobre aproximadamente 3,02 millones de clips de audio en macedonio, con una tasa de aprendizaje máxima de 2e-4.

La arquitectura es un transformer encoder-decoder que opera directamente sobre la forma de onda en bruto a 16 kHz, con 6 capas de encoder y 6 de decoder, tamaño oculto de 288 y 27,1 millones de parámetros almacenados en float32. Al procesar la señal sin ventanas fijas de 30 segundos, el coste computacional crece con la duración real del audio, lo que lo hace adecuado para inferencia en CPU y dispositivos de borde.

Es relevante porque cubre un idioma con escasa representación en modelos ASR abiertos (el macedonio) y porque publica pesos, datos y métricas de evaluación de forma abierta bajo licencia Apache 2.0. Existe un modelo hermano, vezilka-moonshine-tiny-mk-lr5e-4, con la misma arquitectura y datos pero entrenado con tasa de aprendizaje máxima de 5e-4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine Tiny (`MoonshineForConditionalGeneration`): transformer encoder-decoder sobre forma de onda bruta a 16 kHz, 6 capas de encoder y 6 de decoder, tamaño oculto 288 |
| Parametros totales | 27.092.736 (27,1 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | clips de audio de hasta 30 segundos; transcripción de hasta 192 tokens (decoder con 194 posiciones) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | macedonio (mk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de UsefulSensors/moonshine-tiny (revisión `390624ed33d5`) y se ajusta de forma completa (todos los pesos) con el `Seq2SeqTrainer` de Hugging Face Transformers. La arquitectura es un transformer encoder-decoder que consume directamente la forma de onda a 16 kHz, sin extractor de características con ventanas fijas, de modo que el coste de inferencia escala con la longitud del audio. Cuenta con 6 capas de encoder, 6 de decoder y un tamaño oculto de 288.

El entrenamiento se planificó para 3 épocas (284.226 pasos de optimizador) y los pesos publicados corresponden al checkpoint del paso 244.000 (época 2,58). Se usó AdamW (implementación fusionada de PyTorch) con β₁ = 0,9, β₂ = 0,999, batch de 32 clips en una GPU sin acumulación de gradientes, longitud máxima de clip de 30 segundos y longitud máxima de transcripción de 192 tokens. Los datos suman unos 3,02 millones de clips por época, procedentes de Vezilka-ASRI (grabaciones de FINKI, sesiones parlamentarias y audiolibros), donaciones de Doniraj, Mozilla Common Voice en macedonio, Google FLEURS y un conjunto de vocabulario técnico. Parte de las transcripciones son automáticas y no fueron revisadas manualmente. No se usaron corpus de habla regional (dialectal).

## Capacidades

- Reconocimiento automático del habla en macedonio: transcripción de audio a texto.
- Procesamiento de audio en bruto a 16 kHz sin ventanas fijas de 30 segundos.
- Manejo de clips de hasta 30 segundos y transcripciones de hasta 192 tokens.
- Inferencia eficiente en CPU y dispositivos de borde gracias a su tamaño reducido (27,1 millones de parámetros).
- Adaptación a distintos registros: discurso académico (clases y consultas), parlamentario, audiolibros y habla leída.
- Cierto vocabulario técnico gracias al conjunto de datos de jerga incluido en el entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al macedonio.
- Capacidades especiales (modo thinking, visión, audio de entrada distinto de ASR): no disponible.

## Casos de uso

- Transcripción de clases universitarias: el modelo está entrenado con grabaciones de FINKI (clases, ejercicios auditivos y consultas) y transcribe audio de hasta 30 segundos segmentado, lo que permite generar apuntes automáticos de asignaturas en macedonio.
- Subtitulado de sesiones parlamentarias: al haber sido entrenado con sesiones plenarias de la Asamblea de Macedonia del Norte, puede transcribir discursos públicos y facilitar la accesibilidad y el archivo documental.
- Accesibilidad para personas con discapacidad visual: la procedencia de audiolibros en el entrenamiento permite convertir contenido hablado en texto para lectores de pantalla y sistemas de navegación.
- Dictado y entrada de voz en aplicaciones: su tamaño de 27,1 millones de parámetros y su coste proporcional a la duración del audio lo hacen viable en dispositivos de borde y aplicaciones de escritorio para dictado en macedonio.
- Transcripción de entrevistas y notas de voz: para periodistas, investigadores o profesionales que necesiten convertir grabaciones cortas en texto sin depender de servicios en la nube.
- Procesamiento por lotes de archivos de audio: puede integrarse en pipelines de transcripción masiva en servidores CPU, segmentando el audio en clips de hasta 30 segundos.
- Investigación en ASR de bajos recursos: sirve como punto de partida para ajuste fino en otras lenguas eslavas del sur o para experimentos de destilación y cuantización.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| Vezilka FINKI Lecture ASR Benchmark (full, test) | WER | 12,00 |
| Vezilka FINKI Lecture ASR Benchmark (full, test) | CER | 4,79 |
| Vezilka FINKI Lecture ASR Benchmark (speaker-balanced, test) | WER | 10,79 |
| Vezilka FINKI Lecture ASR Benchmark (speaker-balanced, test) | CER | 4,12 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (27,1 millones de parámetros, unos 108 MB de pesos); en cuantización de 8 bits o 4 bits el requisito sería aún menor, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el modelo está pensado para CPU y dispositivos de borde, por lo que no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en Raspberry Pi y dispositivos móviles.
- Opciones de despliegue: transformers (librería nativa), y potencialmente llama.cpp u Ollama si se generan versiones GGUF, aunque no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles; el coste crece con la duración del audio al procesar la forma de onda bruta, lo que según el autor lo hace "suficientemente rápido para CPU o dispositivo de borde".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | WER (FINKI) |
|---|---|---|---|---|---|
| vezilka-moonshine-tiny-mk-lr2e-4 | 27,1 M | clips de 30 s | macedonio | Apache 2.0 | 12,00 (full) / 10,79 (balanceado) |
| vezilka-moonshine-tiny-mk-lr5e-4 | 27,1 M | clips de 30 s | macedonio | Apache 2.0 | no disponible en la información |
| UsefulSensors/moonshine-tiny (base) | 27,1 M | clips de 30 s | inglés (principalmente) | MIT (según modelo base) | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: los datos de entrenamiento proceden de contextos muy concretos (clases universitarias, parlamento, audiolibros, habla leída), lo que puede sesgar el rendimiento hacia esos registros y penalizar habla coloquial o dialectal.
- No se usaron corpus de habla regional (dialectal), por lo que el rendimiento en variedades dialectales del macedonio puede degradarse.
- Riesgo de alucinación: parte de las transcripciones de entrenamiento son automáticas y no fueron revisadas manualmente, lo que puede introducir errores sistemáticos en la salida.
- Limitación de contexto: solo procesa clips de hasta 30 segundos; audios más largos requieren segmentación previa.
- Limitación de idioma: solo soporta macedonio; no es multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datos subyacentes (CC0, CC BY 4.0) y el hecho de que los audiolibros no se publican.
- Datos personales: los datos de entrenamiento son grabaciones de voz humana, que pueden identificar a hablantes; no se usaron nombres, identificadores ni atributos demográficos, y el modelo solo genera texto.
- Caveat para producción: los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; conviene validar el WER en el dominio concreto de despliegue antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vezilka-ai/vezilka-moonshine-tiny-mk-lr2e-4
- Modelo hermano (lr5e-4): https://huggingface.co/vezilka-ai/vezilka-moonshine-tiny-mk-lr5e-4
- Modelo base Moonshine Tiny: https://huggingface.co/UsefulSensors/moonshine-tiny
- Dataset de habla macedonia: https://huggingface.co/datasets/vezilka-ai/macedonian-speech
- Plataforma de donaciones Doniraj: https://doniraj.vezilka.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Contacto: contact@vezilka.ai
