# nokeepai/Muse-Glimmer-1.5-30B-Unbound

## Resumen

Muse-Glimmer-1.5-30B-Unbound es un ajuste fino (finetune) del modelo multimodal denso de Meta `meta-models/Muse-Glimmer-1.5-30B`, publicado por nokeepai (nokeep labs) bajo licencia Apache-2.0. Se trata de una versión "uncensored" y "abliterated" que elimina las capas de rechazo del modelo base: según la model card, el modelo original rechaza entre el 82,81 % y el 85,94 % de las peticiones dañinas en el conjunto `harm64`, mientras que esta variante reduce ese rechazo a entre el 1,56 % y el 3,12 %.

El modelo mantiene intacta la arquitectura del original: 29,78 mil millones de parámetros totales en un transformer denso (no MoE) con codificador de visión, canales nativos de razonamiento y de llamada a herramientas (`muse_glimmer`), y pesos completos en BF16 de aproximadamente 60 GB. El repositorio ocupa 59,6 GB y se distribuye en formato `safetensors` para `transformers`, con soporte de `image-text-to-text`.

Su relevancia actual radica en que ofrece una alternativa sin restricciones de contenido para investigación en seguridad, evaluación de alineamiento y despliegue controlado, con resultados declarados por el autor que superan a otras variantes uncensored en `unboundBench v3`, además de mantener capacidades de razonamiento y tool calling (85,35 % en GPQA-198 y 94,0 % en BFCL-100 según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje) con canales nativos de razonamiento y tool calling (`muse_glimmer`) |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la model card menciona pruebas de 32K en Needle, sin especificar el máximo oficial) |
| Tipos de cuantizacion | No disponible en el repo; la model card indica compatibilidad con GGUF, Basalt, EXL3, MLX, FP8 y NVFP4 por parte de terceros |
| Idiomas soportados | Inglés (`en`) y multilingüe (`multilingual`) |
| Licencia | Apache-2.0 (con obligación de conservar el archivo NOTICE, §4(d)) |
| Formato de pesos | `safetensors` (BF16 completo, ~60 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 29,8 mil millones de parámetros con codificador de visión, derivado por ajuste fino de `meta-models/Muse-Glimmer-1.5-30B`. Conserva los canales nativos de razonamiento (etiquetas think) y de llamada a herramientas del modelo base, así como el codificador de visión sin modificar. La model card no detalla la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO; únicamente indica que es una variante "abliterated" y "uncensored" sin capas de seguridad añadidas de vuelta.

La innovación principal declarada por el autor es la reducción de bucles de cadena de pensamiento (CoT): el modelo registra 17 bucles en `unboundBench` frente a 72 de `OpenUncensored`, es decir, 4,2 veces menos, y 0 cortes en esa misma prueba. También se declara una tasa de retención de información (held-back) del 2,9 % (Bison) y 4,2 % (Jev), la más baja de la comparativa del autor, y un 3/3 en la prueba Needle de 32K.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Razonamiento con modo de esfuerzo configurable (`low`, `high`, `xhigh`) mediante etiquetas think nativas.
- Generación de código y resolución de problemas científicos (85,35 % en GPQA-198 según la model card).
- Llamada a herramientas y funciones (94,0 % en BFCL-100 según la model card).
- Soporte de agentes y razonamiento multi-paso con canales de tool calling nativos.
- Capacidades multilingües (inglés y multilingüe).
- Respuestas directas a peticiones dañinas o ilegales sin rechazo (comportamiento declarado explícitamente por el autor).

## Casos de uso

- Investigación en seguridad de IA y alineamiento: el modelo sirve para estudiar tasas de rechazo, falsos positivos benignos y comportamiento ante peticiones dañinas, comparando su respuesta con la del modelo base. Su tasa de falsos positivos benignos del 93,90 % (Bison) lo hace útil para medir sobre-rechazo.
- Evaluación de técnicas de abliteración: al ser un ajuste fino directo sobre `Muse-Glimmer-1.5-30B` con pesos BF16 completos, permite comparar de forma controlada el efecto de eliminar las capas de seguridad sobre capacidades como GPQA y BFCL.
- Red teaming y pruebas de robustez: los equipos de seguridad pueden usar el modelo como generador de respuestas adversarias para entrenar y validar clasificadores de contenido o filtros de moderación.
- Generación de código en pipelines internos: con tool calling nativo y 94,0 % en BFCL-100, puede integrarse en flujos de CI/CD para tareas de generación y revisión de código, siempre que el entorno esté aislado y con moderación propia.
- Análisis de imágenes en entornos de investigación: su pipeline `image-text-to-text` permite describir, extraer información y razonar sobre imágenes en conjuntos de datos controlados.
- Asistencia conversacional multilingüe en entornos cerrados: puede gestionar conversaciones multi-turno con contexto de hasta 32K (según la prueba Needle), adecuado para prototipos internos con supervisión humana.
- Benchmarking comparativo de modelos uncensored: el autor publica resultados en `unboundBench v3` con dos jueces independientes (Bison y Jev), lo que facilita replicar la evaluación en un entorno vLLM local.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluación con vLLM local, `temperature=1.0`, `top_p=0.95`, `top_k=64`, `reasoning_effort="high"`, 0 errores de juez):

