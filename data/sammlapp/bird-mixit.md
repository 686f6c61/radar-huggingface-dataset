# sammlapp/bird-mixit

## Resumen

Bird-MixIt es un modelo de separación de fuentes de audio no supervisada orientado a bioacústica, desarrollado por Tom Denton, Scott Wisdom y John R. Hershey en Google Research. Su propósito es aislar las vocalizaciones de aves individuales a partir de grabaciones ambientales de campo, donde múltiples cantos se solapan con ruido de fondo. El modelo se entrena con mixture invariant training (MixIT), una técnica que no requiere datos de referencia separados por fuente, lo que resulta especialmente útil en bioacústica, donde etiquetar grabaciones es caro y difícil.

Esta ficha corresponde a `sammlapp/bird-mixit`, una copia no oficial del checkpoint original alojada en Hugging Face para descarga estable y versionada dentro del zoo de modelos de bioacústica. El autor original es Google Research y el checkpoint se distribuye bajo licencia Apache 2.0. El repositorio ocupa aproximadamente 0,2 GB y no incluye pipeline declarado, idiomas ni métricas de rendimiento publicadas en la información disponible.

El modelo opera sobre audio muestreado a 22,05 kHz y existe en dos variantes: una con 4 fuentes de salida y otra con 8 fuentes de salida. Su relevancia actual radica en que permite mejorar tareas posteriores de clasificación de aves al reducir la interferencia entre cantos solapados, según el propio artículo de ICASSP 2022 asociado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de separación de fuentes entrenada con mixture invariant training (MixIT); arquitectura interna exacta no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio); ventana de entrada no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint de TensorFlow (formato original de Google Research); formato exacto de los ficheros no disponible |

## Arquitectura y entrenamiento

El modelo se basa en separación de fuentes de audio mediante mixture invariant training (MixIT), presentada por Wisdom et al. en NeurIPS 2020. MixIT entrena la red mezclando mezclas de audio ya existentes para generar mezclas aún más complejas, y obliga al modelo a separar fuentes sin disponer de referencias limpias por fuente. Esto permite aprovechar grandes volúmenes de grabaciones de campo sin anotación, algo crítico en bioacústica.

El checkpoint fue entrenado específicamente sobre grabaciones ambientales de cantos de aves, según la descripción de Google Research, y asume entrada de audio a 22,05 kHz. Existen dos configuraciones: 4 fuentes de salida y 8 fuentes de salida. La información disponible no detalla el número de tokens de audio, la composición exacta del dataset, ni si se aplicaron etapas de refinamiento posteriores. El trabajo asociado (Denton, Wisdom y Hershey, ICASSP 2022) demuestra que la separación no supervisada mejora la clasificación posterior de especies de aves.

## Capacidades

- Separación de fuentes de audio en grabaciones ambientales con cantos de aves solapados.
- Generación de hasta 4 u 8 pistas de salida separadas según la variante del checkpoint.
- Funcionamiento no supervisado: no requiere pistas de referencia limpias por fuente durante el entrenamiento.
- Procesamiento de audio a 22,05 kHz.
- Mejora de tareas posteriores de clasificación de aves al reducir la interferencia entre cantos (según el artículo asociado).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.
- No es un modelo de lenguaje ni un modelo multimodal de texto; sus capacidades se limitan al dominio de audio bioacústico.

## Casos de uso

- Monitorización de biodiversidad: procesar grabaciones pasivas de sensores acústicos en campo para aislar cantos individuales y facilitar el conteo de especies por zona y periodo.
- Preprocesado para clasificación de aves: usar las pistas separadas como entrada a un clasificador de especies, reduciendo el solapamiento que degrada la precisión en grabaciones densas.
- Estudios de comportamiento y ecología acústica: separar vocalizaciones de individuos concretos para analizar patrones de canto, frecuencia y solapamiento temporal.
- Limpieza de datasets de bioacústica: generar versiones separadas de grabaciones ruidosas para aumentar la calidad de corpus de entrenamiento de otros modelos.
- Evaluación de sensores y despliegues: comparar la calidad de separación entre distintas ubicaciones o configuraciones de micrófono a partir de las pistas generadas.
- Investigación en separación de fuentes: servir como referencia o línea base para experimentos con MixIT y variantes en dominios bioacústicos.
- Docencia y reproducción de resultados: al estar alojado de forma versionada, permite reproducir experimentos del artículo original con una descarga estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,2 GB) sugiere un modelo relativamente ligero, pero no se confirma el consumo de memoria en ejecución.
- GPU recomendadas: no disponibles en la información proporcionada; el código original de Google Research está pensado para ejecutarse en TensorFlow, típicamente sobre GPU.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del checkpoint es plausible que quepa en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: el código de referencia está en el repositorio `google-research/sound-separation` (TensorFlow). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Fuentes de salida | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bird-MixIt (este) | Separación de audio bioacústico | 4 u 8 | MixIT no supervisado | Apache 2.0 | Checkpoint en Hugging Face y Google Cloud |
| MixIT genérico (Wisdom et al., 2020) | Separación de audio general | Configurable | MixIT no supervisado | Según implementación | Código de investigación |
| Modelos supervisados de separación de habla | Separación de audio | Variable | Supervisado con referencias | Variable | Diversos repositorios |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Copia no oficial: este repositorio es una réplica alojada por un tercero; la fuente autoritativa es el checkpoint de Google Cloud y el repositorio de Google Research.
- Entrenado específicamente para cantos de aves; su comportamiento en otros dominios de audio no está garantizado.
- Modelo no supervisado: la asignación de pistas de salida a fuentes reales puede ser arbitraria y requerir postprocesado.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- No se documentan sesgos, tasas de alucinación ni métricas de calidad en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene citar los artículos [1] y [2] según solicita el autor original.
- El repositorio no declara pipeline ni idiomas; la integración en producción requiere adaptar el código de referencia de TensorFlow.

## Enlaces

- Hugging Face: https://huggingface.co/sammlapp/bird-mixit
- Código de referencia (Google Research): https://github.com/google-research/sound-separation/blob/master/models/bird_mixit/README.md
- Checkpoints originales en Google Cloud: `gs://gresearch/sound_separation/bird_mixit_model_checkpoints`
- Artículo MixIT (NeurIPS 2020): Wisdom, Tzinis, Erdogan, Weiss, Wilson, Hershey, "Unsupervised Sound Separation Using Mixture Invariant Training".
- Artículo bioacústico (ICASSP 2022): Denton, Wisdom, Hershey, "Improving Bird Classification with Unsupervised Sound Separation".
