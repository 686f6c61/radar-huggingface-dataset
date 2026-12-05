# pylotlight/Libra-TTS

## Resumen

Libra-TTS es un modelo de síntesis de voz (text-to-speech) multilingüe publicado por el desarrollador pylotlight bajo licencia Apache 2.0. Se trata de un destilado del modelo Qwen3-TTS-12Hz-1.7B-CustomVoice de Alibaba, reducido a aproximadamente 307 millones de parámetros (frente a los 1.700 millones del modelo original), lo que lo sitúa en la categoría de modelos TTS ligeros capaces de ejecutarse en hardware de consumo. El modelo cubre 16 idiomas y ofrece 8 voces predefinidas junto con 12 estilos de locución.

La propuesta de valor del modelo es la eficiencia: según la model card, supera en tasa de error de palabras (WER) a los modelos Qwen3-TTS de 1.7B y 0.6B en sus diez idiomas comunes, con un tamaño seis y tres veces menor respectivamente, y también al modelo de 1.9B del que fue destilado. Añade seis idiomas adicionales (árabe, hindi, panyabí, bengalí, urdu e indonesio) respecto al modelo base.

El modelo se distribuye en múltiples formatos de ejecución: MLX para Apple Silicon, PyTorch con CUDA graphs para GPUs NVIDIA en Windows y Linux, y ONNX Runtime para CPU. Según el autor, alcanza velocidades de 7,7x tiempo real en un MacBook Pro y 8,7x en una RTX 3090 para frases sueltas, y hasta 72x en texto largo con la RTX 3090. El repositorio ocupa 4,1 GB e incluye pesos en safetensors, ONNX y cuantizaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (destilado de Qwen3-TTS-12Hz-1.7B-CustomVoice) |
| Parámetros totales | 307.149.568 (aproximadamente 0,3B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, quantization (formatos concretos no detallados) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, it, pt, ru, ar, hi, pa, bn, ur, id (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, MLX |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Se sabe que es un modelo de destilación del Qwen3-TTS-12Hz-1.7B-CustomVoice, un modelo TTS de Alibaba, y que el resultado final tiene 307 millones de parámetros. La referencia "12Hz" en el nombre del modelo base sugiere una tasa de tokens de audio de 12 Hz, aunque no se confirma en la información disponible.

El entrenamiento se realizó mediante destilación desde el modelo base de 1.7B, según indica la model card al mencionar que el modelo "fue destilado" del de 1.9B (probablemente refiriéndose al tamaño efectivo del modelo base con componentes adicionales). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o mecanismos de atención lineal.

La model card destaca que el modelo lee texto en bruto sin preprocesamiento: números, fechas, horas y divisas se procesan directamente. También menciona 12 estilos de locución (desde cálido hasta susurrante) y control de velocidad de lectura.

## Capacidades

- Síntesis de voz multilingüe en 16 idiomas: inglés, chino, japonés, coreano, alemán, francés, español, italiano, portugués, ruso, árabe, hindi, panyabí, bengalí, urdu e indonesio.
- Ocho voces predefinidas con nombres propios (Nina, Bob, Sofia, Aliya, Maya, Sam, Jon, Omar).
- Doce estilos de locución, desde tono cálido hasta susurrante, con control de velocidad (más lento o más rápido).
- Lectura de texto en bruto: números, fechas, horas y divisas sin necesidad de normalización previa.
- Ejecución en múltiples backends: MLX (Apple Silicon), PyTorch con CUDA graphs (NVIDIA en Windows/Linux) y ONNX Runtime (CPU).
- No se mencionan capacidades de clonación de voz, tool calling, agentes ni razonamiento multi-paso, ya que es un modelo exclusivamente TTS.

## Casos de uso

- Audiolibros y narración automatizada: el modelo puede leer texto largo a alta velocidad (hasta 72x tiempo real en una RTX 3090) con 12 estilos de locución, lo que permite generar horas de audio en minutos y ajustar el tono según el contenido.
- Asistentes de voz para aplicaciones móviles y de escritorio: al ejecutarse en CPU con ONNX Runtime (2,4x tiempo real) y en Apple Silicon con MLX, puede integrarse en aplicaciones Electron o WebGPU sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: la lectura de texto en bruto (números, fechas, divisas) sin preprocesamiento simplifica la integración en lectores de pantalla y sistemas de lectura de documentos.
- Localización de contenido multimedia: con 16 idiomas y 8 voces, permite doblar o generar pistas de audio para vídeos, pódcast y tutoriales en mercados como India (hindi, panyabí, bengalí, urdu), Oriente Medio (árabe) o Sudeste Asiático (indonesio).
- Sistemas de atención al cliente con respuesta de voz: la velocidad de inferencia (7,7x tiempo real en MacBook Pro) permite generar respuestas habladas en tiempo real en centros de contacto automatizados.
- Generación de pódcast y boletines de audio: la combinación de estilos (cálido, susurrante, etc.) y control de velocidad permite producir contenido de audio con variación expresiva sin intervención manual.
- Pruebas de accesibilidad y prototipado rápido: al ser un modelo ligero (0,3B) con licencia Apache 2.0, se puede desplegar en entornos de desarrollo y CI/CD para validar flujos de voz antes de pasar a producción.

## Benchmarks y rendimiento

La model card proporciona datos de tasa de error de palabras (WER) comparativos, aunque no se especifica el conjunto de evaluación utilizado:

| Modelo | Parámetros | WER inglés | WER medio (10 idiomas) |
|---|---|---|---|
| Libra-TTS | 0,3B | 1,64% | 1,77% |
| Qwen3-TTS 1.7B | 1,7B | 2,74% | 2,75% |
| Qwen3-TTS 0,6B | 0,6B | 3,21% | 2,62% |
| Magpie-357M | 357M | superior a 1,64% (no se especifica) | no disponible |
| Kokoro-82M | 82M | superior a 1,64% (no se especifica) | no disponible |
| Modelo base de 1,9B | 1,9B | no disponible | 1,91% |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo TTS) en la información disponible. Tampoco se detallan métricas de calidad subjetiva (MOS) ni de similitud de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 307M parámetros en fp16, el peso de los pesos ronda los 0,6 GB, por lo que la VRAM necesaria sería inferior a 2 GB en la mayoría de configuraciones.
- GPU recomendadas: NVIDIA GeForce RTX 20-series o superior (según la model card), con soporte para CUDA graphs. Se menciona explícitamente la RTX 3090 con 8,7x tiempo real en frases y 72x en texto largo.
- Apple Silicon: ejecución nativa con MLX en MacBook Pro, con 7,7x tiempo real en frases y 44x en texto largo.
- CPU: ejecución con ONNX Runtime a 2,4x tiempo real, sin necesidad de GPU.
- Cabe en GPU de consumo: sí, cualquier GPU con más de 2 GB de VRAM; también en CPU y en Apple Silicon.
- Opciones de despliegue: MLX (macOS Apple Silicon), PyTorch con CUDA graphs (Windows/Linux con NVIDIA), ONNX Runtime (CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 7,7x tiempo real (MacBook Pro, MLX), 8,7x (RTX 3090, frase), 44x (MacBook Pro, texto largo), 72x (RTX 3090, texto largo), 2,4x (CPU, ONNX).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER inglés | WER medio 10 idiomas | Licencia | Backends |
|---|---|---|---|---|---|---|
| Libra-TTS | 0,3B | 16 | 1,64% | 1,77% | Apache 2.0 | MLX, CUDA, ONNX |
| Qwen3-TTS 1.7B | 1,7B | 10 | 2,74% | 2,75% | no disponible | no disponible |
| Qwen3-TTS 0,6B | 0,6B | 10 | 3,21% | 2,62% | no disponible | no disponible |
| Kokoro-82M | 82M | no disponible | superior a 1,64% | no disponible | no disponible | no disponible |
| Magpie-357M | 357M | no disponible | superior a 1,64% | no disponible | no disponible | no disponible |

Libra-TTS se posiciona como una alternativa más pequeña y con mejor WER que los modelos Qwen3-TTS, y con más idiomas (16 frente a 10). Frente a Kokoro-82M y Magpie-357M, la model card afirma tener menor WER en inglés, aunque no se aportan los valores exactos de estos competidores. La licencia Apache 2.0 es permisiva para uso comercial, a diferencia de otros modelos TTS que pueden tener restricciones.

## Limitaciones y advertencias

- No se han documentado sesgos específicos del modelo en la información proporcionada; al ser un destilado de Qwen3-TTS, podría heredar sesgos de pronunciación o entonación del modelo base.
- Riesgo de alucinación en TTS: aunque no genera texto libre, puede producir pronunciaciones incorrectas en palabras poco frecuentes, nombres propios o términos técnicos, especialmente en idiomas con menor representación.
- Limitaciones de contexto: no se especifica la longitud máxima de texto de entrada; la model card menciona lectura de "texto largo" pero sin cifras concretas.
- Limitaciones de idioma: aunque cubre 16 idiomas, no se detalla el rendimiento por idioma; los datos de WER se refieren a los 10 idiomas del modelo base y a una media, sin desglose.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero se recomienda verificar las obligaciones de atribución y las posibles patentes asociadas al modelo base Qwen3-TTS.
- Caveat para producción: el modelo se distribuye principalmente a través de un repositorio de GitHub (no como paquete PyPI estándar), lo que puede complicar la gestión de dependencias en pipelines de producción. La instalación se realiza desde un archivo ZIP del repositorio.
- El modelo tiene 118 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que indica una adopción todavía muy limitada y poca validación comunitaria.
- No se especifican los formatos exactos de cuantización disponibles ni sus efectos en la calidad de audio.

## Enlaces

- Hugging Face: https://huggingface.co/pylotlight/Libra-TTS
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Demo en vivo: https://huggingface.co/spaces/Ekam/Libra-TTS
- Repositorio GitHub: https://github.com/ekambrar100/Libra-TTS
- Muestras de audio: https://huggingface.co/Ekam/Libra-TTS/resolve/main/samples/ (diversos archivos MP3 por idioma y voz)
