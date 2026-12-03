# prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview-NVFP4

## Resumen

OpenSCAD-Code-Qwen3.5-Preview-NVFP4 es una compilación cuantizada en NVFP4 del modelo OpenSCAD-Code-Qwen3.5-Preview, desarrollada por el usuario prithivMLmods. Se trata de un modelo multimodal de 9.653 millones de parámetros (9,65 B) derivado de Qwen3.5-9B y afinado mediante SFT sobre aproximadamente 11.000 muestras del dataset OpenSCAD-Code-to-3D-50K-HF. Su tarea principal es la generación de código OpenSCAD (`.scad`) a partir de descripciones en lenguaje natural, abarcando formas geométricas, componentes mecánicos, objetos funcionales y diseños estructurales paramétricos.

La relevancia de esta variante concreta reside en su cuantización NVFP4 (formato de punto flotante de 4 bits de NVIDIA) aplicada mediante `GPTQModifier` de llm-compressor, con el objetivo de reducir el uso de memoria y acelerar la inferencia en hardware Blackwell (SM120, GB202, B200, B300, RTX Pro 6000). El repositorio ocupa 9,4 GB e incluye pesos en safetensors, un modelo auxiliar de Multi-Token Prediction (MTP) para decodificación especulativa y el procesador multimodal para entradas de imagen y texto.

El modelo se publica como preview experimental: el propio autor advierte de que puede generar artefactos y de que aún está en entrenamiento, con una versión estable prevista. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-9B, con cabecera MTP para decodificación especulativa |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, esquema GPTQ con `weight_observer: imatrix_mse`, `block_size: 128`, `dampening_frac: 0.01`); se ignoran `lm_head` y las capas visuales (`re:.*visual.*`) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards: 4,99 GB + 3,89 GB) + `model_mtp.safetensors` (487 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con torre visual (procesador de imagen configurado en `processor_config.json`), y se afina sobre aproximadamente 11.000 muestras del dataset `prithivMLmods/OpenSCAD-Code-to-3D-50K-HF` para la tarea text-to-OpenSCAD. El pipeline declarado es `image-text-to-text`, por lo que admite entradas de imagen además de texto, aunque la model card no detalla la composición exacta del dataset de entrenamiento ni el número de tokens utilizados.

La innovación técnica principal es la cuantización NVFP4 con GPTQ: se aplica `GPTQModifier` sobre todas las capas `Linear` excepto `lm_head` y las capas visuales, usando calibración (`requires_calibration_data: true`) y un observador de pesos `imatrix_mse`. Además, el repositorio incluye un modelo auxiliar MTP (`model_mtp.safetensors`) que habilita decodificación especulativa para acelerar la generación. El autor declara explícitamente el soporte de speculative decoding mediante MTP.

## Capacidades

- Generación de código OpenSCAD (`.scad`) a partir de descripciones en lenguaje natural: formas geométricas, componentes mecánicos, objetos funcionales y diseños estructurales paramétricos.
- Modelado 3D paramétrico: producción de código CAD con parámetros ajustables.
- Entrada multimodal imagen-texto: el pipeline `image-text-to-text` y el procesador visual indican soporte de imágenes como entrada.
- Conversación multi-turno: incluye `chat_template.jinja` para formatear conversaciones.
- Decodificación especulativa mediante MTP para acelerar la generación.
- Inferencia compatible con Text Generation Inference (tag `text-generation-inference`) y endpoints compatibles.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Generación de piezas paramétricas para impresión 3D: el modelo traduce una descripción como "soporte para sensor con dos agujeros M3" a código `.scad` con variables ajustables, que el usuario renderiza y exporta a STL.
- Prototipado rápido de componentes mecánicos: ingenieros describen un componente y obtienen código OpenSCAD que pueden modificar manualmente antes de fabricar.
- Automatización de pipelines de diseño CAD: integración del modelo en un flujo que recibe especificaciones en texto y genera archivos `.scad` versionables en Git, dado que OpenSCAD es código de texto plano.
- Asistencia en educación técnica: generación de ejemplos de código paramétrico para enseñar modelado 3D y programación CAD.
- Generación de objetos decorativos o funcionales a partir de imágenes de referencia, aprovechando la entrada multimodal del pipeline image-text-to-text.
- Creación de bibliotecas de diseños estructurales reutilizables: el modelo puede producir código con módulos y parámetros que se reutilizan en proyectos mayores.
- Aceleración de la iteración en hardware Blackwell: al estar cuantizado en NVFP4, encaja en estaciones de trabajo con GPU RTX Pro 6000 o B200/B300 para generar múltiples variantes de diseño con menor huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman aproximadamente 8,88 GB en safetensors (4,99 GB + 3,89 GB) más 487 MB del modelo MTP; en la práctica se necesita algo más de 9-10 GB de VRAM para cargar pesos y estado de inferencia, aunque la cifra exacta no está publicada.
- GPU recomendadas: el modelo está orientado a hardware NVIDIA Blackwell con soporte NVFP4, es decir, SM120, GB202, B200, B300 y RTX Pro 6000, según los tags del repositorio.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; los tags apuntan exclusivamente a arquitecturas Blackwell profesionales y de centro de datos. No hay datos sobre funcionamiento en RTX 4090 u otras GPU sin soporte NVFP4 nativo.
- Opciones de despliegue: transformers (librería declarada), Text Generation Inference (tag `text-generation-inference`) y endpoints compatibles. No se mencionan llama.cpp, Ollama ni vLLM de forma explícita, aunque la cuantización se generó con llm-compressor, del ecosistema vLLM.
- Latencia y throughput: no disponibles. El modelo incluye MTP para decodificación especulativa, lo que debería reducir la latencia de generación en hardware compatible, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| OpenSCAD-Code-Qwen3.5-Preview-NVFP4 | 9,65 B | no disponible | NVFP4 | Apache 2.0 | Preview experimental, especializado en OpenSCAD, requiere hardware Blackwell |
| OpenSCAD-Code-Qwen3.5-Preview (modelo base) | no disponible | no disponible | pesos completos | Apache 2.0 | Modelo sin cuantizar del que deriva esta versión |
| Qwen3.5-9B | 9 B (aproximado) | no disponible | múltiples | no disponible en la información | Modelo base generalista de Alibaba |

No se dispone de datos de benchmarks ni de otros modelos especializados en generación de OpenSCAD en la información proporcionada para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Modelo experimental en preview: el autor advierte que puede generar artefactos y que sigue en entrenamiento; el código generado requiere inspección, depuración y refinamiento manual.
- Riesgo de alucinación: al ser un modelo de generación de código, puede producir código OpenSCAD sintácticamente válido pero geométricamente incorrecto o no compilable.
- Idioma: solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no publicada, lo que dificulta planificar tareas con descripciones o historiales largos.
- Hardware: la cuantización NVFP4 está pensada para GPU Blackwell; en hardware sin soporte nativo el rendimiento puede degradarse o la carga fallar.
- Sesgos: no se documentan sesgos específicos en la model card.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de benchmarks desaconsejan su uso en producción sin validación previa.
- Dataset de entrenamiento limitado (aproximadamente 11.000 muestras), lo que puede reducir la cobertura de dominios de diseño muy específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview-NVFP4
- Modelo base (sin cuantizar): https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/prithivMLmods/OpenSCAD-Code-to-3D-50K-HF
- llm-compressor (repositorio): https://github.com/vllm-project/llm-compressor
- Licencia Apache 2.0: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md
