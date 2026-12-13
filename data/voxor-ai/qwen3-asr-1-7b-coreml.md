# voxor-ai/qwen3-asr-1.7b-coreml

## Resumen

Qwen3-ASR 1.7B audio encoder, Core ML es una conversión del codificador de audio del modelo Qwen/Qwen3-ASR-1.7B de Alibaba Qwen a formato Core ML compilado (`AudioEncoder.mlmodelc`), publicada por el usuario voxor-ai. No se trata de un modelo de reconocimiento de voz completo, sino únicamente del componente encoder que transforma características log-mel en representaciones de audio (`audio_features`) que después consume el decodificador de texto del pipeline original. El paquete está pensado para ejecución en el ecosistema Apple (iOS 17 / macOS 14 o superior) con precisión fp16.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta el pipeline completo ni el decodificador. Es un artefacto de conversión de formato, no un modelo entrenado desde cero, y su utilidad depende de que el desarrollador reconstruya el resto del sistema ASR alrededor del encoder.

El modelo base, Qwen3-ASR-1.7B, es un sistema de reconocimiento automático del habla de la familia Qwen3; los detalles de arquitectura, datos de entrenamiento e idiomas del modelo base no están disponibles en la información proporcionada, por lo que se marcan como no disponibles en las secciones correspondientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de audio de Qwen3-ASR convertido a Core ML (mlmodelc), precisión fp16 |
| Parámetros totales | 1.7B en el modelo base (el encoder convertido es un subcomponente; desglose no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (entrada `mel` [1, 128, 3000]); contexto de texto no disponible |
| Tipos de cuantización | fp16 (modelo compilado); pesos del repo comprimidos con zstd (`.zst`) para ficheros > 1 MB |
| Idiomas soportados | No disponibles en la model card; la evaluación FLEURS cubre en, de, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`AudioEncoder.mlmodelc`), ficheros `.zst` |
| Entradas | `mel` [1, 128, 3000] float32; `length` [1] int32 |
| Salida | `audio_features` [1, 390, 2048] float32 |
| Requisito de plataforma | iOS 17 / macOS 14 o superior |
| Tamaño del repo | 1.1 GB |

## Arquitectura y entrenamiento

El artefacto publicado es una conversión de formato, no un entrenamiento nuevo. Se toma el codificador de audio del modelo Qwen/Qwen3-ASR-1.7B y se compila a Core ML en fp16 para su ejecución nativa en dispositivos Apple. La interfaz es explícita: recibe un tensor log-mel de 128 bandas y 3000 frames (equivalente a 30 segundos de audio) junto con un vector de longitudes, y devuelve 390 tokens de características de dimensión 2048. No hay información en la model card sobre la arquitectura interna del encoder (número de capas, tipo de atención, uso de convoluciones subsampling), ni sobre los datos de entrenamiento del modelo base, el número de tokens de audio vistos, ni si hubo etapas de RLHF o ajuste fino supervisado.

La innovación técnica documentada es la fidelidad de la conversión: la similitud coseno de la salida frente al encoder original en PyTorch fp32 es de 0.9993 de media y 0.9987 en el peor caso sobre una ventana de 250 frames. En la evaluación con FLEURS (4 idiomas, 240 clips: inglés, alemán, árabe e hindi), las transcripciones generadas con este encoder obtienen un 7.31 % de WER/CER frente al 7.27 % del encoder sin convertir en el mismo pipeline, una degradación de 0.04 puntos porcentuales. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Extracción de características de audio: convierte log-mel de 30 s en representaciones de 390×2048 para el decodificador de Qwen3-ASR.
- Reconocimiento automático del habla (indirecto): habilita el pipeline ASR completo solo si se combina con el decodificador correspondiente del modelo base.
- Procesamiento por lotes de clips de hasta 30 s mediante el tensor `length` para enmascarar frames válidos.
- Ejecución en dispositivo Apple con Core ML (iOS 17 / macOS 14 o superior).
- Idiomas: la model card solo aporta evidencias de evaluación en inglés, alemán, árabe e hindi; el conjunto completo de idiomas del modelo base no está disponible.
- Tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida o modo thinking: no disponibles (el artefacto es solo un encoder de audio).

## Casos de uso

