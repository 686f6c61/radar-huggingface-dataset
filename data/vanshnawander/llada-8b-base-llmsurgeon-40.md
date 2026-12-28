# vanshnawander/LLaDA-8B-Base-LLMSurgeon-40

## Resumen

LLaDA-8B-Base-LLMSurgeon-40 es una versión podada del modelo de difusión enmascarada LLaDA-8B-Base (GSAI-ML), publicada por el usuario vanshnawander. Se trata de un experimento de poda estructurada mediante la técnica LLM Surgeon (van der Ouderaa et al., ICLR 2024) aplicada con un esquema de 40 disparos hasta eliminar el 40 % de los pesos en las capas lineales de cada bloque decodificador. El repositorio contiene los pesos en formato safetensors en precisión BF16, con un total de 8.015.581.184 parámetros, y mantiene la forma densa del modelo original (las filas y columnas eliminadas se anulan, no se recortan).

El modelo resulta relevante como línea base de investigación para estudiar cómo se comporta la poda estructurada de tipo KFAC cuando se adapta al objetivo de difusión enmascarada de LLaDA, en lugar del objetivo autorregresivo estándar. El repo no incluye datos de licencia, idiomas ni métricas de evaluación, y el pipeline no está definido, por lo que debe considerarse un artefacto experimental para laboratorio más que un modelo listo para producción.

### Diferencias respecto al modelo base

- Poda global con umbral lineal aplicado a filas y columnas de cada capa lineal del decodificador, guiada por la curvatura KFAC del propio objetivo de difusión enmascarada.
- Pérdida usada: entropía cruzada sobre tokens enmascarados normalizada por t, con t muestreada de U(eps, 1).
- Calibración: las mismas 128 ventanas de 2048 tokens de WikiText-2 (semilla 42) empleadas por los baselines SparseGPT, SinkAware y SliceGPT.
- Configuración completa en `pruning_statistics.json` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión enmascarada (LLaDA), con poda estructurada KFAC sobre capas lineales del decodificador |
| Parametros totales | 8.015.581.184 (metadatos del Hub; forma densa conservada tras la poda) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; pesos entrenados/podados en FP32 y guardados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16); requiere `trust_remote_code=True` |
| Modelo base | GSAI-ML/LLaDA-8B-Base (commit 0f2787f2d87eac5eed8a087d5ecd24277e6255b2) |
| Tamaño del repositorio | 16.0 GB |
| Porcentaje de poda | 40 % de los pesos de las capas lineales (medido 0.4000) |

## Arquitectura y entrenamiento

LLaDA-8B-Base es un modelo generativo de difusión enmascarada construido sobre un transformer denso de aproximadamente 8 000 millones de parámetros. En lugar de predecir el siguiente token de forma autorregresiva, genera texto denoising de forma iterativa: se enmascaran tokens y el modelo aprende a predecirlos. La variante LLMSurgeon-40 hereda esta arquitectura y este objetivo de entrenamiento, sin reentrenamiento adicional; el único cambio respecto al base es la eliminación (anulación a cero) de filas y columnas en las capas lineales del decodificador, manteniendo la forma densa del tensor.

La poda se realizó con el algoritmo LLM Surgeon de van der Ouderaa et al. (ICLR 2024), usando curvatura KFAC del objetivo de difusión enmascarada propio del modelo. Se aplicó un umbral global y una programación lineal de 40 disparos que alcanza una fracción eliminada del 40 % (valor medido 0.4000). La calibración empleó 128 ventanas de 2048 tokens de WikiText-2 con semilla 42, idénticas a las usadas por los baselines SparseGPT, SinkAware y SliceGPT. El proceso se ejecutó en FP32 y los pesos se guardaron en BF16, con una verificación de recarga posterior. No hay información sobre RLHF, DPO ni datos adicionales de entrenamiento.

## Capacidades

- Generación de texto mediante mecanismo de difusión enmascarada (denoising iterativo), no autorregresivo.
- Razonamiento general y modelado de lenguaje, heredado del modelo base.
- Capacidad de inundación controlada por máscaras, con el patrón de inferencia propio de la familia LLaDA.
- No hay evidencia en la información proporcionada de soporte de tool calling, function calling ni agentes.
- No hay información sobre soporte multilingüe, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Como experimento de poda, las capacidades efectivas deben validarse empíricamente; el autor no publica resultados de evaluación.

