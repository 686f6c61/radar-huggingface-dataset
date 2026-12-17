# Ryuchen/Qwen4-35B-A3B-NVIDIA-NVFP4-IQ4_NL-Basalt

## Resumen

Qwen4-35B-A3B-NVIDIA-NVFP4-IQ4_NL-Basalt es una conversión comunitaria, publicada por el usuario Ryuchen, del checkpoint NVFP4 de NVIDIA para el modelo Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos, arquitectura MoE según la nomenclatura A3B). La conversión reempaqueta el modelo en un único fichero en formato Basalt y recurantiza la capa PLE (probablemente "Positional/Learned Embedding" o componente equivalente de la arquitectura original, dato no confirmado) de FP8 a IQ4_NL. No se ha realizado ningún ajuste fino adicional ni fusión de LoRA.

El modelo está pensado para su uso con el runtime Stralith (o Basalt v0.8.0 con soporte para Qwen4) y no puede cargarse directamente con Transformers. Su interés radica en que reduce el peso del checkpoint a 33,8 GB en un solo fichero, permitiendo inferencia híbrida GPU+RAM en equipos de consumo como una RTX 5070 Ti de 16 GiB. La licencia es Apache 2.0 y los idiomas declarados son chino (zh) e inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (checkpoint base de NVIDIA) + PLE en IQ4_NL (requantizado en esta conversión) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (fichero único `.basalt`, 33.832.701.545 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, según la convención de nombres "35B-A3B" del modelo base Qwen/Qwen4-35B-A3B. El checkpoint de partida es la versión NVFP4 de NVIDIA, que aplica cuantización de punto flotante de 4 bits con escalas por bloque (NVFP4). Esta conversión comunitaria mantiene esa cuantización NVFP4 para la mayor parte de los pesos y recurantiza únicamente la componente PLE de FP8 a IQ4_NL (cuantización entera de 4 bits con escalas no lineales, típica del ecosistema llama.cpp/ggml).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La conversión no añade entrenamiento ni LoRA: el autor indica explícitamente que es una transformación con pérdida ("转换有损") y que no ha evaluado la degradación de precisión respecto al modelo fuente.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento y matemáticas: capacidades inferidas del modelo base Qwen4, no verificadas en esta conversión.
- Generación de código: capacidades inferidas del modelo base, no verificadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a zh y en según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el fichero de 33,8 GB puede ejecutarse con inferencia híbrida GPU+RAM (el autor lo probó en una RTX 5070 Ti de 16 GiB con 32 GiB de RAM), lo que permite desplegar un MoE de 35B en hardware de gama media-alta sin servidor dedicado.
- Prototipado de aplicaciones en chino e inglés: al soportar ambos idiomas, sirve para pruebas de generación de texto bilingüe en entornos de desarrollo con recursos limitados.
- Evaluación de cuantizaciones NVFP4/IQ4_NL: útil para investigadores que quieran medir el impacto de la requantización de PLE sobre la calidad del modelo base.
- Integración en pipelines con Stralith: el modelo está empaquetado específicamente para el runtime Stralith, por lo que encaja en flujos de trabajo que ya usen ese ecosistema (servidor `stralith serve --combined`).
- Experimentación con arquitecturas MoE de bajo número de parámetros activos: los 3B activos permiten throughput relativamente alto por token en comparación con modelos densos de 35B.
- Benchmarking de formatos Basalt: como ejemplo de referencia para validar cargadores compatibles con Basalt v0.8.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica además que no ha evaluado la pérdida de precisión respecto al checkpoint NVFP4 original de NVIDIA.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 33,8 GB; el autor advierte que el tamaño del fichero no equivale al requisito de VRAM, ya que el runtime Stralith usa inferencia híbrida GPU+RAM.
- Configuración mínima probada: RTX 5070 Ti de 16 GiB + Ryzen 7 9700X + 32 GiB de RAM en Windows, con reparto entre GPU y memoria principal.
- GPU recomendadas: no disponible (no se han documentado pruebas en A100, H100 u otras).
- Compatibilidad con GPU de consumo: sí, al menos en RTX 5070 Ti de 16 GiB con 32 GiB de RAM del sistema.
- Opciones de despliegue: Stralith (repositorio `Ryuchen/Stralith`, rama `develop`) o Basalt v0.8.0 con soporte para Qwen4. No es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ryuchen/Qwen4-35B-A3B-NVIDIA-NVFP4-IQ4_NL-Basalt | 35B totales / 3B activos | no disponible | Basalt | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 (checkpoint NVIDIA) | no disponible en la informacion | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache 2.0 (segun la model card) | Hugging Face (modelo original) |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La conversión es con pérdida: el PLE se requantiza de FP8 a IQ4_NL y el autor no ha medido la degradación de precisión resultante.
- Requiere un cargador compatible con Basalt (Stralith o Basalt v0.8.0 con soporte Qwen4); no se puede cargar directamente con Transformers ni con los runtimes habituales (vLLM, llama.cpp, Ollama, TGI).
- Idiomas limitados a chino e inglés según los metadatos; no hay soporte declarado de español.
- No se han publicado benchmarks ni evaluaciones de calidad, por lo que el rendimiento real es desconocido.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar también la licencia y condiciones del modelo base NVIDIA y del modelo original Qwen.
- El tamaño del fichero (33,8 GB) no equivale a la VRAM necesaria; el despliegue depende de la gestión de memoria híbrida del runtime.
- Riesgo de alucinación y sesgos: no evaluados en esta conversión; se heredan del modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Ryuchen/Qwen4-35B-A3B-NVIDIA-NVFP4-IQ4_NL-Basalt
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/Ryuchen
- Runtime Stralith: https://github.com/Ryuchen/Stralith/tree/develop
- Licencia Apache 2.0: https://huggingface.co/Ryuchen/Qwen4-35B-A3B-NVIDIA-NVFP4-IQ4_NL-Basalt/blob/main/LICENSE
