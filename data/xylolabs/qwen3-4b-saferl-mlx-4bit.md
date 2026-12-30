# Xylolabs/Qwen3-4B-SafeRL-MLX-4bit

## Resumen

Qwen3-4B-SafeRL-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs el 3 de diciembre de 2026 y actualizada el 28 de diciembre del mismo año. Se trata de un checkpoint orientado a generación de texto y conversación, pensado para ejecutarse con la librería mlx-lm sobre hardware de Apple Silicon (series M de Apple), donde el formato MLX ofrece un rendimiento nativo superior al de otras rutas de inferencia.

El modelo hereda la arquitectura Qwen3 del modelo base: un transformer de 4.000 millones de parámetros con una ventana de contexto de 32.000 tokens, según indica la model card. El sufijo "SafeRL" del modelo base apunta a un ajuste posterior mediante refuerzo con criterios de seguridad, orientado a reducir respuestas dañinas o inseguras en entornos conversacionales.

Su relevancia práctica radica en la relación entre tamaño y fidelidad: los pesos ocupan 2,318 GB en disco, frente a los 4,274 GB de la versión de 8 bits del mismo autor, con una divergencia media de KL de 0,0644 y un 89,1 % de acuerdo top-1 respecto al modelo en BF16. Licenciado bajo Apache 2.0, permite uso comercial y redistribución sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizado a 4 bits en formato MLX |
| Parametros totales | 4B (heredados del modelo base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 4 bits MLX (<4,5 bpw); el autor publica tambien versiones de 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx / mlx-lm) |

## Arquitectura y entrenamiento

La ficha del modelo no detalla la arquitectura interna más allá de indicar que es un transformer Qwen3 de 4.000 millones de parámetros cuantizado a 4 bits en formato MLX. El modelo base declarado es Qwen/Qwen3-4B-SafeRL, de Qwen (Alibaba), con una ventana de contexto de 32.000 tokens. El sufijo "SafeRL" indica un ajuste posterior mediante aprendizaje por refuerzo con objetivos de seguridad, aunque no se especifican en la información disponible el conjunto de datos, el número de tokens de entrenamiento ni el método exacto de RLHF/DPO aplicado.

La innovación técnica destacable de este checkpoint es el proceso de cuantización de Xylolabs, que el autor documenta con métricas de fidelidad respecto al modelo en BF16 en tres dominios: WikiText-2, conversación (chat) y prosa de validación (held-out). La versión de 4 bits obtiene una divergencia KL media de 0,0644 y un 89,1 % de coincidencia top-1, lo que supone una mejora sustancial frente a la cuantización de 3 bits del mismo autor (KL 0,2252; top-1 80,7 %) y se acerca a la de 6 bits (KL 0,0044; top-1 97,3 %). Otro aspecto notable es que el peso efectivo queda por debajo de 4,5 bpw, lo que permite reducir el espacio en disco a 2,318 GB desde los 4,274 GB de la versión de 8 bits.

## Capacidades

