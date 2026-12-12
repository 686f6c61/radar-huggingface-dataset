# NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX

## Resumen

Qwen3-TTS-12Hz-Codec-ONNX es la exportacion a formato ONNX del tokenizador de voz Qwen/Qwen3-TTS-Tokenizer-12Hz, desarrollado originalmente por el equipo Qwen y exportado por el usuario NeuralCodecs. No se trata de un modelo de sintesis de voz completo, sino del componente codec (encoder y decoder de audio) que convierte formas de onda en tokens discretos y viceversa, y que resulta imprescindible para ejecutar los modelos TTS de la familia Qwen3-TTS-12Hz en ONNX Runtime.

El repositorio contiene dos grafos ONNX: `vocoder.onnx`, que decodifica codigos de audio en forma de onda a 24 kHz mono, y `codec_encoder.onnx`, que realiza la operacion inversa. El codec opera a una tasa de 12,5 Hz (1920 muestras por frame) con 16 codebooks de 2048 entradas cada uno, lo que produce una representacion discreta muy compacta del audio.

Su relevancia practica radica en que permite desplegar la cadena TTS completa de Qwen3 sin depender de PyTorch, facilitando la inferencia en entornos de produccion basados en ONNX Runtime, tanto en CPU como en CUDA. El repo pesa aproximadamente 0,7 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal de audio exportado a ONNX (encoder y decoder/vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de frames de 1 a 8000 por inferencia) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible (el codec es agnostico al idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 20, fp32) |

## Arquitectura y entrenamiento

El modelo es un codec de audio neural compuesto por dos grafos exportados con PyTorch desde el paquete `qwen-tts`. El encoder recibe audio float32 de un solo canal a 24 kHz, estructurado en un numero entero de frames de 1920 muestras, y produce codigos int64 con forma [B, frames, 16]. El decoder (vocoder) realiza la operacion inversa: parte de codigos int64 [B, frames, 16] y genera una forma de onda float32 mono a 24 kHz. La tasa de frames es de 12,5 Hz, con 16 codebooks de 2048 entradas.

Ambos grafos usan opset 20, pesos fp32 y admiten batch entre 1 y 64 y entre 1 y 8000 frames. Los scripts de exportacion (`export_decoder.py`, `export_encoder.py` y sus verificadores) comparan cada grafo con el tokenizador original en PyTorch y solo conservan la exportacion si todos los casos pasan: las muestras decodificadas quedan dentro de 0,001 respecto a PyTorch y los codigos codificados coinciden exactamente. Se valido con ONNX Runtime 1.32.0. No se dispone de informacion sobre el dataset de entrenamiento original del tokenizador.

## Capacidades

- Codificacion de audio: convierte formas de onda de 24 kHz mono en codigos discretos int64 con 16 codebooks.
- Decodificacion de audio: reconstruye la forma de onda a partir de los codigos con fidelidad verificada frente a PyTorch (diferencia inferior a 0,001).
- Ejecucion en ONNX Runtime: soporta CPU y CUDA, con batches de 1 a 64 y secuencias de 1 a 8000 frames.
- Integracion con la familia TTS: es el componente codec compartido por todos los repositorios `Qwen3-TTS-12Hz-*-ONNX` del mismo namespace.
- Compatibilidad con la libreria NeuralCodecs: `OnnxModels.CreateQwen3TtsAsync` descarga este repositorio junto con el modelo TTS correspondiente.
- No realiza sintesis de voz por si mismo: requiere un modelo TTS que genere los codigos de audio.

## Casos de uso

- Despliegue de TTS en produccion sin PyTorch: al estar en ONNX Runtime, se puede integrar en servicios backend en C#, C++ o Python sin arrastrar dependencias de PyTorch, reduciendo el tamano de la imagen de contenedor.
- Sintesis de voz en CPU para servicios de atencion al cliente: el codec en fp32 y con soporte de CPU permite generar audio en servidores sin GPU, aunque con mayor latencia que en CUDA.
- Generacion de audiolibros y contenido narrado por lotes: el soporte de batch hasta 64 y de hasta 8000 frames por inferencia permite procesar varios fragmentos de audio en una sola pasada.
- Clonacion de voz y TTS personalizado: como componente del pipeline Qwen3-TTS, se usa para reconstruir la forma de onda final a partir de los codigos generados por el modelo de lenguaje TTS.
- Preprocesamiento de datasets de voz: el encoder permite convertir corpus de audio a codigos discretos para entrenamiento o evaluacion de modelos TTS.
- Integracion en aplicaciones .NET: la libreria NeuralCodecs esta orientada a este ecosistema, por lo que el codec encaja en aplicaciones de escritorio o servicios corporativos en C#.
- Validacion y comparacion de codecs: al ser un export fiel y verificado, sirve como referencia para medir la calidad de reconstruccion de otros codecs de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la fidelidad del export: las muestras decodificadas quedan dentro de 0,001 respecto a PyTorch y los codigos codificados coinciden exactamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo completo ocupa 0,7 GB en fp32, por lo que la huella en memoria es modesta en comparacion con modelos de lenguaje.
- GPU recomendadas: cualquier GPU compatible con CUDA y ONNX Runtime; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, dado el tamano reducido del codec, aunque no se detallan requisitos minimos.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA) y la libreria NeuralCodecs; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se puede senalar que el modelo base es Qwen/Qwen3-TTS-Tokenizer-12Hz, del que este repositorio es una exportacion ONNX equivalente en comportamiento.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen3-TTS-12Hz-Codec-ONNX | no disponible | frames 1-8000 | Apache 2.0 | ONNX |
| Qwen3-TTS-Tokenizer-12Hz | no disponible | no disponible | Apache 2.0 | PyTorch |
| Alternativas de codec de audio | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo TTS autonomo: solo codifica y decodifica audio; necesita un modelo Qwen3-TTS que genere los codigos.
- Dependencia de estructura de entrada: el encoder exige un numero entero de frames de 1920 muestras a 24 kHz y audio mono.
- Pesos en fp32: no se ofrecen variantes cuantizadas, lo que limita la optimizacion de memoria y velocidad.
- Limites de inferencia: batch maximo de 64 y frames maximos de 8000 por pasada.
- Idiomas: la model card no declara idiomas soportados, aunque el codec es independiente del idioma.
- Sin benchmarks publicados: no hay datos de calidad perceptual (MOS) ni de latencia que permitan evaluar el rendimiento en produccion.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en la comunidad ni de mantenimiento continuo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-TTS-Tokenizer-12Hz.
- Fecha de creacion futura (2026-12-12) en los metadatos: conviene tratar los datos de actividad con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Libreria NeuralCodecs: https://github.com/DillionLowry/NeuralCodecs
- Scripts de exportacion y verificacion: https://github.com/DillionLowry/OnnxTools/tree/main/Qwen3
