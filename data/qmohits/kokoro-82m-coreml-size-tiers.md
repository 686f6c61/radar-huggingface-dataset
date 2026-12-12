# qmohits/kokoro-82m-coreml-size-tiers

## Resumen

Kokoro-82M Core ML size tiers es una colección de paquetes Core ML derivados del modelo de síntesis de voz hexgrad/Kokoro-82M (versión 1.0, revisión f3ff357). La publica el desarrollador qmohits como un estudio de ingeniería orientado a un dispositivo concreto (iPhone 12) y una voz concreta (af_heart), con el objetivo de reducir el tamaño del modelo en el dispositivo manteniendo una inteligibilidad aceptable. El repositorio organiza los artefactos en carpetas por tramo de tamaño (25, 50, 100, 200 y 500 MB), de modo que cada una corresponde a una configuración de cuantización y destilación distinta.

El modelo base Kokoro-82M es un TTS de 82 millones de parámetros con licencia Apache 2.0. Esta variante no incluye el frontend de texto a fonemas: consume directamente identificadores de tokens de fonemas de Kokoro, por lo que no es un sintetizador completo por sí sola. Las etapas en Swift (redondeo de duraciones, alineamiento, DSP de origen e ISTFT inversa) viven en el repositorio de GitHub del autor, que se presenta únicamente como arnés de validación.

La relevancia actual del proyecto es práctica: documenta con métricas reproducibles (WER con whisper.cpp, distancia DTW log-mel, RTF en iPhone 12 y pruebas de escucha ciega) cómo un estudiante destilado y cuantizado puede acercarse a la inteligibilidad del modelo de referencia. El tramo recomendado es el de 25 MB, que contiene 24.267.610 bytes de modelos compilados e incorpora el estudiante reentrenado S018.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal derivado de Kokoro-82M; paquetes Core ML (decodificador y generador) con estudiante destilado en los tramos pequeños |
| Parámetros totales | 82 M en el modelo base Kokoro-82M; el estudiante destilado no declara recuento de parámetros |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; no aplica ventana de contexto de texto) |
| Tipos de cuantización | int4 en el decodificador (S014) y generador mixto de 8 bits (mixed8) en el tramo de 50 MB; el estudiante se publica tal como se entrenó; el resto de tramos no detalla su esquema |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | paquetes Core ML compilados (.mlmodelc / .mlpackage); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M es un sistema de síntesis de voz neuronal de 82 millones de parámetros. Esta distribución no reimplementa la arquitectura, sino que exporta el modelo a Core ML y añade un estudiante destilado (kokoro_student_w256.mlpackage) para los tramos de 25 y 50 MB. El estudiante se entrena por destilación desde el modelo de referencia y se combina con un decodificador cuantizado a int4 y un generador mixed8 en el tramo de 50 MB; el tramo de 25 MB usa el mismo estudiante con la cadena de 25 MB. Los tramos de 100, 200 y 500 MB no emplean el estudiante y permanecen sin cambios.

La innovación documentada es el reentrenamiento S018 del estudiante. El estudiante S017 pronunciaba mal palabras comunes (chapter, catch, nice, okay, gave, life, courage) cuando la salida se transcribía con reconocimiento de voz, porque los sonidos implicados (ch, j, vocales largas como ay e i, y el sonido w) son raros en texto corrido y la pérdida promediada por fotogramas no penalizaba fallos de pocos fotogramas. La corrección consistió en un ajuste fino desde el checkpoint del estudiante anterior sobre texto general más frases dirigidas, con mayor peso en esos sonidos en las pérdidas por token y un término adicional de log-mel. La receta es genérica y está publicada en el repositorio de GitHub (docs/README_RETRAIN.md y scripts/s018_*.py). El paquete mantiene la misma interfaz y el mismo tamaño compilado (6.076.256 bytes para el estudiante).

## Capacidades

- Síntesis de voz a partir de identificadores de tokens de fonemas de Kokoro; no incluye frontend de texto a fonemas en inglés.
- Voz única (af_heart) en todas las evaluaciones publicadas.
- Ejecución en el dispositivo mediante Core ML, con cadenas de decodificador y generador separadas.
- Cuantización agresiva (int4 en decodificador) para reducir el tamaño en disco y memoria.
- Destilación de estudiante para tramos de 25 y 50 MB con calidad de inteligibilidad medida por WER.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo TTS.
- Capacidades multilingües: solo inglés (en).
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en aplicaciones iOS: los paquetes Core ML se integran en una app Swift que aporta el frontend de fonemas y las etapas de DSP; el tramo de 25 MB es adecuado para apps con presupuesto de tamaño ajustado.
- Lectura de textos largos en el dispositivo: con RTF mediano de 0,062 a 0,103 en iPhone 12 para entradas de 3 a 30 segundos, el tramo de 25 MB permite narrar párrafos sin conexión y sin coste de servidor.
- Asistentes de accesibilidad: la voz af_heart y el tamaño reducido permiten incorporar lectura en voz alta en apps de accesibilidad que deben funcionar offline.
- Prototipado de TTS embebido: el arnés de validación en Swift del repositorio de GitHub sirve para evaluar la cadena completa (redondeo de duraciones, alineamiento, ISTFT inversa) antes de integrarla en producción.
- Aplicaciones con restricciones de almacenamiento: los tramos de 100, 200 y 500 MB ofrecen alternativas cuando el tamaño de 25 MB no basta y se puede asumir más espacio.
- Investigación en destilación y cuantización: la receta S018 y los scripts publicados permiten reproducir el ajuste fino con pérdidas ponderadas por token y término log-mel en otros estudiantes TTS.
- Evaluación comparativa de calidad TTS: los resultados de WER y las pruebas de escucha ciega documentadas sirven como referencia metodológica para medir inteligibilidad en modelos destilados.

