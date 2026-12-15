# Younicorn/wav2vec2-large-xlsr-53-english-ONNX

## Resumen

wav2vec2-large-xlsr-53-english-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) jonatasgrosman/wav2vec2-large-xlsr-53-english, publicado por el usuario Younicorn. El modelo original es un wav2vec2-large fine-tuneado sobre XLSR-53 (preentrenamiento multilingüe con 53 idiomas) y ajustado para transcripción de inglés. Esta versión empaqueta los grafos ONNX en varias precisiones (fp16, int16, q8f16) para su uso directo con ONNX Runtime en Python, C++, C#, WebGPU, WASM o transformers.js.

La relevancia de esta conversión radica en que permite desplegar un modelo ASR de ~300M de parámetros en entornos donde PyTorch no está disponible o no es deseable, incluyendo navegador (WASM/WebGPU) y dispositivos con NPU. El repositorio ocupa 1,3 GB e incluye pesos externos (*.onnx_data) junto a cada grafo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | no disponible (modelo base wav2vec2-large, ~300M estimados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la tarea ASR) |
| Tipos de cuantizacion | fp16, int16 (A16W8: activaciones int16, pesos int8), q8f16 (pesos 8 bits, computo float16) |
| Idiomas soportados | ingles (modelo ajustado para ingles; base XLSR-53 multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (*.onnx_data) |

## Arquitectura y entrenamiento

El modelo base jonatasgrosman/wav2vec2-large-xlsr-53-english sigue la arquitectura wav2vec2-large: un extractor de características convolucional seguido de un encoder transformer de 24 capas. El preentrenamiento XLSR-53 se realizó de forma auto-supervisada sobre audio de 53 idiomas, y posteriormente se hizo fine-tuning supervisado para transcripción de inglés (probablemente sobre Common Voice, aunque la model card no lo detalla). No se dispone de información sobre el número de tokens de audio, composición del dataset ni si hubo técnicas de alineación o decodificación especulativa.

La conversión a ONNX ha sido realizada por Younicorn, que publica tres precisiones: fp16 (pesos y cómputo float16), int16 (activaciones int16 con pesos int8) y q8f16 (pesos de 8 bits con cómputo float16). La model card indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que los grafos float32 de referencia no se publican. La fidelidad se mide como similitud coseno frente al grafo float32 en entradas reales.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés: transcripción de audio a texto.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, WebGPU, WASM y transformers.js.
- Soporte de cuantización para despliegue en GPU, CPU, NPU (int16) y WebNN/WASM.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.
- No se documenta modo de pensamiento ni capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de reuniones y llamadas en inglés: el modelo convierte audio a texto en tiempo casi real (7,5 clips/s en GPU según la model card) y puede integrarse en pipelines de actas automáticas.
- Subtitulado automático de vídeo en inglés: al ejecutarse en ONNX Runtime, puede desplegarse en servidores sin PyTorch o en el navegador vía transformers.js para subtitulado en cliente.
- Procesamiento de audio en el navegador: la precisión fp16 soporta WebGPU y WASM, permitiendo transcripción local sin enviar audio a servidores, útil para aplicaciones de privacidad.
- Despliegue en dispositivos con NPU: la precisión int16 (A16W8) está pensada para NPU, CPU, WebNN y WASM, adecuada para edge computing en dispositivos con acelerador neuronal.
- Análisis de grabaciones de atención al cliente: transcripción por lotes de llamadas para extraer métricas y búsqueda de texto sobre audio archivado.
- Accesibilidad y dictado por voz: integración en aplicaciones de escritorio (C#/C++) que necesitan transcripción local sin dependencias de Python.
- Generación de datasets etiquetados: transcripción masiva de audio en inglés para construir corpus de texto a partir de fuentes habladas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad (similitud coseno frente al grafo float32) y de calidad de alineación sobre fleurs-en_us, así como velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (alineacion fleurs-en_us, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 632 MB | GPU, CPU, WebGPU, WASM | 99,73 | 7,5 clips/s (GPU) | 1.065 MB |
| int16 | 356 MB | NPU, CPU, WebNN, WASM | 98,75 | no disponible | no disponible |
| q8f16 | 348 MB | GPU, CPU, WASM | 99,29 | 7,1 clips/s (GPU) | 795 MB |

No se han publicado resultados de benchmarks estándar (WER sobre Common Voice, LibriSpeech, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 (1.065 MB medidos en carga ligera), 795 MB en q8f16; int16 no tiene memoria medida pero su tamaño de fichero es de 356 MB.
- GPU recomendadas: la model card midió en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; cualquier GPU con soporte CUDA y al menos 2 GB de VRAM debería ser suficiente para fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060, RTX 4070 Ti).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR).
- Latencia y throughput estimados: 7,5 clips/s en GPU con fp16 y 7,1 clips/s con q8f16, medidos en RTX 4070 Ti con ONNX Runtime 1.29; no se proporcionan latencias por clip ni rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-large-xlsr-53-english-ONNX | ~300M (estimado, no disponible) | no disponible | 99,73 % fidelidad fp16 vs float32; 7,5 clips/s en RTX 4070 Ti | Apache 2.0 | Hugging Face, ONNX |
| jonatasgrosman/wav2vec2-large-xlsr-53-english | ~300M (estimado, no disponible) | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face, PyTorch |
| whisper-large-v3 (referencia ASR) | no disponible | no disponible | no disponible en la informacion | no disponible | no disponible |

No se dispone de datos comparativos de WER ni de otros modelos ASR en la información proporcionada; la comparativa se limita al modelo base y a la versión ONNX del mismo.

## Limitaciones y advertencias

- Solo soporta inglés: el modelo base está ajustado para inglés, aunque el preentrenamiento XLSR-53 sea multilingüe; no se garantiza transcripción correcta en otros idiomas.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede producir palabras inexistentes en audio ruidoso o con acentos no representados en el entrenamiento.
- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo base puede tener sesgos derivados de los datos de preentrenamiento y fine-tuning (no detallados en la model card).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: los grafos float32 de referencia no se publican, por lo que no es posible verificar la fidelidad frente al modelo original en PyTorch; las mediciones de memoria son en carga ligera y con el pool de memoria por defecto de ONNX Runtime pueden aumentar; la precisión int16 no tiene velocidad ni memoria medidas.
- No se documentan limitaciones de contexto de audio (duración máxima de clip) ni el pipeline de decodificación (CTC, atención) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/wav2vec2-large-xlsr-53-english-ONNX
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-english
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
