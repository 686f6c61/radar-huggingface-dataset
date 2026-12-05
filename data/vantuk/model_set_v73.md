# Vantuk/model_set_v73

## Resumen

Vantuk/model_set_v73 es un conjunto de modelos empaquetados para ejecución local en dispositivos móviles con System-on-Chip Qualcomm Snapdragon 8 Gen 2 (SM8550), orientado específicamente a su unidad de procesamiento neuronal Hexagon HTP v73. No se trata de un único modelo generativo, sino de un pipeline completo de voz a voz (speech-to-speech) que encadena identificación de idioma hablado, reconocimiento automático del habla, traducción automática y síntesis de voz, distribuyendo cada etapa entre la NPU, la CPU y el motor de inferencia llama.cpp.

El componente generativo principal es un modelo de traducción de 1.601.173.504 parámetros (aproximadamente 1,8 mil millones), identificado en la model card como "Hy-MT2-1.8B-Q4_0-enviko32k", cuantizado a Q4_0 y con una ventana de contexto declarada de 32.000 tokens. El resto del conjunto lo forman modelos acústicos y de voz de menor tamaño: un clasificador de idioma basado en ECAPA, variantes INT8 de Gipformer (vietnamita) y SenseVoice (inglés y coreano) para ASR, y modelos Piper para TTS en coreano, vietnamita e inglés.

La relevancia de este paquete es su enfoque en despliegue totalmente en dispositivo: usa el SDK QNN 2.51.0 para las etapas aceleradas por NPU, Sherpa-ONNX para el reconocimiento en CPU y llama.cpp con optimizaciones KleidiAI (+dotprod+i8mm) para la traducción. Está publicado con licencia Apache 2.0 y un repositorio de 2,0 GB que contiene 388 ficheros. El interés práctico está en escenarios de traducción de voz sin conectividad y con requisitos de privacidad, aunque la documentación pública es escasa y muy específica del hardware objetivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de voz a voz; el componente generativo es un transformer decoder-only para traducción (Hy-MT2-1.8B), combinado con ECAPA (LID), Gipformer y SenseVoice (ASR) y Piper (TTS) |
| Parámetros totales | 1.601.173.504 (componente de traducción; el conjunto completo incluye varios modelos adicionales de menor tamaño) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.000 tokens (según el nombre del fichero de traducción: `enviko32k`) |
| Tipos de cuantización | Q4_0 (traducción, GGUF); INT8 (ASR Gipformer y SenseVoice); modelos QNN compilados para HTP v73 (LID, readiness y decodificadores TTS) |
| Idiomas soportados | Inglés, coreano y vietnamita (ASR, traducción y TTS); identificación de idioma hablado adicional vía ECAPA-LID |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, ONNX, artefactos QNN (HTP v73) y datos de Piper/eSpeak-NG |

## Arquitectura y entrenamiento

El conjunto no documenta un proceso de entrenamiento propio: es un empaquetado de modelos preexistentes adaptados y compilados para el hardware objetivo. La etapa de traducción emplea un transformer decoder-only de 1,8 mil millones de parámetros cuantizado a Q4_0 en formato GGUF, ejecutado sobre llama.cpp con kernels KleidiAI optimizados para las extensiones ARM `+dotprod` e `+i8mm`. Las etapas de reconocimiento usan arquitecturas acústicas específicas: ECAPA para identificación de idioma (ejecutada en NPU), Gipformer para vietnamita y SenseVoice para inglés y coreano, ambas en INT8 sobre Sherpa-ONNX en CPU.

La innovación técnica principal es la orquestación heterogénea: las etapas 1 y 3 (identificación de idioma y comprobación de "source readiness") y los decodificadores de los modelos Piper se ejecutan en la NPU Hexagon HTP v73 mediante QNN SDK 2.51.0 (con `soc_model = 43`, `htp_arch = 73`), mientras que los codificadores y flujos de TTS híbridos usan CPU con fallback. El pipeline incluye además un ASR en streaming para coreano y datos de eSpeak-NG para conversión grafema-fonema en inglés y vietnamita. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Traducción automática de texto entre inglés, coreano y vietnamita con contexto de hasta 32.000 tokens.
- Reconocimiento automático del habla en vietnamita (Gipformer INT8), inglés y coreano (SenseVoice INT8), con modo streaming para coreano.
- Identificación de idioma hablado mediante ECAPA-LID ejecutada en NPU.
- Síntesis de voz en coreano (piper-ko-kss), vietnamita (piper-vi-vais1000) e inglés (piper-en-lessac), con decodificadores acelerados por NPU y fallback a CPU.
- Conversión grafema-fonema para inglés y vietnamita mediante eSpeak-NG.
- Evaluación de "source readiness" como etapa intermedia del pipeline, ejecutada en NPU.
- Ejecución completamente en dispositivo, sin dependencia de servicios en la nube.
- Integración declarada con llama.cpp, Sherpa-ONNX y el runtime QNN de Qualcomm.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni visión.

