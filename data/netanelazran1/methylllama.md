# netanelazran1/MethylLlama

## Resumen

MethylLlama es un encoder Transformer preentrenado para perfiles de metilación del ADN en arrays, desarrollado por netanelazran1 y publicado en Hugging Face bajo licencia Apache 2.0. Resuelve el problema de representar de forma genérica perfiles epigenéticos de alta dimensión (miles de sitios CpG por muestra) mediante un objetivo de autoentrenamiento denominado Whole-CpG Encoder–Decoder (WCED). El paquete incluye además cinco modelos fine-tuned para predicción de edad cronológica, uno por cada fold de validación cruzada.

El modelo tiene 16,6 M de parámetros y una arquitectura compacta de 6 capas con hidden size 256, 4 cabezas de atención, SwiGLU de dimensión 512 y RMSNorm. La innovación principal es el uso de embeddings posicionales rotatorios (RoPE) guiados por el rango genómico de cada CpG, lo que permite introducir la posición genómica real como señal posicional. Es relevante porque ofrece una base preentrenada reutilizable para tareas epigenéticas (edad, tejido, enfermedad) sin necesidad de entrenar desde cero sobre paneles de decenas de miles de CpG.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco se han publicado benchmarks ni la longitud de contexto en el material proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-norm, 6 capas, hidden 256, 4 cabezas, SwiGLU 512, RMSNorm, RoPE guiado por rango genómico |
| Parametros totales | 16,6 M (encoder) + cabeza de edad 256 → 128 → 64 → 1 en los checkpoints fine-tuned |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada variable según panel: 49.156 CpG en preentrenamiento, 21.368 CpG en downstream) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo sobre datos genómicos, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch Lightning (.ckpt), con tensores y hiperparámetros; carga con `weights_only=False` |

## Arquitectura y entrenamiento

MethylLlama es un encoder Transformer de 6 capas con normalización previa (pre-norm), hidden size de 256, 4 cabezas de atención, capa feed-forward SwiGLU de dimensión 512 y RMSNorm. La señal posicional no es una posición secuencial arbitraria, sino el rango genómico de cada sitio CpG, inyectado mediante embeddings posicionales rotatorios (RoPE). La representación de muestra se obtiene mediante pooling de la salida CLS. Sobre esa representación se añade una cabeza de edad con arquitectura 256 → 128 → 64 → 1 en los modelos fine-tuned.

El preentrenamiento utiliza el objetivo Whole-CpG Encoder–Decoder (WCED), que reconstruye el perfil completo de CpG a partir de la representación codificada. El checkpoint publicado corresponde a la época 85, seleccionada por menor pérdida de reconstrucción en validación. El panel de preentrenamiento contiene 49.156 CpG y el panel downstream 21.368 CpG; cada uno requiere su fichero de rangos genómicos (`cpg_genomic_rank.npy` y `cpg_genomic_rank_finetune.npy`). No se especifica el número de tokens, el volumen de muestras ni el uso de RLHF/DPO.

## Capacidades

- Representación de perfiles de metilación de ADN en arrays mediante un encoder Transformer con posición genómica real.
- Reconstrucción de perfiles completos de CpG gracias al objetivo WCED.
- Predicción de edad cronológica mediante cinco modelos fine-tuned (un fold por checkpoint).
- Extracción de embeddings de muestra (pooled CLS) reutilizables para tareas downstream epigenéticas.
- Tokenización de sitios CpG mediante un vocabulario de 49.161 entradas (`MultiFieldTokenizer`).
- No orientado a generación de texto, código, visión, tool calling ni agentes.

## Casos de uso

- Predicción de edad cronológica a partir de arrays de metilación: se usan los checkpoints `finetuned_age/fold*.ckpt` directamente sobre el panel de 21.368 CpG con sus rangos genómicos.
- Validación cruzada de modelos de reloj epigenético: los cinco folds permiten evaluar variabilidad y robustez de la predicción sin reentrenar.
- Extracción de embeddings para clasificación downstream (tejido, enfermedad, respuesta a tratamiento): se congela el encoder preentrenado y se entrena una cabeza ligera sobre el vector CLS.
- Aprendizaje por transferencia en cohortes pequeñas: al partir de un encoder preentrenado con WCED sobre 49.156 CpG, se reduce la necesidad de datos etiquetados en estudios con pocas muestras.
- Control de calidad y detección de anomalías en perfiles de metilación: la pérdida de reconstrucción del objetivo WCED puede usarse como señal de desviación respecto a los patrones aprendidos.
- Investigación en epigenética computacional: el modelo sirve como línea base reproducible (pesos con checksums SHA-256) para comparar nuevos objetivos de preentrenamiento.
- Integración en pipelines de análisis bioinformático en PyTorch: los checkpoints se cargan desde el paquete del repositorio y se aplican con el tokenizador incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el encoder de 16,6 M de parámetros; el repositorio completo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libres.
- Opciones de despliegue: PyTorch/PyTorch Lightning nativo mediante el paquete del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MethylLlama | 16,6 M | no disponible | Metilación de ADN / edad epigenética | Apache 2.0 | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en el material proporcionado.

## Limitaciones y advertencias

- El modelo está restringido a perfiles de arrays de metilación; no procesa texto ni otras modalidades.
- Los inputs deben usar los ficheros de rangos genómicos correspondientes al panel exacto (49.156 CpG en preentrenamiento, 21.368 en downstream); usar el fichero equivocado invalida la posición genómica.
- Los checkpoints se cargan con `weights_only=False` porque contienen objetos Python además de tensores; deben tratarse como datos no confiables si provienen de terceros.
- No hay benchmarks ni métricas de rendimiento publicadas, por lo que no es posible evaluar su precisión frente a alternativas.
- No se especifican datos de entrenamiento (tamaño, origen, sesgos de población), lo que limita la evaluación de generalización a cohortes diversas.
- La cita académica aún no está disponible ("To be added with the preprint").
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/netanelazran1/MethylLlama
- Repositorio GitHub: https://github.com/netanelazran11/MethylLlama
- Paper: no disponible (pendiente de preprint)
