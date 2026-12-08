# saostad/buzzasr-english-onnx

## Resumen

BuzzASR English ONNX es una exportación a formato ONNX con cuantización INT8 del modelo BuzzASR/english, un ajuste fino completo de OpenAI Whisper-large-v3 para inglés desarrollado por Lemn Lab con EleutherAI. El modelo original está pensado para reconocimiento automático del habla (ASR) en inglés y sustituye el tokenizador nativo de Whisper por uno propio, lo que lo hace incompatible con whisper.cpp y obliga a usar ONNX Runtime para su ejecución.

Esta exportación, publicada por el usuario saostad, empaqueta el modelo en dos grafos ONNX (encoder y decoder) con pesos cuantizados dinámicamente a INT8 mediante operaciones MatMul y Gather, junto con los filtros mel, el tokenizador BPE y un fichero de configuración específico para la herramienta Dictate. El objetivo es ofrecer una vía de despliegue ligera y portable para transcripción de voz en inglés, integrada en el flujo de descarga de Dictate mediante el comando `dictate download --buzz-english`.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue más que de un modelo con entrenamiento propio: no aporta mejoras de calidad sobre BuzzASR/english, sino una conversión de formato y precisión orientada a inferencia en entornos con recursos limitados. El modelo conserva la arquitectura encoder-decoder de Whisper-large-v3, con 1.550 millones de parámetros aproximadamente, ventana de contexto de audio de 30 segundos y vocabulario de 53.474 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-large-v3), exportado a ONNX Runtime |
| Parametros totales | Aproximadamente 1.550 millones (heredados de Whisper-large-v3; no confirmado en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (mel [1, 128, 3000]); contexto de texto limitado por la cache de self-attention |
| Tipos de cuantizacion | INT8 dinamica (MatMul y Gather) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder_int8.onnx + .data, decoder_int8.onnx + .data), mel_filters.npy, tokenizer.json, dictate.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper-large-v3: un transformer encoder-decoder con atención multi-cabeza, front-end de log-mel spectrogram de 128 bandas y 3.000 frames (30 segundos), y 32 capas de decoder con dimensión oculta de 1.280. El encoder produce las claves y valores de cross-attention (`cross_k`, `cross_v` con forma [32, 1, 1500, 1280]) que el decoder consume junto con la cache de self-attention (`self_k`, `self_v`). La salida del decoder es un vector de logits de 53.474 posiciones, correspondiente al tokenizador BPE propio de BuzzASR.

