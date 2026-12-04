# SlayerLab/SlayLiq-1.7B

## Resumen

SlayLiq 1.7B es un modelo de lenguaje base de tipo causal, solo texto, desarrollado por SlayerLab (Fabryka AI) bajo el nombre de Arkadiusz Słota. Se trata de un experimento de preentrenamiento independiente que parte de inicialización aleatoria sobre un corpus propio de Fabryka AI, reutilizando la arquitectura y el tokenizador públicos de Liquid AI LFM3-1.7B-Base (revisión `7bca5038`). No se emplean los pesos del checkpoint público de Liquid para inicializar el entrenamiento; ese checkpoint se usa únicamente como referencia para comprobaciones de implementación y evaluación.

El modelo se encuentra en fase de entrenamiento en el momento de redactar esta ficha: el preentrenamiento arrancó el 4 de diciembre de 2026 a las 00:41 UTC sobre ocho GPU NVIDIA B300 en modalidad spot, con un contexto inicial de 4.096 tokens y 262.080 tokens de entrenamiento por actualización. La arquitectura de referencia combina capas de convolución corta con puertas, atención de ventana deslizante y atención global, con 24 capas en total y 1.728.801.536 parámetros entrenables.

La relevancia del proyecto es fundamentalmente investigadora: propone una receta reproducible (runner y packer publicados) para entrenar desde cero sobre la arquitectura LFM3 y propone una metodología de evaluación comparativa por bytes UTF-8 y por cómputo igualado. No se han publicado pesos, resultados de evaluación ni licencia de pesos, por lo que no es utilizable todavía en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido LFM3 (13 convoluciones cortas con puertas, 5 capas de atención de ventana deslizante, 6 capas de atención global), 24 capas |
| Parametros totales | 1.728.801.536 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en la primera fase de preentrenamiento; la configuración de referencia admite hasta 262.144, pero no se establece contexto entrenado ni validado |
| Tipos de cuantizacion | no disponible (no se han publicado pesos) |
| Idiomas soportados | no disponible (el corpus de Fabryka AI incluye textos en polaco e inglés segun la metodologia de evaluacion descrita) |
| Licencia | no disponible (la licencia de los pesos debe determinarse por separado de la del codigo, tokenizador y fuentes de entrenamiento de referencia) |
| Formato de pesos | no disponible (no se han liberado pesos) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño LFM3 de Liquid AI: 24 capas compuestas por 13 convoluciones cortas con puertas, 5 capas de atención de ventana deslizante y 6 capas de atención global, con 16 cabezas de consulta y 4 cabezas de clave/valor. El tokenizador de referencia define 125.033 identificadores de token, mientras que la matriz de embedding y salida atada tiene 128.000 filas. El runner contabilizó 1.728.801.536 parámetros entrenables. La configuración de referencia fija un contexto máximo de 262.144 tokens, aunque el autor advierte explícitamente que ese valor no constituye un contexto entrenado ni validado para SlayLiq.

El entrenamiento parte de inicialización aleatoria sobre el corpus de Fabryka AI, sin usar los pesos de Liquid. La primera fase corre a 4.096 tokens de contexto sobre ocho NVIDIA B300 spot, con 262.080 tokens por actualización según el registro de Fabryka Track. El informe técnico de LFM3 describe la secuenciación de etapas y longitudes de contexto de Liquid, pero no especifica optimizador, calendario de tasa de aprendizaje ni tamaño de lote del preentrenamiento original; las decisiones de SlayLiq en esos aspectos se documentarán a partir de la configuración ejecutada. Un corpus codificado con el tokenizador de Slayer no puede reutilizarse directamente como identificadores de token LFM3. Se publican un runner (`train_lfm3.py`) con reanudación desde checkpoints y un packer (`pack_lfm3.py`), junto con una validación en CPU que no cubre el entrenamiento CUDA/DDP a escala completa.

## Capacidades

- Generación de texto y completado de texto: uso previsto declarado por el autor.
- Modelo base sin alineación conversacional: no se declara capacidad de chat ni de instrucciones.
- Razonamiento de múltiples pasos: no disponible ni declarado.
- Tool calling / function calling: no declarado; el autor indica que no se reclama fiabilidad de herramientas antes de medirla.
- Capacidades de agente: no declaradas.
- Capacidades multilingües: no declaradas formalmente; la metodología de evaluación menciona textos en polaco e inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es solo texto.
- Rendimiento en contexto largo: no declarado ni medido.

## Casos de uso

