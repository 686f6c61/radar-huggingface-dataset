# NeuralCodecs/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX es una exportación a formato ONNX del modelo de síntesis de voz Qwen3-TTS de 0,6 mil millones de parámetros desarrollado por Qwen (Alibaba). La exportación la mantiene el usuario NeuralCodecs y está pensada para ejecutarse con ONNX Runtime, lo que permite integrar el modelo en aplicaciones .NET/C# y en entornos donde no se dispone de PyTorch. El modelo original resuelve el problema de la generación de voz natural a partir de texto con voces predefinidas (CustomVoice), sin necesidad de clonación por referencia de audio.

La relevancia de esta ficha radica en que ofrece tres variantes de cuantización y precisión (fp16 para CUDA, fp32 para CPU e int8 para CPU) con grafos separados para el talker, el predictor de códigos y las capas de embedding, además de un códec de audio independiente alojado en otro repositorio. El modelo trabaja a una tasa de 12 Hz sobre tokens de códec y genera audio mono a 24 kHz.

El modelo cubre doce idiomas (incluidos chino, inglés, español, francés, alemán, italiano, portugués, japonés, coreano y ruso, además de dos dialectos chinos) y nueve hablantes integrados. Su licencia Apache 2.0 facilita el uso comercial, aunque el ecosistema de referencia (la librería NeuralCodecs) está orientado principalmente a C#.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (talker) con GroupQueryAttention y predictor de códigos residual; códec de audio neuronal separado |
| Parametros totales | 0,6 mil millones (aproximado, según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | limitada por `max_position_embeddings` de `talker_config` (valor concreto no disponible) |
| Tipos de cuantizacion | fp16 (CUDA), fp32 (CPU), int8 mediante `MatMulNBits` en el talker (CPU) |
| Idiomas soportados | chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés, ruso, dialecto de Pekín, dialecto de Sichuan |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `talker.onnx`, `code_predictor.onnx`, `text_embed.onnx`, `codec_embed.onnx`, `residual_embed.onnx`); códec en repositorio ONNX aparte |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas típico de los TTS neuronales modernos: un "talker" autorregresivo que predice tokens de códec a 12 Hz y un códec neuronal que reconstruye la forma de onda a 24 kHz. El talker es un transformer con atención de consultas agrupadas (GroupQueryAttention) y caché KV por capa; sus entradas son embeddings de texto y de códec, y produce logits sobre un vocabulario de 3072 tokens. El predictor de códigos genera los 15 códigos residuales de cada trama a partir del estado oculto del talker, con muestreo configurable (temperatura, top-k, top-p y números aleatorios por fila).

La exportación a ONNX separa prefill y decode en un único grafo con caché KV en búferes fijos, lo que permite reutilizar grafos CUDA capturados. La variante `cuda_fp16` mantiene en fp32 las capas cuyas activaciones se acercan al máximo representable en fp16; la variante `cpu_int8` cuantiza a 8 bits las matrices del talker mientras deja el predictor de códigos en fp32. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO en la model card proporcionada.

## Capacidades

- Síntesis de voz a partir de texto con nueve voces integradas: `serena`, `vivian`, `uncle_fu`, `ryan`, `aiden`, `ono_anna`, `sohee`, `eric`, `dylan`, `dylan`.
- Generación de audio mono a 24 kHz con tokens de códec a 12 Hz.
- Soporte multilingüe en doce idiomas y variantes dialectales del chino.
- Muestreo configurable por fila (temperatura, top-k, top-p, semilla uniforme) en el predictor de códigos.
- Ejecución en lote con hasta 64 filas (`max_batch` = 64), con prompts de distinta longitud mediante prefill individual y decode conjunto.
- Ejecución en CPU (fp32 o int8) y en GPU CUDA (fp16 con CUDA 13 y cuDNN 9).
- Integración con ONNX Runtime 1.32.0 y con la librería NeuralCodecs 0.5.0 para C#.
- No se documentan capacidades de clonación de voz por referencia de audio (el modelo es CustomVoice con hablantes fijos), tool calling ni razonamiento multi-paso.

## Casos de uso