- Transcripción local en apps iOS: integrar `AudioEncoder.mlmodelc` con el decodificador de Qwen3-ASR para dictado o notas de voz sin enviar audio a la nube, aprovechando la ejecución nativa de Core ML en iOS 17.
- Subtitulado de reuniones en macOS: procesar clips de hasta 30 s por ventana y encadenar ventanas para generar subtítulos en aplicaciones de escritorio, con la ventaja de que el encoder corre en el Neural Engine o la GPU del Mac.
- Preprocesado de audio en pipelines híbridos: usar el encoder en el dispositivo para generar `audio_features` y enviar solo esas representaciones (390×2048 floats) a un servidor con el decodificador, reduciendo el ancho de banda frente a transmitir audio crudo.
- Prototipado de ASR multilingüe: validar calidad en inglés, alemán, árabe e hindi con el WER/CER documentado (7.31 %) antes de comprometerse con el pipeline completo.
- Investigación en eficiencia en el borde: comparar latencia y consumo del encoder Core ML fp16 frente a la versión PyTorch fp32, usando la similitud coseno (0.9993) como criterio de aceptación numérica.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real de voz a texto en dispositivos Apple sin conexión, útil para personas con problemas de audición en entornos sin red.
- Evaluación de conversiones Core ML: servir como referencia de metodología (métricas de similitud coseno y WER/CER en FLEURS) para otros equipos que conviertan encoders de audio.

## Benchmarks y rendimiento

| Métrica | Este encoder (Core ML fp16) | Encoder original (PyTorch fp32) |
|---|---|---|
| Similitud coseno media vs. fp32 | 0.9993 | Referencia (1.0) |
| Similitud coseno mínima vs. fp32 | 0.9987 | Referencia (1.0) |
| WER/CER en FLEURS (4 idiomas, 240 clips) | 7.31 % | 7.27 % |

La evaluación FLEURS cubre inglés, alemán, árabe e hindi. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo está pensado para memoria unificada de dispositivos Apple. El repo ocupa 1.1 GB comprimido con zstd, por lo que el encoder fp16 descomprimido requiere del orden de 1-2 GB de memoria, aunque el dato exacto no está disponible.
- GPU recomendadas: no disponibles; el artefacto está diseñado para el Neural Engine y la GPU integrada de chips Apple (series A y M) bajo Core ML.
- Cabe en hardware de consumo: sí, en dispositivos Apple compatibles con iOS 17 / macOS 14 (iPhone, iPad y Mac con chip Apple Silicon o Intel compatible con Core ML).
- Opciones de despliegue: Core ML (`.mlmodelc`) mediante Core ML Tools, Xcode y las APIs de Vision/Speech según la integración; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voxor-ai/qwen3-asr-1.7b-coreml | Encoder ASR en Core ML | 1.7B (modelo base) | 30 s por ventana | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-ASR-1.7B | ASR completo (encoder + decodificador) | 1.7B | No disponible | No disponible en la información | Hugging Face (modelo base) |
| Whisper large-v3 (OpenAI) | ASR encoder-decoder | 1.55B | 30 s por ventana | MIT (según conocimiento general, no verificado aquí) | Hugging Face y múltiples runtimes |
| Whisper small (OpenAI) | ASR encoder-decoder | 244M | 30 s por ventana | MIT (según conocimiento general, no verificado aquí) | Hugging Face y múltiples runtimes |

La comparación con Whisper se ofrece solo como referencia de categoría; los datos de parámetros y ventana de audio de Whisper no provienen de la información proporcionada y deberían verificarse antes de usarse en producción. No hay datos de benchmarks comparativos entre este encoder y alternativas en la información disponible.

## Limitaciones y advertencias

- No es un modelo ASR completo: sin el decodificador de Qwen3-ASR, el encoder por sí solo no produce transcripciones.
- La model card no documenta los idiomas soportados por el modelo base; la única evidencia empírica es FLEURS en inglés, alemán, árabe e hindi.
- Ventana fija de 30 s: audios más largos requieren segmentación y concatenación manual, con riesgo de errores en las fronteras.
- Dependencia de plataforma: solo ejecutable en iOS 17 / macOS 14 o superior; no hay soporte documentado para Linux, Windows o Android.
- Los ficheros de más de 1 MB están comprimidos con zstd y deben descomprimirse antes de cargar el modelo; un paso omitido provoca fallos de carga.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un encoder, el riesgo se traslada al decodificador del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse el `NOTICE` incluido por posibles atribuciones adicionales.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado; la fecha de creación (2026-10-28) y actualización (2026-11-09) son recientes.
- No se documentan métricas de latencia, consumo energético ni throughput en dispositivos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voxor-ai/qwen3-asr-1.7b-coreml
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Core ML Tools (documentación de conversión): https://apple.github.io/coremltools/
- Dataset FLEURS (referencia de evaluación): https://huggingface.co/datasets/google/fleurs
