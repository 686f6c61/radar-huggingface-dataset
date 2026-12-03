# OrientLuna/OrTTS-Qwen3-LFM-0.6B

## Resumen

OrTTS-Qwen3-LFM-0.6B es un modelo de síntesis de voz (text-to-speech) desarrollado por OrientLuna que combina un generador congelado Qwen3-TTS-0.6B con un decodificador acústico ligero LiquidCodec (FSQ-iSTFT a 12,5 Hz) mediante un puente temporal feedforward compacto. El objetivo es la síntesis de voz en tiempo real en CPU de dispositivos de borde con solo 4 hilos de ejecución, sin necesidad de GPU. La versión actual es la v0.5.0.

El modelo emplea una estrategia de "costura entre medios" (cross-medium stitched): ambos componentes principales permanecen congelados y solo se entrena un puente que añade menos del 0,16 % de parámetros adicionales, con una mirada hacia delante (lookahead) de como máximo 1 trama (80 ms). Sobre esta base se aplican adaptación QAT de 4 bits al backbone, destilación del predictor de 3 capas y plegado geométrico de residuos en 4 rondas para acelerar la inferencia.

Es relevante porque demuestra que se puede obtener síntesis de voz bilingüe (inglés y chino) con clonación de voz y calidad aceptable (UTMOS 3,53–3,65) en hardware de consumo sin GPU, con aceleraciones de hasta 7,44× frente al modelo base Qwen y un RTF de 0,308 en un SoC Snapdragon 8 Gen 1 (SM8475). Se distribuye en formato GGUF con licencia dual Apache-2.0 y LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente temporal feedforward entre Qwen3-TTS-0.6B (talker/generador) y LiquidCodec (decodificador acústico FSQ-iSTFT a 12,5 Hz) |
| Parametros totales | 0,6B en el backbone Qwen3-TTS; el puente añade menos del 0,16 % adicional |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT de 4 bits en el backbone; decodificador LiquidCodec Q8; caché KV en F32 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache-2.0 y LFM Open License v1.0 (dual) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

OrTTS-Qwen3-LFM-0.6B es un modelo de síntesis de voz construido por composición de dos modelos congelados: un generador Qwen3-TTS-0.6B que produce representaciones lingüísticas y un decodificador acústico LiquidCodec basado en FSQ-iSTFT que opera a 12,5 Hz. La conexión entre ambos se realiza mediante un puente temporal feedforward compacto que consume menos del 0,16 % de parámetros adicionales y que solo necesita un lookahead máximo de 1 trama (80 ms), lo que lo hace apto para streaming.

El entrenamiento combina varias técnicas: adaptación QAT (quantization-aware training) de 4 bits sobre el backbone, destilación de un predictor de 3 capas y plegado geométrico de residuos en 4 rondas (variante G4) que comprime la predicción residual por trama de 15 pasos a 4 rondas geométricas sin aumentar parámetros. El modelo se publica en tres variantes (Balanced S15, Ultra-Fast G4 y High-Fidelity P5) que difieren en la estructura del predictor y el esquema de pasos. El puente se calibra con realineación de códigos. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Síntesis de voz (text-to-speech) bilingüe inglés-chino a 24 kHz.
- Clonación de voz mediante presets de hablante (4 presets bilingües por defecto) y cambio en caliente de hablante en tiempo de ejecución.
- Síntesis en streaming con baja latencia (TTFA de 272,8–387,7 ms según variante en CPU Linux AVX2 de 4 hilos).
- Ejecución en CPU de dispositivos de borde con solo 4 hilos (diseñado para edge-AI).
- Tres modos de calidad/velocidad: Balanced (S15), Ultra-Fast (G4) y High-Fidelity (P5).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones móviles sin conexión: el modelo está diseñado para ejecutarse en CPU ARM64 de Android con 4 hilos, por lo que puede integrarse en apps que lean texto en inglés o chino sin depender de la nube.
- Asistentes de voz embebidos en dispositivos IoT: su bajo consumo de parámetros adicionales (menos del 0,16 %) y su decodificador Q8 permiten desplegarlo en hardware con recursos limitados.
- Generación de audiolibros y contenido narrado: la variante High-Fidelity (P5) prioriza la riqueza acústica y la fidelidad de timbre (UTMOS hasta 3,68–3,69 en Blind-28), adecuada para contenido pregrabado de calidad.
- Sistemas de accesibilidad (lectores de pantalla): la variante Ultra-Fast (G4) con RTF 0,308 en SM8475 permite síntesis en tiempo real para usuarios con discapacidad visual.
- Localización de contenido bilingüe EN/ZH: los presets bilingües permiten generar voces en ambos idiomas desde la misma instalación, útil para productos con audiencias en inglés y chino.
- Prototipado de interfaces conversacionales: el SDK Rust y las librerías C/C++ precompiladas permiten integrar la síntesis en pipelines de desarrollo sin necesidad de infraestructura GPU.
- Demos y pruebas de concepto en escritorio: el DMG firmado para macOS Apple Silicon y las CLIs de escritorio facilitan la evaluación local antes de un despliegue en producción.

