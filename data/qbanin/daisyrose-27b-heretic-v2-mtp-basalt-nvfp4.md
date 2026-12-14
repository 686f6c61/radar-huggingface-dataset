# QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-NVFP4

## Resumen

DaisyRose-27B-Heretic-v2-MTP-Basalt-NVFP4 es un pack de inferencia del modelo DaisyRose-27B-Heretic-v2-MTP, un finetune denso de 27.000 millones de parametros basado en la arquitectura qwen35 (derivada de Qwen3.5) que incorpora una cabeza de prediccion multi-token (MTP) y un codificador de vision (mmproj). El pack lo publica el usuario QBANIN a partir del checkpoint BF16 original de kelsey1337, y no es un checkpoint estandar de Hugging Face: es un fichero unico en formato `.basalt` que carga directamente el motor de inferencia Basalt, optimizado para GPUs Blackwell.

La relevancia de esta publicacion es fundamentalmente de infraestructura: demuestra el pipeline de cuantizacion NVFP4 (FP4 de 4 bits) sobre las matrices MLP de un modelo de 27B, manteniendo las matrices de atencion en Q8_0 y los embeddings en BF16. El pack ocupa aproximadamente 20,5 GB, lo que lo situa en el rango de una unica GPU consumer de gama alta con suficiente VRAM, y aprovecha los tensor cores FP4 de arquitecturas sm_120 (RTX 5090) para maximizar el throughput.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base, los datos utilizados, los idiomas soportados ni resultados de benchmarks. La ficha refleja exclusivamente lo que la model card del pack documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (basada en Qwen3.5), transformer denso con cabeza MTP y vision (mmproj) |
| Parametros totales | 27B (denso) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4_PLANES (FP4, 4 bits) en matrices MLP; Q8_0 (int8) en matrices de atencion; BF16 en embeddings y GDN alpha/beta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack de motor Basalt, fichero unico); no compatible con safetensors ni GGUF |
| Tamano del pack | ~20,5 GB |
| SHA-256 | d33a63f43887dae89c0e06ca2d56df6b4b4717c045ba777f2cc3ce04b95d6b29 |
| Modelo base | kelsey1337/DaisyRose-27B-Heretic-v2-MTP (finetune BF16) |
| Hardware requerido | GPU Blackwell (sm_120), p. ej. RTX 5090 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27B parametros con arquitectura qwen35, que incluye una cabeza de prediccion multi-token (MTP) identificada como blk.64 en el pack, y un proyector de vision (mmproj) que habilita entrada multimodal. La presencia de tensores GDN alpha/beta sugiere componentes de atencion lineal o mecanismos gated dentro de la arquitectura, aunque la model card no detalla su funcion exacta.

El pack en si no aporta informacion sobre el entrenamiento del modelo base: no se documentan el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o similares. La unica informacion tecnica sobre el proceso de cuantizacion es que las matrices MLP se convirtieron de BF16 a NVFP4 (4 bits) mediante el conversor de Basalt (`convert.py --checkpoint ... --head nvfp4`), mientras que las matrices de atencion se mantuvieron en Q8_0 y los embeddings en BF16. La innovacion tecnica destacable es el uso de FP4 nativo en tensor cores Blackwell para las capas FFN, lo que reduce el tamano del pack a ~20,5 GB y acelera la inferencia en sm_120.

## Capacidades

- Generacion de texto y razonamiento: modelo denso de 27B orientado a tareas generativas generales.
- Procesamiento de vision: incluye tensores mmproj, por lo que el modelo base soporta entrada de imagenes.
- Prediccion multi-token (MTP): la cabeza MTP permite decodificacion especulativa o generacion de varios tokens por paso, mejorando el throughput.
- Tool calling / function calling: no documentado en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingues: no documentadas; no disponible.
- Modo thinking: no documentado; no disponible.

## Casos de uso

- Despliegue en estaciones con RTX 5090: el pack esta disenado para cargarse directamente con el motor Basalt en GPUs Blackwell, lo que permite ejecutar un modelo de 27B en una unica GPU consumer de gama alta con un fichero de ~20,5 GB.
- Inferencia de baja latencia con FP4: gracias al uso de tensor cores FP4 en las matrices MLP, es adecuado para escenarios interactivos donde prima el throughput sobre la maxima fidelidad numerica.
- Tareas multimodales: al incluir los tensores mmproj, puede emplearse en pipelines de descripcion de imagenes o respuesta a preguntas sobre documentos visuales, siempre que el motor Basalt exponga esa capacidad.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran contrastar NVFP4 frente a Q8_0 o F8_E4M3 del mismo modelo (publicados por el mismo autor) en terminos de calidad y velocidad.
- Prototipado de generacion asistida por MTP: la cabeza multi-token permite experimentar con decodificacion especulativa en entornos de investigacion.
- Entornos de desarrollo con licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales internos sin restricciones de copyleft, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~20,5 GB solo para los pesos del pack, mas overhead de contexto y buffers del motor; se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: RTX 5090 (sm_120) es el objetivo principal; cualquier GPU Blackwell con suficiente VRAM. No hay soporte documentado para arquitecturas anteriores (Ampere, Hopper) en este formato NVFP4.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) y previsiblemente en futuras Blackwell consumer de gama alta.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt run <fichero>.basalt`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un formato estandar.
- Latencia y throughput: no disponibles; la model card solo afirma que NVFP4 es la cuantizacion mas rapida de las tres soportadas en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-Heretic-v2-MTP NVFP4 (este) | 27B denso | no disponible | `.basalt` | Apache 2.0 | Basalt, GPU Blackwell |
| DaisyRose-27B-Heretic-v2-MTP Basalt Q8_0 | 27B denso | no disponible | `.basalt` | Apache 2.0 | Basalt, GPU Blackwell (~30,4 GB) |
| DaisyRose-27B-Heretic-v2-MTP Basalt F8_E4M3 | 27B denso | no disponible | `.basalt` | Apache 2.0 | Basalt, GPU Blackwell (~30 GB) |
| DaisyRose-27B-Heretic-v2-MTP (BF16) | 27B denso | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face, transformers |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor, ya que no se dispone de datos de rendimiento ni de modelos externos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Formato no estandar: el pack `.basalt` solo se carga con el motor Basalt y requiere GPU Blackwell (sm_120); no funciona con transformers, vLLM, llama.cpp ni Ollama.
- Perdida de precision: la cuantizacion FP4 de las matrices MLP puede degradar la calidad respecto al checkpoint BF16 original, especialmente en tareas de razonamiento numerico o codigo.
- Falta de documentacion del modelo base: no se conocen datos de entrenamiento, sesgos, idiomas ni rendimiento, lo que dificulta evaluar su idoneidad en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no documentados; no disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base kelsey1337/DaisyRose-27B-Heretic-v2-MTP, ya que el pack es una derivacion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.
- Integridad: se proporciona un SHA-256 para verificar el fichero; conviene comprobarlo antes de cargarlo.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-NVFP4
- Modelo base: https://huggingface.co/kelsey1337/DaisyRose-27B-Heretic-v2-MTP
- Variante Q8_0: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-Q8_0
- Variante F8_E4M3: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-MTP-Basalt-F8_E4M3
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt: https://github.com/jesdga95/basalt/tree/main/docs
