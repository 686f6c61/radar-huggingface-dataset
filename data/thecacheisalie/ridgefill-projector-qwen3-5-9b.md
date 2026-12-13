# TheCacheIsALie/RidgeFill-Projector-Qwen3.5-9B

## Resumen

RidgeFill-Projector-Qwen3.5-9B es un conjunto de mapas ridge (matrices de proyección lineal) para acelerar el prefill de Qwen3.5-9B, un modelo híbrido de atención y capas Gated DeltaNet desarrollado por Alibaba Qwen. No es un modelo de lenguaje en sí: son ficheros de pesos auxiliares que permiten predecir el estado de entrada de las capas superiores a partir del estado de una capa intermedia, evitando ejecutar esas capas en su totalidad durante el prefill. Lo publica el usuario TheCacheIsALie y acompaña al preprint *RidgeFill: Training-Free Late-Layer Cache Fill for Faster Prefill* de Johnston y Smith (2026).

La técnica, denominada RidgeFill, ajusta una proyección ridge por capa en forma cerrada (sin entrenamiento por gradiente) sobre texto de calibración. Para cada fila del prompt que no sea exacta, la capa superior escribe su caché KV a partir de la predicción en lugar de ejecutarse completa; las últimas miles de tokens, las filas seleccionadas por atención y todos los pasos de decodificación sí ejecutan el modelo completo. El resultado declarado es una reducción del coste de prefill con una pérdida de calidad no inferior a 2 puntos en RULER para el split primario.

