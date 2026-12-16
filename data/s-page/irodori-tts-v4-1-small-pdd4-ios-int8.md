# s-page/Irodori-TTS-v4.1-Small-PDD4-iOS-int8

## Resumen

Irodori-TTS v4.1 Small PDD4 iOS int8 es una conversión cuantizada a int8 del modelo de síntesis de voz japonés Irodori-TTS v4.1 Small PDD4, publicado originalmente por DeNA. La conversión ha sido realizada de forma independiente por el usuario s-page y está orientada a la inferencia en dispositivo (on-device) en iOS, mediante ONNX Runtime y Core ML. El modelo toma texto en japonés junto con una descripción de voz y sintetiza audio a 48 kHz en formato mono.

El pipeline combina cuatro grafos ONNX convertidos a int8 dinámico (QInt8, por canal) —`text_encoder.onnx`, `duration.onnx`, `context_kv.onnx` y `dit_step.onnx`— con un decodificador `decoder.mlpackage` en Core ML FP32 que requiere iOS 17 o superior. No incluye el codificador de audio de referencia ni el codificador de hablante, por lo que la voz se controla únicamente mediante descripción textual.

Su relevancia radica en que permite ejecutar un modelo de TTS japonés de calidad razonable completamente en un dispositivo Apple, sin depender de servicios en la nube, con un repositorio de 0,8 GB y licencia mixta MIT-Apache 2.0. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y su uso está sujeto a advertencias explícitas sobre clonación de voz y deepfakes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo DiT con decodificador DAC-VAE; el repositorio contiene grafos ONNX y un paquete Core ML) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el texto se procesa con el tokenizador de ModernBERT-ja; no se especifica ventana máxima) |
| Tipos de cuantizacion | int8 dinámico (QInt8, por canal) en los cuatro grafos ONNX; decodificador Core ML en FP32 |
| Idiomas soportados | Japonés (ja) |
| Licencia | Mixta MIT-Apache 2.0 (`mit-apache-2.0-mixed`), con avisos de terceros en `THIRD_PARTY_NOTICES.md` |
| Formato de pesos | ONNX (int8) y Core ML (`decoder.mlpackage`, FP32) |
| Tamano del repositorio | 0,8 GB |
| Frecuencia de muestreo de salida | 48 kHz, mono |
| Requisito de sistema | iOS 17 o superior para el decodificador Core ML |
| Modelo base | dena-ai/Irodori-TTS-v4.1-Small-PDD-4step |

## Arquitectura y entrenamiento

El modelo base es Irodori-TTS v4.1 Small PDD4, un sistema de texto a voz de DeNA que combina un codificador de texto (ModernBERT-ja), un predictor de duración y un modelo de difusión tipo DiT (Diffusion Transformer) que opera sobre latentes de 32 dimensiones, seguido de un decodificador DAC-VAE destilado (Semantic-DACVAE-Japanese-32dim-Distilled-Decoder, w768-48k). El proceso de inferencia descrito en la model card sigue cinco pasos: tokenización separada de texto y descripción de voz, codificación y predicción de duración (con frames acotados entre 13 y 750), cálculo único de K/V por capa, cinco pasos de integración del DiT con tiempos 1, cos(π/8), cos(π/4), cos(3π/8) y 0, y decodificación final a waveform mediante Core ML con solapamiento de 8 frames por extremo.

La conversión a int8 dinámico se realizó con ONNX Runtime 1.23.2, cuantizando por canal los cuatro grafos ONNX. El decodificador se mantiene en FP32 en Core ML para preservar la calidad de la waveform. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla si el modelo base emplea decodificación especulativa u otras optimizaciones de inferencia. El repositorio incluye un `manifest.json` con las versiones de origen, tamaños y hashes SHA-256 de cada archivo.

## Capacidades

- Síntesis de voz en japonés a partir de texto y una descripción textual de la voz.
- Control de la voz únicamente mediante descripción textual (no se incluye codificador de hablante ni de audio de referencia).
- Generación de audio a 48 kHz en mono.
- Ejecución completamente en dispositivo (on-device) en iOS mediante ONNX Runtime y Core ML.
- No se indica soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se indica soporte multilingüe más allá del japonés.
- No se indica modo de pensamiento, visión ni audio de entrada.