- **Locución automatizada de artículos y documentación**: el modelo puede convertir texto largo en audio con una voz consistente (`serena`, `ryan`, etc.) para podcasts o audiolibros, aprovechando la caché KV para mantener coherencia entre tramas.
- **Atención al cliente con respuestas habladas**: integrado en un backend .NET, permite generar respuestas de voz en español o inglés para asistentes telefónicos, con la ventaja de que la variante `cpu_int8` reduce el coste de infraestructura en servidores sin GPU.
- **Accesibilidad web y aplicaciones de lectura**: la exportación ONNX permite incrustar el TTS en aplicaciones de escritorio C# (WPF, MAUI) que lean contenido en pantalla sin depender de servicios en la nube.
- **Generación de voces para videojuegos y prototipos**: los nueve hablantes integrados y el muestreo configurable permiten asignar voces distintas a personajes sin entrenar modelos adicionales, con latencia controlable en GPU.
- **Doblaje y localización de contenido corto**: con soporte para doce idiomas, se puede generar una primera versión de voz para vídeos o tutoriales antes de recurrir a un actor de doblaje, usando la variante `cuda_fp16` para mayor fidelidad.
- **Sistemas de anuncios y notificaciones por voz**: en entornos industriales o de domótica, el modelo puede sintetizar mensajes dinámicos en CPU con la variante int8, manteniendo un consumo de memoria moderado.
- **Investigación en TTS y evaluación de exportaciones ONNX**: los scripts de verificación (`batch_verify.py`) y las métricas de coincidencia con PyTorch permiten usar el modelo como referencia para estudiar el impacto de la cuantización en la calidad de voz.

## Benchmarks y rendimiento

La model card incluye métricas de verificación frente a generación codiciosa en PyTorch fp32, no benchmarks estándar de TTS (MOS, WER sobre corpus públicos). Se reproducen a continuación los valores mínimos reportados:

| Variante | Primer código del talker | Coseno de logits del talker | Códigos codiciosos del predictor | Códigos muestreados del predictor |
|---|---|---|---|---|
| `cuda_fp16` | 99,83 % | 1,00000 | 97,93 % | 98,36 % |
| `cpu_fp32` | 100 % | 1,00000 | 100 % | 100 % |
| `cpu_int8` | 99,5 % | 0,99902 | 100 % | 100 % |

Además, el autor indica que la voz generada por todas las variantes se transcribe con una tasa de error de palabra inferior al 15 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo TTS y no de un modelo de lenguaje general.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; con 0,6 mil millones de parámetros, la variante `cuda_fp16` requiere del orden de 1,2 GB solo para pesos, más la caché KV (8 cabezas × 128 dimensiones × longitud de contexto × capas) y los búferes de activaciones.
- **GPU recomendadas**: cualquier GPU NVIDIA compatible con CUDA 13 y cuDNN 9; se espera que funcione en RTX 4090, A100 y H100, aunque no se documentan pruebas concretas.
- **Consumer GPU**: sí, previsiblemente cabe en GPUs de consumo con 4 GB o más de VRAM en fp16; la variante `cpu_int8` está pensada para ejecución sin GPU.
- **Opciones de despliegue**: ONNX Runtime 1.32.0 (CPU y CUDA), librería NeuralCodecs 0.5.0 para C#, y captura de grafos CUDA para pasos de decode.
- **Latencia y throughput**: no disponibles; el autor no publica cifras de latencia ni de RTF (real-time factor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX | 0,6 B | no disponible | 12 | Apache 2.0 | ONNX |
| Qwen3-TTS-12Hz-0.6B-CustomVoice (original) | 0,6 B | no disponible | 12 | Apache 2.0 | safetensors (PyTorch) |
| Otros TTS open source de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (por ejemplo, otros TTS open source de 0,5 a 1 B parámetros) no está disponible en la información proporcionada. La diferencia principal frente al modelo original es el formato de pesos y el runtime: la versión ONNX prescinde de PyTorch y añade variantes cuantizadas para CPU.

## Limitaciones y advertencias

- **Voces fijas**: el modelo es CustomVoice; no permite clonar voces arbitrarias a partir de audio de referencia, solo usar los nueve hablantes integrados.
- **Riesgo de alucinación y artefactos**: como todo TTS neuronal, puede producir pronunciaciones incorrectas, omisiones o artefactos acústicos en textos largos o con caracteres poco frecuentes; el autor reporta un WER inferior al 15 %, lo que implica margen de error.
- **Pérdida de fidelidad en cuantización**: en `cpu_int8` el primer código del talker difiere del original cuando los dos logits más altos están próximos, lo que puede afectar a la prosodia.
- **Dependencia de la caché KV**: el contexto máximo está limitado por `max_position_embeddings` de `talker_config`, cuyo valor no se detalla; textos muy largos requieren troceado.
- **Requisitos de entorno**: `cuda_fp16` exige CUDA 13 y cuDNN 9, y ONNX Runtime 1.32.0; versiones distintas pueden no ser compatibles.
- **Ecosistema orientado a C#**: la librería de referencia es NeuralCodecs para .NET; el uso desde Python u otros lenguajes requiere cargar los grafos ONNX manualmente.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del códec en sus repositorios respectivos.
- **Sesgos**: no se documentan sesgos específicos de género, acento o idioma en la información disponible; al ser un modelo entrenado con datos no especificados, pueden aparecer sesgos en la representación de voces y dialectos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralCodecs/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Códec ONNX: https://huggingface.co/NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX
- Librería NeuralCodecs (GitHub): https://github.com/DillionLowry/NeuralCodecs
