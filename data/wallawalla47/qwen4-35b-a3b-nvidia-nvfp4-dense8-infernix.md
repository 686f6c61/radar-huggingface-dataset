# wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix es un artefacto de inferencia derivado de Qwen4-35B-A3B, el modelo multimodal de tipo MoE (Mixture of Experts) desarrollado por Qwen, empaquetado por el usuario wallawalla47 para el motor de inferencia C++/CUDA Infernix. Se trata de una cuantización NVFP4 de NVIDIA (producida con NVIDIA Model Optimizer) combinada con una conversión "Dense8" que mantiene los expertos en NVFP4 bit-exactos y almacena las proyecciones densas en 8 bits, reduciendo el tamaño total a 24 GB.

El objetivo principal es ejecutar el modelo completo, con todos los expertos enrutados residentes en VRAM, en una única GPU consumidor RTX 5090 de 32 GB. El artefacto integra en un solo archivo el modelo de texto, el drafter MTP de Qwen, el drafter DFlash2 de RadixArk, la torre de visión, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas. Requiere un volumen n-gram externo (PLE n-gram table) de 20,48 GB en FP8, que no se incluye en el repositorio.

Es relevante para desarrolladores que quieren desplegar un modelo MoE multimodal de 35B parámetros en hardware de consumo, con decodificación especulativa integrada y un rendimiento medido de 340 tok/s en decodificación plana. Es un proyecto de aficionado, tal como advierte el propio autor, y no debe tratarse como un artefacto de producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con MTP (Multi-Token Prediction) y torre de visión |
| Parametros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, bit-exactos de NVIDIA), 8 bits (proyecciones densas, conversión Dense8), 2 bits (cabezas), FP8 (tabla n-gram externa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix); volumen n-gram separado `.ngram` |
| Tamano del artefacto | 24,018,005,248 bytes (24 GB) |
| Motor de inferencia | Infernix (C++/CUDA), versión main en commit `755e91aa7` |
| Modelo base | nvidia/Qwen4-35B-NVFP4 |
| Pipeline | image-text-to-text (multimodal) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parámetros totales y 3B activos por token, lo que permite un coste computacional por token equivalente a un modelo denso de 3B. Incluye una torre de visión para entrada image-text-to-text, un mecanismo MTP (Multi-Token Prediction) para decodificación especulativa y una tabla de embeddings por capa (PLE) basada en n-gramas de 160.003.584 filas. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO.

La conversión Dense8 de wallawalla47 preserva los expertos NVFP4 de NVIDIA sin modificar y cuantiza a 8 bits las proyecciones densas que el checkpoint original mantiene en BF16. El artefacto integra además el drafter DFlash2 de RadixArk para decodificación especulativa, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas. La tabla n-gram PLE se almacena en un volumen externo FP8 de 20,48 GB que el motor lee desde NVMe y puede mantener en RAM con `--ngram-residency`. Según el autor, la tabla de NVIDIA es byte a byte idéntica a la de RadixArk y a la cuantización FP8 por tensor de la tabla BF16 de Qwen.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversational).
- Procesamiento multimodal image-text-to-text mediante torre de visión integrada.
- Razonamiento y matemáticas (capacidades esperadas del modelo base Qwen4-35B-A3B; no se detallan benchmarks).
- Generación de código (capacidad esperada del modelo base; no se detalla).
- Decodificación especulativa con drafter MTP de Qwen y drafter DFlash2 de RadixArk integrados en el artefacto.
- Modo de propuesta de cabeza con `--lm-head-draft`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal local en RTX 5090: el artefacto está diseñado para ejecutar el modelo completo con todos los expertos en VRAM en una única GPU de 32 GB, lo que permite procesar entradas image-text-to-text sin depender de la nube.
- Asistente conversacional de alto rendimiento: con 340 tok/s en decodificación plana y decodificación especulativa integrada, es adecuado para aplicaciones interactivas donde la latencia percibida es crítica.
- Procesamiento de documentos con imágenes: la torre de visión integrada permite extraer información de capturas, diagramas o documentos escaneados en un pipeline local.
- Experimentación con decodificación especulativa: el artefacto incluye dos drafters (MTP y DFlash2) y una cabeza de propuesta, lo que lo convierte en una plataforma para investigar y medir el impacto de distintas estrategias de drafting en velocidad y calidad.
- Evaluación de cuantizaciones NVFP4: al mantener los expertos bit-exactos de NVIDIA y compararse con el artefacto de RadixArk, sirve para estudiar el efecto de distintas calibraciones NVFP4 en calidad (KL +1,9 % en prompts y +2,5 % en decode respecto a RadixArk, según el autor).
- Despliegue en entornos con VRAM limitada: la reducción a 24 GB frente a los 26 GB del artefacto bit-exacto permite ajustar el modelo en configuraciones de 32 GB con margen para el volumen n-gram en RAM o NVMe.
- Investigación sobre arquitecturas MoE con PLE n-gram: el artefacto expone la tabla n-gram como volumen externo configurable, facilitando experimentos con distintas cuantizaciones de la tabla (FP8 de NVIDIA/RadixArk, FP8 de Qwen o BF16 P12).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor reporta mediciones internas de velocidad y calidad:

