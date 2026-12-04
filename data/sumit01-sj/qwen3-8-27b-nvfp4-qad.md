# sumit01-sj/Qwen3.8-27B-NVFP4-QAD

## Resumen

Qwen3.8-27B-NVFP4-QAD es una versión cuantizada del modelo Qwen3.8-27B de Alibaba, publicada por el usuario sumit01-sj en Hugging Face y derivada del trabajo de NVIDIA sobre su pipeline de optimización. El modelo aplica cuantización NVFP4 (formato de coma flotante de 4 bits con escalado por bloques) mediante Quantization-Aware Distillation (QAD) con NVIDIA ModelOpt v0.48.0, lo que permite reducir el peso del repositorio a 19,9 GB frente a los aproximadamente 55 GB que ocuparía el modelo en BF16. El objetivo es ofrecer un modelo listo para desplegar en sistemas de agentes, chatbots y RAG sin necesidad de cuantizar en el momento de la inferencia.

La arquitectura subyacente es un transformer autorregresivo de tipo `Qwen3_5ForConditionalGeneration` con 27.728.983.792 parámetros totales (dato real de los safetensors) y una ventana de contexto de hasta 262.144 tokens. La model card declara entradas multimodales (texto, imagen y vídeo) y salida exclusivamente textual, lo que sitúa al modelo en la categoría de modelos de lenguaje con capacidades de visión. La cuantización NVFP4 está pensada para hardware NVIDIA Blackwell, y los motores de inferencia soportados oficialmente son vLLM y SGLang.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo artefacto: cuantización de 4 bits con recuperación de precisión mediante destilación, contexto ultralargo de 256K y soporte multimodal de entrada. No obstante, conviene señalar que el repositorio no incluye resultados de benchmarks propios y que la licencia NVIDIA Open Model Agreement impone condiciones adicionales respecto al modelo base Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 27.728.983.792 |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | hasta 262.144 tokens (entrada y salida configurable) |
| Tipos de cuantizacion | NVFP4 (4 bits, escalado por bloques) con QAD; repo etiquetado como 8-bit en metadatos |
| Idiomas soportados | no disponible en la model card; datos de entrenamiento en inglés |
| Licencia | NVIDIA Open Model Agreement (modelo base Qwen3.8-27B bajo Apache 2.0) |
| Formato de pesos | safetensors (librería Model Optimizer) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parámetros basado en Qwen3.8-27B. La model card identifica la clase de red como `Qwen3_5ForConditionalGeneration`, lo que sugiere una variante de la familia Qwen3.5 con soporte de entradas multimodales (texto, imagen RGB y vídeo MP4/WebM). No se detalla en la información disponible si incorpora atención lineal, decodificación especulativa u otras innovaciones de eficiencia; tampoco se especifica la composición exacta del corpus original de Qwen, más allá de que el modelo base es de Alibaba.

El proceso de cuantización es el elemento diferencial. Se aplica NVFP4 mediante Quantization-Aware Distillation (QAD) con NVIDIA ModelOpt v0.48.0, usando como dataset de calibración Nemotron-Post-Training-Dataset-v3 (conversaciones multi-turno curadas por NVIDIA). El entrenamiento de destilación emplea Nemotron-Cascade-2-SFT-Data, con 1.260 millones de tokens en inglés que cubren matemáticas, ciencia, chat, seguimiento de instrucciones, seguridad, agentes conversacionales, ingeniería de software y tareas de agente de terminal. La receta combina datos automáticos, manuales y sintéticos, y la model card declara que no contiene datos personales. El resultado es una versión de 4 bits que, según el autor, recupera precisión respecto a la cuantización naïve, aunque no se publican métricas de esa recuperación.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento en dominios científicos y de posgrado (evaluado en GPQA Diamond).
- Seguimiento de instrucciones con restricciones estructuradas (IFBench).
- Codificación científica y de software (SciCode) y tareas de ingeniería.
- Razonamiento multimodal de entrada: texto, imagen y vídeo (MMMU Pro, configuración vision-only).
- Capacidades agénticas en entornos de terminal (Terminal-Bench 2.1).
- Recuperación en contexto largo (AA-LCR).
- Soporte de tool calling y function calling: no declarado explícitamente en la model card; los benchmarks agénticos sugieren compatibilidad, pero no se confirma en la información disponible.
- Modo thinking o etiquetas think: no mencionado en la información disponible.
- Capacidades multilingües: no declaradas; los datos de entrenamiento son en inglés.

## Casos de uso

