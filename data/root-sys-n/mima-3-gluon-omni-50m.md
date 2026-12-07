# root-sys-n/Mima-3-Gluon-Omni-50m

## Resumen

Mima 3 Gluon Omni (v2 Preview) es un modelo experimental multimodal any-to-any desarrollado por root-sys-n. Combina un modelo de lenguaje turco de 51,24 millones de parámetros (Mima 3 Gluon 50M) con dos codificadores congelados: SigLIP-Base (visión, 86M en FP16) y Whisper-Base (audio, 20,6M en FP16). El resultado es un sistema de tres modalidades (texto, imagen y audio) que procesa entradas visuales y sonoras y las proyecta en un espacio de fusión cruzada compartido con el texto.

La innovación arquitectónica principal es que los tokens de imagen y audio se saltan el núcleo BiGRU de 1B del modelo base y entran directamente en la sección de fusión (AffectiveEncoderHead más un encoder Bi-Transformer de 2 capas). Esto reduce drásticamente el coste computacional y permite ejecutar las tres modalidades simultáneamente con un pico de VRAM de 619,1 MB en una GPU de portátil NVIDIA MX450 de 2 GB.

Se trata de una versión de investigación y previsualización, entrenada con 2.000 muestras de imagen (Flickr8k turco) y 2.000 clips de audio emocional en turco, con 2.500 pasos de entrenamiento. No está pensada para conversación libre en producción; el propio autor recomienda el modelo base Mima-3-Gluon-50m para ese fin. Es relevante como ejemplo de acoplamiento ligero de codificadores multimodales congelados a un LLM pequeño en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: BiGRU de 1B (bypass para multimodal) + AffectiveEncoderHead + Bi-Transformer Encoder de 2 capas; codificadores SigLIP-Base y Whisper-Base congelados |
| Parametros totales | 51,24M (modelo principal) + 86M SigLIP-Base + 20,6M Whisper-Base (codificadores congelados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de 205 MB, sin copiar pesos de SigLIP/Whisper) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de fusión multimodal con codificadores congelados. El núcleo lingüístico es Mima 3 Gluon 50M, un modelo turco basado en BiGRU de 1B (según la model card). Las entradas visuales se procesan con `google/siglip-base-patch16-224` (86M en FP16), que produce 17 tokens espaciales y globales. Las entradas de audio se procesan con `openai/whisper-base` (20,6M en FP16), que genera hasta 48 tokens con recorte de audio activo. Ambos conjuntos de tokens evitan el BiGRU y se inyectan directamente en la sección 2 del modelo (AffectiveEncoderHead más un Bi-Transformer Encoder de 2 capas) para la fusión cruzada entre modalidades.

El entrenamiento se realizó con 2.000 muestras de imagen del dataset `atasoglu/flickr8k-turkish` (1.900 de entrenamiento y 100 held-out) y 2.000 clips del dataset `atasoglu/turkish-emotional-speech-11h` (1.900 de entrenamiento y 100 held-out, basado en TTS neuronal). Se ejecutaron 2.500 pasos en una GPU local de 2 GB. La pérdida LM de imagen bajó de 4,50 a 3,26 y la de audio de 6,14 a 2,26. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en turco a partir del modelo base Mima 3 Gluon 50M.
- Comprensión de imágenes: extracción de contexto básico de sujeto y objeto en fotografías reales (por ejemplo, perro con pelota, hombre sobre un vehículo).
- Comprensión de audio en turco: reconocimiento de emoción (por ejemplo, "calm") y decodificación fonética y de palabras en clips de habla.
- Fusión multimodal texto-imagen-audio en un único espacio latente mediante cross-attention en el Bi-Transformer Encoder.
- Pipeline any-to-any: acepta combinaciones de texto, imagen y audio como entrada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking.
- Capacidad multilingüe limitada al turco.

## Casos de uso