## Casos de uso

- Investigación en compresión de modelos: servir de línea base reproducible (misma calibración y semilla que otros métodos) para comparar LLM Surgeon frente a SparseGPT, SinkAware y SliceGPT en modelos de difusión enmascarada.
- Estudio de robustez de la poda en modelos no autorregresivos: analizar cómo afecta la eliminación de curvatura KFAC de filas/columnas a la calidad de muestreo en denoising iterativo.
- Benchmarking académico de métodos de poda: el repositorio publica la configuración de calibración y el porcentaje de poda medido, lo que permite reproducir experimentos con el mismo protocolo.
- Experimentos de eficiencia de memoria: aunque la forma densa se mantiene, los pesos nulos (40 % de ciertas proyecciones) pueden aprovecharse para medir el efecto de sparsity en kernels de inferencia específicos.
- Validación de recarga con `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)` en pipelines de evaluación propios.
- Análisis comparativo de la degradación de capacidad generativa tras poda estructural en el intervalo de 8B, un tamaño todavía costoso de estudiar con modelos de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta la fracción de pesos eliminada (0.4000 medido) y la configuración de calibración (128 ventanas de WikiText-2, 2048 tokens, semilla 42). No hay datos de perplejidad, MMLU, HumanEval, GSM8K ni de calidad de generación.

## Requisitos de hardware

- Peso del repositorio: 16,0 GB en BF16, lo que en inferencia de memoria requiere en torno a 16 GB solo para los pesos (más activaciones y caché de KV).
- No cabe en GPU de consumo de 8 GB; sí podría cargarse en GPU de 24 GB (RTX 4090) si se usa cuantización adicional, no documentada en este repositorio.
- Para BF16 sin cuantizar, se recomienda A100 40 GB, H100 80 GB o equivalentes con al menos ~20-24 GB efectivos para margen de activaciones.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (modo documentado). No hay información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles. Al tratarse de un modelo de difusión enmascarada, la inferencia requiere múltiples pasos de denoising, lo que incrementa el coste computacional frente a un decoder autorregresivo equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Base-LLMSurgeon-40 (este) | 8,016 B (forma densa, 40 % podado en capas lineales) | No disponible | Artefacto experimental, sin eval publicada | No disponible | Repo HF vanshnawander, 0 descargas, 0 likes |
| GSAI-ML/LLaDA-8B-Base | ~8 B | No disponible en la info | Modelo base de difusión enmascarada | No disponible en la info | Repo oficial en HF |
| SparseGPT / SinkAware / SliceGPT sobre LLaDA-8B-Base | ~8 B | No disponible | Baselines de poda citados en la model card | No disponible | No disponibles |

No hay datos suficientes para comparar rendimiento numérico con rivales de la misma categoría (poda de modelos de difusión enmascarada) ni se dispone de cifras de benchmarks del propio modelo.

## Limitaciones y advertencias

- Artefacto experimental con 0 descargas y 0 likes; no ha sido evaluado de forma independiente.
- Sin licencia declarada en el repositorio: el uso comercial presenta incertidumbre legal y debe verificarse contra la licencia del modelo base GSAI-ML/LLaDA-8B-Base.
- Sin información sobre idiomas soportados, contexto máximo ni sesgos conocidos.
- Al ser una poda del 40 % sin reentrenamiento anunciado, es esperable degradación de calidad generativa, pero no hay mediciones publicadas para cuantificarla.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del autor (riesgo de seguridad en producción).
- La forma densa de los tensores no se reduce: los beneficios de la poda no se traducen automáticamente en ahorro de memoria sin kernels de sparsity o una cuantización específica.
- Depende de un modelo base de difusión enmascarada, cuyo ecosistema de despliegue y herramientas es menor que el de los modelos autorregresivos estándar.
- No hay datos de latencia ni throughput; los modelos de difusión enmascarada suelen ser más costosos por paso que decoders autorregresivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Base-LLMSurgeon-40
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Base
- Paper de referencia de la técnica (LLM Surgeon, van der Ouderaa et al., ICLR 2024): no disponible como enlace en la información proporcionada
- Paper de LLaDA original: no disponible como enlace en la información proporcionada
- Configuración de poda: archivo `pruning_statistics.json` dentro del repositorio del modelo
- Demo o espacio: no disponible