- Generación de texto conversacional en modo chat, heredada del modelo base Qwen3.
- Razonamiento y generación de código y matemáticas, capacidades estándar de la familia Qwen3, aunque no se desglosan en la ficha.
- Generación multi-turno dentro de una ventana de 32.000 tokens.
- Alineamiento de seguridad reforzado mediante el ajuste SafeRL del modelo base, que prioriza respuestas seguras en contextos sensibles.
- Ejecución nativa sobre Apple Silicon mediante mlx-lm, con soporte de Python y CLI.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de pensamiento.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo se ejecuta directamente con mlx-lm en un Mac con chip de la serie M, sin necesidad de GPU dedicada ni de conexión a internet, lo que resulta adecuado para privacidad en el puesto de trabajo.
- Prototipado rápido de chatbots: el formato de 2,318 GB permite cargarlo y descargarlo en segundos, acelerando la iteración en entornos de desarrollo sobre Apple Silicon.
- Evaluación de modelos Qwen3 antes de pasar a producción: la cuantización de 4 bits conserva un 89,1 % de acuerdo top-1 con BF16, suficiente para pruebas funcionales y de prompt engineering sobre un modelo de referencia.
- Aplicaciones de escritorio o herramientas CLI con IA integrada: el tamaño reducido y la API de mlx-lm encajan con proyectos que necesitan inferencia embebida en una aplicación nativa de macOS.
- Educación e investigación sobre cuantización: las métricas KL y top-1 publicadas por el autor proporcionan una referencia útil para estudiar el impacto de la cuantización de 4 bits en modelos de 4B.
- Despliegue en equipos con memoria unificada limitada (8 o 16 GB): el modelo cabe con holgura junto a otros procesos, algo que no ocurre con la versión de 8 bits de 4,274 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización respecto a BF16:

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 3-bit | 1,713 GB | 0,2443 | 0,2109 | 0,2205 | 0,2252 | 80,7 % |
| **Xylolabs MLX 4-bit** | 2,318 GB | 0,0644 | 0,0620 | 0,0669 | 0,0644 | 89,1 % |
| Xylolabs MLX 6-bit | 3,366 GB | 0,0048 | 0,0043 | 0,0041 | 0,0044 | 97,3 % |
| mlx-lm 6-bit RTN | 3,366 GB | 0,0114 | 0,0099 | 0,0112 | 0,0108 | 95,9 % |
| Xylolabs MLX 8-bit | 4,274 GB | 0,0020 | 0,0016 | 0,0020 | 0,0019 | 97,9 % |

Una divergencia KL menor indica mayor cercanía al modelo en BF16; top-1 mide la coincidencia del token elegido entre cuantizado y BF16.

## Requisitos de hardware

- VRAM/memoria unificada: alrededor de 2,3 GB solo para los pesos en 4 bits; el consumo total depende de la longitud de contexto y del estado KV, no cuantificado con los datos disponibles.
- Hardware recomendado: exclusivamente Apple Silicon (series M1, M2, M3, M4 y posteriores) con mlx-lm; el formato MLX no está pensado para GPUs NVIDIA o AMD.
- Consumer GPU: no procede, es un formato para memoria unificada de Apple.
- Despliegue: mlx-lm (Python y CLI `mlx_lm.generate`), con instalación mediante `pip install -U mlx-lm`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Biblioteca |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-SafeRL-MLX-4bit | 4B | 32K | 4 bits MLX | Apache 2.0 | mlx-lm |
| Xylolabs Qwen3-4B-SafeRL-MLX-8bit | 4B | 32K | 8 bits MLX | Apache 2.0 | mlx-lm |
| Xylolabs Qwen3-4B-SafeRL-MLX-3bit | 4B | 32K | 3 bits MLX | Apache 2.0 | mlx-lm |
| Qwen/Qwen3-4B-SafeRL (base, BF16) | 4B | 32K | BF16 | Apache 2.0 | transformers |

La versión de 4 bits ofrece el mejor compromiso entre espacio en disco (2,318 GB) y fidelidad (89,1 % top-1) frente a las variantes de 3 y 8 bits del mismo autor. Frente al modelo base en BF16, este checkpoint reduce el tamaño de los pesos aproximadamente a la mitad y añade la ruta de inferencia nativa de mlx-lm en Apple Silicon.

## Limitaciones y advertencias

- Restricción de hardware: solo se puede ejecutar con MLX en Apple Silicon; no es desplegable directamente en GPUs NVIDIA o AMD sin conversión a otro formato.
- La cuantización de 4 bits introduce diferencias respecto al modelo en BF16 (KL media 0,0644; top-1 89,1 %), que pueden manifestarse en tareas sensibles a la precisión, como código y matemáticas.
- No hay datos sobre idiomas soportados ni overfitting de dominio.
- La model card no documenta sesgos, riesgo de alucinación ni evaluación en inglés/español.
- Aunque la licencia Apache 2.0 permite uso comercial, no se publica información sobre los datos de entrenamiento del modelo base ni sobre los criterios del ajuste SafeRL.
- No se ha verificado el número de parámetros del recuento automático de Hugging Face; el tamaño de pesos y la VRAM no deben inferirse de ese recuento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-4bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proceso de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Versión de 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit
- Versión de 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Versión de 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Benchmarks de terceros: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit/blob/main/BENCHMARKS.md