El modelo original BuzzASR/english es un ajuste fino completo de Whisper-large-v3 realizado por Lemn Lab con EleutherAI, documentado en el paper arXiv:2609.09554. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica principal de esta exportación es la sustitución del tokenizador de Whisper, que rompe la compatibilidad con whisper.cpp y motiva el uso de ONNX Runtime, junto con la cuantización dinámica INT8 que reduce el peso del modelo sin requerir un proceso de calibración estático.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio de hasta 30 segundos por ventana.
- Transcripción de voz con decodificación greedy, reproducible palabra por palabra frente a las transcripciones fp32 de transformers en los clips verificados por el autor.
- Tokenizador BPE byte-level propio, con vocabulario de 53.474 tokens.
- Integración con la herramienta Dictate mediante el comando `dictate download --buzz-english`.
- Detección de voz integrada en el flujo de Dictate: solo se decodifica una ventana cuando el detector de voz detecta habla.
- Soporte de ejecución en ONNX Runtime con pesos INT8, orientado a despliegue en CPU y entornos sin GPU dedicada.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo procesa ventanas de 30 segundos con detección de voz previa, lo que permite segmentar audio largo en fragmentos y transcribirlos secuencialmente con ONNX Runtime.
- Dictado por voz en aplicaciones de escritorio: la integración con Dictate mediante `dictate download --buzz-english` permite añadir transcripción local en inglés a editores de texto o herramientas de productividad sin depender de servicios en la nube.
- Subtitulado automático de vídeos en inglés: la ventana de 30 segundos encaja con la segmentación habitual de subtítulos, y la cuantización INT8 reduce los requisitos de memoria para procesar lotes de vídeos en servidores modestos.
- Procesamiento por lotes en CPU: al ser un export ONNX INT8, puede ejecutarse en entornos sin GPU, lo que resulta adecuado para pipelines de transcripción masiva en servidores de bajo coste.
- Asistentes de voz embebidos: la exportación ONNX permite integrar el modelo en aplicaciones nativas o contenedores ligeros donde no es viable desplegar PyTorch completo.
- Investigación en ASR: sirve como referencia para comparar el impacto de la cuantización dinámica INT8 frente a fp32 en la calidad de transcripción de un ajuste fino de Whisper-large-v3.
- Verificación de compatibilidad de tokenizadores: útil para estudiar el comportamiento de modelos Whisper con tokenizador sustituido y su portabilidad entre runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que la decodificación greedy con los grafos INT8 reprodujo las transcripciones fp32 de transformers palabra por palabra en los clips comprobados por el autor, sin aportar métricas agregadas como WER, MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de una exportación INT8 de un modelo de aproximadamente 1.550 millones de parámetros, se estima en torno a 1,5-2 GB para los pesos cuantizados, más memoria para activaciones y caches de atención.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, podría ejecutarse en GPU consumer como RTX 3060, RTX 4060 o superiores, así como en A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (requisito, dado que whisper.cpp no es compatible por el cambio de tokenizador); integración con Dictate; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuzzASR English ONNX (este) | ~1.550 M | 30 s | ONNX INT8 | MIT | Hugging Face |
| BuzzASR/english | ~1.550 M | 30 s | Pesos originales (no especificado) | MIT | Hugging Face |
| OpenAI Whisper-large-v3 | ~1.550 M | 30 s | safetensors, GGUF (via whisper.cpp) | MIT | Hugging Face, OpenAI |
| Whisper-large-v3-turbo | ~809 M | 30 s | safetensors, GGUF | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamaño, ya que no se dispone de datos de rendimiento comparativo. La diferencia principal de esta exportación frente a Whisper-large-v3 es el tokenizador propio de BuzzASR y el formato ONNX INT8, que sacrifica compatibilidad con whisper.cpp a cambio de portabilidad en ONNX Runtime.

## Limitaciones y advertencias

- Solo soporta inglés; no se debe emplear para otros idiomas.
- Como otros ajustes finos de Whisper, inventa texto ante silencio o ruido; Dictate mitiga esto decodificando solo cuando el detector de voz detecta habla, pero el modelo por sí solo no incorpora esa protección.
- La cuantización INT8 puede degradar la calidad en casos límite; el autor solo verificó coincidencia palabra por palabra en los clips comprobados, no en un conjunto amplio.
- Incompatible con whisper.cpp debido al tokenizador sustituido; requiere ONNX Runtime.
- La decodificación es greedy simple: el autor eliminó la penalización por repetición y la restricción de no repetir 3-gramas de la model card original porque borraban repeticiones reales y empeoraban la puntuación en su comprobación.
- No se documentan sesgos específicos, pero al derivar de Whisper-large-v3 y de un ajuste fino en inglés, es probable que herede sesgos del corpus original; no hay información disponible sobre su evaluación.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base BuzzASR/english y de Whisper-large-v3.
- No se han publicado métricas de WER ni benchmarks agregados, por lo que la evaluación en producción queda a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saostad/buzzasr-english-onnx
- Modelo base BuzzASR/english: https://huggingface.co/BuzzASR/english
- Paper de BuzzASR: https://arxiv.org/abs/2609.09554
- Repositorio Dictate: https://github.com/saostad/dictate
- Script de exportación: https://github.com/saostad/dictate/blob/main/scripts/export-buzzasr-onnx.py