El repositorio contiene cuatro ficheros safetensors correspondientes a cuatro profundidades de split (8, 12, 16 y 20 de 32 capas), con un tamaño total de 2,4 GB. La licencia es Apache 2.0 y el modelo base es Qwen/Qwen3.5-9B (revisión c2022362), aunque estos mapas solo cubren su ruta de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mapas ridge lineales (una matriz [4096, 4097] por capa) para el modelo híbrido atención + Gated DeltaNet Qwen3.5-9B |
| Parámetros totales | No disponible (el modelo base Qwen3.5-9B tiene 9B; los mapas son auxiliares) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (evaluado de 8K a 64K en RULER) |
| Tipos de cuantización | No disponible (los tensores se distribuyen en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

Los ficheros no contienen un transformer, sino un tensor bf16 `layer.L` de forma [4096, 4097] (pesos más bias) por cada capa L situada por encima del punto de split. Cada mapa se ajusta en forma cerrada con regresión ridge (λ = 0,03) sobre 839.652 filas procedentes de 71 documentos de calibración, en una sola pasada. El split primario es 12 de 32 capas; los otros splits (8, 16 y 20) ofrecen distintos compromisos entre ahorro de cómputo y fidelidad.

El mecanismo: las capas inferiores se ejecutan exactamente hasta el split. Para cada fila del prompt no exacta, el mapa ridge de cada capa posterior predice la entrada de esa capa a partir del estado de la capa de split, y la capa escribe su caché desde la predicción en lugar de ejecutarse completa. Sus proyecciones key y value propias se aplican sin cambios y, en capas Gated DeltaNet, también su actualización de estado recurrente. La idea procede de DeepSeek-V4.1-Flash, donde la proyección se entrena dentro del modelo; aquí se retrofita sin entrenamiento. No se descarta ningún token.

## Capacidades

- Aceleración de prefill para Qwen3.5-9B mediante sustitución de la ejecución de capas superiores por una predicción lineal.
- Funciona sobre la ruta de texto del modelo base; no se declara soporte para otras modalidades.
- Cuatro profundidades de split configurables (8, 12, 16 y 20 de 32 capas) para ajustar el equilibrio velocidad/calidad.
- Selección de filas exactas guiada por atención, que recupera la calidad del modelo exacto en la región rellenada.
- Compatible con decodificación completa: todos los pasos de generación ejecutan el modelo sin modificar.
- No incorpora tool calling, agentes ni capacidades multilingües propias: estas dependen íntegramente de Qwen3.5-9B.
- No es un modelo servible por sí mismo: requiere la implementación de referencia (`code/kva`) del repositorio de datos.

## Casos de uso

- Reducción de latencia en prefill de prompts largos: en escenarios de RAG o análisis de documentos de 8K a 64K tokens, los mapas evitan ejecutar las capas superiores sobre la mayor parte del prompt, disminuyendo el tiempo hasta el primer token en el modelo base.
- Servicio de chat con contexto extenso: al mantener exactas las últimas miles de tokens y todos los pasos de decodificación, se preserva la coherencia de la respuesta reciente mientras se acelera el procesamiento del histórico.
- Evaluación e investigación de técnicas de aceleración: sirve como referencia reproducible para comparar relleno de caché ridge frente a relleno por identidad u otros proyectores, con los splits y hashes documentados.
- Experimentación con el fork de llama.cpp: el repositorio enlaza un fork específico (`llama.cpp-ridgefill`) para probar la técnica en un motor de inferencia local.
- Ajuste de compromiso calidad/rendimiento: los cuatro splits permiten seleccionar el punto de corte según la tolerancia a la pérdida de calidad (de +0,033 nats en split 8 a +0,008 nats en split 20 frente al modelo exacto).
- Reproducción de resultados académicos: los ficheros con sha256 verificable permiten replicar las mediciones del estudio de referencia sobre Qwen3.5-9B.

## Benchmarks y rendimiento

Resultados del estudio de referencia con cola exacta de 4.096 tokens, split 12:

| Medida | Valor |
|---|---|
| RULER en región rellenada, RidgeFill − relleno por identidad (219 muestras, 8K–64K) | +3,3 puntos [−1,3, +7,8] |
| RULER en región rellenada, RidgeFill + filas seleccionadas por atención − exacto | 0,0 puntos (cota inferior −1,36; no inferior a 2 puntos) |
| Pérdida en tokens clave, RidgeFill − relleno por identidad | −0,347 nats [−0,523, −0,196] |
| Pérdida en tokens nuevos frente a exacto, splits 8 / 12 / 16 / 20 | +0,033 / +0,024 / +0,017 / +0,008 nats |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM adicional para los mapas: entre 0,4 GB (split 20) y 0,8 GB (split 8) en bf16, sumados a los requisitos del modelo base Qwen3.5-9B.
- GPU recomendadas: no especificadas en la información; el modelo base de 9B requiere en torno a 18 GB en bf16, por lo que encaja en A100, H100, L40S o RTX 4090 (24 GB) con cuantización o en FP16 ajustado.
- GPU de consumo: los mapas en sí caben en cualquier GPU con margen; el límite lo impone el modelo base.
- Despliegue: implementación de referencia `code/kva` del repositorio de datos y fork `llama.cpp-ridgefill`. No se declara soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles de forma numérica; el beneficio se mide en puntos de RULER y nats de pérdida, no en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RidgeFill-Projector-Qwen3.5-9B | Mapas ridge de aceleración de prefill | Auxiliares (4 ficheros, 2,4 GB) | No disponible | Apache 2.0 | Hugging Face |
| Q3-8B-KVA-Projector (kishida) | Proyector con cabezas key/value entrenadas para Qwen3-8B | Auxiliares | No disponible | No disponible | Hugging Face |
| DeepSeek-V4.1-Flash | Modelo con proyección integrada en entrenamiento | No disponible | No disponible | No disponible | No disponible |

La comparación directa con modelos de lenguaje completos no aplica: este artefacto es un complemento del modelo base y su rendimiento se mide en calidad de relleno de caché, no en tareas generativas.

## Limitaciones y advertencias

- No es un modelo autónomo: sin Qwen3.5-9B y la implementación de referencia no produce ninguna salida.
- Solo cubre la ruta de texto del modelo base; no se declara soporte para otras modalidades de Qwen3.5-9B.
- El soporte en motores de inferencia es limitado: únicamente la implementación de referencia y un fork de llama.cpp; no hay integración con vLLM, TGI u Ollama.
- Los resultados publicados son del preprint (no revisado por pares) y con intervalos de confianza amplios; la ganancia en RULER (+3,3 puntos) incluye el cero en su intervalo.
- La pérdida en tokens nuevos frente al modelo exacto es pequeña pero no nula en todos los splits.
- Riesgo de que existan ficheros con el mismo nombre pero ajustes anteriores: el autor recomienda verificar el sha256.
- No se documentan sesgos, idiomas ni comportamiento de alucinación propios; hereda los del modelo base.
- Uso comercial permitido por Apache 2.0, pero sujeto también a la licencia del modelo base Qwen3.5-9B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheCacheIsALie/RidgeFill-Projector-Qwen3.5-9B
- Repositorio de datos y código: https://github.com/Approximate-Science/ridgefill-data
- Fork de llama.cpp: https://github.com/Approximate-Science/llama.cpp-ridgefill
- Perfil del autor: https://huggingface.co/TheCacheIsALie
- Preprint RidgeFill (DOI): https://doi.org/10.5281/zenodo.23890247
- Nota técnica anterior (DOI): https://doi.org/10.5281/zenodo.23179168
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