- Investigación en preentrenamiento desde cero: el runner y el packer publicados permiten reproducir y auditar la receta de entrenamiento sobre la arquitectura LFM3, útil para estudiar efectos de tokenizador, escala y cómputo.
- Estudios comparativos de arquitectura: la metodología propuesta (bits por byte en textos retenidos de polaco e inglés, puntuaciones por tarea bajo un protocolo compartido de modelos base) sirve para aislar efectos de arquitectura frente a receta completa.
- Completado de texto en dominios controlados: una vez existan pesos, el uso previsto es completado de texto sobre documentos aprobados, adecuado para tareas de continuación sin requisitos de alineación.
- Evaluación de eficiencia de tokenizadores: con 125.033 identificadores de token y evaluación por bytes UTF-8, el modelo sirve para medir el impacto del vocabulario en la calidad por exposición igualada.
- Docencia y experimentación con arquitecturas híbridas: la combinación de convoluciones cortas con puertas y atención de ventana deslizante y global es un caso de estudio útil en cursos de arquitecturas de lenguaje.
- Base para ajuste fino posterior: al ser un modelo base sin alineación, puede servir como punto de partida para experimentos de ajuste supervisado o preferencias, siempre que se resuelva antes la licencia de los pesos.
- Reproducibilidad de infraestructura: el registro en Fabryka Track y la configuración de ocho B300 spot documentan un patrón de entrenamiento de bajo coste con reanudación desde checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se han liberado resultados de evaluación y que las puntuaciones publicadas del checkpoint de Liquid son referencias externas con un presupuesto de entrenamiento distinto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos publicados. Como referencia teórica para un modelo denso de 1,7B, la inferencia en FP16 requeriría del orden de 3,5 GB solo para pesos, y en cuantización de 4 bits alrededor de 1 GB, más memoria para caché KV y activaciones; estas cifras son estimaciones de orden de magnitud, no medidas del modelo.
- GPU recomendadas: el entrenamiento documentado usa ocho NVIDIA B300 spot. Para inferencia no hay recomendación del autor.
- GPU de consumo: no confirmado por el autor; por tamaño, un modelo de 1,7B cabría previsiblemente en GPU de consumo con cuantización, pero no hay validación publicada.
- Opciones de despliegue: no disponible; no se han publicado pesos en safetensors, GGUF ni ningún otro formato, por lo que no procede hablar de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| SlayLiq 1.7B | 1,7B | 4.096 en primera fase (config. de referencia hasta 262.144) | no disponible | no publicados |
| LiquidAI LFM3-1.7B-Base | 1,7B | 262.144 en configuración de referencia | según checkpoint de Liquid (consultar) | públicos en Hugging Face |
| Alternativas de ~1,7B de código abierto | ~1,5-2B | variable | variable | públicas |

La comparación directa con LFM3-1.7B-Base es la más pertinente, ya que SlayLiq reutiliza su arquitectura y tokenizador; sin embargo, el autor advierte que las comparaciones entre recetas completas no aíslan efectos de arquitectura cuando difieren tokenizador, escala u otros ajustes, y que las puntuaciones de Liquid corresponden a otro presupuesto de entrenamiento.

## Limitaciones y advertencias

- Modelo en entrenamiento: no hay pesos, resultados ni licencia de pesos publicados; no es apto para uso en producción.
- Sin alineación conversacional: no se ha aplicado RLHF ni DPO según la información disponible; no se declara capacidad de chat.
- Sin fiabilidad de herramientas ni de contexto largo: el autor indica que no se reclama ninguna de las dos antes de medirla.
- Contexto entrenado limitado: la primera fase usa 4.096 tokens; el máximo de 262.144 de la configuración de referencia no implica contexto entrenado ni validado.
- Riesgo de alucinación: inherente a un modelo base sin evaluación publicada; no cuantificado.
- Sesgos: no documentados; el corpus de Fabryka AI no se describe en composición ni filtrado en la información disponible.
- Idiomas: no se declara cobertura formal; la evaluación menciona polaco e inglés, sin garantías para otras lenguas.
- Licencia: la licencia de los pesos debe determinarse por separado de la del código, tokenizador y fuentes de entrenamiento de referencia; el uso comercial queda sin definir.
- Reproducibilidad parcial: el autor reconoce que el informe técnico de LFM3 no especifica optimizador, calendario de tasa de aprendizaje ni tamaño de lote, y que sus propias elecciones se documentarán a partir de la configuración ejecutada.
- Validación incompleta: la validación en CPU publicada no cubre el entrenamiento CUDA/DDP a escala completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/SlayLiq-1.7B
- Registro de entrenamiento en Fabryka Track: https://track.fabryka.ai/run/6987cf22-d57b-5566-8642-f2567f1c56ac
- Checkpoint de referencia LiquidAI/LFM3-1.7B-Base (revisión fijada): https://huggingface.co/LiquidAI/LFM3-1.7B-Base/tree/7bca5038823c0d0f14efe06439109354a10e014c
- Configuración de referencia: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/7bca5038823c0d0f14efe06439109354a10e014c/config.json
- Informe técnico de LFM3: https://arxiv.org/html/2612.00514v1#S5
