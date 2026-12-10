# zoeyzhi/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-fp16-int4-rtn-hipep

## Resumen

Este repositorio contiene una versión cuantizada y exportada a ONNX del modelo `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16`, publicada por el usuario `zoeyzhi`. Se trata de una conversión orientada a la librería `onnxruntime-genai` con soporte para aceleración en GPUs AMD (etiqueta `hip-ep`) y NVIDIA, empleando cuantización de pesos a int4 mediante la técnica RTN (round-to-nearest). El modelo base es un transformer de tipo Mixture of Experts (MoE) multimodal, capaz de procesar texto, imagen y audio, y entrenado con capacidad de razonamiento explícito.

El modelo original pertenece a la familia Nemotron 3 Nano de NVIDIA, con 30 000 millones de parámetros totales y aproximadamente 3000 millones de parámetros activos por token (de ahí la nomenclatura A3B). La variante aquí publicada mantiene el pipeline `image-text-to-text` y conserva las capacidades multimodales del modelo base, pero adaptada al formato ONNX para su despliegue con `onnxruntime-genai`.

La relevancia de esta ficha radica en que el repositorio no es un modelo original, sino una conversión de terceros con cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse con cautela en entornos de producción. No se dispone de model card detallada, benchmarks propios ni información sobre licencia específica más allá de la etiqueta `license:other` heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, según el modelo base Nemotron 3 Nano |
| Parámetros totales | 30B (según nomenclatura del ID) |
| Parámetros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 RTN (round-to-nearest), con pesos fp16 en la exportación |
| Idiomas soportados | inglés (etiqueta `en`); no disponible el resto |
| Licencia | `other` (heredada del modelo base; no disponible el detalle) |
| Formato de pesos | ONNX (para `onnxruntime-genai`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con enrutamiento disperso, donde solo una fracción de los parámetros totales (aproximadamente 3B de 30B) se activa por token, lo que reduce el coste computacional en inferencia manteniendo una capacidad de representación elevada. La variante multimodal incorpora codificadores para imagen y audio, lo que permite el procesamiento conjunto de texto, imagen y audio en una única arquitectura. El modelo base está etiquetado como `Reasoning`, lo que indica que fue entrenado con capacidades de razonamiento explícito, probablemente mediante técnicas de RLHF o DPO, aunque no se dispone de detalles en la información proporcionada.

La conversión publicada por `zoeyzhi` aplica cuantización int4 RTN sobre los pesos originales en BF16, exportándolos a formato ONNX para su uso con `onnxruntime-genai`. Se incluye soporte para el backend HIP de AMD (etiqueta `hip-ep`), lo que permite ejecutar la inferencia en GPUs AMD además de NVIDIA. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni innovaciones técnicas específicas del modelo base más allá de lo indicado por las etiquetas.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento explícito (etiquetas think) según la etiqueta `Reasoning` del modelo base.
- Procesamiento multimodal: entrada de imagen y texto (`image-text-to-text`), con soporte adicional de audio según la etiqueta `audio`.
- Conversación multi-turno (`conversational`).
- Capacidades de razonamiento matemático y de código: no confirmadas explícitamente en la información disponible, pero plausibles dado el perfil del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `en`; no disponible el resto.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.

## Casos de uso

- Asistente multimodal conversacional: el modelo puede gestionar diálogos multi-turno combinando texto e imagen, adecuado para aplicaciones de atención al cliente donde el usuario adjunta capturas o fotos y espera respuestas contextualizadas.
- Análisis de documentos con imagen y texto: útil para extraer información de facturas, formularios o capturas de pantalla, combinando el codificador visual con el razonamiento textual del modelo.
- Transcripción y comprensión de audio: gracias a la etiqueta `audio`, puede emplearse en pipelines de resumen de reuniones o análisis de contenido hablado, aunque la información disponible no detalla la calidad de esta capacidad.
- Razonamiento asistido en entornos con GPUs AMD: la inclusión del backend HIP permite desplegar el modelo en infraestructura AMD, un caso de uso relevante para organizaciones con hardware no NVIDIA.
- Prototipado rápido con `onnxruntime-genai`: al estar en formato ONNX, facilita la integración en aplicaciones .NET, Python o C++ que ya usan este runtime, reduciendo la fricción de despliegue.
- Investigación en cuantización extrema: el repositorio sirve como referencia para estudiar el impacto de la cuantización int4 RTN en un MoE multimodal de 30B, comparando con el modelo base en BF16.
- Despliegue en entornos con memoria limitada: la cuantización int4 reduce el footprint de pesos, permitiendo ejecutar un modelo de 30B en GPUs con menos VRAM que la requerida por la versión BF16, aunque el rendimiento real no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización int4, los pesos de un modelo de 30B ocupan aproximadamente 15 GB, más overhead de activaciones y caché KV; se estima un mínimo de 20-24 GB de VRAM, aunque no está confirmado en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño, se sugieren GPUs con al menos 24 GB (RTX 4090, A100, H100) o GPUs AMD con soporte HIP, pero esto es una estimación, no un dato confirmado.
- ¿Cabe en consumer GPU? Probablemente en RTX 4090 (24 GB) con cuantización int4, aunque no confirmado.
- Opciones de despliegue: `onnxruntime-genai` (librería declarada), con soporte para ejecución en NVIDIA y AMD vía HIP EP. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| zoeyzhi/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-fp16-int4-rtn-hipep | 30B totales / ~3B activos | no disponible | other | ONNX | Hugging Face (0 descargas) |
| nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 (modelo base) | 30B totales / ~3B activos | no disponible | other | safetensors/BF16 | Hugging Face (oficial) |
| Alternativas MoE multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas. La comparación más directa es con el modelo base en BF16, que ofrece mayor precisión numérica a costa de mayor footprint de memoria.

## Limitaciones y advertencias

- Repositorio de terceros: no es una publicación oficial de NVIDIA; el autor es `zoeyzhi` y el repositorio tiene 0 descargas y 0 likes, lo que impide validar su calidad o integridad.
- Sin model card detallada: no se documentan datos de entrenamiento, evaluación ni limitaciones específicas de esta conversión.
- Cuantización int4 RTN: la técnica round-to-nearest es la más básica y puede degradar la calidad respecto a métodos como GPTQ o AWQ, especialmente en modelos MoE y multimodales; no hay evaluación publicada del impacto.
- Licencia `other`: no se detalla el texto de la licencia, por lo que el uso comercial es incierto y requiere consultar el modelo base.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones específicas para esta conversión.
- Sesgos: no documentados en la información disponible.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Soporte limitado a `onnxruntime-genai`: no hay garantía de compatibilidad con otros runtimes, lo que restringe las opciones de despliegue.
- Fecha de creación futura (2026-12-10): la marca temporal del repositorio es posterior a la fecha actual, lo que puede indicar un error de metadatos o una publicación programada; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zoeyzhi/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-fp16-int4-rtn-hipep
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Documentación de onnxruntime-genai: no disponible en la información proporcionada
- Paper, blog o demo del modelo base: no disponible en la información proporcionada
