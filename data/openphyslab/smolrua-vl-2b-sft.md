# OpenPhysLab/SmolRUA-VL-2B-SFT

## Resumen

SmolRUA-VL-2B-SFT es un ajuste fino supervisado (SFT) del modelo base LiquidAI/LFM3-VL-2B, publicado por el laboratorio OpenPhysLab con el pipeline declarado `robotics`. Se trata de un modelo multimodal de visión-lenguaje orientado a la manipulación robótica en el entorno de benchmark LIBERO, con un total de 1.918.181.888 parámetros de pesos y un repositorio de 3,9 GB en formato safetensors.

El checkpoint publicado corresponde al paso 85.157 del proceso de SFT e incluye los pesos ajustados junto con el modelo, el tokenizador y los ficheros de procesador necesarios para su carga. Según la model card, obtiene 1.791/2.000 (89,55 %) en la suite estándar de LIBERO, aunque el manifiesto de entrenamiento contiene 1.774 de los 2.000 estados iniciales de evaluación, por lo que existe solapamiento entre entrenamiento y evaluación. El modelo se distribuye bajo la licencia LFM Open License v1.0, heredada del modelo base, con términos de redistribución y uso propios.

Su relevancia es acotada: se trata de una publicación muy reciente (24 de diciembre de 2026) sin descargas ni likes en el Hub, sin idiomas declarados y con arquitectura propietaria documentada solo por referencia al modelo base. Resulta interesante como referencia de ajuste fino multimodal para robótica, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_vl (etiqueta del Hub); detalles internos no disponibles. Requiere `custom_code` y `trust_remote_code` |
| Parametros totales | 1.918.181.888 (metadatos de pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican conversiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`license_name: lfm1.0`, `license: other`) |
| Formato de pesos | safetensors, con ficheros de modelo, tokenizador y procesador |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia LFM3-VL de LiquidAI, identificada en el Hub con la etiqueta `lfm3_vl`. No se detallan en la información disponible el tipo de bloque (transformer denso, híbrido o MoE), la longitud de contexto, el número de capas ni la ICD de atención. El tamaño de pesos (1.918.181.888 parámetros) es coherente con la denominación "2B" del modelo base, si bien no se especifica qué fracción corresponde al codificador visual.

El entrenamiento consistió en un ajuste fino supervisado sobre LiquidAI/LFM3-VL-2B hasta el paso 85.157, orientado a tareas del benchmark LIBERO. La model card indica que el manifiesto de entrenamiento incluye 1.774 de los 2.000 estados iniciales de la evaluación estándar de LIBERO, lo que implica fuga de datos entre el conjunto de entrenamiento y el de evaluación. La evaluación de 2.000 muestras se repartió entre dos máquinas con el mismo checkpoint y protocolo. No se informa del número de tokens, de la composición del dataset, de si hubo RLHF o DPO, ni de técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Percepción visual y comprensión de instrucciones multimodales (visión-lenguaje), inferidas del pipeline `robotics` declarado y del modelo base LFM3-VL.
- Política de acciones para manipulación robótica en el benchmark LIBERO: el checkpoint se ha ajustado específicamente para generar acciones o predicciones de la tarea en dicho entorno.
- Carga con código personalizado: el repositorio requiere `custom_code` y probablemente `trust_remote_code` para instanciar el modelo y el procesador.
- No se documentan capacidades de tool calling, function calling ni de agentes multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de audio, vídeo ni de percepción 3D.
- El soporte multilingüe no se declara y la lista de idiomas figura como no disponible.

## Casos de uso