- Agentes de terminal y automatización de DevOps: el modelo se evaluó en Terminal-Bench 2.1 y se entrenó con tareas de terminal, por lo que puede integrarse en pipelines que ejecutan comandos, interpretan salidas y corrigen errores en bucle.
- Asistentes de ingeniería de software: con contexto de 256K puede cargar repositorios medianos completos y razonar sobre múltiples ficheros; su entrenamiento en SciCode lo hace adecuado para código científico y numérico.
- RAG sobre documentación extensa: la ventana de 262.144 tokens permite inyectar manuales, contratos o bases de conocimiento sin troceado agresivo, reduciendo la pérdida de contexto en la recuperación.
- Análisis de documentos con imágenes y vídeo: al aceptar entradas RGB y MP4/WebM, puede procesar capturas, diagramas o clips junto a texto para tareas de inspección y resumen multimodal.
- Atención al cliente automatizada: conversaciones multi-turno con memoria larga y datos de entrenamiento específicos de chat y seguridad; requiere validación adicional con datos del dominio según la propia model card.
- Evaluación de razonamiento científico: útil como componente en pipelines de verificación de respuestas de posgrado en biología, física y química, dado el entrenamiento en ciencia y la evaluación en GPQA Diamond.
- Despliegue en clústeres Blackwell con vLLM o SGLang: pensado para servir en producción con throughput alto gracias a los pesos de 4 bits y al soporte nativo de estos motores.

## Benchmarks y rendimiento

La model card enumera los conjuntos de evaluación utilizados (GPQA Diamond, IFBench, MMMU Pro, SciCode, Terminal-Bench 2.1 y AA-LCR), pero no incluye las puntuaciones obtenidas. No se han publicado resultados numéricos de benchmarks en la información disponible, por lo que no es posible presentar una tabla comparativa sin inventar datos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan aproximadamente 14 GB (27,7B parámetros a 4 bits); con overhead de activaciones, KV cache y contexto largo, se recomienda reservar al menos 24-32 GB para contextos moderados y bastante más para 256K tokens.
- GPU recomendadas: NVIDIA Blackwell (GB300 es el hardware de prueba declarado); el formato NVFP4 no está soportado de forma nativa en generaciones anteriores.
- GPU de consumo: no se garantiza compatibilidad con RTX 4090 (Ada Lovelace) ni anteriores, ya que NVFP4 requiere soporte de hardware Blackwell; no se confirma en la información disponible el soporte en RTX 50xx.
- Opciones de despliegue: vLLM y SGLang son los motores declarados; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo afirma que el modelo está optimizado para sistemas acelerados por GPU NVIDIA con CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVFP4-QAD (este) | 27,7B | 262.144 | NVFP4 + QAD | NVIDIA Open Model Agreement | Hugging Face (repo de terceros) |
| Qwen3.8-27B (base) | 27B | no disponible | BF16 | Apache 2.0 | Hugging Face (Qwen) |
| Versión oficial NVIDIA Qwen3.8-27B-NVFP4-QAD | 27B | 262.144 | NVFP4 + QAD | NVIDIA Open Model Agreement | Hugging Face (nvidia) |

No se dispone de datos de benchmarks del modelo base ni de la versión oficial de NVIDIA en la información proporcionada, por lo que no es posible comparar rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks del modelo cuantizado; la recuperación de precisión tras QAD no está cuantificada en la información disponible.
- El repositorio pertenece a un usuario tercero (sumit01-sj) y no a NVIDIA; la model card indica que la versión oficial se publicó en `nvidia/Qwen3.8-27B-NVFP4-QAD`, por lo que conviene verificar la procedencia antes de usar en producción.
- La licencia NVIDIA Open Model Agreement impone condiciones adicionales a la Apache 2.0 del modelo base; es necesario revisar los términos de uso comercial antes del despliegue.
- El formato NVFP4 está limitado a hardware NVIDIA Blackwell; no es portable a GPUs de generaciones anteriores ni a aceleradores de otros fabricantes.
- Los datos de entrenamiento de la destilación son en inglés; el soporte multilingüe no está declarado y podría degradarse respecto al modelo base.
- Riesgo de alucinación inherente a modelos de 27B en tareas de razonamiento abierto; la model card recomienda pruebas específicas de caso de uso siguiendo la metodología V-model.
- El contexto de 256K implica un coste elevado de KV cache y posibles degradaciones en la recuperación de información en posiciones intermedias, no evaluadas en la información disponible.
- La etiqueta de metadatos indica "8-bit" mientras la model card describe NVFP4; esta discrepancia debe resolverse inspeccionando los safetensors antes de asumir un tamaño de pesos concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sumit01-sj/Qwen3.8-27B-NVFP4-QAD
- Versión oficial NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Blog de NVIDIA sobre Quantization-Aware Training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset de calibración Nemotron-Post-Training-Dataset-v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Dataset de entrenamiento Nemotron-Cascade-2-SFT-Data: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-SFT-Data