- Investigación en fusión multimodal ligera: el modelo sirve como banco de pruebas para estudiar cómo codificadores congelados (SigLIP, Whisper) se acoplan a un LLM pequeño mediante proyecciones y cross-attention, con un coste de VRAM inferior a 1 GB.
- Prototipado en hardware de consumo: permite experimentar con pipelines any-to-any en GPUs de portátil de 2 GB (MX450) o incluso en iGPU con suficiente memoria compartida, algo inviable con modelos multimodales de mayor tamaño.
- Descripción de imágenes en turco para accesibilidad: generación de descripciones básicas de sujeto y objeto en fotografías, útil como base para sistemas de alt-text en turco.
- Análisis de emoción en habla turca: clasificación y transcripción aproximada de clips emocionales, aprovechando la decodificación fonética observada en las pruebas held-out.
- Educación e investigación académica: ejemplo reproducible de entrenamiento multimodal con 2.000 muestras por modalidad y 2.500 pasos, útil para cursos y artículos sobre eficiencia en multimodalidad.
- Evaluación de arquitecturas de bypass: estudio comparativo de cómo evitar el núcleo recurrente (BiGRU) afecta a la calidad de la fusión multimodal frente a inyectar tokens en el modelo completo.
- Base para fine-tuning específico en turco: al tener licencia Apache 2.0 y pesos ligeros, puede servir de punto de partida para tareas concretas de imagen-texto o audio-texto en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son las pérdidas de entrenamiento:

| Metrica | Valor inicial | Valor final (2.500 pasos) |
|---|---|---|
| Pérdida LM de imagen | 4,50 | 3,26 |
| Pérdida LM de audio | 6,14 | 2,26 |
| Pico de VRAM (3 modalidades, MX450 2 GB) | no disponible | 619,1 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: 619,1 MB de pico con las tres modalidades activas (texto, imagen y audio) en FP16, según el autor.
- Checkpoint en disco: 205 MB (no incluye pesos de SigLIP ni Whisper, que se cargan por separado).
- GPU recomendadas: NVIDIA MX450 (2 GB) validada por el autor; cualquier GPU consumer con 2 GB o más de VRAM es suficiente.
- Cabe en GPU consumer: sí, en modelos como MX450, GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de investigación con arquitectura personalizada (BiGRU + cross-attention), requiere código propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos en la documentación proporcionada. Como referencia cualitativa, se puede contrastar con los codificadores que utiliza:

| Modelo | Parametros | Modalidades | Licencia | Uso |
|---|---|---|---|---|
| Mima 3 Gluon Omni 50M | 51,24M + codificadores congelados | Texto, imagen, audio | Apache 2.0 | Investigación any-to-any en turco |
| SigLIP-Base patch16-224 | 86M (FP16) | Imagen | Apache 2.0 | Codificador visual congelado |
| Whisper-Base | 20,6M (FP16) | Audio | MIT | Codificador de audio congelado |
| Mima 3 Gluon 50M | 50M aprox. | Texto | Apache 2.0 | Modelo base de lenguaje turco |

No se dispone de datos de rendimiento comparativo frente a otros modelos any-to-any de tamaño similar.

## Limitaciones y advertencias

- Versión de previsualización (v2 Preview): entrenada con solo 2.000 muestras por modalidad y 2.500 pasos; no apta para conversación libre en producción. El autor recomienda Mima-3-Gluon-50m para chat de texto.
- Sesgos conocidos: no documentados, pero el dataset de audio es TTS neuronal, lo que puede introducir artefactos y sesgos de síntesis; el dataset visual es Flickr8k, con posibles sesgos de composición y etiquetado.
- Riesgo de alucinación: alto en descripciones de imagen y transcripción de audio dada la escasa cantidad de entrenamiento y el tamaño reducido del modelo.
- Limitaciones de idioma: solo turco; no hay soporte documentado de otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está documentada; los codificadores producen un número fijo de tokens (17 visuales, hasta 48 de audio).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental del modelo desaconseja su uso en producción sin validación adicional.
- Dependencia de código propio: al no integrarse en frameworks estándar de inferencia, el despliegue requiere el código del autor y la carga separada de SigLIP y Whisper.
- Repositorio sin descargas ni interacciones: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/root-sys-n/Mima-3-Gluon-Omni-50m
- Modelo base: https://huggingface.co/root-sys-n/Mima-3-Gluon-50m
- Codificador visual: https://huggingface.co/google/siglip-base-patch16-224
- Codificador de audio: https://huggingface.co/openai/whisper-base
- Dataset visual: https://huggingface.co/datasets/atasoglu/flickr8k-turkish
- Dataset de audio: https://huggingface.co/datasets/atasoglu/turkish-emotional-speech-11h