- Investigación en manipulación robótica con LIBERO: el checkpoint puede desplegarse como política de evaluación sobre el entorno estándar de LIBERO para reproducir el protocolo de 2.000 tareas iniciales descrito en el dataset de rollouts, comparando frente a otros ajustes del mismo modelo base.
- Reproducción y auditoría de resultados: al publicarse el dataset de rollouts y el número exacto de paso (85.157), el modelo sirve para auditar la cifra de 89,55 % y medir el efecto de la fuga de datos detectada en el manifiesto.
- Línea base para ajustes posteriores: se puede partir de SmolRUA-VL-2B-SFT como punto de inicio de nuevos SFT sobre tareas robóticas distintas, aprovechando el tokenizador y procesador incluidos en el repositorio.
- Estudio de políticas visión-lenguaje en entornos simulados: como modelo de 1,9B parámetros, cabe en una única GPU de consumo para experimentación con rollouts cortos, lo que permite ciclos rápidos de evaluación.
- Análisis de distribución y cobertura de datos: los 1.774 estados de entrenamiento frente a 2.000 de evaluación permiten estudiar cómo varía el rendimiento en el subconjunto no visto (226 estados), útil para medir generalización real.
- Docencia y formación en ajuste fino multimodal: el repositorio combina pesos safetensors, tokenizador y procesador con licencia explícita, lo que lo convierte en un ejemplo práctico de exportación de un SFT sobre un modelo base con `custom_code`.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| LIBERO estándar | Éxito en 2.000 muestras | 1.791/2.000 (89,55 %) | Evaluación repartida en dos máquinas; el manifiesto de entrenamiento incluye 1.774 de los 2.000 estados iniciales |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se dispone de comparativas cuantitativas con otros checkpoints del mismo modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, los 1.918.181.888 parámetros equivalen a unos 3,8 GB de pesos; con el estado de activaciones y el codificador visual, el requisito práctico ronda los 5-6 GB en bf16 y los 2,5-3,5 GB en cuantización de 8 bits.
- GPU recomendadas: el modelo cabe holgadamente en una NVIDIA RTX 4090 (24 GB), una RTX 3090 (24 GB) o incluso en GPUs de 8-12 GB en cuantización, por lo que también plantea uso en A100 o H100 sin necesidad de paralelismo.
- Cabría en GPU de consumo: sí, en las gamas de 8 GB o superiores con cuantización, y en 16 GB sin cuantizar.
- Opciones de despliegue: al requerir `custom_code` para `lfm3_vl`, no es un modelo directamente soportado por vLLM, TGI o llama.cpp sin trabajo previo de conversión. La vía realista es cargarlo con `transformers` y `trust_remote_code=True`, con el procesador incluido en el repositorio.
- Latencia y throughput: no disponibles; no se publican cifras de tiempo por paso ni de frecuencia de acciones en LIBERO.
- Nota adicional: el peso del repositorio (3,9 GB) excede el tamaño estricto de los pesos en bf16, lo que sugiere ficheros adicionales de procesador, tokenizador o copias duplicadas de pesos; conviene verificar el contenido del repo antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenPhysLab/SmolRUA-VL-2B-SFT | 1.918.181.888 | no disponible | 89,55 % (1.791/2.000) con solapamiento de 1.774 estados | LFM Open License v1.0 | Hugging Face, 0 descargas, 0 likes |
| LiquidAI/LFM3-VL-2B (base) | ~2B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |
| Otros ajustes LIBERO de la familia LFM3-VL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables de la misma categoría en la información proporcionada, más allá del modelo base citado.

## Limitaciones y advertencias

- Fuga de datos en la evaluación: 1.774 de los 2.000 estados iniciales de la evaluación estándar de LIBERO están presentes en el manifiesto de entrenamiento, de modo que la cifra de 89,55 % no puede interpretarse como rendimiento en tareas no vistas. El subconjunto no contaminado es de 226 estados.
- Evaluación distribuida: las 2.000 muestras se repartieron entre dos máquinas con el mismo checkpoint y protocolo; no se documenta la reproducibilidad exacta ni la varianza entre ejecuciones.
- Licencia no comercial por defecto: se aplica la LFM Open License v1.0, que establece términos propios de redistribución y uso; es necesario revisar el fichero LICENSE antes de cualquier uso comercial o de redistribución del checkpoint modificado.
- `custom_code`: el modelo requiere ejecutar código del repositorio (`trust_remote_code`), lo que implica una superficie de riesgo de seguridad en producción y una carga de mantenimiento asociada al código del autor.
- Metadatos incompletos: no se declaran idiomas, contexto, cuantizaciones ni el tipo de arquitectura interna; el modelo no es apto como referencia sin inspeccionar el código del repo.
- Acotado al dominio robótico: aunque el modelo base es visión-lenguaje, este checkpoint se ha ajustado para LIBERO; no hay evidencia de rendimiento en conversación general, generación de código, matemáticas u otras tareas.
- Riesgo de sobreajuste: 85.157 pasos de SFT sobre un modelo de ~2B, con posible coincidencia entre datos de entrenamiento y evaluación, elevan el riesgo de memorización de la distribución LIBERO y de degradación de capacidades generales del modelo base.
- Sin validación de comunidad: 0 descargas y 0 likes a fecha de creación; no existen terceros que hayan reproducido el resultado ni su uso.
- No se documentan sesgos ni alucinaciones específicas del ajuste, pero ninguna de las dos cuestiones está evaluada en la información disponible.
- Sin soporte declarado de herramientas ni de agentes: no debe asumirse capacidad de tool calling en este checkpoint.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/OpenPhysLab/SmolRUA-VL-2B-SFT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Dataset de rollouts: https://huggingface.co/datasets/OpenPhysLab/SmolRUA-VL-2B-SFT-LIBERO
- Licencia declarada (fichero LICENSE en el repo): https://huggingface.co/OpenPhysLab/SmolRUA-VL-2B-SFT/blob/main/LICENSE