| Metrica | Valor |
|---|---|
| Decodificacion plana (plain) | 340 tok/s |
| Decodificacion plana, artefacto bit-exacto alternativo | 235 tok/s |
| KL vs. modelo oficial de Qwen (prompts) | +1,9 % |
| KL vs. modelo oficial de Qwen (decode) | +2,5 % |
| Tamano del artefacto | 24,0 GB |
| Tamano del artefacto bit-exacto alternativo | 26,0 GB (2,0 GB mayor) |

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GB para el artefacto principal; el volumen n-gram FP8 ocupa 20,48 GB adicionales en RAM o NVMe.
- GPU recomendada: NVIDIA RTX 5090 (32 GB), arquitectura Blackwell, requisito para NVFP4.
- Cabe en GPU consumidor: sí, en RTX 5090 de 32 GB con todos los expertos residentes en VRAM.
- Otras GPU: no se especifican; NVFP4 requiere soporte Blackwell.
- Opciones de despliegue: motor Infernix (C++/CUDA) exclusivamente; no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Almacenamiento: se recomienda NVMe para el volumen n-gram (`--ngram-volume`), con opción de residencia en RAM (`--ngram-residency`).
- Latencia y throughput: 340 tok/s en decodificación plana según el autor; el rendimiento con drafting depende de cuántos borradores acepta cada prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix | 35B totales / 3B activos | no disponible | 340 tok/s plain; KL +1,9 %/+2,5 % | Apache 2.0 | Hugging Face (117 descargas) |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix (bit-exacto) | 35B totales / 3B activos | no disponible | 235 tok/s plain; pesos bit-exactos | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix (RadixArk) | 35B totales / 3B activos | no disponible | no disponible; expertos NVFP4 de RadixArk | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8-Infernix | 35B totales / 3B activos | no disponible | más lento; expertos en RAM | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Proyecto de aficionado: el autor advierte explícitamente que el artefacto, la receta de conversión, el motor y la model card se hicieron con IA y probablemente no estén completos ni sean del todo precisos.
- Dependencia de un volumen externo: el artefacto no funciona sin la tabla n-gram PLE (`Qwen4-35B-A3B-NVFP4-Infernix.ngram`, 20,48 GB), que debe descargarse por separado.
- Requisito de hardware estricto: NVFP4 requiere GPU Blackwell; no es portable a arquitecturas anteriores.
- Exclusividad de motor: solo funciona con Infernix; no hay soporte para vLLM, llama.cpp, Ollama, TGI ni otros motores estándar.
- Calidad ligeramente inferior a la cuantización de RadixArk: los expertos NVFP4 de NVIDIA muestran KL +1,9 % en prompts y +2,5 % en decode respecto a RadixArk, según el autor.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe sin datos.
- Longitud de contexto: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto hereda las obligaciones de atribución y los avisos del modelo base y de los componentes de terceros (RadixArk, NVIDIA).
- Compatibilidad de versión: verificado con Infernix en el commit `755e91aa7` (2026-12-15); versiones posteriores del motor podrían romper la compatibilidad.
- Uso en producción: no recomendado sin validación propia de calidad, estabilidad y seguridad.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Artefacto Dense8 de RadixArk: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Artefacto FP8 de Qwen: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Artefacto NVFP4 bit-exacto: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix
- Volumen n-gram FP8 (NVIDIA/RadixArk): https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix/blob/main/Qwen4-35B-A3B-NVFP4-Infernix.ngram
- Volumen n-gram FP8 (Qwen): https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix/blob/main/Qwen4-35B-A3B-FP8-Infernix.ngram
- Volumen n-gram BF16 P12: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