## Casos de uso

- Traducción de voz presencial sin conectividad: el pipeline completo permite a un usuario hablar en inglés, coreano o vietnamita y recibir la traducción hablada en otro de esos idiomas, todo en el propio teléfono, lo que resulta adecuado para viajes o entornos sin red.
- Interpretación en atención al ciudadano: en oficinas públicas o sanitarias con población migrante, el conjunto puede mediar conversaciones multi-turno entre hablantes de coreano, vietnamita e inglés sin enviar audio a servidores externos, cumpliendo requisitos de privacidad.
- Subtitulado y transcripción local: las etapas ASR de Sherpa-ONNX permiten generar transcripciones en dispositivo para reuniones o notas de voz, con identificación automática del idioma de entrada mediante ECAPA-LID.
- Asistentes de voz embebidos en aplicaciones Android: al estar compilado para Snapdragon 8 Gen 2 con QNN, el conjunto puede integrarse en apps nativas que necesiten dictado, lectura en voz alta o traducción puntual sin consumir datos móviles.
- Traducción de documentos y textos largos: el componente de traducción con 32.000 tokens de contexto permite procesar artículos, informes o hilos de conversación completos en una sola pasada, manteniendo coherencia terminológica.
- Accesibilidad: la combinación de ASR y TTS posibilita interfaces habladas para personas con discapacidad visual o motriz en los tres idiomas cubiertos, con latencia baja al ejecutarse localmente.
- Evaluación y prototipado en investigación: el paquete sirve como referencia reproducible de un pipeline speech-to-speech heterogéneo (NPU + CPU) para estudiar reparto de cargas y latencias en dispositivos móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo declarado: Qualcomm Snapdragon 8 Gen 2 (SM8550) con NPU Hexagon HTP v73 y QNN SDK 2.51.0.
- El componente de traducción (1,8 mil millones de parámetros en Q4_0) ocupa aproximadamente 1 GB en disco; el repositorio completo son 2,0 GB en 388 ficheros.
- En GPU de escritorio, la etapa de traducción cabría en tarjetas con 6-8 GB de VRAM en Q4_0 (por ejemplo, RTX 3060, RTX 4060 o superiores), aunque las etapas QNN no son portables fuera de hardware Qualcomm.
- Las etapas ASR INT8 y TTS Piper son ligeras y pueden ejecutarse en CPU ARM o x86 sin GPU.
- Opciones de despliegue: llama.cpp (traducción), Sherpa-ONNX (ASR), runtime QNN de Qualcomm (etapas NPU) y Piper para TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vantuk/model_set_v73 | 1,8 B (traducción) + modelos auxiliares | 32.000 tokens | Pipeline speech-to-speech en dispositivo para Snapdragon 8 Gen 2 | Apache 2.0 | Hugging Face |
| SeamlessM4T (Meta) | 2,3 B | no disponible | Speech-to-speech multilingüe en servidor | CC-BY-NC 4.0 | Hugging Face |
| Whisper + NLLB (combinación) | 1,5 B + 600 M | 448 tokens (Whisper) | ASR y traducción de texto separadas | MIT / CC-BY-NC | Hugging Face |
| Qwen2-Audio | 7 B | no disponible | Comprensión de audio y voz | Apache 2.0 | Hugging Face |

La comparación es aproximada: Vantuk/model_set_v73 se distingue por su acoplamiento al hardware Qualcomm y por cubrir solo tres idiomas, mientras que las alternativas son genéricas y no están optimizadas para NPU móvil.

## Limitaciones y advertencias

- Cobertura idiomática muy restringida: solo inglés, coreano y vietnamita; no hay soporte documentado de castellano.
- Dependencia fuerte de hardware Qualcomm: las etapas QNN requieren Snapdragon 8 Gen 2 (HTP v73) y QNN SDK 2.51.0; en otros dispositivos solo funcionarían las etapas CPU.
- Documentación escasa: la model card no detalla datos de entrenamiento, evaluación ni procedencia exacta del modelo de traducción "Hy-MT2-1.8B".
- Riesgo de alucinación en la traducción inherente a un modelo de 1,8 mil millones de parámetros, especialmente en contextos largos o dominios técnicos.
- La cuantización Q4_0 puede degradar la calidad de traducción frente a precisión completa.
- No se documentan sesgos conocidos ni evaluaciones de robustez; el uso en producción requeriría validación propia.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias de los componentes de terceros empaquetados (Piper, eSpeak-NG, SenseVoice, Gipformer) antes de un despliegue comercial.
- Sin datos publicados de latencia, throughput ni benchmarks de calidad; no es posible estimar su rendimiento real sin pruebas en el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vantuk/model_set_v73
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