## Casos de uso

- Lectura de texto en aplicaciones iOS: integración del pipeline ONNX + Core ML en una app nativa para convertir artículos, noticias o correos en audio sin conexión, aprovechando el tamaño reducido del repositorio (0,8 GB) y la ejecución local.
- Asistentes de voz accesibles: generación de respuestas habladas en japonés para usuarios con discapacidad visual, con control de la voz mediante descripción textual para adaptar el timbre.
- Audiolibros y contenido narrado: síntesis por lotes de capítulos en japonés en un Mac o servidor con Core ML, usando la descripción de voz para mantener un estilo consistente entre fragmentos.
- Sistemas de navegación o avisos en vehículo: avisos cortos en japonés generados localmente en un dispositivo Apple, sin latencia de red ni envío de texto a la nube.
- Prototipado de interfaces conversacionales: pruebas de UX con voces sintéticas en japonés en entornos de desarrollo iOS, dado que el modelo no requiere GPU dedicada ni servicios externos.
- Aplicaciones de aprendizaje de idiomas: reproducción de frases en japonés con una voz controlada por descripción, útil para ejercicios de escucha y pronunciación.
- Evaluación de pipelines de TTS en dispositivo: referencia para medir latencia y consumo en iOS 17+ antes de adoptar el modelo base completo de DeNA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,8 GB y los grafos ONNX están en int8, por lo que la huella en memoria debería ser inferior a 1 GB, aunque no se confirma.
- GPU recomendadas: no aplica GPU de escritorio; el decodificador requiere Core ML en iOS 17 o superior (Apple Silicon o iPhone/iPad compatibles).
- Compatibilidad con GPU de consumo: no está orientado a GPU NVIDIA; la ejecución es en dispositivo Apple.
- Opciones de despliegue: ONNX Runtime 1.23.2 para los cuatro grafos ONNX y Core ML para `decoder.mlpackage`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Irodori-TTS v4.1 Small PDD4 iOS int8 (este) | No disponible | No disponible | Japonés | MIT-Apache 2.0 mixta | ONNX int8 + Core ML | Hugging Face, 0 descargas |
| dena-ai/Irodori-TTS-v4.1-Small-PDD-4step (base) | No disponible | No disponible | Japonés | No disponible en la información | No disponible | Hugging Face (modelo base) |
| dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder | No disponible | No disponible | Japonés | No disponible en la información | No disponible | Hugging Face (decodificador) |

No se dispone de datos de benchmarks ni de otros modelos comparables de TTS japonés on-device en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no hay indicios de soporte multilingüe.
- No incluye codificador de audio de referencia ni codificador de hablante, por lo que no se puede clonar una voz a partir de un audio; la voz se controla únicamente por descripción textual.
- La model card advierte explícitamente contra la clonación de voz sin consentimiento, la suplantación de identidad y la generación de deepfakes o desinformación.
- El modelo no incluye funcionalidad de marca de agua (watermarking), lo que dificulta distinguir audio sintético de real.
- Existe riesgo de que una voz generada a partir de descripción textual se parezca accidentalmente a una persona real.
- La licencia es mixta MIT-Apache 2.0 y requiere revisar `THIRD_PARTY_NOTICES.md` y las licencias incluidas antes de uso comercial.
- No hay relación de afiliación ni aprobación por parte de DeNA ni de los autores originales; la conversión es independiente.
- El decodificador Core ML requiere iOS 17 o superior, lo que limita la compatibilidad con dispositivos más antiguos.
- No se han publicado benchmarks, latencias ni métricas de calidad; el rendimiento real no está verificado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- Riesgo de alucinación o errores de pronunciación en texto japonés complejo no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/s-page/Irodori-TTS-v4.1-Small-PDD4-iOS-int8
- Modelo base: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-4step
- Decodificador destilado: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Avisos de terceros y licencias: https://huggingface.co/s-page/Irodori-TTS-v4.1-Small-PDD4-iOS-int8/blob/main/THIRD_PARTY_NOTICES.md