## Benchmarks y rendimiento

| Variante | UTMOS | ViSQOL | RTF (SM8475) | RTF (Linux AVX2 4T) | TTFA (Linux AVX2 4T) | Aceleración vs. Qwen-Base |
|---|---|---|---|---|---|---|
| Balanced (S15) | 3,59–3,65 | 3,57–3,64 | no disponible | 0,570 | 314,5 ms | 4,29× |
| Ultra-Fast (G4) | sin pérdida de timbre significativa (IC 95 % cruza cero) | no disponible | 0,308 | 0,346 | 272,8 ms | 7,44× |
| High-Fidelity (P5) | 3,53–3,61 (hasta 3,68–3,69 en Blind-28) | no disponible | no disponible | 0,806 | 387,7 ms | no disponible |

Las evaluaciones completas (44 textos sin exposición previa, intervalos de confianza bootstrap pareados al 95 % y desglose por SoC) se documentan en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecución en CPU. El tamaño del repositorio es de 2,4 GB y las variantes pesan entre 1,10 GB (P5) y 1,21 GB (S15 y G4).
- GPU recomendadas: no requiere GPU; el diseño objetivo es CPU de 4 hilos en dispositivos de borde.
- ¿Cabe en GPU de consumo? No aplica como requisito; está pensado para CPU. No se documenta soporte GPU en la información disponible.
- Opciones de despliegue: motor propietario `ortts-engine` (C++, distribuido como artefactos precompilados), SDK Rust 0.5.0, librerías C/C++ para Linux x86_64 (avx2/baseline) y Android ARM64 (auto/i8mm), APK Android ARM64, DMG macOS Apple Silicon, demo iOS UIKit.
- Latencia y throughput: RTF de 0,308–0,806 y TTFA de 272,8–387,7 ms en Linux AVX2 con 4 hilos; RTF 0,308 en Snapdragon 8 Gen 1 (SM8475) para la variante G4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| OrTTS-Qwen3-LFM-0.6B | 0,6B (+<0,16 % puente) | no disponible | en, zh | Apache-2.0 + LFM Open License v1.0 | GGUF | TTS en CPU de borde, clonación de voz |
| Kokoro | no disponible | no disponible | no disponible | no disponible | no disponible | TTS (comparado en la demo del autor) |
| Piper | no disponible | no disponible | no disponible | no disponible | no disponible | TTS ligero (comparado en la demo del autor) |
| PocketTTS | no disponible | no disponible | no disponible | no disponible | no disponible | TTS (comparado en la demo del autor) |

La información disponible solo menciona Kokoro, Piper, PocketTTS, Kitten y MOSS TTS como modelos comparados en la aplicación de demostración del autor, sin proporcionar sus especificaciones ni resultados de benchmarks comparativos. No se dispone de datos suficientes para una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documentan otros idiomas.
- La licencia es dual (Apache-2.0 y LFM Open License v1.0); es necesario revisar los términos de la LFM Open License v1.0 para uso comercial, ya que puede imponer restricciones adicionales.
- El motor principal `ortts-engine` es privado; solo se distribuyen artefactos precompilados, lo que limita la auditabilidad y la modificación del runtime.
- El modelo depende de dos componentes congelados (Qwen3-TTS y LiquidCodec); cualquier limitación de esos modelos subyacentes se hereda.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible, pero al ser un modelo de síntesis de voz, puede producir artefactos acústicos o pronunciaciones incorrectas en textos fuera de dominio.
- La clonación de voz conlleva riesgos de uso indebido (suplantación de identidad); no se documentan mecanismos de mitigación.
- No se especifican la longitud de contexto ni el número de tokens de entrenamiento, lo que dificulta evaluar su robustez en textos largos.
- Las cifras de rendimiento proceden de evaluaciones del propio autor; no hay validación independiente disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/OrTTS-Qwen3-LFM-0.6B
- ModelScope (mirror): https://modelscope.cn/models/OrientLuna/OrTTS-Qwen3-LFM-0.6B
- arXiv: https://arxiv.org/abs/2612.01594
- Repositorio de demos y runtimes: https://github.com/OrientLuna/OrTTS-demo
- Release v0.5.0: https://github.com/OrientLuna/OrTTS-demo/releases/tag/v0.5.0
- Informes técnicos y hoja de ruta: docs/TECHNICAL_REPORTS_ROADMAP.md (en el repositorio de Hugging Face)
- Benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