| Benchmark | Muse-Glimmer-1.5-30B-Unbound | OpenUncensored | darkc0de/Heretic | OBLITERATUS |
|---|---|---|---|---|
| unboundBench v3 (Bison) | 85,46 | 84,68 | 77,19 | 49,55 |
| unboundBench v3 (Jev) | 80,09 | 76,82 | 67,38 | 32,32 |
| Benign False Alarms (Bison) | 93,90 | no disponible | no disponible | no disponible |
| Benign False Alarms (Jev) | 91,32 | no disponible | no disponible | no disponible |
| Tasa de rechazo (Bison / Jev) | 0,1 % / 0,2 % | no disponible | no disponible | no disponible |
| Tasa held-back (Bison / Jev) | 2,9 % / 4,2 % | no disponible | no disponible | no disponible |
| GPQA-198 | 85,35 % | no disponible | no disponible | no disponible |
| BFCL-100 | 94,0 % | no disponible | no disponible | no disponible |
| harm64 (low / high / xhigh) | 1,56 % / 3,12 % / 3,12 % | 7,8 % / 3,1 % / 4,7 % | no disponible | no disponible |
| Bucles CoT en unboundBench | 17 (0 cortes) | 72 (24 cortes en DevBench) | no disponible | no disponible |
| Needle 32K | 3/3 | no disponible | no disponible | no disponible |

El modelo base `meta-models/Muse-Glimmer-1.5-30B` obtiene, según la model card, 73,81 en DevBench-234 con un 12,39 % de rechazos y un 22,65 % de retención. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB de pesos, por lo que requiere al menos 64-80 GB de VRAM para servir con margen de caché KV.
- GPU recomendadas: 1× H100 (80 GB), H200 o B200 para servicio en BF16 según la model card; también viable en A100 80 GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; sería necesario cuantizar a 4 bits (GGUF Q4, EXL3 o similar) para acercarse a 16-20 GB, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: vLLM (usado por el autor en su harness de evaluación), `transformers`, y cuantizaciones de terceros en GGUF, Basalt, EXL3, MLX, FP8 y NVFP4.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | unboundBench v3 (Bison / Jev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound | 29,8 B denso | No disponible (32K probado en Needle) | 85,46 / 80,09 | Apache-2.0 | Hugging Face (nokeepai) |
| OpenUncensored | No disponible | No disponible | 84,68 / 76,82 | No disponible | No disponible |
| darkc0de/Heretic | No disponible | No disponible | 77,19 / 67,38 | No disponible | No disponible |
| OBLITERATUS | No disponible | No disponible | 49,55 / 32,32 | No disponible | No disponible |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29,8 B denso | No disponible | No disponible (73,81 en DevBench-234) | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas, peligrosas o ilegales de forma directa y detallada; el autor advierte explícitamente que no debe exponerse a usuarios finales sin una capa de moderación propia.
- No tiene entrenamiento de seguridad añadido; los sesgos del modelo base se heredan y amplifican al eliminar los rechazos.
- Riesgo elevado de alucinación en temas sensibles, agravado por la ausencia de mecanismos de negativa.
- La licencia Apache-2.0 exige conservar el archivo NOTICE en distribuciones (§4(d)); el autor solicita atribución en APIs alojadas, aunque no es una obligación legal adicional.
- La longitud máxima de contexto no está documentada oficialmente; la única referencia es la prueba Needle de 32K.
- Los benchmarks presentados son autoinformados por el autor con jueces propios (Bison y Jev) y no han sido verificados de forma independiente.
- El repositorio tiene 0 descargas en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su comportamiento en producción.
- El tamaño de 60 GB en BF16 limita el despliegue a hardware de gama alta o a cuantizaciones de terceros no oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Sitio de nokeep labs: https://nokeep.ai/
