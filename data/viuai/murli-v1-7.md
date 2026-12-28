# ViuAI/Murli-V1.7

## Resumen

Murli TTS V1.7 Pro es un modelo de síntesis de voz (text-to-speech) en hindi, multihablante y de 24 kHz, desarrollado por ViuAI y entrenado desde cero sobre el corpus propio ViuAI/Murli-Hindi-Corpus (140,18 horas de audio, 396 hablantes y 80.000 pasos de entrenamiento). Con 134,42 millones de parámetros, resuelve la generación de voz natural en hindi a partir de texto en devanagari mediante una cadena completa de normalización de texto, conversión grafema-fonema (G2P) a IPA y síntesis neuronal.

El modelo destaca por su arquitectura híbrida: un codificador de texto RoPE de 8 capas acoplado a un predictor de duración, tono (Log-F0) y energía condicionado por hablante mediante FiLM, un módulo de alineación monótona exacta (MAS) y un decoder DiT de 14 capas con bloques ConvNeXt-V2 que genera mel-espectrogramas mediante flow matching con transporte óptimo condicional (OT-CFM). La salida se convierte a audio con el vocoder `charactr/vocos-mel-24khz`.

Su relevancia actual radica en que cubre un hueco poco atendido: TTS hindi de calidad con soporte multihablante amplio (396 voces), manejo explícito de fenómenos fonéticos del hindi (asunción de schwa, nasalización por varga, nuqta y conjuntos consonánticos) y normalización automática de símbolos, monedas y abreviaturas devanagari. Se publica con licencia Apache 2.0 y pesos en PyTorch (archivo `best.pt`), con exportación ONNX mencionada en las etiquetas del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de texto RoPE (8 capas, d=512, 8 cabezas, QK-Norm, SwiGLU=2048) + MAS exacto + predictores de duración/Log-F0/energía con Speaker-FiLM + decoder DiT híbrido ConvNeXt-V2 + RoPE (14 capas, d=640, 10 cabezas, AdaLN-Zero, SwiGLU=1792) con OT-CFM |
| Parámetros totales | 134,42 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en PyTorch; etiqueta ONNX en el repositorio) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`); etiqueta ONNX en metadatos del repositorio; vocoder `charactr/vocos-mel-24khz` |

## Arquitectura y entrenamiento

El modelo se entrena desde cero sobre el dataset ViuAI/Murli-Hindi-Corpus, con 140,18 horas de audio y 396 hablantes, durante 80.000 pasos. La entrada de texto pasa por un tokenizador IPA unificado de vocabulario 128 que aplica asimilación nasal contextual por varga, eliminación de schwa, soporte de nuqta y conjuntos consonánticos, y expansión automática de símbolos (`%`, `₹`, `Rs.`, `INR`, `रु.`, `$`, `°C`/`°F`, `AM`/`PM`, unidades como `km`, `kg`, `cm`, `mm`, `ml`, `gm`) y abreviaturas devanagari (`डॉ.`, `प्रो.`, `पं.`, `स्व.`).

El codificador de texto alimenta un módulo de alineación monótona exacta (MAS) junto con un mel previo (`prior_mel`) y predictores de duración, Log-F0 y energía condicionados por el hablante mediante FiLM. El decoder DiT de 14 capas combina bloques ConvNeXt-V2 con atención RoPE y normalización AdaLN-Zero, y sintetiza el mel-espectrograma mediante flow matching con transporte óptimo condicional (OT-CFM). La inferencia incluye división por frases (`।`), nivelación de sonoridad RMS entre fragmentos, pausas respiratorias a nivel de cláusula, CFG seguro respecto al hablante y el vocoder `charactr/vocos-mel-24khz`. Los pesos recomendados son los EMA (por defecto; no pasar `--raw`).

## Capacidades

- Síntesis de voz en hindi a 24 kHz a partir de texto en devanagari.
- Multihablante: 396 voces (IDs 0–395), con voces destacadas como `syspin_male_01` (41,06 h), `syspin_female_01` (31,38 h), `rasa_male_01` (8,46 h), `rasa_female_01` (6,34 h), `indictts_female_01` (4,12 h) e `indictts_male_01` (3,57 h).
- Estilos de habla: `neutral` en todas las voces destacadas; `story`, `happy` y `sad` en las voces `rasa` (IDs 0 y 7).
- Control de velocidad (`--speed`), pasos de muestreo (`--steps`), guía sin clasificador (`--cfg`), temperatura y sway.
- Normalización automática de texto: monedas, porcentajes, unidades, horas y abreviaturas devanagari.
- G2P/IPA con asimilación nasal contextual por varga, eliminación de schwa y soporte de nuqta y conjuntos consonánticos.
- Segmentación por frases con nivelación de sonoridad y pausas respiratorias.
- No se documentan tool calling, capacidades de agente, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración en hindi: el modelo ofrece estilos `story`, `happy` y `sad` en las voces `rasa`, además de segmentación por frases con pausas respiratorias, lo que permite narrar textos largos con prosodia consistente entre fragmentos.
- Atención al cliente telefónica en hindi: con 396 voces disponibles se pueden asignar identidades de voz distintas por marca o departamento, y la nivelación RMS entre fragmentos evita saltos de volumen en respuestas generadas dinámicamente.
- Generación de anuncios y avisos institucionales: la normalización automática de `₹`, `Rs.`, `INR`, porcentajes y unidades permite leer precios, descuentos y medidas sin preprocesado manual del texto.
- Accesibilidad y lectura de contenidos: conversión de artículos, mensajes o documentos en devanagari a voz para usuarios con discapacidad visual, con control de velocidad (`--speed`) para ajustar la cadencia.
- Doblaje y locución para vídeo corto: el control de temperatura, CFG y pasos permite ajustar la expresividad y la fidelidad de la síntesis según el material, y el estilo `happy` o `sad` cubre tonos emocionales básicos.
- Educación y aprendizaje de hindi: la salida en IPA subyacente y la pronunciación controlada (schwa, nasalización, nuqta) facilitan materiales de práctica de pronunciación con múltiples voces de referencia.
- Sistemas de megafonía y notificaciones: integración en pipelines que reciben texto dinámico y generan avisos de audio en hindi con una voz fija por despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 134,42 M de parámetros, los pesos en FP32 ocupan aproximadamente 0,54 GB y en FP16 aproximadamente 0,27 GB, a lo que se suma el vocoder `charactr/vocos-mel-24khz`.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 2 GB de VRAM debería ser suficiente en FP16.
- GPU de consumo: cabe en GPU consumer (por ejemplo, GTX 1650, RTX 3050 o superiores) según el tamaño del modelo; el autor no publica requisitos verificados.
- Opciones de despliegue: inferencia vía el paquete `murli` con `python -m murli.infer` y dependencias `vocos==0.1.0`, `soundfile`, `huggingface_hub`, `num2words==0.5.14`, `cmudict==1.0.32` y `torch`. El repositorio incluye la etiqueta ONNX, aunque no se documenta el procedimiento de exportación.
- Latencia y throughput: no disponibles. La configuración recomendada usa 48 pasos de muestreo con CFG 1,5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murli TTS V1.7 Pro | 134,42 M | No disponible | Hindi | Apache 2.0 | Hugging Face (ViuAI/Murli-V1.7) |
| Alternativas TTS hindi multihablante | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta hindi; no se documenta cobertura multilingüe.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.
- No se han publicado benchmarks objetivos (MOS, inteligibilidad, WER) que permitan evaluar la calidad frente a alternativas.
- Los estilos emocionales (`story`, `happy`, `sad`) solo están disponibles en las voces `rasa` (IDs 0 y 7); el resto de voces destacadas solo soportan `neutral`.
- El vocabulario IPA está limitado a 128 tokens y orientado al hindi, lo que puede degradar la pronunciación de préstamos de otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo debe usarse con atribución y manteniendo el aviso de licencia.
- Riesgo de alucinación prosódica o pronunciaciones incorrectas en texto fuera de dominio (siglas no cubiertas, nombres propios extranjeros, números complejos).
- Requiere el vocoder externo `charactr/vocos-mel-24khz` y dependencias fijadas por versión; cambios de versión en `vocos` o `huggingface_hub` pueden romper la inferencia.
- Los pesos recomendados son los EMA; usar `--raw` puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViuAI/Murli-V1.7
- Dataset de entrenamiento: https://huggingface.co/datasets/ViuAI/Murli-Hindi-Corpus
- Vocoder: https://huggingface.co/charactr/vocos-mel-24khz
