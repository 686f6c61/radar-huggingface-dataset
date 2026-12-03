# vadimsuhanov/gigaam-v4-rnnt-coreml

## Resumen

GigaAM v4 RNN-T Core ML es una conversión no oficial del modelo de reconocimiento automático del habla GigaAM v4 (desarrollado por ai-sage) al formato Core ML de Apple. El artefacto publicado por el usuario vadimsuhanov empaqueta el encoder y las cabezas de decodificación en un `.mlpackage` ejecutable en Apple Silicon (macOS 26+), con el objetivo de permitir inferencia ASR local en dispositivos Apple sin depender de frameworks de Python.

El modelo original es un sistema ASR end-to-end basado en RNN-T (transducer) con encoder compartido y dos cabezas independientes (e2e y raw), pensado principalmente para ruso e inglés. La conversión mantiene los pesos en Float32 sin cuantización y expone un contrato de entrada/salida fijo: features log-mel de 64 bins, ventanas de hasta 30 segundos y decodificación greedy RNNT.

Su relevancia actual radica en la posibilidad de desplegar ASR de calidad en aplicaciones macOS nativas (transcripción local, dictado, subtitulado) sin subir audio a la nube, aunque el pipeline de streaming completo no está incluido en este export y la verificación se limita a una comparación numérica con el checkpoint PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con encoder compartido y cabezas e2e/raw; predictor LSTM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 30 segundos por ventana (750 frames codificados) |
| Tipos de cuantizacion | Float32 sin cuantizacion (ML Programs) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | Core ML `.mlpackage` (Float32 ML Programs) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura RNN-T clásica: un encoder que transforma features log-mel (64 bins, mono 16 kHz, FFT/window 320, hop 160, mel HTK sin normalización, `center=false`) en representaciones de 768 dimensiones (salida `[1,750,768]` para 30 segundos), un predictor LSTM con estado oculto y de celda de 320 dimensiones, y un joiner que combina frame codificado y predicción para producir logits sobre un vocabulario SentencePiece de 1024 tokens más un token blank (índice 1024). La decodificación es greedy RNNT con un máximo de 10 símbolos por frame.

La conversión incluye dos cabezas independientes (e2e y raw), siendo la raw opcional y desactivable. Los parámetros exactos de frontend (ventanas y filterbank) se transfieren desde el checkpoint original a ficheros JSON (`frontend.json` y `vad_frontend.json`). El export se realizó con coremltools 9.0 y PyTorch 2.10.0. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) end-to-end en ruso e inglés.
- Transcripción de audio mono a 16 kHz con ventanas de hasta 30 segundos.
- Decodificación greedy RNNT con vocabulario SentencePiece de 1024 tokens.
- Dos cabezas independientes (e2e y raw) que pueden ejecutarse por separado.
- Detección de actividad de voz (VAD) mediante frontend específico (`vad_frontend.json`).
- Generación de marcas temporales a nivel de palabra basadas en la emisión de tokens (no son forced alignment).
- Ejecución local en Apple Silicon mediante Core ML, con posibilidad de usar ANE (aunque no garantizada para todas las operaciones).

## Casos de uso

- Dictado local en aplicaciones macOS: integración del `.mlpackage` en una app nativa que captura audio del micrófono, aplica el frontend log-mel y ejecuta el encoder y decodificador en el dispositivo, sin enviar audio a servidores externos.
- Transcripción de reuniones y notas de voz: procesamiento por ventanas de hasta 30 segundos con solapamiento gestionado por la aplicación, adecuado para audio en ruso o inglés en entornos de oficina.
- Subtitulado offline de vídeo: generación de transcripciones con marcas temporales por palabra (aunque no sean forced alignment) para sincronizar subtítulos en herramientas de edición en macOS.
- Asistentes de voz en aplicaciones de escritorio: uso del detector VAD incluido para activar la transcripción solo cuando hay habla, reduciendo consumo y latencia en primer plano.
- Herramientas de accesibilidad: conversión de voz a texto en tiempo real para usuarios con dificultades auditivas o motoras, aprovechando la ejecución local y la privacidad del procesamiento en dispositivo.
- Investigación en ASR sobre Apple Silicon: banco de pruebas para evaluar el rendimiento de modelos RNN-T convertidos a Core ML, comparando latencia y uso de ANE/GPU/CPU en distintos chips de la familia M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el artefacto pasó una verificación numérica frente al checkpoint PyTorch fijado (agregados en `conversion.json`), pero no se aportan métricas de WER/CER ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en memoria unificada de Apple Silicon. El repositorio ocupa 1.0 GB, lo que da una idea del tamaño de los pesos en Float32.
- GPU recomendadas: chips Apple Silicon (familia M1/M2/M3/M4) con macOS 26 o superior. No se especifican modelos concretos ni requisitos mínimos de memoria unificada.
- Cabe en consumer GPU: sí, en equipos Apple Silicon; no está pensado para GPUs NVIDIA/AMD.
- Opciones de despliegue: Core ML (`.mlpackage`) integrado en aplicaciones macOS; el autor indica que la app compila el paquete y ejecuta frontend, decodificación y ensamblado de la línea temporal por su cuenta. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles. El autor advierte que `computeUnits=.all` no garantiza que todas las operaciones se ejecuten en la ANE.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM v4 RNN-T Core ML (este) | RNN-T transducer | ru, en | 30 s por ventana | MIT | Core ML |
| ai-sage/GigaAM-v4 (original) | RNN-T transducer | ru, en | no disponible | no disponible | PyTorch (checkpoint) |
| Whisper (variantes) | Transformer encoder-decoder | multilingüe | 30 s por ventana | MIT (variantes) | PyTorch, GGUF, Core ML (conversiones de terceros) |
| wav2vec 2.0 / HuBERT | Transformer CTC/SSL | multilingüe (según checkpoint) | variable | varía según checkpoint | PyTorch |

No se dispone de datos de rendimiento comparativo (WER/CER) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Conversión no oficial: no está mantenida por ai-sage, sino por un tercero (vadimsuhanov); posibles divergencias con el modelo original no están cubiertas por el autor original.
- Solo admite ruso e inglés; no se garantiza calidad en otros idiomas.
- Ventana máxima de 30 segundos por inferencia; la gestión de audio más largo debe implementarse en la aplicación.
- El pipeline de streaming completo no está incluido en este export.
- Las marcas temporales por palabra se basan en la emisión de tokens y no constituyen forced alignment; pueden ser imprecisas.
- La verificación numérica frente al checkpoint no demuestra superioridad de calidad acústica frente a otros sistemas ASR.
- Requiere macOS 26+ y Apple Silicon; no es portable a otras plataformas.
- `computeUnits=.all` no garantiza el uso de la ANE para todas las operaciones, lo que puede afectar a la latencia esperada.
- Licencia MIT, lo que permite uso comercial, pero se recomienda revisar el texto completo en el fichero LICENSE del repositorio.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vadimsuhanov/gigaam-v4-rnnt-coreml
- Modelo base original: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio de código GigaAM (referenciado en la model card, commit `e9bbf2e773eedd217c6f0d3b89b9728c41332b7d`): no se proporciona URL directa en la información disponible.
