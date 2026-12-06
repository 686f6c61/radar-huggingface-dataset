# vipenl26/anlp-a3-mamba

## Resumen

anlp-a3-mamba es un modelo de secuencia decoder-only basado en la arquitectura Mamba (state space model selectivo), implementado desde cero en PyTorch sin dependencias de `mamba-ssm` ni `fla`. Fue desarrollado por el usuario vipenl26 como parte de la asignación 3 (Parte A) del curso ANLP Monsoon 2026. El modelo resuelve una tarea muy concreta: descifrado de texto cifrado con un esquema de cifrado por flujo determinista, condicionado por el tipo de cifrado.

Con apenas 3.964.416 parámetros, 9 capas y una dimensión de modelo de 256, se trata de un modelo de laboratorio académico orientado a demostrar la viabilidad de Mamba para modelado de secuencias en una tarea de descifrado condicionado. Su relevancia es fundamentalmente didáctica y de investigación: permite estudiar cómo un SSM pequeño aprende dependencias de prefijo en un cifrado determinista, y documenta de forma explícita las limitaciones de generalización fuera del conjunto de entrenamiento.

El modelo se entrenó como prefix LM sobre el formato `[BOS] ciphertext [SEP] plaintext [EOS]`, calculando la pérdida únicamente sobre el span de plaintext. Alcanzó una precisión de token de validación de 0,8364. La model card advierte que, pese a esa métrica, el modelo solo recupera por completo plaintexts que aparecen en el conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM selectivo, decoder-only) |
| Parametros totales | 3.964.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoint PyTorch cargado via `load_checkpoint`) |

## Arquitectura y entrenamiento

El modelo es un decoder-only basado en Mamba, la familia de state space models selectivos que sustituye la atención por una recurrencia lineal con parámetros dependientes de la entrada. La implementación es propia en PyTorch, sin usar las librerías `mamba-ssm` ni `fla`, lo que la hace útil como referencia didáctica. La configuración concreta es d_model = 256, 9 capas y longitud máxima de secuencia de 256 tokens. El coste analítico declarado es de 2.115.764.224 FLOPs por secuencia de 256 tokens.

El entrenamiento se realizó como prefix LM sobre pares `[BOS] ciphertext [SEP] plaintext [EOS]`, con la pérdida aplicada solo al span de plaintext. Se usó el dataset revisado `data_new` (publicado el 2026-11-11), con pares que cumplen `len(cipher) + len(plain) <= 253`, 200.000 pares durante 2 épocas y una tasa de aprendizaje de 0,001. La model card indica que el cifrado es un cifrado de flujo determinista con clave derivada del prefijo del plaintext, y que tras eliminar los 18 símbolos de puntuación nulos el cifrado queda alineado 1:1 con el plaintext. No se documenta uso de RLHF, DPO ni datos multilingües.

## Capacidades

- Descifrado condicionado: dado un ciphertext y una indicación de cifrado, genera el plaintext correspondiente sobre el span de salida.
- Modelado de secuencias con SSM selectivo: aprende dependencias de prefijo en secuencias de hasta 256 tokens.
- Condicionamiento por tipo de cifrado ("cipher conditioning" real según la model card).
- Generación autoregresiva de texto limitada al dominio de la tarea de descifrado.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; el modelo está entrenado sobre un dataset sintético de cifrado, no sobre corpus lingüísticos generales.

## Casos de uso

- Investigación educativa sobre SSM: sirve como implementación de referencia en PyTorch de un Mamba decoder-only para estudiar el flujo de entrenamiento y la dinámica de estados en cursos de procesamiento de lenguaje natural.
- Análisis de generalización en tareas de cifrado: permite reproducir el experimento de la model card y medir hasta qué punto un modelo de ~4M de parámetros memoriza frente a generalizar en descifrado determinista.
- Benchmark de implementaciones Mamba: útil para comparar el rendimiento de una implementación propia frente a `mamba-ssm` o `fla` en términos de precisión y FLOPs.
- Prototipado de pipelines de descifrado condicionado: el formato prefix LM con separador permite experimentar con variantes de la tarea (otros cifrados, otras longitudes) reutilizando el código de carga.
- Docencia y trabajos de asignatura: base para que estudiantes extiendan el modelo con más capas, mayor contexto o datasets distintos y comparen resultados.
- Estudio de límites de memorización: dado que solo recupera plaintexts vistos en entrenamiento, es un caso práctico para ilustrar el sobreajuste y diseñar métricas de evaluación más allá de la precisión de token.
- Reproducibilidad de experimentos académicos: al estar publicado con licencia MIT y código de carga documentado, facilita replicar los resultados del informe asociado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de token en validacion | 0,8364 |
| FLOPs analiticos por secuencia de 256 tokens | 2.115.764.224 |
| Parametros totales | 3.964.416 |
| Epocas de entrenamiento | 2 |
| Pares de entrenamiento | 200.000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (≈16 MB de pesos) más overhead de activaciones y estados; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: carga mediante `huggingface_hub.snapshot_download` y `part1.hf_utils.load_checkpoint`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anlp-a3-mamba | 3,96 M | 256 | Mamba | MIT | Hugging Face |
| Mamba-130M | 130 M | 2048 | Mamba | Apache 2.0 | Hugging Face |
| Mamba-370M | 370 M | 2048 | Mamba | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 | Transformer | MIT | Hugging Face |

La comparación es orientativa: los modelos Mamba oficiales y GPT-2 small son modelos de propósito general con contextos y volúmenes de entrenamiento mucho mayores, mientras que anlp-a3-mamba es un modelo académico especializado en una única tarea de descifrado.

## Limitaciones y advertencias

- Generalización nula fuera del conjunto de entrenamiento: según la model card, solo recupera por completo plaintexts que aparecen en el conjunto de entrenamiento; no descifra plaintexts no vistos en su totalidad.
- Métrica engañosa: la precisión de token de 0,8364 no implica descifrado correcto, ya que el modelo acierta los primeros caracteres pero falla en la recuperación completa.
- Contexto muy limitado: 256 tokens, insuficiente para la mayoría de aplicaciones reales.
- Dominio restringido: entrenado exclusivamente sobre pares ciphertext/plaintext sintéticos; no es un modelo de lenguaje general.
- Idiomas: no se documenta soporte multilingüe ni corpus lingüístico; no debe usarse para generación de texto libre.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre datos sintéticos no se han realizado evaluaciones de sesgo.
- Riesgo de alucinación: alto en cualquier uso fuera de la tarea de descifrado; el modelo no está diseñado para responder preguntas ni generar contenido fiable.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no ofrece garantías y su utilidad práctica fuera del ámbito académico es muy limitada.
- Dependencia de código externo: la carga requiere el paquete `part1` del autor, no incluido en el repositorio de Hugging Face según la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vipenl26/anlp-a3-mamba
- Repositorio Mamba original (referencia): https://github.com/state-spaces/mamba
- Paper Mamba: https://arxiv.org/abs/2312.00752
- Librería `mamba-ssm`: https://github.com/state-spaces/mamba
- Librería `fla` (Flash Linear Attention): https://github.com/fla-org/flash-linear-attention