## Benchmarks y rendimiento

Resultados publicados por el autor para la voz af_heart, con whisper.cpp ggml-medium.en transcribiendo cada render y WER calculado contra el texto de entrada (minúsculas, sin puntuación), mismos token ids y filas de estilo en todas las columnas, Core ML en Mac solo con CPU, cadena de 25 MB:

| Comprobación | Kokoro de referencia | Estudiante S017 | Estudiante S018 |
|---|---:|---:|---:|
| WER en conjunto reservado (751 palabras, texto de dominio público no usado en entrenamiento) | 2,93 % | 19,57 % | 3,86 % |
| WER A/B neutro (135 palabras, frases cotidianas) | 1,48 % | 20,00 % | 0,74 % |
| Distancia DTW log-mel frente a Kokoro fp32, 15 elementos (dB, menor es mejor) | n/a | 1,787 | 2,576 (peor) |

En la cadena de 50 MB (mismo estudiante con decodificador int4 S014 y generador mixed8): WER en reservado 2,93 % / 19,57 % / 3,86 % (referencia / S017 / S018) y WER A/B neutro 1,48 % / 22,22 % / 0,74 %; DTW 1,901 dB (S017) frente a 2,754 dB (S018, peor).

Velocidad y escucha del estudiante S018:

| Tramo | RTF mediano iPhone 12 (3 s / 7 s / 15 s / 30 s) | Puerta RTF | Escucha ciega |
|---|---:|---:|---|
| 25 MB | 0,062 / 0,073 / 0,092 / 0,103 | 0,30 | 12 empates de 12 pares, 0 preferencias por la referencia |
| 50 MB | 0,184 / 0,193 / 0,195 / 0,210 | 0,30 | 12 empates de 12 pares, 0 preferencias por la referencia |

La puerta de WER (dentro de 1 punto porcentual de la referencia en el mismo conjunto y voz, y ninguna palabra que la referencia pronuncie bien fallando en más de una frase) se cumple en ambos conjuntos: +0,93 puntos en reservado y -0,74 puntos en A/B neutro, sin fallos repetidos de palabras. La distancia DTW log-mel empeora respecto a S017 (+0,789 dB en 25 MB) y se registra sin ser puerta de calidad.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el objetivo es ejecución en el dispositivo. El tramo de 25 MB ocupa 24.267.610 bytes de modelos compilados y el estudiante 6.076.256 bytes.
- GPU recomendadas: no disponibles; las pruebas de velocidad se hicieron en iPhone 12 con Core ML.
- Cabe en hardware de consumo: sí, está diseñado para iPhone 12 y dispositivos Apple equivalentes; no se documentan requisitos para GPU de escritorio.
- Opciones de despliegue: Core ML en iOS/macOS mediante xcrun coremlcompiler; el repositorio de GitHub incluye el arnés de validación en Swift. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: RTF mediano en iPhone 12 de 0,062 a 0,103 en el tramo de 25 MB y de 0,184 a 0,210 en el de 50 MB para entradas de 3 a 30 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M Core ML size tiers (25 MB) | 82 M en base; estudiante sin recuento declarado | no aplica | WER 3,86 % en reservado, RTF 0,062-0,103 en iPhone 12 | apache-2.0 | Hugging Face y GitHub |
| hexgrad/Kokoro-82M (referencia) | 82 M | no aplica | WER 2,93 % en reservado (misma prueba) | apache-2.0 | Hugging Face |
| Estudiante S017 (versión anterior) | no disponible | no aplica | WER 19,57 % en reservado, DTW 1,787 dB | apache-2.0 | commit anterior en Hugging Face |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un sintetizador completo: requiere tokens de fonemas de Kokoro y las etapas Swift (redondeo de duraciones, alineamiento, DSP de origen, ISTFT inversa) del repositorio de GitHub.
- Solo admite inglés (en) y una única voz evaluada (af_heart); no se documenta equivalencia perceptual amplia con Kokoro.
- El estudio se limita a un dispositivo (iPhone 12) y a un oyente principal, con un segundo oyente solo en la prueba de cuatro longitudes del tramo de 25 MB.
- La distancia DTW log-mel del estudiante S018 es peor que la de S017 (2,576 dB frente a 1,787 dB en 25 MB), aunque la inteligibilidad medida por WER mejora.
- Riesgo de errores de pronunciación en sonidos poco frecuentes si se usan estudiantes distintos del S018; el S017 mostraba fallos en palabras comunes.
- No se publican datos de sesgos, alucinación ni comportamiento fuera del dominio evaluado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base hexgrad/Kokoro-82M y de los artefactos derivados.
- Los tramos de 100, 200 y 500 MB no usan el estudiante y no se detallan sus métricas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/qmohits/kokoro-82m-coreml-size-tiers
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio GitHub: https://github.com/qmohitsingh/kokoro-82m-coreml-size-tiers
- Versión anterior (commit): https://huggingface.co/qmohits/kokoro-82m-coreml-size-tiers/tree/e7ed75f144376a2d11377cb8af706c3c54b0b0f6
