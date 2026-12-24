# tonythethompson/Qwen3-ASR-0.6B-ONNX

## Resumen

Qwen3-ASR-0.6B-ONNX es un paquete de conversión a ONNX del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B de Qwen (Alibaba). Lo publica el usuario tonythethompson como espejo de empaquetado, con el objetivo de facilitar la ejecución de un modelo ASR multimodal (audio a texto) mediante ONNX Runtime, sin depender del stack nativo de PyTorch.

El paquete distribuye un encoder convolucional con atención por ventanas que convierte log-mel spectrogramas en características de audio, junto con un decoder de arquitectura Qwen3 (28 capas, GQA, SwiGLU, MRoPE) dividido en dos grafos: `decoder_init` (prefill) y `decoder_step` (paso autorregresivo). Se ofrece en dos precisiones: FP32 completa y una variante int4 con cuantización MatMulNBits INT4 RTN (accuracy_level=4) en los decoders, manteniendo el encoder en FP32.

Es relevante para desarrolladores que quieran desplegar ASR multilingüe en entornos donde ONNX Runtime esté disponible (Windows, Linux, móviles, edge) con un único binario y control explícito del pipeline, aunque el propio autor advierte de que no se publican benchmarks de paridad independientes y que conviene validar en el execution provider objetivo antes de llevar a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder conv+attention por ventanas (mel a features) + decoder Qwen3 (28 capas, GQA, SwiGLU, MRoPE) en formato split init/step |
| Parametros totales | 0,6B (según nombre del modelo base Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (encoder y decoders) e INT4 RTN MatMulNBits con accuracy_level=4 para los decoders |
| Idiomas soportados | Multilingüe (sin lista detallada en la información disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder/decoders `.onnx`), pesos externos `.data`, `embed_tokens.bin` (float16, [151936, 1024]), tokenizer HF |

## Arquitectura y entrenamiento

El modelo consta de un encoder que transforma log-mel spectrogramas (16 kHz, 128 bins, n_fft=400, hop_length=160, ventana Hann, escala mel Slaney, 0-8 kHz, idéntico a Whisper) en características de audio mediante Conv2D y atención por ventanas. El decoder sigue la arquitectura Qwen3 con 28 capas, atención con GQA, activación SwiGLU y MRoPE, y se reparte en dos grafos ONNX distintos para separar prefill y decodificación.

`decoder_init` acepta `input_ids` e integra la tabla de embeddings en el grafo, gestionando internamente el scatter de las características de audio. `decoder_step` acepta `input_embeds` precalculados, manteniendo fuera del grafo la tabla de embeddings, que el consumidor carga una sola vez desde `embed_tokens.bin` (float16). La inferencia es greedy decoding hasta EOS. En cuanto a datos de entrenamiento, número de tokens, composición del dataset o técnicas de alineación (RLHF/DPO), la información disponible no los detalla: este repositorio es un espejo de empaquetado, no la ficha del modelo original.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio de 16 kHz a texto.
- Arquitectura multimodal audio-texto con prompt de chat (tokens `audio_start`, `audio_pad`, `audio_end`).
- Multilingüe (la model card indica `multilingual`, sin listado concreto de idiomas en los datos disponibles).
- Decodificación autorregresiva greedy con KV cache reutilizable entre pasos.
- Doble precisión: FP32 para máxima fidelidad y INT4 para menor huella en memoria.
- Compatible con el formato de log-mel de Whisper (WhisperFeatureExtractor), lo que facilita interoperabilidad de preprocesadores.
- No se documentan tool calling, function calling, capacidades de agente ni modos de razonamiento especiales en la información disponible.

## Casos de uso

- Transcripción de audio en entornos edge sin PyTorch: ONNX Runtime está disponible en Windows, Linux, Android y otros; el empaquetado permite ejecutar ASR en dispositivos con stack ONNX sin dependencias de framework de deep learning.
- Subtitulado y transcripción offline de contenidos pregrabados: el pipeline (mel → encoder → decoder greedy) se scriptea fácilmente y se integra en batch jobs que convierten horas de audio a texto en un servidor modesto.
- Integración en aplicaciones web o de escritorio que ya usan ONNX Runtime para otros modelos: se comparte runtime y se evita añadir una segunda pila de inferencia al producto.
- Prototipado de pipelines de voz a texto con control total del preprocesado: al ser pesos abiertos en formato ONNX, se puede inspeccionar y ajustar el preprocesado (mel) y la decodificación (greedy, KV cache) paso a paso.
- Evaluación comparativa de precisión FP32 frente a INT4 en un execution provider concreto: el repo ofrece ambas versiones para validar trade-offs de precisión y latencia antes de fijar la versión de producción.
- Investigación y docencia: un modelo ASR de 0,6B con grafos ONNX separados por fase (init/step) es útil para estudiar cómo funciona la decodificación autorregresiva de modelos audio-texto y para experimentar con cuantización INT4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que este espejo de empaquetado no publica benchmarks de paridad independientes y recomienda validar sobre el execution provider objetivo antes de usarlo en producción.

## Requisitos de hardware

- El tamaño del repositorio es de 9,2 GB, pero corresponde a artefactos ONNX y pesos externos; la huella real en memoria depende de la variante elegida.
- Variante INT4: los decoders se cargan en int4 (MatMulNBits), con `embed_tokens.bin` en float16; es la ruta recomendada para hardware con poca VRAM o RAM.
- Variante FP32: mayor precisión y mayor huella; conviene para GPUs con holgura o para validación de calidad.
- GPU recomendadas: no hay datos específicos en la información disponible; al tratarse de un modelo de 0,6B con encoder convolucional, cabe en GPUs consumer de gama media y alta (tipo RTX 3060/4060 o superiores) con la variante INT4; GPUs de datacenter (A100, H100) no son necesarias para un modelo de este tamaño.
- Cabe en consumer GPU con la variante INT4; para FP32 se recomienda al menos 8 GB de VRAM como referencia orientativa (no dato confirmado en la model card).
- Opciones de despliegue: ONNX Runtime (principal, indicado por `library_name: onnxruntime`), con distintos execution providers según plataforma; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete ONNX.
- Latencia y throughput estimados: no disponibles; el autor recomienda medirlos en el execution provider destino.

## Comparativa con modelos similares

No se han encontrado comparativas explícitas en la información disponible. Como referencia, el modelo base es Qwen/Qwen3-ASR-0.6B (licencia Apache 2.0, disponible en Hugging Face) y este repositorio es su conversión a ONNX con cuantización INT4 opcional. Otros modelos ASR de tamaño similar (por ejemplo, variantes de Whisper small o distilados) no se han documentado en los datos proporcionados, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- El repositorio es un espejo de empaquetado, no el modelo original: la responsabilidad de calidad recae en el modelo base Qwen3-ASR-0.6B.
- No se publican benchmarks de paridad; la precisión real de la versión INT4 frente a FP32 no está cuantificada en la información disponible.
- Es necesario validar sobre el execution provider concreto (CPU, CUDA, DirectML, etc.) antes de usar en producción, tal como advierte el autor.
- El decoder en modo `decoder_step` requiere gestionar manualmente la tabla de embeddings (`embed_tokens.bin`) y el lookup por token; errores en este paso degradan la calidad o rompen la generación.
- El decoder usa greedy decoding en el ejemplo documentado; no se describen estrategias de muestreo ni beam search.
- Licencia Apache 2.0: permite uso comercial, pero se debe mantener el aviso de licencia y atribución; el repositorio no añade términos nuevos.
- No hay información sobre sesgos, riesgo de alucinación en transcripción, ni idiomas concretos soportados con calidad: conviene evaluar con muestras reales del dominio objetivo.
- El tamaño del repo (9,2 GB) puede ser un problema en despliegues con ancho de banda o almacenamiento limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tonythethompson/Qwen3-ASR-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Herramienta de exportación: https://github.com/andrewleech/qwen3-asr-onnx
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
