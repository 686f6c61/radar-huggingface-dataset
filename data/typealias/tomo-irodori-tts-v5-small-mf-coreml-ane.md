# typealias/Tomo-Irodori-TTS-v5-Small-MF-CoreML-ANE

## Resumen

Tomo-Irodori-TTS-v5-Small-MF-CoreML-ANE es la conversión a Core ML del modelo de síntesis de voz Irodori-TTS v5 Small MeanFlow (Aratako/Irodori-TTS-v5-Small-MF), empaquetada por el usuario typealias como el bundle de voz en dispositivo de la aplicación Tomo. El objetivo es ejecutar la síntesis de voz japonesa íntegramente en la Apple Neural Engine (ANE) de los dispositivos Apple, sin depender de servidores externos ni de GPU dedicadas, lo que reduce la latencia y preserva la privacidad del audio del usuario.

El pipeline combina el modelo TTS base con el códec neuronal Semantic-DACVAE-Japanese-32dim (48 kHz) y un generador de marca de agua AudioSeal. La conversión aplica cuantización agresiva por componente: codificadores de texto, estilo y prefijo en 6 bits, la red DiT en W8A8/W8A16, y el decodificador DACVAE de dos etapas en FP16. El resultado se distribuye como modelos multifunción compilados (`.mlmodelc`) con cinco cubos de longitud para optimizar la ejecución en el hardware.

Es relevante porque demuestra un caso práctico de despliegue de TTS neuronal de alta calidad en hardware de consumo Apple mediante Core ML y ANE, un nicho poco cubierto por las herramientas habituales de inferencia (vLLM, llama.cpp) y con requisitos de integración muy distintos. La licencia MIT de todos los componentes facilita su reutilización, aunque las restricciones éticas del modelo original siguen aplicando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal: codificadores de texto/estilo/prefijo + red DiT (MeanFlow) + decodificador DACVAE de dos etapas; convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (codificadores texto/estilo/prefijo), W8A8/W8A16 (DiT), FP16 (decodificador DACVAE) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | Core ML compilado (`.mlmodelc`), modelos multifuncion con cinco cubos de longitud |
| Frecuencia de muestreo de audio | 48 kHz |
| Modelo base | Aratako/Irodori-TTS-v5-Small-MF |
| Codec de audio | Aratako/Semantic-DACVAE-Japanese-32dim |
| Marca de agua | AudioSeal (Meta, MIT) |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un sistema TTS de dos etapas. La primera etapa transforma texto y estilo en latentes acústicos mediante una red DiT (Diffusion Transformer) con formulación MeanFlow, junto con codificadores separados de texto, estilo y prefijo. La segunda etapa decodifica esos latentes a audio de 48 kHz con el códec neuronal Semantic-DACVAE-Japanese-32dim, que emplea una representación semántica de 32 dimensiones. La conversión a Core ML respeta esta división y aplica cuantizaciones distintas a cada bloque según su sensibilidad numérica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta ficha es el propio proceso de conversión: el uso de modelos multifunción con cinco cubos de longitud para adaptar la forma de entrada a la ANE, la cuantización mixta (6 bits en codificadores, W8A8/W8A16 en DiT, FP16 en decodificador) y la compilación a `.mlmodelc`. El bundle incluye `files.json` con tamaños y hashes SHA-256 de cada artefacto para verificación de integridad.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a 48 kHz.
- Control de estilo mediante codificador de estilo dedicado.
- Continuación de audio a partir de latentes generados en el dispositivo (el codificador DACVAE no se incluye; la continuación parte de latentes locales).
- Voces proporcionadas como embeddings de hablante (el codificador de hablante no se incluye en el bundle).
- Ejecución íntegra en la Apple Neural Engine, sin GPU dedicada ni servidor.
- Generación de marca de agua de audio mediante AudioSeal (`audioseal_generator.mlmodelc`).
- Modelos multifunción con cinco cubos de longitud para distintas duraciones de entrada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones iOS/macOS: el bundle se integra como `.mlmodelc` en una app y sintetiza texto japonés en el dispositivo, sin enviar datos a la nube, lo que es adecuado para lectores de artículos, accesibilidad o asistentes locales.
- Asistentes de voz offline: al ejecutarse en la ANE, permite respuestas habladas con baja latencia y sin conexión, útil en entornos con conectividad limitada o requisitos de privacidad estrictos.
- Audiolibros y contenido narrado en japonés: el control de estilo y la frecuencia de 48 kHz permiten generar narraciones de calidad con variaciones de entonación, procesables por lotes en un Mac con Apple Silicon.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan un TTS japonés local para pruebas de UX pueden desplegar el bundle sin infraestructura de servidores.
- Trazabilidad de contenido sintético: el generador AudioSeal incluido permite insertar marcas de agua en el audio generado, útil en flujos de moderación y verificación de autenticidad.
- Aplicaciones de accesibilidad: conversión de texto a voz para usuarios con discapacidad visual en dispositivos Apple, con la ventaja de que el procesamiento es local y la latencia no depende de la red.
- Integración en apps de aprendizaje de idiomas: síntesis de frases japonesas con control de estilo para practicar pronunciación y entonación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en la Apple Neural Engine, no en GPU con memoria dedicada.
- Hardware objetivo: dispositivos Apple con Neural Engine (iPhone, iPad y Mac con Apple Silicon). No se especifican los modelos mínimos compatibles.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el formato `.mlmodelc` está pensado para el stack Core ML de Apple.
- Despliegue: Core ML / ANE exclusivamente. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio: 1,2 GB, lo que condiciona el espacio de almacenamiento en el dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Ejecución |
|---|---|---|---|---|---|
| Tomo-Irodori-TTS-v5-Small-MF-CoreML-ANE | TTS (MeanFlow + DACVAE) | ja | Core ML (`.mlmodelc`) | MIT | Apple Neural Engine |
| Aratako/Irodori-TTS-v5-Small-MF | TTS (modelo base) | ja | no disponible | MIT (según modelo base) | no disponible |
| Aratako/Semantic-DACVAE-Japanese-32dim | Códec de audio | ja | no disponible | MIT | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta japonés; no hay evidencia de capacidades multilingües.
- El bundle no incluye el codificador de hablante ni el codificador DACVAE: las voces deben aportarse como embeddings y la continuación parte de latentes generados en el dispositivo, lo que limita ciertos flujos de uso.
- Dependencia total del ecosistema Apple: no es desplegable en Linux, Windows ni en GPUs NVIDIA/AMD.
- Riesgo de alucinación y artefactos de audio inherente a los modelos TTS; no se documentan métricas de calidad (MOS, WER) en la información disponible.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse presumiblemente con datos en japonés puede reflejar sesgos de hablantes y estilos de ese corpus.
- Restricciones éticas del modelo original: prohibición de suplantación de identidad y de generar desinformación; estas condiciones se heredan aunque la licencia sea MIT.
- La licencia MIT permite uso comercial, pero debe respetarse la atribución de los componentes (Irodori-TTS, Semantic-DACVAE, ModernBERT-ja-310m y AudioSeal).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- No se especifican los requisitos mínimos de hardware (modelo de iPhone, iPad o Mac) para un rendimiento aceptable.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/Tomo-Irodori-TTS-v5-Small-MF-CoreML-ANE
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Códec de audio: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- AudioSeal (Meta): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
